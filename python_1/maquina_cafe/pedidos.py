ARCHIVO_PEDIDOS = "pedidos.txt"

def pedir_cafe():
    print("\nElige el tipo de cafe que deseas pedir: \n")
    print("1. Espresso")
    print("2. Latte")
    print("3. Cappuccino")
    print("4. Americano")
    print("5. Mocha")
    print("6. Volver al menu principal")

    opcion = input("\nSelecciona una Opcion: ")

    cafes = {
        "1": "Espresso",
        "2": "Latte",
        "3": "Cappuccino",
        "4": "Americano",
        "5": "Mocha"
    }

    if opcion in cafes:
        cafe_seleccionado = cafes[opcion]
        print(f"\n Has pedido un {cafe_seleccionado}. ¡Disfrútalo! \n")

        with open(ARCHIVO_PEDIDOS, "a", encoding="utf-8") as historial:
            historial.write(f"{cafe_seleccionado}\n")
    else:
        print("\n Opcion no valida, por favor seleccione una opcion del menu \n")