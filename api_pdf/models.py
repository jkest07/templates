from django.db import models

class PDFEncriptado(models.Model):
    usuario = models.ForeignKey('api1.usuario', on_delete=models.CASCADE)
    nombre_pdf = models.CharField(max_length=255)
    ruta_archivo = models.CharField(max_length=500)
    password = models.CharField(max_length=255)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre_pdf} - {self.usuario.nombre}"
