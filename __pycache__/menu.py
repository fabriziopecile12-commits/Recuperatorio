

def menu():
    bandera = True
    while bandera:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Registrarse")
        print("2. Iniciar sesión")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print ("en construccion... ")
        elif opcion == "2":
            print ("en construccion..")
        elif opcion == "3":
            bandera = False
            print("Saliendo del sistema...")
        else:
            print("Error!. Opción inválida.")


menu()


