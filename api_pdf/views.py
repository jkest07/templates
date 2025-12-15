from django.http import HttpResponse
from django.core.mail import EmailMessage
from utilidades.backup import generar_pdf, encriptar_pdf
import os

def enviar_pdf_correo(request):
    destinatario = request.GET.get('email', 'malaver6@gmail.com')
    asunto = 'Reporte PDF Automático'
    mensaje = 'Adjunto encontrarás el PDF generado automáticamente. Contraseña: 1234'

    # Generar PDF con datos
    pdf_normal = generar_pdf(nombre_archivo='reporte.pdf')

    # Encriptar PDF
    pdf_encriptado = encriptar_pdf(pdf_normal, password='1234')

    try:
        email = EmailMessage(
            subject=asunto,
            body=mensaje,
            to=[destinatario]
        )
        email.attach_file(pdf_encriptado)
        email.send(fail_silently=False)
        respuesta = f"PDF encriptado generado y enviado a {destinatario} correctamente."
    except Exception as e:
        respuesta = f"Ocurrió un error al enviar el correo: {str(e)}"
    finally:
        # Limpiar archivos temporales
        if os.path.exists(pdf_normal):
            os.remove(pdf_normal)
        if os.path.exists(pdf_encriptado):
            os.remove(pdf_encriptado)

    return HttpResponse(respuesta)



