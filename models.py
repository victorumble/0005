from django.db import models

class Celular(models.Model):
    marca = models.CharField(max_length=20)
    modelo = models.CharField(max_length=20)
    imagen = models.ImageField(upload_to="imagenes_celular", null=True)
    precio = models.IntegerField(help_text="Precio en dólares")
    
    def __str__(self):
        return f"{self.marca} {self.modelo}"