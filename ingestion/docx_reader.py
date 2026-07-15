def extract_doc(path):
    from docx import Document

    doc=Document(path)
    text=""
    print(f"Number of paragraphs in Document: {len(doc.paragraphs)}")
    print("-----------------------------")
    for paragraph_number, paragraph in enumerate(doc.paragraphs, start=1):
        print(f"Paragraph {paragraph_number}")
        text+=paragraph.text+'\n'
        print("\n-----------------------------\n")
        print(paragraph.text)
        print('\n')
    return text
    
if __name__=="__main__":
    extract_text=extract_doc("../data/727723EUIT036-DAY-2-1.docx")