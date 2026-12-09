# Ejercicio de Repaso Integral
# Integra TODOS los conceptos: variables, condicionales, bucles, listas,
# dicts, funciones y excepciones. Construye un Sistema de Perfiles.

# TODO 1: Define validar_edad(): con while True + try/except ValueError,
# pide la edad con int(input(...)). Si 0 < edad < 120, devuélvela con
# return; si no, imprime "Edad no válida (debe estar entre 1 y 119)".
def validar_edad():
    while True:
        try:
            edad = int(input("Edad: "))
            if 0 < edad < 120:
                return edad
            else:
                print("Edad no válida (debe estar entre 1 y 119)")
        except ValueError:
            print("Debes escribir un número entero")


# TODO 2: Define crear_perfil():
#   - Pide el nombre con .strip() y repite hasta que tenga 3+ caracteres.
#   - Pide la edad con validar_edad().
#   - Con un for de range(3), pide 3 intereses y agrégalos a una lista.
#   - Arma y devuelve el diccionario:
#     {"nombre": ..., "edad": ..., "intereses": [...], "premium": False}
def crear_perfil():
    nombre = input("Nombre: ").strip()
    while len(nombre) < 3:
        print("El nombre debe tener al menos 3 caracteres")
        nombre = input("Nombre: ").strip()

    edad = validar_edad()

    intereses = []
    for i in range(3):
        interes = input(f"Interés {i + 1}: ").strip()
        intereses.append(interes)

    perfil = {
        "nombre": nombre,
        "edad": edad,
        "intereses": intereses,
        "premium": False
    }
    return perfil


# TODO 3: Define mostrar_perfil(perfil): imprime nombre, edad, los
# intereses unidos con ", ".join(...) y "Premium: Sí/No" usando un
# condicional en una línea.
def mostrar_perfil(perfil):
    print(f"Nombre: {perfil['nombre']}")
    print(f"Edad: {perfil['edad']}")
    print(f"Intereses: {', '.join(perfil['intereses'])}")
    premium = "Sí" if perfil["premium"] else "No"
    print(f"Premium: {premium}")


# TODO 4: Programa principal — crea la lista vacía 'perfiles' y un menú
# while True con las opciones:
#   1. Crear perfil  → llama crear_perfil(), agrégalo a la lista y muéstralo.
#   2. Ver perfiles  → si no hay, avisa; si hay, recórrelos con
#      enumerate(perfiles, 1) y muéstralos con mostrar_perfil().
#   3. Salir         → imprime "¡Hasta luego!" y break.
#   Cualquier otra cosa → "❌ Opción inválida".
perfiles = []

while True:
    print("\n--- Sistema de Perfiles ---")
    print("1. Crear perfil")
    print("2. Ver perfiles")
    print("3. Salir")
    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        perfil = crear_perfil()
        perfiles.append(perfil)
        print("\n✅ Perfil creado:")
        mostrar_perfil(perfil)
    elif opcion == "2":
        if len(perfiles) == 0:
            print("No hay perfiles registrados")
        else:
            for numero, perfil in enumerate(perfiles, 1):
                print(f"\nPerfil {numero}:")
                mostrar_perfil(perfil)
    elif opcion == "3":
        print("¡Hasta luego!")
        break
    else:
        print("❌ Opción inválida")


# TODO 5: Al salir del bucle, imprime cuántos perfiles se crearon en la sesión.
print(f"Se crearon {len(perfiles)} perfiles en esta sesión.")