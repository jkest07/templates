import io
import os
import hashlib
from decimal import Decimal
from django.conf import settings
from django.core.mail import EmailMessage
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from PyPDF2 import PdfReader, PdfWriter

from django.db import connection, transaction
from datetime import datetime

# ---- Generar PDF desde datos (stream) ----
def generar_pdf_bytes(context: dict) -> bytes:
    """
    Genera un PDF en memoria con ReportLab y devuelve bytes.
    context: dict con los datos a incluir (titulo, filas, etc)
    """
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    y = height - 50
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, context.get('titulo', 'Reporte'))
    y -= 30
    c.setFont("Helvetica", 10)
    for linea in context.get('lineas', []):
        c.drawString(50, y, linea)
        y -= 16
        if y < 60:
            c.showPage()
            y = height - 50
    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer.read()

# ---- Encriptar PDF (bytes in) ----
def encriptar_pdf_bytes(pdf_bytes: bytes, password: str) -> bytes:
    reader = PdfReader(io.BytesIO(pdf_bytes))
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    # usar contraseña (owner = same)
    writer.encrypt(user_pwd=password, owner_pwd=None, use_128bit=True)
    salida = io.BytesIO()
    writer.write(salida)
    salida.seek(0)
    return salida.read()

# ---- Enviar correo con adjunto ----
def enviar_correo_con_pdf(destino_email: str, asunto: str, cuerpo: str, filename: str, pdf_bytes: bytes) -> None:
    email = EmailMessage(subject=asunto, body=cuerpo, from_email=settings.DEFAULT_FROM_EMAIL, to=[destino_email])
    email.attach(filename, pdf_bytes, 'application/pdf')
    email.send(fail_silently=False)

# ---- Registrar envio en BD (usando Django ORM si EnvióPDF existe, si no, inserir con raw SQL) ----
def registrar_envio(usuario_id: int, correo: str, nombre_archivo: str, password: str, estado: str, mensaje_error: str = None):
    # Si tienes el modelo EnvioPDF importalo y úsalo. Aquí lo hacemos con SQL para que conecte a tu DB trabajo.
    sql = """
    INSERT INTO envio_pdf (usuario_id, correo_destino, nombre_archivo, fecha_envio, contraseña, estado, mensaje_error)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    params = (usuario_id, correo, nombre_archivo, datetime.utcnow(), password, estado, mensaje_error)
    with connection.cursor() as cursor:
        cursor.execute(sql, params)
    transaction.commit()

# ---- Generar contraseña segura por usuario (ejemplo) ----
def generar_password_para_usuario(usuario_correo: str, salt: str = None) -> str:
    # Deriva una contraseña basada en correo + SALT de entorno para no exponer contraseñas previsibles
    salt = salt or os.environ.get('PDF_SECRET_SALT', 'mi_salt_secreto_local')
    h = hashlib.sha256((usuario_correo + salt).encode('utf-8')).hexdigest()
    # toma 12 caracteres
    return h[:12]
