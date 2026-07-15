import fitz

def extract_pdf(path):
    doc=fitz.open(path)
    text=""
    print("Number of pages: ", len(doc))
    print("-----------------------------")
    for page_number,page in enumerate(doc,start=1):
        print(f"Page {page_number}")
        text+=page.get_text()
        print("\n")
        print("-----------------------------")
        print("\n")
    doc.close()

    return text

if __name__=="__main__":
    pdf_path="../data/Resources.pdf"
    extract_text=extract_pdf(pdf_path)

    print(extract_text)