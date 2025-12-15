from django.db import models

class EnvioPDF(models.Model):
    usuario_id = models.IntegerField()
    correo_destino = models.CharField(max_length=255)
    nombre_archivo = models.CharField(max_length=255)
    fecha_envio = models.DateTimeField(auto_now_add=True)
    contraseña = models.CharField(max_length=255, null=True, blank=True)
    estado = models.CharField(max_length=50)
    mensaje_error = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'envio_pdf'
        