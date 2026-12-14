# BITACORA PCEP PERSONAL
# Documenta las 5 trampas en las que caiste durante la sesion.
# Para cada trampa: el snippet, tu prediccion incorrecta, el resultado real, la regla mental.
# Comentarios sin acentos ni enies: encoding portable.

# FORMATO DE EJEMPLO:
# =====================
# TRAMPA 1: [nombre de la categoria, ej. "Scope - sombra de variable"]
#
# Snippet que falle:
# x = 5
# def f():
#     x = 10
# f()
# print(x)
#
# Lo que predije: 10
# Output real: 5
# Por que falle: dentro de def, la asignacion crea una variable local.
# Regla mental: para modificar la global necesito 'global x'; si no, marco LOCAL.
# =====================

# TODO: Llena las 5 trampas debajo. Usa el banco de preguntas de la sesion.
# Si no caiste en 5 trampas distintas, inventa casos que te parezcan confusos.


# TRAMPA 1: [nombre de la categoria, "La excepción a la regla: mutación in-place"]
# Snippet que falle:
# proveedores = ["acme", "norte_sa", "logix"]
# def registrar_proveedor(lista_destino):
#     lista_destino.append("delta_mx")   # muta el objeto, no reasigna el nombre
# registrar_proveedor(proveedores)
# print(proveedores)
# Lo que predije: "acme", "norte_sa", "logix"
# Output real: "acme", "norte_sa", "logix", "delta_mx"
# Por que falle: pense que la funcion no podia modificar la lista original, pero si puede   
# Regla mental: si paso un objeto mutable a una funcion, puedo mutarlo in-place, aunque no pueda reasignar el nombre.   


# TRAMPA 2: [nombre de la categoria, "Índices: la frontera excluida"]
# Snippet que falle:
# lotes = ["L-010", "L-011", "L-012", "L-013", "L-014", "L-015", "L-016"]
# auditados = lotes[1:5:2]
# print(auditados)   
# Lo que predije: ["L-011", "L-013", "L-015"]
# Output real: ["L-011", "L-013"]   
# Por que falle: pense que el indice final era inclusivo, pero es exclusivo.
# Regla mental: el indice final en slicing es excluyente, no inclusivo.  


# TRAMPA 3: [nombre de la categoria, "Tuplas: el contenedor es inmutable, el contenido puede no serlo"]
# Snippet que falle:
# datos = ([1, 2], [3, 4])
# datos[0].append(99)
# print(datos)   
# # Lo que predije: TypeError
# Output real: ([1, 2, 99], [3, 4])
# Por que falle: pense que al ser tupla, no podia modificar el contenido, pero si puedo mutar los objetos dentro de la tupla.
# Regla mental: la tupla es inmutable, pero los objetos que contiene pueden ser mutables y modificables.    

# TRAMPA 4: [nombre de la categoria, " Booleanos: precedencia y cortocircuito"]
# Snippet que falle:
# unidades_vendidas = 0
# ingreso_total = 184000
# if unidades_vendidas == 0 or ingreso_total / unidades_vendidas > 500:
#  print("Sin ventas o ticket promedio alto")
# # Lo que predije: "Sin ventas o ticket promedio alto"
# Output real: ZeroDivisionError: division by zero
# Por que falle: pense que el operador 'or' cortocircuitaria la evaluacion y no ejecutaria la division, pero no fue asi.
# Regla mental: el operador 'or' cortocircuita, pero la division se evalua antes si esta en una expresion compuesta.


# TRAMPA 5: [nombre de la categoria, "comportamientos no intuitivos"]
# Snippet que falle:
# print(math.ceil(-2.4))
# # Lo que predije: -3
# Output real: -2
# Por que falle: pense que ceil siempre redondea hacia arriba, pero para negativos es hacia cero.
# Regla mental: ceil redondea hacia el entero mayor , floor hacia el menor. Para negativos, ceil es hacia cero y floor es hacia mas negativo.


if __name__ == "__main__":
  print("Bitacora PCEP Personal cargada correctamente.")
  print("Revisa este archivo antes de cada sesion de estudio.")
