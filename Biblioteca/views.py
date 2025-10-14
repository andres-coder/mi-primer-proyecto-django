# Biblioteca/views.py

from django.shortcuts import render, get_object_or_404 
from .models import Libro, RevistaCientifica, Anime, Pelicula 


# 1. Vistas de Listado
def lista_libros(request):
    libros = Libro.objects.all()
    context = {'libros': libros}
    return render(request, 'Biblioteca/lista_libros.html', context)

def lista_revistas(request):
    revistas = RevistaCientifica.objects.all()
    context = {'revistas': revistas}
    return render(request, 'Biblioteca/lista_revistas.html', context)

def lista_anime(request):
    animes = Anime.objects.all()
    context = {'animes': animes}
    return render(request, 'Biblioteca/lista_anime.html', context)

def lista_peliculas(request):
    peliculas = Pelicula.objects.all()
    context = {'peliculas': peliculas}
    return render(request, 'Biblioteca/lista_peliculas.html', context)


# 2. Vistas de Detalle 
def detalle_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    context = {
        'libro': libro,
    }

    return render(request, 'Biblioteca/detalle_libro.html', context)

def detalle_revista(request, pk):
    revista = get_object_or_404(RevistaCientifica, pk=pk)
    context = {'revista': revista}
    return render(request, 'Biblioteca/detalle_revista.html', context)

def detalle_anime(request, pk):
    anime = get_object_or_404(Anime, pk=pk)
    context = {'anime': anime}
    return render(request, 'Biblioteca/detalle_anime.html', context)

def detalle_pelicula(request, pk):
    pelicula = get_object_or_404(Pelicula, pk=pk)
    context = {'pelicula': pelicula}
    return render(request, 'Biblioteca/detalle_pelicula.html', context)


# 3. Vista de Inicio (Home)
def home(request):
    conteo_libros = Libro.objects.count()
    conteo_revistas = RevistaCientifica.objects.count()
    conteo_anime = Anime.objects.count()
    conteo_peliculas = Pelicula.objects.count()

    destacados = {
        'libros': Libro.objects.all().order_by('?')[:3],
        'anime': Anime.objects.all().order_by('?')[:3],
        'peliculas': Pelicula.objects.all().order_by('?')[:3],
        'revistas': RevistaCientifica.objects.all().order_by('?')[:3],
    }

    context = {
        'conteo': {
            'libros': conteo_libros,
            'revistas': conteo_revistas,
            'anime': conteo_anime,
            'peliculas': conteo_peliculas,
        },
        'destacados': destacados,
    }
    return render(request, 'Biblioteca/home.html', context)