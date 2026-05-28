# Creamos el sistema para el registro de usuarios, 
# con opciones para registrarse e iniciar sesión.



usuarios = {}



def registrar_usuario():
    usuario = input("Creá un nombre de usuario: ")

    if usuario in usuarios:
        print("Ese usuario ya existe")
        return

    contraseña = input("Creá una contraseña: ")

    print("""
    Tipo de usuario:
    1. Administrador
    2. Jugador
    """)

    tipo = input("Elegí una opción: ")

    if tipo == "1":
        tipo = "Administrador"

    elif tipo == "2":
        tipo = "Jugador"

    else:
        print("Tipo de usuario inválido")
        return

    # Guardado usuario
    usuarios[usuario] = {
        "contraseña": contraseña,
        "tipo": tipo
    }

    print("Usuario registrado con éxito")

def menu_administrador():
    print("""
    --- MENÚ ADMINISTRADOR ---
    
    (Vacío por ahora)
    """)

def menu_jugador():
    print("""
    --- MENÚ JUGADOR ---
    
    (Vacío por ahora)
    """)

def iniciar_sesion():
    usuario = input("Ingresá tu usuario: ")
    contraseña = input("Ingresá tu contraseña: ")

    if usuario in usuarios:

        if usuarios[usuario]["contraseña"] == contraseña:

            print("Inicio de sesión exitoso\n")

            # Verificar tipo
            if usuarios[usuario]["tipo"] == "Administrador":
                menu_administrador()

            elif usuarios[usuario]["tipo"] == "Jugador":
                menu_jugador()

        else:
            print("Contraseña incorrecta\n")

    else:
        print("El usuario no existe\n")