import os
import json

# =============================
# ARCHIVOS
# =============================

PRODUCTOS_FILE = "productos.json"
CATEGORIAS = {"alimentos", "bebidas", "limpieza", "electrónica", "otro"}


# =============================
# UTILIDADES
# =============================

def limpiar():
    os.system("cls" if os.name == "nt" else "clear")


def cargar(archivo):
    if not os.path.exists(archivo):
        return {}
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print(f"\n[Aviso]: {archivo} corrupto, se reinicio")
        return {}


def guardar(archivo, datos):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)


def generar_id(datos):
    if not datos:
        return "1"

    ids = list(map(int, datos.keys()))
    return str(max(ids) + 1)


def buscar_por_id_nombre(productos, texto):

    texto = texto.lower()

    for p in productos.values():

        if p["id"] == texto or texto in p["nombre"].lower():
            return p

    return None


# =============================
# AGREGAR PRODUCTO
# =============================

def agregar_producto():
    limpiar()

    productos = cargar(PRODUCTOS_FILE)

    nombre = input("Nombre del producto: ").strip()
    if not nombre:
        print("❌ Nombre inválido")
        return
    categoria = input("Categoria: ").lower().strip()
    if categoria not in CATEGORIAS:
        print(f"❌ Categoría inválida. Opciones: {', '.join(CATEGORIAS)}")
        return


    try:
        precio = float(input("Precio: "))
        stock = int(input("Stock inicial: "))
    except ValueError:
        print("❌ Datos inválidos")
        return

    if precio <= 0 or stock < 0:
        print("❌ Valores incorrectos")
        return

    nuevo_id = generar_id(productos)

    productos[nuevo_id] = {
        "id": nuevo_id,
        "nombre": nombre,
        "precio": precio,
        "stock": stock,
        "categoria": categoria
    }

    guardar(PRODUCTOS_FILE, productos)

    print("\n✅ Producto agregado")
    print("ID:", nuevo_id)


# =============================
# LISTA PRODUCTOS
# =============================

def lista_productos():
    limpiar()

    productos = cargar(PRODUCTOS_FILE)

    if not productos:
        print("No hay productos")
        return

    print("📦 PRODUCTOS\n")

    for p in productos.values():

        print(f"ID: {p['id']}")
        print(f"Nombre: {p['nombre']}")
        print(f"Precio: ${p['precio']}")
        print(f"Stock: {p['stock']}")
        print(f"Categoria: {p['categoria']}")
        print("-" * 25)


# =============================
# VER STOCK
# =============================

def ver_stock():
    limpiar()

    productos = cargar(PRODUCTOS_FILE)

    print("📊 STOCK\n")

    for p in productos.values():
        print(f"{p['nombre']} → {p['stock']}")


# =============================
# BUSCAR
# =============================

def buscar_producto():
    limpiar()

    productos = cargar(PRODUCTOS_FILE)

    texto = input("Buscar (ID o nombre): ")

    producto = buscar_por_id_nombre(productos, texto)

    if not producto:
        print("❌ No encontrado")
        return

    print("\n----------------")
    print("ID:", producto["id"])
    print("Nombre:", producto["nombre"])
    print("Precio:", producto["precio"])
    print("Stock:", producto["stock"])
    print("Categoria:", producto["categoria"])


# =============================
# FILTRAR POR CATEGORIA
# =============================

def filtrar_por_categoria():
    limpiar()
    productos = cargar(PRODUCTOS_FILE)

    if not productos:
        print("No hay productos")
        return
    
    categorias_existentes = {p["categoria"] for p in productos.values()}
    print("Categorias disponibles:", ",".join(categorias_existentes))

    cat = input("Filtrar por: ").lower().strip()

    for p in productos.values():
        if p["categoria"] == cat:
            print(f" {p['nombre']} | ${p['precio']} | Stock: {p['stock']}")



# =============================
# ACTUALIZAR PRODUCTO
# =============================

def actualizar_producto():
    limpiar()

    productos = cargar(PRODUCTOS_FILE)

    texto = input("ID o nombre del producto: ")

    producto = buscar_por_id_nombre(productos, texto)

    if not producto:
        print("❌ No encontrado")
        return

    print("\nProducto:", producto["nombre"])
    print("1. Actualizar precio")
    print("2. Actualizar stock")
    print("3. Actualizar categoria")

    opcion = input("Opción: ")

    if opcion == "1":

        try:
            nuevo = float(input("Nuevo precio: "))
            if nuevo <= 0:
                raise ValueError
        except ValueError:
            print("❌ Precio inválido")
            return

        producto["precio"] = nuevo

    elif opcion == "2":

        try:
            nuevo = int(input("Nuevo stock: "))
            if nuevo < 0:
                raise ValueError
        except ValueError:
            print("❌ Stock inválido")
            return

        producto["stock"] = nuevo

    elif opcion == "3":
        nueva_cat = input("Nueva categoria: ").lower().strip()
        if nueva_cat not in CATEGORIAS:
            print(f"❌ Opciones: {', '.join(CATEGORIAS)}")
            return 
        producto["categoria"] = nueva_cat

    else:
        print("❌ Opción inválida")
        return

    guardar(PRODUCTOS_FILE, productos)

    print("\n✅ Producto actualizado")


# =============================
# ELIMINAR PRODUCTO
# =============================

def eliminar_producto():
    limpiar()

    productos = cargar(PRODUCTOS_FILE)

    texto = input("ID o nombre a eliminar: ")

    producto = buscar_por_id_nombre(productos, texto)

    if not producto:
        print("❌ No existe")
        return

    print("\nProducto:", producto["nombre"])

    confirm = input("¿Eliminar? (s/n): ").lower()

    if confirm != "s":
        print("Cancelado")
        return

    id_prod = producto["id"]

    del productos[id_prod]

    guardar(PRODUCTOS_FILE, productos)

    print("\n✅ Producto eliminado")


# =============================
# MENÚ
# =============================

def menu():

    while True:

        print("\n===== TIENDA CLI =====\n")

        print("1. Lista de productos")
        print("2. Ver stock")
        print("3. Buscar producto")
        print("4. Filtrar por categoria")
        print("5. Actualizar producto")
        print("6. Agregar producto")
        print("7. Eliminar producto")
        print("8. Salir")

        opcion = input("\nOpción: ")

        if opcion == "1":
            lista_productos()

        elif opcion == "2":
            ver_stock()

        elif opcion == "3":
            buscar_producto()

        elif opcion == "4":
            filtrar_por_categoria()

        elif opcion == "5":
            actualizar_producto()

        elif opcion == "6":
            agregar_producto()

        elif opcion == "7":
            eliminar_producto()

        elif opcion == "8":
            print("\n👋 Saliendo...")
            break

        else:
            print("❌ Opción inválida")

        input("\nENTER para continuar...")
        limpiar()


# =============================
# MAIN
# =============================

if __name__ == "__main__":
    limpiar()
    menu()