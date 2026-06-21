class NodoCola:
    def __init__(self, dni, nombre):
        self.dni = dni
        self.nombre = nombre
        self.siguiente = None


class ColaTurnos:
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, dni, nombre):
        # enqueue: O(1), llega un cliente nuevo y se agrega al final de los turnos pendientes.
        nuevo = NodoCola(dni, nombre)

        if self.head is None:
            self.head = nuevo
            self.tail = nuevo
        else:
            self.tail.siguiente = nuevo
            self.tail = nuevo

    def dequeue(self):
        # dequeue: O(1), se atiende al cliente que llegó primero.
        if self.head is None:
            return None

        cliente = self.head
        self.head = self.head.siguiente

        if self.head is None:
            self.tail = None

        return cliente

    def esta_vacia(self):
        # esta_vacia: O(1)
        return self.head is None

    def mostrar(self):
        # mostrar: O(n)
        actual = self.head

        if actual is None:
            print("No hay turnos pendientes.")
            return

        print("Turnos pendientes:")
        while actual is not None:
            print(f"- DNI: {actual.dni} | Nombre: {actual.nombre}")
            actual = actual.siguiente
