import fitz
import os

from image_reader import extract_image


def extract_pdf(path):
    doc = fitz.open(path)

    text = ""

    for page_num, page in enumerate(doc, start=1):

        page_text = page.get_text()

        if page_text.strip():
            print(f"Page {page_num} -> Text extracted successfully.")
            text += page_text

        else:
            print(f"Page {page_num} -> No text found. Running OCR...")

            pix = page.get_pixmap()

            temp_image = f"temp_page_{page_num}.png"
            pix.save(temp_image)
            try:
                text += extract_image(temp_image)
            finally:
                if os.path.exists(temp_image):
                    os.remove(temp_image)

    doc.close()

    return text


if __name__ == "__main__":
    extracted_text = extract_pdf("../data/Resources.pdf")
    print(extracted_text)            