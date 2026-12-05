# GESTOR DE TAREAS v3.0 — Entregable Sprint 6
# Construye el sistema completo TÚ. Sigue los TODOs por secciones.

import os
import random

# ========================================
# FUNCIONES DE VALIDACIÓN (Input Robusto)
# ========================================

# TODO 1: Define obtener_numero(mensaje, minimo=None, maximo=None):
# while True → try int(input(mensaje)) → except ValueError imprime error
# y continue → else valida el rango (si minimo/maximo no son None) y,
# si todo está bien, return numero.


# TODO 2: Define obtener_texto(mensaje, min_length=1): pide input con
# .strip() y repite hasta que tenga al menos min_length caracteres.


# TODO 3: Define limpiar_pantalla():
# os.system('clear' if os.name == 'posix' else 'cls')


# ========================================
# FUNCIONES DE LÓGICA DE NEGOCIO
# ========================================

# TODO 4: Define crear_tarea(descripcion) que devuelva un diccionario con:
#   "id" → random.randint(1000, 9999)
#   "descripcion" → el parámetro
#   "completada" → False


# TODO 5: Define agregar_tarea(lista_tareas): pide la descripción con
# obtener_texto(min_length=3), crea la tarea con crear_tarea(), agrégala
# con .append() y confirma imprimiendo el ID.


# TODO 6: Define ver_tareas(lista_tareas): si está vacía avisa
# "No hay tareas registradas"; si no, recórrela con enumerate(..., 1)
# mostrando ✅ si está completada o ⬜ si no, la descripción y el ID.


# TODO 7: Define marcar_completada(lista_tareas): si no hay tareas avisa y
# return. Si hay, muéstralas, pide el número con obtener_numero(minimo=1,
# maximo=len(lista_tareas)) y cambia "completada" a True en esa tarea.


# TODO 8: Define eliminar_tarea(lista_tareas): igual que la anterior pero
# eliminando con .pop(indice - 1) y confirmando qué se eliminó.


# TODO 9: Define mostrar_estadisticas(lista_tareas): imprime total,
# completadas y pendientes. BONUS: porcentaje de progreso con :.1f


# ========================================
# FUNCIÓN DE MENÚ (UI)
# ========================================

# TODO 10: Define mostrar_menu() que imprima las 6 opciones:
# 1. Agregar tarea / 2. Ver todas / 3. Marcar completada /
# 4. Eliminar / 5. Estadísticas / 6. Salir


# TODO 11: Define ejecutar_opcion(opcion, tareas): con if/elif llama a la
# función correspondiente. Si opcion == 6 devuelve False (señal de salir);
# en cualquier otro caso devuelve True para seguir en el menú.


# ========================================
# FUNCIÓN PRINCIPAL (Main)
# ========================================

# TODO 12: Define main():
#   - Crea la lista tareas y agrega 2 tareas de ejemplo con crear_tarea().
#   - Bucle while True dentro de un try:
#       muestra el menú, pide la opción con obtener_numero(minimo=1, maximo=6),
#       llama ejecutar_opcion() y si devuelve False imprime la despedida y break.
#   - except KeyboardInterrupt: avisa que se interrumpió y break.


# TODO 13: Punto de entrada — ejecuta main() solo si el archivo corre directo:
# if __name__ == "__main__":
#     main()
