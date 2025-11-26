from logica_sistema import Gestor

def main():
    peluqueria = Gestor()

    while True:
        print("\n" + "-"*40)
        print(" ---Sistemas de Turnos de Peluqueria--- ")
        print("1. Registrar nuevo cliente")
        print("2. Agregar nuevo empleado")
        print("3. Listar empleados")
        print("4. Solicitar turno")
        print("5. Listar turnos existentes")
        print("6. Modificar o cancelar turno")
        print("7. Guardar/Cargar datos")
        print("8. Salir")
        print("-"*40)
        opcion = input("Seleccione una opcion: ")

        if opcion == '1':
            peluqueria.registrar_cliente()
        elif opcion == '2':
            peluqueria.agregar_empleado()
        elif opcion == '3':
            peluqueria.listar_empleados()
        elif opcion == '4':
            peluqueria.solicitar_turno()
        elif opcion == '5':
            peluqueria.listar_turnos()
        elif opcion == '6':
            peluqueria.modificar_cancelar_turno()
        elif opcion == '7':
            print(" ---Gestion de Datos--- ")
            print("1. Guardar datos")
            print("2. Cargar datos")
            sub_opcion = input("Seleccione una opcion: ")
            if sub_opcion == '1':
                peluqueria.guardar_datos()
                print("Datos guardados")
            elif sub_opcion == '2':
                peluqueria.cargar_datos()
                print("Datos cargados")
            else:
                print("Opción invalida")
        elif opcion == '8':
            peluqueria.guardar_datos()
            print("Saliendo del sistema. Datos guardados.")
            break
        else:
            print("Opcion invalida, intente nuevamente")

if __name__ == "__main__":
    main()