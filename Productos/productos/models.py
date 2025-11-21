from django.db import models

# Create your models here.


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre


class Etiqueta(models.Model):
    nombre = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nombre


class DetalleProducto(models.Model):
    dimensiones = models.CharField(max_length=100, blank=True, null=True)   
    peso = models.CharField(max_length=50, blank=True, null=True)           

    def __str__(self):
        return f"Detalle #{self.id}"


class Producto(models.Model):
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True, null=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,    
        related_name='productos'      
    )

    etiquetas = models.ManyToManyField(
        Etiqueta,
        related_name='productos',
        blank=True
    )

    detalle = models.OneToOneField(
        DetalleProducto,
        on_delete=models.CASCADE,
        related_name='producto',
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return self.nombre
