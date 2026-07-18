from pathlib import Path
from image_reader import extract_image
from audio_reader import extract_audio
from pdf_reader import extract_pdf
from cleaner import clean_text
from docx_reader import extract_doc
def ingest_file(path):
    file=Path(path)
    suffix=file.suffix.lower()
    match suffix:
        case ".png" | ".jpg" | ".jpeg":
            text= extract_image(path)
            text=clean_text(text)
        case ".wav" | ".mp3":
            text= extract_audio(path)
            text=clean_text(text)
        case ".pdf":
            text = extract_pdf(path)
            text=clean_text(text)
        case ".docx":
            text= extract_doc(path)
            text=clean_text(text)
        case _:
            raise ValueError("Unsupported file type")
    return {
            "text":text,
                "metadata":{
                    "filename":file.name,
                    "filetype":suffix,
                }
        }

if __name__=="__main__":
    print(ingest_file("data/Resources.pdf"))