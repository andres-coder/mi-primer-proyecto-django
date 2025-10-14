# Biblioteca/models.py

from django.db import models

# Modelo existente para Libros (con pequeñas mejoras)
class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    # Hacemos la fecha opcional para evitar problemas al agregar libros antiguos
    fecha_publicacion = models.DateField(null=True, blank=True) 
    portada = models.URLField(max_length=500, default='https://ejemplo.com/portada_generica.jpg')
    biografia = models.TextField(verbose_name="Biografía del Autor", blank=True, null=True)
    foto_autor = models.URLField(
        verbose_name="Foto del Autor (URL)", 
        max_length=900, 
        blank=True, 
        null=True
    )
    
    def __str__(self):
        return self.titulo
    
# Nuevo Modelo: Revistas Científicas
class RevistaCientifica(models.Model):
    titulo = models.CharField(max_length=250)
    editor = models.CharField(max_length=150)
    volumen = models.IntegerField()
    numero = models.IntegerField()
    ISSN = models.CharField(max_length=20, unique=True, blank=True, null=True)
    portada = models.URLField(max_length=500, default='https://example.com/default.jpg')
    
    def __str__(self):
        return f"{self.titulo} (Vol. {self.volumen}, No. {self.numero})"

# Clase para Anime 
class Anime(models.Model):
    titulo = models.CharField(max_length=200)
    genero = models.CharField(max_length=100) 
    temporada = models.IntegerField()
    sinopsis = models.TextField(blank=True, null=True)
    portada = models.URLField(
        max_length=200, 
        blank=True, 
        null=True, 
        default='URL_de_imagen_por_defecto'
    )

    def __str__(self):
        return f"{self.titulo} ({self.genero})"

# Nuevo Modelo: Películas
class Pelicula(models.Model):
    titulo = models.CharField(max_length=200)
    director = models.CharField(max_length=100)
    anio_lanzamiento = models.IntegerField()
    duracion_minutos = models.IntegerField(null=True, blank=True)
    poster = models.URLField(max_length=500, default='https://example.com/default.jpg')

    def __str__(self):
        return self.titulo