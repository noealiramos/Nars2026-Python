# DRILL 2: LISTADO (READ) — SOFÍA REVISA EL REPORTE

# TODO 1: Reutiliza la lista 'acreditaciones' del drill anterior.
# Para esta práctica, llénala con tres diccionarios manualmente.
# Cada uno con claves: "nombre", "medio", "zona".
acreditaciones = [
    {"nombre": "Ana López", "medio": "El Heraldo", "zona": "Prensa"},
    {"nombre": "Luis Pérez", "medio": "Radio BI", "zona": "Cancha"},
    {"nombre": "Marta Ruiz", "medio": "Canal 6", "zona": "Palco"}
]


# TODO 2: Define una función llamada 'listar_acreditaciones' sin parámetros.
# Dentro:
#   - Si la lista está vacía (len == 0), imprime un mensaje y termina con return.
#   - Imprime un encabezado: "=== ACREDITACIONES REGISTRADAS ==="
#   - Recorre la lista con un for. En cada vuelta imprime:
#     "[número]. [nombre] | [medio] | Zona: [zona]"
#   - Después del bucle, imprime el total: "Total: [n] acreditaciones."
def listar_acreditaciones():
    if len(acreditaciones) == 0:
        print("No hay acreditaciones registradas.")
        return

    print("=== ACREDITACIONES REGISTRADAS ===")

    numero = 1
    for periodista in acreditaciones:
        print(f"{numero}. {periodista['nombre']} | {periodista['medio']} | Zona: {periodista['zona']}")
        numero = numero + 1

    print(f"Total: {len(acreditaciones)} acreditaciones.")


# TODO 3: Llama a la función para verificar la salida.
listar_acreditaciones()


# TODO 4: Vacía la lista (acreditaciones = []) y vuelve a llamar
# a la función. Verifica que se ejecuta el mensaje de "no hay nada"
# y NO se imprime el resto.
acreditaciones = []
listar_acreditaciones()