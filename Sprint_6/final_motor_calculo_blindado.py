# MOTOR DE CÁLCULO BLINDADO — SonidoLibre
# Calcula indicadores financieros sin romperse ante inputs inválidos.

# TODO 0 (arranque): import os al inicio. Muestra os.getcwd() y reporta
# con os.path.exists() si "bitacora_calculos.txt" ya existe antes del menú.
import os

print("Directorio de trabajo:", os.getcwd())

if os.path.exists("bitacora_calculos.txt"):
    print("El archivo 'bitacora_calculos.txt' ya existe.")
else:
    print("El archivo 'bitacora_calculos.txt' no existe todavía.")


# TODO 1: Define calcular_razon_endeudamiento(pasivos, patrimonio)
# Retorna pasivos / patrimonio.
# Si patrimonio == 0, retorna None e imprime "[ERROR] Patrimonio no puede ser cero."
def calcular_razon_endeudamiento(pasivos, patrimonio):
    if patrimonio == 0:
        print("[ERROR] Patrimonio no puede ser cero.")
        return None
    return pasivos / patrimonio


# TODO 2: Define calcular_margen_nomina(utilidad, costo_nomina)
# Retorna utilidad / costo_nomina.
# Si costo_nomina == 0, retorna None e imprime "[ERROR] Costo de nómina no puede ser cero."
def calcular_margen_nomina(utilidad, costo_nomina):
    if costo_nomina == 0:
        print("[ERROR] Costo de nómina no puede ser cero.")
        return None
    return utilidad / costo_nomina


# TODO 3: Define pedir_numero(mensaje) usando el loop de acero:
# while True -> try float(input(mensaje)) -> break si ok
# except ValueError -> imprime "[ERROR] Ingresa un número válido."
def pedir_numero(mensaje):
    while True:
        try:
            numero = float(input(mensaje))
            break
        except ValueError:
            print("[ERROR] Ingresa un número válido.")
    return numero


# TODO 4: Construye el menú while True con estas opciones:
# 1) Calcular razón de endeudamiento
# 2) Calcular margen sobre nómina
# 3) Salir
# Usa pedir_numero() para leer los inputs.
# Muestra el resultado con 4 decimales si no es None.
while True:
    print("\n--- MENÚ SonidoLibre ---")
    print("1) Calcular razón de endeudamiento")
    print("2) Calcular margen sobre nómina")
    print("3) Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        pasivos = pedir_numero("Pasivos: ")
        patrimonio = pedir_numero("Patrimonio: ")
        resultado = calcular_razon_endeudamiento(pasivos, patrimonio)
        if resultado is not None:
            print(f"Razón de endeudamiento: {resultado:.4f}")

    elif opcion == "2":
        utilidad = pedir_numero("Utilidad: ")
        costo_nomina = pedir_numero("Costo de nómina: ")
        resultado = calcular_margen_nomina(utilidad, costo_nomina)
        if resultado is not None:
            print(f"Margen sobre nómina: {resultado:.4f}")

    elif opcion == "3":
        print("Saliendo del motor de cálculo. ¡Hasta luego!")
        break

    else:
        print("[ERROR] Opción no válida. Elige 1, 2 o 3.")

# Salida esperada para razón de endeudamiento (pasivos=50000, patrimonio=200000):
# Razón de endeudamiento: 0.2500
# Salida esperada para margen sobre nómina (utilidad=30000, nómina=120000):
# Margen sobre nómina: 0.2500