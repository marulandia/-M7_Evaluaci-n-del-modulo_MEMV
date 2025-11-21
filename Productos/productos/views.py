from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db import transaction

from .models import Producto, Categoria, Etiqueta, DetalleProducto
from .forms import ProductoForm, DetalleForm

def index(request):
    return render(request, 'index.html')

def lista_productos(request):
    productos = Producto.objects.select_related('categoria','detalle').prefetch_related('etiquetas').all()
    return render(request, 'productos/lista.html', {'productos': productos})



@login_required
@permission_required('producto.add_producto', raise_exception=True)
@transaction.atomic
def crear_producto(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        detalle_form = DetalleForm(request.POST)
        if form.is_valid() and detalle_form.is_valid():
            detalle = detalle_form.save()
            producto = form.save(commit=False)
            producto.detalle = detalle
            producto.save()
            form.save_m2m()
            messages.success(request, "Producto creado correctamente.")
            return redirect('lista_productos')
        messages.error(request, "Corrige los errores del formulario.")
    else:
        form = ProductoForm()
        detalle_form = DetalleForm()
    return render(request, 'productos/crear.html', {'form': form, 'detalle_form': detalle_form})

def detalle_producto(request, id):
    producto = get_object_or_404(Producto.objects.select_related('categoria','detalle').prefetch_related('etiquetas'), id=id)
    return render(request, 'productos/detalle.html', {'producto': producto})

@login_required
@permission_required('producto.change_producto', raise_exception=True)
@transaction.atomic
def editar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    detalle = producto.detalle
    if request.method == "POST":
        form = ProductoForm(request.POST, instance=producto)
        detalle_form = DetalleForm(request.POST, instance=detalle)
        if form.is_valid() and detalle_form.is_valid():
            detalle_obj = detalle_form.save()
            prod = form.save(commit=False)
            prod.detalle = detalle_obj
            prod.save()
            form.save_m2m()
            messages.success(request, "Producto actualizado.")
            return redirect('detalle_producto', id=prod.id)
        messages.error(request, "Corrige los errores del formulario.")
    else:
        form = ProductoForm(instance=producto)
        detalle_form = DetalleForm(instance=detalle)
    return render(request, 'productos/editar.html', {'form': form, 'detalle_form': detalle_form, 'producto': producto})

@login_required
@permission_required('producto.delete_producto', raise_exception=True)
def eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == "POST":
        producto.delete()
        messages.success(request, "Producto eliminado.")
        return redirect('lista_productos')
    return render(request, 'productos/eliminar.html', {'producto': producto})

# Categorías
@login_required
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'categorias/lista.html', {'categorias': categorias})

@login_required
def crear_categoria(request):
    if request.method == "POST":
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion','')
        if nombre:
            Categoria.objects.create(nombre=nombre, descripcion=descripcion)
            messages.success(request, "Categoría creada.")
            return redirect('lista_categorias')
        messages.error(request, "Nombre obligatorio.")
    return render(request, 'categorias/formulario.html')

@login_required
def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == "POST":
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion','')
        if nombre:
            categoria.nombre = nombre
            categoria.descripcion = descripcion
            categoria.save()
            messages.success(request, "Categoría actualizada.")
            return redirect('lista_categorias')
        messages.error(request, "Nombre obligatorio.")
    return render(request, 'categorias/formulario.html', {'categoria': categoria})

@login_required
def eliminar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == "POST":
        categoria.delete()
        messages.success(request, "Categoría eliminada.")
        return redirect('lista_categorias')
    return render(request, 'categorias/eliminar.html', {'categoria': categoria})

# Etiquetas
@login_required
def lista_etiquetas(request):
    etiquetas = Etiqueta.objects.all()
    return render(request, 'etiquetas/lista.html', {'etiquetas': etiquetas})

@login_required
def crear_etiqueta(request):
    if request.method == "POST":
        nombre = request.POST.get('nombre')
        if nombre:
            Etiqueta.objects.create(nombre=nombre)
            messages.success(request, "Etiqueta creada.")
            return redirect('lista_etiquetas')
        messages.error(request, "Nombre obligatorio.")
    return render(request, 'etiquetas/formulario.html')

@login_required
def editar_etiqueta(request, id):
    etiqueta = get_object_or_404(Etiqueta, id=id)
    if request.method == "POST":
        nombre = request.POST.get('nombre')
        if nombre:
            etiqueta.nombre = nombre
            etiqueta.save()
            messages.success(request, "Etiqueta actualizada.")
            return redirect('lista_etiquetas')
        messages.error(request, "Nombre obligatorio.")
    return render(request, 'etiquetas/formulario.html', {'etiqueta': etiqueta})

@login_required
def eliminar_etiqueta(request, id):
    etiqueta = get_object_or_404(Etiqueta, id=id)
    if request.method == "POST":
        etiqueta.delete()
        messages.success(request, "Etiqueta eliminada.")
        return redirect('lista_etiquetas')
    return render(request, 'etiquetas/eliminar.html', {'etiqueta': etiqueta})
