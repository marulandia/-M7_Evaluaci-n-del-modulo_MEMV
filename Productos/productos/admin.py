from django.contrib import admin
from .models import Categoria, Etiqueta, DetalleProducto, Producto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)

@admin.register(Etiqueta)
class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)

@admin.register(DetalleProducto)
class DetalleProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'dimensiones', 'peso')

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'created_at')
    list_filter = ('categoria', 'etiquetas')
    search_fields = ('nombre', 'descripcion')
    raw_id_fields = ('detalle',)
