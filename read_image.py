import os
import io
import fitz
import pytesseract
from PIL import Image
import arabic_reshaper
from bidi.algorithm import get_display
from docx import Document
from lxml import etree

def reshape_text(text):
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped)

def read(file_path):
    file = os.path.splitext(file_path)[1].lower()

    if file == ".pdf":
        pdf = fitz.open(file_path)
        for n, page in enumerate(pdf, start=1):
            print(f"\n--- PDF Page {n} ---\n")

            pix = page.get_pixmap(dpi=300)
            img = Image.open(io.BytesIO(pix.tobytes("png")))
            text = pytesseract.image_to_string(img, lang="ara+eng")
            if text.strip():
                print(reshape_text(text))
            else:
                print(" cant find any text!")

    elif file == ".docx":
        doc = Document(file_path)
        nsmap = {
            "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
            "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
            "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
        }
        
        xml = etree.fromstring(doc.element.xml.encode("utf-8"))

        print(f"\n--- DOCX Content ---\n")
        for node in xml.iter():
          
            if node.tag.endswith("t") and node.text and node.text.strip():
                print(reshape_text(node.text))

       
            if node.tag.endswith("blip"):
                rid = node.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed")
                if rid in doc.part.related_parts:
                    image_part = doc.part.related_parts[rid]
                    img = Image.open(io.BytesIO(image_part.blob))
                    text = pytesseract.image_to_string(img, lang="ara+eng")
                    if text.strip():
                        print(reshape_text(text))
                    else:
                        print(" cant find any text on img!")

    else:
        print(" can insert excpet PDF or DOCX!")

# read("/Users/aboez/Downloads/test pdf & img.docx")
read("/Users/aboez/Downloads/pdf img.pdf")