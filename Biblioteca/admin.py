# Biblioteca/admin.py

from django.contrib import admin
# CAMBIO CLAVE AQUÍ: Reemplazar Manga por Anime
from .models import Libro, RevistaCientifica, Anime, Pelicula 


# Clase personalizada para Libro (se mantiene)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'fecha_publicacion', 'portada')

# Clase personalizada para Película (se mantiene)
class PeliculaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'director', 'anio_lanzamiento')

# 2. REGISTRA TODOS LOS MODELOS
admin.site.register(Libro, LibroAdmin) 
admin.site.register(RevistaCientifica)
# CAMBIO CLAVE AQUÍ: Usar Anime en lugar de Manga
admin.site.register(Anime) 
admin.site.register(Pelicula, PeliculaAdmin)