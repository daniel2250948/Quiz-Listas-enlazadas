
HTOTAL = 5 # Total de habitaciones
habitaciones = {1, 2, 3, 4, 5} # Habitaciones disponibles

registro_llegadas = [] #orden de llegada

def asignar_habitacion():
    nombre = input("Nombre del cliente: ")
    cedula = input("Número de cédula: ")
    habitacion = int(input("Número de habitación: "))

    if habitacion not in habitaciones:
        print("Habitación no existe.")
        return

    if habitaciones[habitacion] is not None:
        print("Habitación ocupada.")
        return

    datos = {
        "nombre": nombre,
        "cedula": cedula,
        "habitacion": habitacion
    }

    habitaciones[habitacion] = datos
    registro_llegadas.append(datos)

    print("Habitación asignada correctamente.")


def check_out():
    habitacion = int(input("Número de habitación a liberar: "))

    if habitacion not in habitaciones:
        print("Habitación no existe.")
        return

    if habitaciones[habitacion] is None:
        print("La habitación ya está libre.")
        return

    datos = habitaciones[habitacion]
    habitaciones[habitacion] = None


    registro_llegadas.remove(datos)

    print("Check-out realizado correctamente.")


def consultar_por_cedula():
    cedula = input("Ingrese cédula: ")
    for datos in registro_llegadas:
        if datos["cedula"] == cedula:
            print(datos)
            return
    print("No se encontró huésped.")


while True:
    print("\n--- SISTEMA HOTEL ---")
    print("1. Asignar habitación")
    print("2. Check-out")
    print("3. Consultar por cédula")
    print("4. Listar huéspedes (orden llegada)")
    print("5. Habitaciones disponibles")
    print("6. Habitaciones ocupadas")
    print("7. Salir")

    opcion = input("Seleccione opción: ")

    if opcion == "1":
        asignar_habitacion()
    elif opcion == "2":
        check_out()
    elif opcion == "3":
        consultar_por_cedula()
    elif opcion == "4":
        print("..")
    elif opcion == "5":
        print("..")
    elif opcion == "6":
        print("..")
    elif opcion == "7":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida.") 
