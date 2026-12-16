# Buyer's and Seller's Guide booklets

`content.py` holds the guide wording; `build.py` lays it out and renders
`assets/guides/rob-vettese-buyers-guide.pdf` and `rob-vettese-sellers-guide.pdf`
(5.5 x 8.5 in pages, table of contents with real page numbers, page count padded
to a multiple of 4 for booklet printing).

To rebuild after editing the text:

    npm i @fontsource/manrope@5      # in this folder, once
    pip install playwright pdfplumber qrcode && playwright install chromium
    python build.py

After rebuilding, bump the `?v=` number on the two PDF links in index.html.
