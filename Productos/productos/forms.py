from django import forms
from .models import Producto, DetalleProducto

class DetalleForm(forms.ModelForm):
    class Meta:
        model = DetalleProducto
        fields = ['dimensiones', 'peso']

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'categoria', 'etiquetas']
        widgets = {
            'etiquetas': forms.CheckboxSelectMultiple(),
            'descripcion': forms.Textarea(attrs={'rows': 3}),
        }
