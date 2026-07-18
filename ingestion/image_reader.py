import pytesseract
from PIL import Image #pillow library

pytesseract.pytesseract.tesseract_cmd=(r"C:\Program Files\Tesseract-OCR\tesseract.exe")

def extract_image(path):
    image=Image.open(path)
    image=image.convert("L")#Convert to grayscale image 
    text=pytesseract.image_to_string(image)
    return text

if __name__=="__main__":
    extract_text=extract_image("../data/images.png")
    print(extract_text)