def mostrar_menu():
    print("\nMENÚ DE INVENTARIO")
    print("1 - Ingresar artículo")
    print("2 - Eliminar artículo")
    print("3 - Buscar artículo por código")
    print("4 - Modificar stock de un artículo")
    print("5 - Mostrar todos los artículos")
    print("6 - Terminar")


def ingresar_articulo(inventario):
    try:
        codigo = int(input("Código interno del artículo: "))
    except ValueError:
        print("El código debe ser un número entero.")
        return

    for art in inventario:
        if art["codigo"] == codigo:
            print("Ya existe un artículo con ese código.")
            return

    nombre = input("Nombre del artículo: ")
    try:
        stock = int(input("Cantidad en stock: "))
    except ValueError:
        print("El stock debe ser un número entero.")
        return

    departamento = input("Unidad o departamento que lo dejó almacenado: ")

    articulo = {
        "codigo": codigo,
        "nombre": nombre,
        "stock": stock,
        "departamento": departamento
    }

    inventario.append(articulo)
    print("Artículo ingresado correctamente.")


def buscar_articulo_por_codigo(inventario, codigo):
    for art in inventario:
        if art["codigo"] == codigo:
            return art
    return None


def eliminar_articulo(inventario):
    try:
        codigo = int(input("Código del artículo a eliminar: "))
    except ValueError:
        print("El código debe ser un número entero.")
        return

    articulo = buscar_articulo_por_codigo(inventario, codigo)
    if articulo is None:
        print("No se encontró un artículo con ese código.")
    else:
        inventario.remove(articulo)
        print("Artículo eliminado correctamente.")


def buscar_articulo(inventario):
    try:
        codigo = int(input("Código del artículo a buscar: "))
    except ValueError:
        print("El código debe ser un número entero.")
        return

    articulo = buscar_articulo_por_codigo(inventario, codigo)
    if articulo is None:
        print("No se encontró un artículo con ese código.")
    else:
        print("\nArtículo encontrado:")
        print(f"Código      : {articulo['codigo']}")
        print(f"Nombre      : {articulo['nombre']}")
        print(f"Stock       : {articulo['stock']}")
        print(f"Departamento: {articulo['departamento']}")


def modificar_stock(inventario):
    try:
        codigo = int(input("Código del artículo a modificar stock: "))
    except ValueError:
        print("El código debe ser un número entero.")
        return

    articulo = buscar_articulo_por_codigo(inventario, codigo)
    if articulo is None:
        print("No se encontró un artículo con ese código.")
        return

    print(f"Stock actual de '{articulo['nombre']}': {articulo['stock']}")
    try:
        nuevo_stock = int(input("Nuevo stock: "))
    except ValueError:
        print("El stock debe ser un número entero.")
        return

    articulo["stock"] = nuevo_stock
    print("Stock actualizado correctamente.")


def mostrar_todos(inventario):
    if len(inventario) == 0:
        print("No hay artículos en el inventario.")
        return

    print("\nLISTA DE ARTÍCULOS EN BODEGA")
    for art in inventario:
        print("-" * 40)
        print(f"Código      : {art['codigo']}")
        print(f"Nombre      : {art['nombre']}")
        print(f"Stock       : {art['stock']}")
        print(f"Departamento: {art['departamento']}")
    print("-" * 40)


def main():
    inventario = []

    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-6): ")

        if opcion == "1":
            ingresar_articulo(inventario)
        elif opcion == "2":
            eliminar_articulo(inventario)
        elif opcion == "3":
            buscar_articulo(inventario)
        elif opcion == "4":
            modificar_stock(inventario)
        elif opcion == "5":
            mostrar_todos(inventario)
        elif opcion == "6":
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intenta nuevamente.")


if __name__ == "__main__":
    main()