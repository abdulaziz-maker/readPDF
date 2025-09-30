import fitz
import pytesseract
from PIL import Image
import io
import arabic_reshaper
from bidi.algorithm import get_display

def read(File):
    pdf = fitz.open(File)
    txtfile=open("read.txt", "w", encoding="utf-8")
    for n in range(len(pdf)):
        page = pdf[n]
        print(f"{n+1}")

            
        Ptext = page.get_text()
        if Ptext.strip():
            reshaped = arabic_reshaper.reshape(Ptext)
            bidi_text = get_display(reshaped)
            print(bidi_text)
            txtfile.write(bidi_text)
            
            

        
        for i in page.get_images(full=True):
            x = i[0]
            base_image = pdf.extract_image(x)
            image = Image.open(io.BytesIO(base_image["image"]))
            itext = pytesseract.image_to_string(image, lang="ara+eng")
            if itext.strip():
                reshaped = arabic_reshaper.reshape(itext)
                bidi_text = get_display(reshaped)
                print(bidi_text)
                txtfile.write(bidi_text)
                
    txtfile.close()
   

# read("/Users/aboez/Downloads/duople.pdf")
# read("/Users/aboez/Downloads/docx test.docx")
# read("/Users/aboez/Downloads/docx عربي.docx") 