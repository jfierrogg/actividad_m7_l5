from django.db import models

class Libro(models.Model):
    titulo = models.CharField(max_length=100)
    autor = models.CharField(max_length=50)
    paginas = models.IntegerField()
    disponible = models.BooleanField(default=True)
    anio = models.IntegerField(null=True, blank=True)
    isbn = models.CharField(max_length=20, unique=True, null=True, blank=True)
    sku = models.CharField(max_length=50, unique=True, null=True, blank=True)
    def __str__(self):
        return self.titulo
    