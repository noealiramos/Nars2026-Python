# PREGUNTAS TIPO PCEP — Responde ANTES de ejecutar.
# Escribe tu respuesta (A/B/C/D) en el comentario "Mi respuesta" de cada
# pregunta. Después ejecuta el código para verificar tus predicciones.

# Pregunta 1: ¿Qué imprime?
import math
resultado = math.floor(7.9) + math.ceil(2.1)
print(resultado)

# A) 9
# B) 10
# C) 11
# D) 10.0

# Mi respuesta: B

# ========================================

# Pregunta 2: ¿Qué imprime?
lista = [10, 20, 30]
lista.insert(1, 15)
lista.pop()
print(len(lista))

# A) 2
# B) 3
# C) 4
# D) Error

# Mi respuesta: B

# ========================================

# Pregunta 3: ¿Cuál lanzará ValueError?
# A) int("42")
# B) int("3.5")
# C) float("3.5")
# D) str(42)

# Mi respuesta: B
# (Verifícalo descomentando cada opción, una por una.)

# ========================================

# Pregunta 4: ¿Qué devuelve?
def misterio(x):
  if x > 0:
      return x * 2
  elif x < 0:
      return x * -1
  # ¿Y si x == 0?

resultado = misterio(0)
print(resultado)

# A) 0
# B) None
# C) Error
# D) False

# Mi respuesta: B

# ========================================

# Pregunta 5: ¿Qué módulo importar?
# Necesitas generar un número aleatorio entre 1 y 100

# A) import math
# B) import random
# C) import os
# D) import platform

# Mi respuesta: B
