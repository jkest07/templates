from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("Servidor Django funcionando correctamente ✅")

urlpatterns = [
    path('', home),  # 👈 ESTA LÍNEA
    path('admin/', admin.site.urls),
    path('api1/', include('api1.urls')),
    path('api2/', include('api2.urls')),
    path('api3/', include('api3.urls')),
    path('api4/', include('api4.urls')),
    path('api5/', include('api5.urls')),
    path('api6/', include('api6.urls')),
    path('api7/', include('api7.urls')),
    path('api8/', include('api8.urls')),
    path('api9/', include('api9.urls')),
    path('api10/', include('api10.urls')),
    path('api_pdf/', include('api_pdf.urls')),
]
