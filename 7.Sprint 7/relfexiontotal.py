datos = {"puntajes": [85, 92, 78, 95, 88]}

def promedio(lista):
    total = 0
    for num in lista:
        total += num
    return total / len(lista)

try:
    resultado = promedio(datos["puntajes"])
    if resultado >= 90:
        print("Excelente")
    elif resultado >= 80:
        print("Bueno")
    else:
        print("Necesitas practicar")
except ZeroDivisionError:
    print("Lista vacía")