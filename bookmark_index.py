"""Create a printable XLSX from a PDF outline. Run with --help for usage."""
import argparse
import os
from tempfile import TemporaryDirectory
from pathlib import Path

from openpyxl import Workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.properties import PageSetupProperties
from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject, TextStringObject, NameObject


def target(node, pages, names):
    action = node.get("/A")
    if action is not None:
        action = action.get_object()
        if not isinstance(action, DictionaryObject):
            return None, "Unresolved action"
        kind = str(action.get("/S", ""))
        if kind != "/GoTo":
            return None, "Non-page action " + (kind or "(unspecified)")
        dest = action.get("/D")
    else:
        dest = node.get("/Dest")
    if dest is None:
        return None, "No destination"
    dest = dest.get_object()
    if isinstance(dest, (TextStringObject, NameObject)):
        named = names.get(str(dest)) or names.get(str(dest).lstrip("/"))
        if named is None:
            return None, "Unresolved named destination"
        dest = named.dest_array
    if isinstance(dest, ArrayObject) and len(dest):
        ref = dest[0]
        if isinstance(ref, IndirectObject):
            pos = pages.get((ref.idnum, ref.generation))
            if pos is not None:
                return pos, "Internal page"
    return None, "Unresolved page destination"


def bookmarks(reader):
    pages = {(p.indirect_reference.idnum, p.indirect_reference.generation): i
             for i, p in enumerate(reader.pages)}
    labels = reader.page_labels if "/PageLabels" in reader.root_object else None
    names = reader.named_destinations
    outline = reader.root_object.get("/Outlines")
    first = outline.get_object().get("/First") if outline else None
    pending = [(first, ())] if first else []
    seen = set()
    while pending:
        ref, ancestors = pending.pop()
        node = ref.get_object()
        identity = (ref.idnum, ref.generation) if isinstance(ref, IndirectObject) else id(node)
        if identity in seen:
            raise ValueError("Repeated outline reference. Check the PDF's bookmark tree.")
        seen.add(identity)
        title = str(node.get("/Title") or "(untitled)")
        path = (*ancestors, title)
        pos, state = target(node, pages, names)
        label = ""
        if pos is not None:
            if labels is None:
                state = "No PDF label tree"
            elif labels[pos]:
                label = labels[pos]
            else:
                state = "Blank PDF label"
        yield len(path), " › ".join(path), pos + 1 if pos is not None else None, label, state
        for key, parents in (("/Next", ancestors), ("/First", path)):
            child = node.get(key)
            if child is not None:
                pending.append((child, parents))


def make_index(source, output):
    reader = PdfReader(source)
    if reader.is_encrypted and not reader.decrypt(""):
        raise ValueError("Open an authorized, unlocked copy of the PDF.")
    book = Workbook()
    sheet = book.active
    sheet.title = "Bookmark index"
    sheet.append(["Depth", "Bookmark path", "PDF position", "PDF label", "Check"])
    for row_index, values in enumerate(bookmarks(reader), start=2):
        for column_index, value in enumerate(values, start=1):
            if isinstance(value, str):
                value = ILLEGAL_CHARACTERS_RE.sub("�", value)
            cell = sheet.cell(row_index, column_index, value)
            if isinstance(value, str):
                cell.data_type = "s"  # A bookmark title is literal text in a spreadsheet.
            cell.alignment = Alignment(vertical="top", wrap_text=True)
    for cell in sheet[1]:
        cell.fill = PatternFill("solid", fgColor="244457")
        cell.font = Font(color="FFFFFF", bold=True)
    for index, width in enumerate([8, 53, 15, 15, 33], start=1):
        sheet.column_dimensions[get_column_letter(index)].width = width
    sheet.freeze_panes = "C2"
    sheet.auto_filter.ref = sheet.dimensions
    sheet.print_title_rows = "1:1"
    sheet.print_area = sheet.dimensions
    sheet.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.fitToWidth = 1
    sheet.page_setup.fitToHeight = 0
    sheet.oddFooter.center.text = "Bookmark index  •  &P of &N"
    with TemporaryDirectory(dir=Path(output).parent) as staging:
        ready = Path(staging) / "index.xlsx"
        book.save(ready)
        os.link(ready, output)  # Publish the complete workbook without overwriting a file.
    return sheet.max_row - 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="PDF with bookmarks")
    parser.add_argument("output", type=Path, help="new .xlsx workbook")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".xlsx":
        parser.error("choose an .xlsx output name")
    try:
        count = make_index(args.source, args.output)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"{exc}\n")
    print(f"Wrote {count} bookmarks to {args.output}")
