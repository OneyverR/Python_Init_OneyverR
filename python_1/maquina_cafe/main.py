from menu import mostrar_menu
from pedidos import pedir_cafe 
from historial import ver_historial

def main ():
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una Opcion: " )

        if opcion == "1":
            pedir_cafe()
        elif opcion == "2":
            ver_historial()
            pass
        elif opcion == "3":
            print("\n Muchas Gracias por usar la maquina de cafe, vuelva pronto! \n")
            break
        else: 
            print("\n Opcion no valida, por favor seleccione una opcion del menu \n")

if __name__ == "__main__":
    main() 