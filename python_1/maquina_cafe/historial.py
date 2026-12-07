ARCHIVO_PEDIDOS = "pedidos.txt"

def ver_historial():
    try:
        print("\nHistorial de Cafe Pedidos:\n")
        print("-------------------------------")
        with open(ARCHIVO_PEDIDOS, "r", encoding="utf-8") as historial:
            pedidos = historial.readlines()
            if pedidos:
                for i,  pedido in enumerate(pedidos, start=1):
                    print(f"{i}. {pedido.strip()}")
            else:
                print("\nNo hay pedidos en el historial.\n")
    except FileNotFoundError:
        print("\nAun no hay pedidos registrados.\n")