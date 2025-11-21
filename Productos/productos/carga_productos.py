from productos.models import Categoria, Etiqueta, DetalleProducto, Producto


# Crear Categorías

c1, _ = Categoria.objects.get_or_create(nombre="Electrónica", descripcion="Dispositivos electrónicos y gadgets")
c2, _ = Categoria.objects.get_or_create(nombre="Hogar", descripcion="Artículos de uso doméstico")
c3, _ = Categoria.objects.get_or_create(nombre="Deportes", descripcion="Artículos deportivos")
c4, _ = Categoria.objects.get_or_create(nombre="Computación", descripcion="Accesorios y periféricos")
c5, _ = Categoria.objects.get_or_create(nombre="Jardinería", descripcion="Herramientas y accesorios")


# Crear Etiquetas

wifi, _ = Etiqueta.objects.get_or_create(nombre="WiFi")
smart, _ = Etiqueta.objects.get_or_create(nombre="Smart")
portable, _ = Etiqueta.objects.get_or_create(nombre="Portable")
eco, _ = Etiqueta.objects.get_or_create(nombre="Ecológico")
premium, _ = Etiqueta.objects.get_or_create(nombre="Premium")

detalle1 = DetalleProducto.objects.create(dimensiones="120x70x8 cm", peso="8 kg")
p1 = Producto.objects.create(
    nombre="Smart TV 55 pulgadas",
    descripcion="Televisor inteligente con resolución 4K",
    precio=499.990,
    categoria=c1,
    detalle=detalle1
)
p1.etiquetas.add(wifi, smart, premium)

detalle2 = DetalleProducto.objects.create(dimensiones="35x35x10 cm", peso="2.5 kg")
p2 = Producto.objects.create(
    nombre="Aspiradora Inteligente RoboVac",
    descripcion="Aspiradora automática con sensores y sistema SmartClean",
    precio=189.990,
    categoria=c2,
    detalle=detalle2
)
p2.etiquetas.add(smart, premium)

detalle3 = DetalleProducto.objects.create(dimensiones="170x25x80 cm", peso="14 kg")
p3 = Producto.objects.create(
    nombre="Bicicleta Mountain Pro 29’’",
    descripcion="Bicicleta profesional para montaña, marco de aluminio",
    precio=279.990,
    categoria=c3,
    detalle=detalle3
)
p3.etiquetas.add(portable)

detalle4 = DetalleProducto.objects.create(dimensiones="45x13x4 cm", peso="0.8 kg")
p4 = Producto.objects.create(
    nombre="Teclado Mecánico RGB",
    descripcion="Teclado gamer con switches rojos y retroiluminación RGB",
    precio=69.990,
    categoria=c4,
    detalle=detalle4
)
p4.etiquetas.add(premium)

detalle5 = DetalleProducto.objects.create(dimensiones="25x8x3 cm", peso="400 g")
p5 = Producto.objects.create(
    nombre="Tijera de Podar Profesional",
    descripcion="Cuchillas de acero inoxidable, mango ergonómico",
    precio=24.990,
    categoria=c5,
    detalle=detalle5
)
p5.etiquetas.add(eco, portable)

print(">>> 5 productos base creados con éxito.")
