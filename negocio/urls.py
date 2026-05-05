from django.urls import path
from .views import *

urlpatterns = [
    path('', inicio),
    path('categoria/', crear_categoria),
    path('producto/', crear_producto),
    path('cliente/', crear_cliente),
    path('buscar/', buscar_producto),
]