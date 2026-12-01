# Sistema de Login con Validación Total

# TODO 1: Define obtener_usuario(): con un while True pide
# input("Usuario (min 3 caracteres): ").strip() y valida:
#   - Si tiene menos de 3 caracteres → imprime error y continue.
#   - Si contiene espacios (" " in usuario) → imprime error y continue.
#   - Si pasa ambos filtros → return usuario.
def obtener_usuario():
    while True:
        usuario = input("Usuario (min 3 caracteres): ").strip()

        if len(usuario) < 3:
            print("X El usuario debe tener al menos 3 caracteres")
            continue

        # " " in usuario cubre espacios; any(...) cubre también tabs y similares
        if " " in usuario or any(c.isspace() for c in usuario):
            print("X El usuario no puede contener espacios")
            continue

        return usuario


# TODO 2: Define obtener_edad() con el patrón try/except/else:
#   - try: convierte input("Edad (13-100): ") con int().
#   - except ValueError: imprime "X La edad debe ser un número" y continue.
#   - else: si edad < 13 o edad > 100 imprime el error correspondiente;
#     si es válida, return edad.
def obtener_edad():
    while True:
        try:
            edad = int(input("Edad (13-100): ").strip())
        except ValueError:
            print("X La edad debe ser un número")
            continue
        else:
            if edad < 13:
                print("X Debes tener al menos 13 años")
            elif edad > 100:
                print("X La edad máxima permitida es 100 años")
            else:
                return edad


# TODO 3: Define obtener_email(): pide el email con .strip() y valida que
# contenga "@" y "." — si no, imprime error y vuelve a pedir; si sí, return.
def obtener_email():
    while True:
        email = input("Email: ").strip()

        if "@" not in email or "." not in email:
            print("X El email debe contener '@' y '.'")
            continue

        # Validaciones extra de formato para que no pase algo como "@." o "a@b."
        if " " in email:
            print("X El email no puede contener espacios")
            continue

        if email.count("@") != 1:
            print("X El email debe tener exactamente un '@'")
            continue

        nombre, dominio = email.split("@")
        if not nombre:
            print("X Falta el nombre antes del '@'")
            continue

        if "." not in dominio or dominio.startswith(".") or dominio.endswith("."):
            print("X El dominio no es válido (ejemplo: correo@dominio.com)")
            continue

        return email


# TODO 4: Define crear_cuenta() usando try/except/else/finally:
#   - try: llama a las tres funciones anteriores imprimiendo un ✅ por cada dato.
#   - except KeyboardInterrupt: avisa que se canceló el registro y return None.
#   - else: arma el diccionario cuenta con "usuario", "edad" y "email",
#     imprime "🎉 ¡Cuenta creada exitosamente!" y devuélvelo.
#   - finally: imprime "--- Proceso de registro finalizado ---" (SIEMPRE corre).
def crear_cuenta():
    try:
        usuario = obtener_usuario()
        print(f"OK Usuario válido: {usuario}")

        edad = obtener_edad()
        print(f"OK Edad válida: {edad}")

        email = obtener_email()
        print(f"OK Email válido: {email}")
    except (KeyboardInterrupt, EOFError):
        # KeyboardInterrupt = Ctrl+C ; EOFError = Ctrl+D / Ctrl+Z (fin de entrada)
        print("\n⚠️ Registro cancelado por el usuario")
        return None
    else:
        cuenta = {
            "usuario": usuario,
            "edad": edad,
            "email": email,
        }
        print("🎉 ¡Cuenta creada exitosamente!")
        return cuenta
    finally:
        print("--- Proceso de registro finalizado ---")


# TODO 5: Llama crear_cuenta(), guarda el resultado y:
#   - Si hay cuenta → imprime sus datos.
#   - Si es None → imprime "No se creó ninguna cuenta".
cuenta = crear_cuenta()

if cuenta:
    print("\n📋 Datos de la cuenta:")
    for clave, valor in cuenta.items():
        print(f"   {clave.capitalize()}: {valor}")
else:
    print("No se creó ninguna cuenta")
