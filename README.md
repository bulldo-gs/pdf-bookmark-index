# Print a PDF bookmark index

Turn the bookmarks in a finished PDF into an editable index for a printed copy. The workbook keeps nested bookmark paths together. It shows the physical position in the PDF alongside the page label stored in the file. Your PDF stays on your computer.

[Open the example casebook](examples/casebook.pdf) · [Download its editable index](examples/bookmark-index.xlsx) · [View the edited, one-page printout](examples/edited-print-index.pdf)

## Try the example

The seven-page field-review casebook has an unnumbered cover, two pages of Roman-numeral front matter and two sites with matching **Evidence** headings. Open the bookmark pane in your PDF viewer and find each heading. North’s evidence starts at PDF position 5, labeled **2**. South’s starts at position 7, labeled **4**. The website bookmark and missing appendix have no local page number.

Open the index in a spreadsheet editor. In Google Sheets, choose **File → Import → Upload**, then select the XLSX. Edit a bookmark path for your printed copy. In **File → Print**, choose the current sheet and fit to width. Check the preview for long headings. The example printout renames South’s Evidence row and keeps its physical position 7 and label 4. Keep the physical position column if readers will use the PDF viewer as well as the paper copy.

## Index another PDF

Install Python 3.10 or later. Download and extract this repository, open a terminal in its directory, and run the following commands. On systems where Python is installed as `python3`, substitute that command for `python`.

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python bookmark_index.py examples/casebook.pdf my-index.xlsx
```

On Windows, use `.venv\Scripts\python.exe` for the last two commands. Replace the example PDF path with your own. Choose a new output filename on each run.

| Column | How to read it |
| --- | --- |
| Depth / Bookmark path | Trail from the root to the selected entry. Repeated headings under different parents remain separate. |
| PDF position | Physical page in the file, starting at 1. |
| PDF label | Page label recorded in the PDF’s numbering metadata. A blank cover stays blank. Compare a few labels with the numbers on the actual printed pages. |
| Check | Identifies internal pages, missing label metadata, unresolved targets and non-page actions. The extractor reads destinations without opening links. |

This index lists bookmark start pages. Where the PDF supplies no labels, you can fill those cells from your paper copy. For a locked PDF, run the tool on an unlocked copy you are authorized to use.

The workbook can stand alone as a printout or accompany a [bookmarked PDF packet](https://bulldo.gs/jobs/pdf-packet/#printed-bookmark-index).

## Check a double-sided print packet

A one-page agenda puts the following budget on its reverse. [Compare the continuous and double-sided meeting packets](examples/duplex/README.md), then run the index extractor. Watch the three bookmark positions change from 1, 2 and 4 to 1, 3 and 5.
