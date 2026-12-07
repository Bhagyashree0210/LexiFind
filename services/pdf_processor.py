
import fitz


def extract_pdf_text(file_bytes):

    pages = []

    with fitz.open(stream=file_bytes, filetype="pdf") as document:

        for page_number, page in enumerate(document, start=1):

            text = page.get_text().strip()

            pages.append({
                "page_number": page_number,
                "text": text
            })

    full_text = "\n".join(page["text"] for page in pages)

    return {
        "total_pages": len(pages),
        "word_count": len(full_text.split()),
        "full_text": full_text,
        "pages": pages
    }
