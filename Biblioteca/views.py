from django.shortcuts import render

# Biblioteca/views.py

from django.shortcuts import render
from .models import Libro

def lista_libros(request):
    libros = Libro.objects.all()
    return render(request, 'Biblioteca/lista_libros.html', {'libros': libros})
