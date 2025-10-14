# Biblioteca/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # 1. CAMBIO AQUÍ: La URL raíz ahora apunta a la nueva vista 'home'
    path('', views.home, name='home'), 
    
    # 2. URL de Libros se mueve a su propia ruta para evitar duplicidad
    path('libros/', views.lista_libros, name='lista_libros'),
    
    # 3. NUEVA URL para Revistas Científicas
    path('revistas/', views.lista_revistas, name='lista_revistas'),
    
    # 4. NUEVA URL para Anime (Antes Mangas)
    path('anime/', views.lista_anime, name='lista_anime'),
    
    # 5. NUEVA URL para Películas
    path('peliculas/', views.lista_peliculas, name='lista_peliculas'),



    # URLs de Detalle (¡NUEVAS RUTAS DINÁMICAS!)
    path('libro/<int:pk>/', views.detalle_libro, name='detalle_libro'), 
    path('revista/<int:pk>/', views.detalle_revista, name='detalle_revista'), 
    path('anime/<int:pk>/', views.detalle_anime, name='detalle_anime'), 
    path('pelicula/<int:pk>/', views.detalle_pelicula, name='detalle_pelicula'), 
]


