class NodoHuesped:

    def __init__(self, cedula, nombre, habitacion):
        self.cedula = cedula
        self.nombre = nombre
        self.habitacion = habitacion
        self.next = None

class Hotel:

    def __init__(self):

        self.head = None

        self.habitaciones = list(range(101,121))

    def registrar(self, cedula, nombre):

        if len(self.habitaciones) == 0:
            print("No hay habitaciones disponibles")
            return

        habitacion = self.habitaciones.pop(0)

        nuevo = NodoHuesped(cedula, nombre, habitacion)

        if self.head is None:
            self.head = nuevo
            return

        nodo_actual = self.head

        while nodo_actual.next:
            nodo_actual = nodo_actual.next

        nodo_actual.next = nuevo

        print("Huésped registrado:", nombre, "Habitación:", habitacion)


    def salida(self, cedula):

        nodo_actual = self.head
        nodo_prev = None

        while nodo_actual:

            if nodo_actual.cedula == cedula:

                self.habitaciones.append(nodo_actual.habitacion)

                if nodo_prev is None:
                    self.head = nodo_actual.next
                else:
                    nodo_prev.next = nodo_actual.next

                print("Huésped retirado:", nodo_actual.nombre)
                return

            nodo_prev = nodo_actual
            nodo_actual = nodo_actual.next

        print("Huésped no encontrado")

    def buscar_huesped(self, cedula):

        nodo_actual = self.head

        while nodo_actual:

            if nodo_actual.cedula == cedula:
                print("Cedula:", nodo_actual.cedula)
                print("Nombre:", nodo_actual.nombre)
                print("Habitación:", nodo_actual.habitacion)
                return True

            nodo_actual = nodo_actual.next

        print("Huésped no encontrado")
        return False

    def lista_llegada(self):

        nodo_actual = self.head

        if nodo_actual is None:
            print("No hay huéspedes registrados")
            return

        print("Lista de huéspedes por orden de llegada")

        while nodo_actual:

            print(
                nodo_actual.cedula,
                nodo_actual.nombre,
                nodo_actual.habitacion
            )

            nodo_actual = nodo_actual.next


    def lista_por_cedula(self):

        lista = []

        nodo_actual = self.head

        while nodo_actual:
            lista.append((nodo_actual.cedula, nodo_actual.nombre, nodo_actual.habitacion))
            nodo_actual = nodo_actual.next

        lista.sort()

        print("Lista de huéspedes por cédula")

        for x in lista:
            print(x)


    def habitaciones_disponibles(self):

        print("Habitaciones disponibles:")

        for h in self.habitaciones:
            print(h)


    def habitaciones_ocupadas(self):

        nodo_actual = self.head

        print("Habitaciones ocupadas:")

        while nodo_actual:
            print(nodo_actual.habitacion)
            nodo_actual = nodo_actual.next

hotel = Hotel()

hotel.registrar(123, "Ana")
hotel.registrar(456, "Luis")
hotel.registrar(789, "Pedro")

print()

print(hotel.lista_llegada())

hotel.buscar_huesped(456)

print()

hotel.habitaciones_ocupadas()

print()

hotel.habitaciones_disponibles()

print()

hotel.salida(456)

print()

hotel.lista_llegada()
