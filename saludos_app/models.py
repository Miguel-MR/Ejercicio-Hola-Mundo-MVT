from django.db import models

# Create your models here.

class Mensaje(models.Model):
    mensaje = models.CharField(max_length=100)
    
    def __str__(self):
        return self.mensaje

# Cada clase es una tabla en la base de datos.
class Articulo(models.Model):
    # Cada atributo es una columna en la tabla.
    
    # VARCHAR(200)
    titulo = models.CharField(max_length=200)
    
    # TEXT
    contenido = models.TextField()
    
    # DATETIME (se guarda automáticamente al crear)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.titulo
    fecha_publicacion = models.DateTimeField(auto_now_add=True)
    
    # BOOLEAN (con valor por defecto)
    esta_publicado = models.BooleanField(default=True)

    def __str__(self):
        # Función mágica de Python para que se vea legible
        # en el panel de admin y en la shell.
        return self.titulo