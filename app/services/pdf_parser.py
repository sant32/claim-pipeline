import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io


def extract_text_with_ocr(page):
    pix = page.get_pixmap()
    img_bytes = pix.tobytes("png")

    image = Image.open(io.BytesIO(img_bytes))
    text = pytesseract.image_to_string(image)

    return text


def pdf_to_pages(file_bytes):
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    pages = []

    for i, page in enumerate(doc):
        text = page.get_text()

        # 🔥 fallback to OCR
        if not text or len(text.strip()) < 50:
            text = extract_text_with_ocr(page)

        pages.append({
            "page_num": i + 1,
            "text": text
        })

    return pages