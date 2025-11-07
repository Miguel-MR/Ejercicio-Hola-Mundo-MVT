from django.shortcuts import render
from .models import Saludo

# Create your views here.

def mostrar_saludo(request):
    saludoDesdeBD = Saludo.objects.first()