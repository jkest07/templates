from fpdf import FPDF
from PyPDF2 import PdfReader, PdfWriter
import os

# Función para generar PDF con lista de datos
def generar_pdf(nombre_archivo='reporte.pdf', lista_datos=None):
    if lista_datos is None:
        lista_datos = [
            "Cliente 1: Juan Pérez",
            "Cliente 2: Ana Gómez",
            "Cliente 3: Carlos Rodríguez",
            "Cliente 4: Laura Martínez",
            "Cliente 5: Andrés Torres",
            "Cliente 6: Paula Jiménez",
            "Cliente 7: Felipe Ramírez",
            "Cliente 8: Daniela Castro",
            "Cliente 9: Jorge Sánchez",
            "Cliente 10: Natalia Morales"
        ]

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, "Reporte de Clientes", ln=True, align="C")
    pdf.ln(10)

    for dato in lista_datos:
        pdf.cell(0, 10, txt=dato, ln=True)

    ruta = os.path.join(os.getcwd(), nombre_archivo)
    pdf.output(ruta)
    return ruta

# Función para encriptar PDF con contraseña
def encriptar_pdf(ruta_pdf, password='1234'):
    lector = PdfReader(ruta_pdf)
    escritor = PdfWriter()

    for pagina in lector.pages:
        escritor.add_page(pagina)

    escritor.encrypt(password)
    ruta_encriptada = ruta_pdf.replace(".pdf", "_encriptado.pdf")
    with open(ruta_encriptada, "wb") as f:
        escritor.write(f)

    return ruta_encriptada


