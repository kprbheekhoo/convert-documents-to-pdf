from fpdf import FPDF
from PIL import Image



def image_to_pdf(image_path, pdf_filename):

    image = Image.open(image_path)


    pdf = FPDF()


    width, height = image.size
    width_mm = width * 0.264583
    height_mm = height * 0.264583


    pdf.add_page(orientation='P' if width < height else 'L')
    pdf.image(image_path, 0, 0, width_mm, height_mm)


    pdf.output(pdf_filename)



image_path = r"C:\Users\paava\Downloads\bat.jpg"
pdf_filename = "oiuhu.pdf"
image_to_pdf(image_path, pdf_filename)

print(f"PDF '{pdf_filename}' has been created successfully.")
