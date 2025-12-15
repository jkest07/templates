import os
import smtplib
from email.message import EmailMessage

def enviar_archivo_correo(destinatario, archivo, clave_encriptacion):
    """
    Envía el archivo encriptado por correo.
    """
    remitente = "TU_CORREO@gmail.com"
    contraseña = "TU_CLAVE_DE_APLICACION"

    msg = EmailMessage()
    msg["Subject"] = "Backup encriptado de tu Base de Datos"
    msg["From"] = remitente
    msg["To"] = destinatario

    msg.set_content(
        "Adjunto va tu base de datos encriptada.\n\n"
        "CLAVE DE DESENCRIPTACIÓN:\n"
        f"{clave_encriptacion.decode()}\n\n"
        "Guárdala muy bien."
    )

    # Adjuntar archivo
    with open(archivo, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="octet-stream",
            filename=os.path.basename(archivo),
        )

    # Enviar correo
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(remitente, contraseña)
        smtp.send_message(msg)

    return True
