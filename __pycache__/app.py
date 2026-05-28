from menu import mostrar_menu
from registro import registrar_usuario, iniciar_sesion


while True:

    mostrar_menu()

    opcion = input("Elegí una opción: ")

    if opcion == "1":
        registrar_usuario()

    elif opcion == "2":
        iniciar_sesion()

    elif opcion == "3":
        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida")
    