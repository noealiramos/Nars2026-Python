# DRILL 3: UPDATE — DANIELA REASIGNA UNA ZONA

# TODO 1: Reutiliza la lista 'acreditaciones' con tres diccionarios.
acreditaciones = [
    {"nombre": "Ana López", "medio": "El Heraldo", "zona": "Prensa"},
    {"nombre": "Luis Pérez", "medio": "Radio BI", "zona": "Cancha"},
    {"nombre": "Marta Ruiz", "medio": "Canal 6", "zona": "Palco"}
]


# TODO 2: Define una función llamada 'actualizar_zona' que reciba dos parámetros:
# 'nombre_buscado' y 'nueva_zona'.
# Dentro:
#   - Recorre la lista con un for.
#   - En cada vuelta, compara persona["nombre"] con nombre_buscado.
#   - Si coincide, modifica persona["zona"] = nueva_zona, imprime un mensaje
#     de éxito y devuelve True con return.
#   - Si terminas el bucle sin encontrar, imprime un mensaje y devuelve False.
def actualizar_zona(nombre_buscado, nueva_zona):
    for persona in acreditaciones:
        if persona["nombre"] == nombre_buscado:
            persona["zona"] = nueva_zona
            print(f"Zona de {nombre_buscado} actualizada a {nueva_zona}.")
            return True

    print(f"No encontrado: {nombre_buscado} no está en la lista.")
    return False


# TODO 3: Llama a la función con un nombre que SÍ existe en la lista.
# Verifica que la zona cambió listando la lista después.
actualizar_zona("Luis Pérez", "Vestidores")
for persona in acreditaciones:
    print(f"{persona['nombre']} | {persona['medio']} | Zona: {persona['zona']}")


# TODO 4: Llama a la función con un nombre que NO existe.
# Verifica que el mensaje de "no encontrado" aparece y la lista no se modifica.
actualizar_zona("Pedro Gómez", "Cancha")
for persona in acreditaciones:
    print(f"{persona['nombre']} | {persona['medio']} | Zona: {persona['zona']}")