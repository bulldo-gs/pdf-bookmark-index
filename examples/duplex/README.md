# Which side of the sheet starts each handout?

A repair club has a one-page agenda, a two-page budget and a one-page location proposal. A coordinator wants each document to start on a fresh front when the meeting packet is printed double-sided.

[Open the editable packet exercise](https://bulldo.gs/jobs/pdf-packet/?utm_source=github&utm_medium=repository&utm_campaign=duplex_packet#meeting-example) and choose **Try a bookmarked meeting packet**. In the continuous version the budget starts on page 2, behind the agenda. The proposal starts on page 4, behind the budget’s second page.

Choose **Start each document on a front side**, then **Prepare complete PDF packet**. The budget now starts on page 3 and the proposal on page 5. Page 2 is deliberately blank. Pick two-sided, long-edge printing and keep blank pages in your printer settings. The last proposal occupies the front of the third sheet.

[Download both packets and their editable bookmark indexes](https://github.com/bulldo-gs/pdf-bookmark-index/releases/download/duplex-workshop-v1/duplex-meeting-proofs.zip). To check the result yourself, use the [local index extractor](../../README.md#try-the-example) from the repository root with the downloaded PDFs:

```sh
.venv/bin/python bookmark_index.py duplex.pdf my-duplex-index.xlsx
```

The **PDF position** column should read 1, 3 and 5. Reorder the proposal above the budget in the browser, prepare another packet, then check its order with the extractor. Document names stay with the appropriate bookmark.

If the Sheets export you want to use contains a page transparency group, the [print-copy exercise](https://bulldo.gs/jobs/pdf-packet/#sheet-print-copy) shows how to make a separate print PDF. Keep the original and compare the result visually before sharing it. All meeting details are fictional.
