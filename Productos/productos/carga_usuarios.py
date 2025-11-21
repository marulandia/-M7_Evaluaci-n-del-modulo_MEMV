from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType

from productos.models import Producto, Categoria, Etiqueta

# --- CREAR GRUPOS ---
groups = ['Manager', 'Editor', 'Viewer']
for g in groups:
    Group.objects.get_or_create(name=g)

# Obtener content types
ct_prod = ContentType.objects.get_for_model(Producto)
ct_cat = ContentType.objects.get_for_model(Categoria)
ct_tag = ContentType.objects.get_for_model(Etiqueta)

# Permisos
perm_add_prod = Permission.objects.get(codename='add_producto', content_type=ct_prod)
perm_change_prod = Permission.objects.get(codename='change_producto', content_type=ct_prod)
perm_delete_prod = Permission.objects.get(codename='delete_producto', content_type=ct_prod)

perm_add_cat = Permission.objects.get(codename='add_categoria', content_type=ct_cat)
perm_change_cat = Permission.objects.get(codename='change_categoria', content_type=ct_cat)
perm_delete_cat = Permission.objects.get(codename='delete_categoria', content_type=ct_cat)

perm_add_tag = Permission.objects.get(codename='add_etiqueta', content_type=ct_tag)
perm_change_tag = Permission.objects.get(codename='change_etiqueta', content_type=ct_tag)
perm_delete_tag = Permission.objects.get(codename='delete_etiqueta', content_type=ct_tag)

# --- ASIGNAR PERMISOS A GRUPOS ---
manager = Group.objects.get(name='Manager')
manager.permissions.set([
    perm_add_prod, perm_change_prod, perm_delete_prod,
    perm_add_cat,  perm_change_cat,  perm_delete_cat,
    perm_add_tag,  perm_change_tag,  perm_delete_tag,
])

editor = Group.objects.get(name='Editor')
editor.permissions.set([
    perm_add_prod, perm_change_prod,
    perm_add_cat,  perm_change_cat,
    perm_add_tag,  perm_change_tag,
])

viewer = Group.objects.get(name='Viewer')
viewer.permissions.clear()

users = [
    ('manager_user', 'Manager123!', 'Manager'),
    ('editor_user',  'Editor123!',  'Editor'),
    ('viewer_user',  'Viewer123!',  'Viewer'),
]

for username, pwd, group_name in users:
    if User.objects.filter(username=username).exists():
        user = User.objects.get(username=username)
        print(f"{username} ya existe")
    else:
        user = User.objects.create_user(username=username, password=pwd)
        print(f"Creado {username}")

    group = Group.objects.get(name=group_name)
    user.groups.add(group)

print("Listo. Usuarios creados.")
