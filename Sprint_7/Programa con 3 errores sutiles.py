# Programa con 3 errores sutiles
# Encuéntralos leyendo el código

def calcular_promedio(numeros):
    """Calcula el promedio de una lista"""
    total = 0
    for num in numeros:
        total += num
    promedio = total / len(numeros)
    # ¿Falta algo?
    return promedio


def validar_edad(edad):
    """Valida que la edad sea válida"""
    return 0 <= edad <= 120


# Programa principal
edades = []

print("Ingresa 3 edades:")
for i in range(3):
    while True:
        edad_str = input(f"Edad {i + 1}: ")
        # ¿Qué pasa aquí?
        try:
            edad = int(edad_str)
        except ValueError:
            print("Ingresa un número entero.")
            continue

        if validar_edad(edad):
            edades.append(edad)
            break

        print("La edad debe estar entre 0 y 120.")

resultado = calcular_promedio(edades)
print(f"Promedio: {resultado}")