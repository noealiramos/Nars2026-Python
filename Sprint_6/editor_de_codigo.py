# GESTOR DE TAREAS v3.0 — Entregable Sprint 6
# Construye el sistema completo TÚ. Sigue los TODOs por secciones.

import os
import random

# Lista global: guarda las tareas entre operaciones mientras el programa corre
tareas = []

# ========================================
# FUNCIONES DE VALIDACIÓN (Input Robusto)
# ========================================

# TODO 1: Define obtener_numero(mensaje, minimo=None, maximo=None):
# while True → try int(input(mensaje)) → except ValueError imprime error
# y continue → else valida el rango (si minimo/maximo no son None) y,
# si todo está bien, return numero.
def obtener_numero(mensaje, minimo=None, maximo=None):
    """Pide un número entero y repite hasta que sea válido y esté en rango."""
    while True:
        try:
            numero = int(input(mensaje))
        except ValueError:
            print("❌ Error: debes escribir un número entero.")
            continue
        else:
            if minimo is not None and numero < minimo:
                print(f"❌ El número debe ser mayor o igual a {minimo}.")
                continue
            if maximo is not None and numero > maximo:
                print(f"❌ El número debe ser menor o igual a {maximo}.")
                continue
            return numero


# TODO 2: Define obtener_texto(mensaje, min_length=1): pide input con
# .strip() y repite hasta que tenga al menos min_length caracteres.
def obtener_texto(mensaje, min_length=1):
    """Pide un texto sin espacios sobrantes con al menos min_length caracteres."""
    while True:
        texto = input(mensaje).strip()
        if len(texto) >= min_length:
            return texto
        print(f"❌ El texto debe tener al menos {min_length} caracteres.")


# TODO 3: Define limpiar_pantalla():
# os.system('clear' if os.name == 'posix' else 'cls')
# os.name devuelve el identificador del sistema operativo
# En Mac/Linux: os.name == 'posix'
# En Windows:   os.name == 'nt'
def limpiar_pantalla():
    """Limpia la terminal según el sistema operativo."""
    os.system('clear' if os.name == 'posix' else 'cls')
    # Mac/Linux → ejecuta 'clear'
    # Windows   → ejecuta 'cls'


# ========================================
# FUNCIONES DE LÓGICA DE NEGOCIO
# ========================================

# TODO 4: Define crear_tarea(descripcion) que devuelva un diccionario con:
#   "id" → random.randint(1000, 9999)
#   "descripcion" → el parámetro
#   "completada" → False
def crear_tarea(descripcion):
    """Crea y devuelve un diccionario de tarea con ID aleatorio."""
    tarea = {
        "id": random.randint(1000, 9999),
        "descripcion": descripcion,
        "completada": False
    }
    return tarea


# TODO 5: Define agregar_tarea(lista_tareas): pide la descripción con
# obtener_texto(min_length=3), crea la tarea con crear_tarea(), agrégala
# con .append() y confirma imprimiendo el ID.
def agregar_tarea(lista_tareas):
    """Pide una descripción y agrega una nueva tarea a la lista."""
    descripcion = obtener_texto("Descripción de la tarea: ", min_length=3)
    tarea = crear_tarea(descripcion)
    lista_tareas.append(tarea)
    print(f"✅ Tarea agregada con ID: {tarea['id']}")


# TODO 6: Define ver_tareas(lista_tareas): si está vacía avisa
# "No hay tareas registradas"; si no, recórrela con enumerate(..., 1)
# mostrando ✅ si está completada o ⬜ si no, la descripción y el ID.
def ver_tareas(lista_tareas):
    """Muestra todas las tareas con su estado, descripción e ID."""
    if len(lista_tareas) == 0:
        print("No hay tareas registradas")
        return
    print("\n--- LISTA DE TAREAS ---")
    for numero, tarea in enumerate(lista_tareas, 1):
        if tarea["completada"]:
            icono = "✅"
        else:
            icono = "⬜"
        print(f"{numero}. {icono} {tarea['descripcion']} (ID: {tarea['id']})")


# TODO 7: Define marcar_completada(lista_tareas): si no hay tareas avisa y
# return. Si hay, muéstralas, pide el número con obtener_numero(minimo=1,
# maximo=len(lista_tareas)) y cambia "completada" a True en esa tarea.
def marcar_completada(lista_tareas):
    """Marca como completada la tarea que elija el usuario."""
    if len(lista_tareas) == 0:
        print("No hay tareas registradas")
        return
    ver_tareas(lista_tareas)
    indice = obtener_numero("Número de la tarea a completar: ",
                            minimo=1, maximo=len(lista_tareas))
    lista_tareas[indice - 1]["completada"] = True
    print(f"✅ Tarea '{lista_tareas[indice - 1]['descripcion']}' marcada como completada.")


# TODO 8: Define eliminar_tarea(lista_tareas): igual que la anterior pero
# eliminando con .pop(indice - 1) y confirmando qué se eliminó.
def eliminar_tarea(lista_tareas):
    """Elimina la tarea que elija el usuario y confirma cuál fue."""
    if len(lista_tareas) == 0:
        print("No hay tareas registradas")
        return
    ver_tareas(lista_tareas)
    indice = obtener_numero("Número de la tarea a eliminar: ",
                            minimo=1, maximo=len(lista_tareas))
    eliminada = lista_tareas.pop(indice - 1)
    print(f"🗑️ Tarea eliminada: '{eliminada['descripcion']}' (ID: {eliminada['id']})")


# TODO 9: Define mostrar_estadisticas(lista_tareas): imprime total,
# completadas y pendientes. BONUS: porcentaje de progreso con :.1f
def mostrar_estadisticas(lista_tareas):
    """Muestra total, completadas, pendientes y porcentaje de progreso."""
    total = len(lista_tareas)
    completadas = 0
    for tarea in lista_tareas:
        if tarea["completada"]:
            completadas = completadas + 1
    pendientes = total - completadas

    print("\n--- ESTADÍSTICAS ---")
    print(f"Total de tareas: {total}")
    print(f"Completadas:     {completadas}")
    print(f"Pendientes:      {pendientes}")
    # BONUS: porcentaje de progreso
    if total > 0:
        porcentaje = completadas / total * 100
    else:
        porcentaje = 0
    print(f"Progreso:        {porcentaje:.1f}%")


# Función extra (UI): pausa para que el usuario lea el resultado antes de limpiar
def pausar():
    """Espera a que el usuario presione Enter."""
    input("\nPresiona Enter para continuar...")


# ========================================
# FUNCIÓN DE MENÚ (UI)
# ========================================

# TODO 10: Define mostrar_menu() que imprima las 6 opciones:
# 1. Agregar tarea / 2. Ver todas / 3. Marcar completada /
# 4. Eliminar / 5. Estadísticas / 6. Salir
def mostrar_menu():
    """Imprime las opciones del menú principal."""
    print("\n========== GESTOR DE TAREAS v3.0 ==========")
    print(f"📁 Ruta actual: {os.getcwd()}")
    print("1. Agregar tarea")
    print("2. Ver todas")
    print("3. Marcar completada")
    print("4. Eliminar")
    print("5. Estadísticas")
    print("6. Salir")


# TODO 11: Define ejecutar_opcion(opcion, tareas): con if/elif llama a la
# función correspondiente. Si opcion == 6 devuelve False (señal de salir);
# en cualquier otro caso devuelve True para seguir en el menú.
def ejecutar_opcion(opcion, tareas):
    """Ejecuta la opción elegida. Devuelve False para salir, True para seguir."""
    if opcion == 1:
        agregar_tarea(tareas)
    elif opcion == 2:
        ver_tareas(tareas)
    elif opcion == 3:
        marcar_completada(tareas)
    elif opcion == 4:
        eliminar_tarea(tareas)
    elif opcion == 5:
        mostrar_estadisticas(tareas)
    elif opcion == 6:
        return False
    return True


# ========================================
# FUNCIÓN PRINCIPAL (Main)
# ========================================

# TODO 12: Define main():
#   - Crea la lista tareas y agrega 2 tareas de ejemplo con crear_tarea().
#   - Bucle while True dentro de un try:
#       muestra el menú, pide la opción con obtener_numero(minimo=1, maximo=6),
#       llama ejecutar_opcion() y si devuelve False imprime la despedida y break.
#   - except KeyboardInterrupt: avisa que se interrumpió y break.
def main():
    """Función principal: carga tareas de ejemplo y controla el ciclo del menú."""
    # Se usa la lista global "tareas" para conservar los datos entre operaciones
    tareas.append(crear_tarea("Estudiar funciones en Python"))
    tareas.append(crear_tarea("Entregar proyecto Sprint 6"))

    while True:
        try:
            limpiar_pantalla()
            mostrar_menu()
            opcion = obtener_numero("Elige una opción (1-6): ", minimo=1, maximo=6)
            continuar = ejecutar_opcion(opcion, tareas)
            if continuar == False:
                print("\n👋 ¡Hasta luego! Gracias por usar el Gestor de Tareas.")
                break
            pausar()
        except KeyboardInterrupt:
            print("\n\n⚠️ Programa interrumpido por el usuario (Ctrl+C). ¡Hasta luego!")
            break
        except EOFError:
            print("\n\n⚠️ Se cerró la entrada de datos (Ctrl+D / Ctrl+Z). ¡Hasta luego!")
            break


# TODO 13: Punto de entrada — ejecuta main() solo si el archivo corre directo:
# if __name__ == "__main__":
#     main()
if __name__ == "__main__":
    main()
