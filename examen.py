def main():
        productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],

        }
        stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
        }


def mostrar_menu():
    print("""
==========MENU PRINCIPAL==========
1. Unidades por categoría
2. Búsqueda de productos por rango de precio
3. Actualizar precio de producto
4. Agregar producto
5. Eliminar producto
6. Salir
=====================================
          """)
def validar_nombre(nombre):
    if nombre.strip() != "":
        return True
    else:
        return False
def validar_categoria(categoria):
    if categoria.strip() != "":
        return True
    else:
        return False
def validar_marca(marca):
    if marca.strip() != "":
        return True
    else:
        return False
def validar_peso_kg(peso_kg):
    if peso_kg >0:
        return True
    else:
        return False
def validar_precio(precio):
    if precio >0:
        return True
    else:
        return False
def validar_unidades(unidades):
    if unidades >=0:
        return True
    else:
        return False
def leer_opcion():
    while True:
        try:
            op = int(input("Ingrese una opcion: "))
        except ValueError:
            print("Error, debe ser un numero entero.")
        else:
            if op >=1 and op <=6:
                return op
            else:
                print("Error, el numero tiene que ser entre 1 a 6.")
def unidades_categorias(categoria, dicc_productos, dicc_stock):
    total_unidades = 0
    cat_buscaba = categoria.lower()
    for codigo, datos in dicc_productos.items():
        cat_producto = datos[1].lower()
        if cat_producto == cat_buscaba:
            total_unidades += dicc_stock[codigo][1]
            print(f"el total de unidades disponible es: {total_unidades}")
def busqueda_productos_rango_precio(p_minimo, p_maximo, dicc_productos, dicc_stock):
    encontrados = []
    for codigo, datos_stock in dicc_stock.items():
        precio = datos_stock[0]
        unidades = datos_stock[1]
        if (p_minimo <= precio <= p_maximo) and (unidades != 0):
            nombre = dicc_productos [codigo][0]
            encontrados.append(f"'{nombre} {codigo}")
    if encontrados:
        salida = ", ".join(encontrados)
        print(f"los productos encontrados son: {salida}")
    else:
        print("No hay productos en ese rango de precios")

def buscar_cod(codigo, diccionario):
    return codigo.upper() in diccionario

def no_existe_codigo(codigo, diccionario):
    return codigo.upper() not in diccionario

def actualizar_precio_producto(codigo, nuevo_precio, dicc_stock):
    cod= codigo.upper()
    if buscar_cod(cod, dicc_stock):
        dicc_stock[cod][0] = nuevo_precio
        return True
def agregar_producto(codigo, nombre, categoria, marca, peso_kg,es_importado, es_para_cachorros,precio,unidades,dicc_productos, dicc_stock):
    cod = codigo.upper()
    imp = True