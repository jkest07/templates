from django.urls import path
from .views import enviar_pdf_correo

urlpatterns = [
    path('enviar_pdf/', enviar_pdf_correo, name='enviar_pdf_correo'),
]
