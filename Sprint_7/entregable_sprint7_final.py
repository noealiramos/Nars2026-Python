"""
Sistema de Gestión de Inventario - Proyecto Capstone
Curso Python PCEP - Sprint 7

Este es TU proyecto final: constrúyelo completo siguiendo los TODOs.
Cada producto es un diccionario {"id", "nombre", "precio", "cantidad"}
y el inventario es una lista de esos diccionarios.
"""

# ========== ESTADO GLOBAL ==========

# TODO 1: Crea la lista global 'inventario' (vacía) y el contador
# 'siguiente_id' iniciando en 1.
inventario = []
siguiente_id = 1


# ========== FUNCIONES DE VALIDACIÓN ==========

# TODO 2: Define obtener_numero_positivo(mensaje, tipo=float):
# while True → try tipo(input(mensaje)) → except ValueError imprime error.
# Si el valor es <= 0, avisa que debe ser positivo y vuelve a pedir.
# Si es válido, return valor.
def obtener_numero_positivo(mensaje, tipo=float):
    """Pide un número hasta que sea válido y mayor que cero, y lo devuelve."""
    while True:
        try:
            valor = tipo(input(mensaje))
        except ValueError:
            if tipo == int:
                print("❌ Error: escribe un número entero, sin letras ni decimales.")
            else:
                print("❌ Error: escribe solo números, sin letras ni comas (ej. 1500.50).")
        else:
            if valor > 0:
                return valor
            print("❌ Error: el número debe ser positivo (mayor que 0).")


# TODO 3: Define obtener_texto(mensaje, longitud_minima=1): pide input con
# .strip() y repite hasta que cumpla la longitud mínima.
def obtener_texto(mensaje, longitud_minima=1):
    """Pide un texto hasta que cumpla la longitud mínima, y lo devuelve."""
    while True:
        texto = input(mensaje).strip()
        if len(texto) >= longitud_minima:
            return texto
        print(f"❌ Error: escribe al menos {longitud_minima} carácter(es).")


# TODO 4: Define confirmar_accion(mensaje): pregunta "(S/N)", normaliza con
# .strip().upper() y devuelve True si "S", False si "N"; cualquier otra
# cosa vuelve a preguntar.
def confirmar_accion(mensaje):
    """Hace una pregunta de sí o no. Devuelve True si es S y False si es N."""
    while True:
        respuesta = input(f"{mensaje} (S/N): ").strip().upper()
        if respuesta == "S":
            return True
        elif respuesta == "N":
            return False
        else:
            print("❌ Error: responde solo con S o N.")


# ========== FUNCIONES CRUD ==========

# TODO 5 (Create): Define crear_producto():
#   - Necesita 'global siguiente_id' para poder incrementarlo.
#   - Pide nombre (mínimo 3 caracteres), precio (float) y cantidad (int)
#     usando tus funciones de validación.
#   - Arma el diccionario del producto, agrégalo con .append() al
#     inventario, incrementa siguiente_id y confirma con un mensaje.
def crear_producto():
    """Pide los datos de un producto, lo guarda en el inventario y lo devuelve."""
    global siguiente_id

    print("\n--- CREAR PRODUCTO ---")
    nombre = obtener_texto("Nombre (mínimo 3 caracteres): ", 3)
    precio = obtener_numero_positivo("Precio: $")
    cantidad = obtener_numero_positivo("Cantidad en stock: ", int)

    producto = {
        "id": siguiente_id,
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    inventario.append(producto)
    siguiente_id += 1

    print(f"✅ Producto '{nombre}' creado con ID {producto['id']}.")
    return producto


# TODO 6 (Read): Define ver_productos():
#   - Si el inventario está vacío, avisa y return.
#   - Imprime una tabla con ID, nombre, precio, stock y valor
#     (precio * cantidad) por producto. Usa f-strings con alineación
#     (ej. {'ID':<5}) y :,.2f para dinero.
#   - Al final imprime el total de productos y el valor total del inventario.
def ver_productos():
    """Muestra la tabla de productos con estadísticas. Devuelve el valor total."""
    if len(inventario) == 0:
        print("\n⚠️  No hay productos en el inventario.")
        return 0

    total_unidades = 0
    valor_total = 0

    print("\n--- INVENTARIO DE PRODUCTOS ---")
    print("=" * 70)
    print(f"{'ID':<5}{'NOMBRE':<22}{'PRECIO':>15}{'STOCK':>10}{'VALOR':>18}")
    print("-" * 70)
    for producto in inventario:
        valor = producto["precio"] * producto["cantidad"]
        total_unidades += producto["cantidad"]
        valor_total += valor
        print(f"{producto['id']:<5}{producto['nombre'][:20]:<22}"
              f"{producto['precio']:>15,.2f}{producto['cantidad']:>10}{valor:>18,.2f}")
    print("=" * 70)

    print(f"Total de productos: {len(inventario)}")
    print(f"Total de unidades en stock: {total_unidades}")
    print(f"Valor total del inventario: ${valor_total:,.2f}")
    return valor_total


# TODO 7: Define buscar_producto_por_id(id_buscado): recorre el inventario
# y devuelve el diccionario cuyo "id" coincida, o None si no existe.
def buscar_producto_por_id(id_buscado):
    """Devuelve el producto que tiene ese ID, o None si no existe."""
    for producto in inventario:
        if producto["id"] == id_buscado:
            return producto
    return None


def mostrar_detalle(producto):
    """Muestra los datos de un solo producto, recibido como parámetro."""
    print("-" * 40)
    print(f"ID:       {producto['id']}")
    print(f"Nombre:   {producto['nombre']}")
    print(f"Precio:   ${producto['precio']:,.2f}")
    print(f"Cantidad: {producto['cantidad']}")
    print("-" * 40)


def ver_producto_individual():
    """Pide un ID y muestra ese producto. Devuelve True si lo encontró."""
    try:
        id_buscado = int(input("ID del producto que quieres ver: "))
    except ValueError:
        print("❌ Error: el ID debe ser un número entero.")
        return False

    producto = buscar_producto_por_id(id_buscado)
    if producto is None:
        print(f"❌ Error: no existe un producto con ID {id_buscado}.")
        return False

    mostrar_detalle(producto)
    return True


# TODO 8 (Update): Define actualizar_producto():
#   - Si no hay productos, avisa y return.
#   - Muestra los productos, pide el ID (con try/except ValueError) y
#     búscalo con buscar_producto_por_id(). Si es None, avisa y return.
#   - Ofrece un submenú: 1) Nombre  2) Precio  3) Cantidad  4) Todo
#     5) Cancelar — y actualiza el campo elegido usando tus validadores.
def actualizar_producto():
    """Modifica los campos de un producto. Devuelve True si hubo cambios."""
    if len(inventario) == 0:
        print("\n⚠️  No hay productos para actualizar.")
        return False

    ver_productos()
    print("\n--- ACTUALIZAR PRODUCTO ---")
    try:
        id_buscado = int(input("ID del producto a actualizar: "))
    except ValueError:
        print("❌ Error: el ID debe ser un número entero.")
        return False

    producto = buscar_producto_por_id(id_buscado)
    if producto is None:
        print(f"❌ Error: no existe un producto con ID {id_buscado}.")
        return False

    print(f"\n¿Qué quieres actualizar de '{producto['nombre']}'?")
    print("1) Nombre")
    print("2) Precio")
    print("3) Cantidad")
    print("4) Todo")
    print("5) Cancelar")
    opcion = input("Elige una opción (1-5): ").strip()

    if opcion == "1":
        producto["nombre"] = obtener_texto("Nuevo nombre (mínimo 3 caracteres): ", 3)
    elif opcion == "2":
        producto["precio"] = obtener_numero_positivo("Nuevo precio: $")
    elif opcion == "3":
        producto["cantidad"] = obtener_numero_positivo("Nueva cantidad: ", int)
    elif opcion == "4":
        producto["nombre"] = obtener_texto("Nuevo nombre (mínimo 3 caracteres): ", 3)
        producto["precio"] = obtener_numero_positivo("Nuevo precio: $")
        producto["cantidad"] = obtener_numero_positivo("Nueva cantidad: ", int)
    elif opcion == "5":
        print("Actualización cancelada.")
        return False
    else:
        print("❌ Opción inválida. No se hizo ningún cambio.")
        return False

    print("✅ Producto actualizado correctamente.")
    mostrar_detalle(producto)
    return True


# TODO 9 (Delete): Define eliminar_producto():
#   - Igual que Update para buscar el producto por ID.
#   - Muestra los datos del producto y pide confirmación con
#     confirmar_accion(). Solo si confirma, elimínalo con .remove().
def eliminar_producto():
    """Elimina un producto si el usuario confirma. Devuelve True si lo eliminó."""
    if len(inventario) == 0:
        print("\n⚠️  No hay productos para eliminar.")
        return False

    ver_productos()
    print("\n--- ELIMINAR PRODUCTO ---")
    try:
        id_buscado = int(input("ID del producto a eliminar: "))
    except ValueError:
        print("❌ Error: el ID debe ser un número entero.")
        return False

    producto = buscar_producto_por_id(id_buscado)
    if producto is None:
        print(f"❌ Error: no existe un producto con ID {id_buscado}.")
        return False

    mostrar_detalle(producto)
    if confirmar_accion("¿Seguro que quieres eliminar este producto?"):
        inventario.remove(producto)
        print(f"✅ Producto '{producto['nombre']}' eliminado.")
        return True
    else:
        print("Eliminación cancelada. El producto sigue en el inventario.")
        return False


# TODO 10 (Extras): Define buscar_por_nombre() (búsqueda parcial,
# insensible a mayúsculas: usa 'termino in nombre.lower()') y
# productos_stock_bajo() (los que tengan cantidad < 5).
def buscar_por_nombre():
    """Busca productos por parte de su nombre. Devuelve la lista de encontrados."""
    encontrados = []

    if len(inventario) == 0:
        print("\n⚠️  No hay productos en el inventario.")
        return encontrados

    print("\n--- BUSCAR POR NOMBRE ---")
    termino = obtener_texto("Nombre o parte del nombre: ").lower()
    for producto in inventario:
        if termino in producto["nombre"].lower():
            encontrados.append(producto)

    if len(encontrados) == 0:
        print(f"⚠️  No se encontraron productos con '{termino}'.")
    else:
        print(f"✅ Productos encontrados: {len(encontrados)}")
        for producto in encontrados:
            mostrar_detalle(producto)
    return encontrados


def productos_stock_bajo():
    """Muestra los productos con menos de 5 unidades. Devuelve esa lista."""
    stock_bajo = []

    if len(inventario) == 0:
        print("\n⚠️  No hay productos en el inventario.")
        return stock_bajo

    print("\n--- PRODUCTOS CON STOCK BAJO (menos de 5) ---")
    for producto in inventario:
        if producto["cantidad"] < 5:
            stock_bajo.append(producto)

    if len(stock_bajo) == 0:
        print("✅ Ningún producto tiene stock bajo.")
    else:
        for producto in stock_bajo:
            print(f"⚠️  ID {producto['id']} - {producto['nombre']}: "
                  f"quedan {producto['cantidad']}")
    return stock_bajo


# ========== MENÚ PRINCIPAL ==========

# TODO 11: Define mostrar_menu() con las 7 opciones:
# 1. Crear / 2. Ver todos / 3. Actualizar / 4. Eliminar /
# 5. Buscar por nombre / 6. Stock bajo / 7. Salir
def mostrar_menu(titulo="SISTEMA DE INVENTARIO"):
    """Muestra el título recibido y las 7 opciones del menú principal."""
    print("\n" + "=" * 40)
    print(f"{titulo:^40}")
    print("=" * 40)
    print("1. Crear producto")
    print("2. Ver todos los productos")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Buscar por nombre")
    print("6. Ver productos con stock bajo")
    print("7. Salir")
    print("=" * 40)


# TODO 12: Define ejecutar_sistema(): bucle while True que muestra el menú,
# lee la opción como STRING (compara "1", "2"... para no necesitar
# try/except aquí) y llama la función correspondiente con if/elif.
# La opción "7" se despide y hace break; cualquier otra cosa avisa
# "Opción inválida".
def ejecutar_sistema(titulo="SISTEMA DE INVENTARIO"):
    """Repite el menú principal hasta que el usuario elige salir."""
    while True:
        mostrar_menu(titulo)
        opcion = input("Elige una opción (1-7): ").strip()

        if opcion == "1":
            crear_producto()
        elif opcion == "2":
            ver_productos()
            if len(inventario) > 0 and confirmar_accion("\n¿Ver un producto por su ID?"):
                ver_producto_individual()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            buscar_por_nombre()
        elif opcion == "6":
            productos_stock_bajo()
        elif opcion == "7":
            print("\n👋 ¡Gracias por usar el sistema! Hasta pronto.")
            break
        else:
            print("❌ Opción inválida. Elige un número del 1 al 7.")


# ========== EJECUCIÓN ==========

# TODO 13: Arranca el sistema solo si el archivo se ejecuta directamente:
# if __name__ == "__main__":
#     ejecutar_sistema()
if __name__ == "__main__":
    ejecutar_sistema()