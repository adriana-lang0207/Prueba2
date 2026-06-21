class NodoCliente:
    def __init__(self, dni, nombre):
        self.dni = dni
        self.nombre = nombre
        self.siguiente = None


class ListaClientes:
    def __init__(self):
        self.cabeza = None

    def agregar(self, dni, nombre):
        # agregar: O(n), agrega un cliente al final de la lista
        nuevo = NodoCliente(dni, nombre)

        if self.cabeza is None:
            self.cabeza = nuevo
            return

        actual = self.cabeza
        while actual.siguiente is not None:
            actual = actual.siguiente

        actual.siguiente = nuevo

    def buscar_por_nombre(self, nombre):
        # buscar_por_nombre: O(n), busca un cliente comparando el nombre completo
        actual = self.cabeza
        nombre_buscado = nombre.lower()

        while actual is not None:
            if actual.nombre.lower() == nombre_buscado:
                return actual
            actual = actual.siguiente

        return None

    def mostrar(self):
        # mostrar: O(n)
        actual = self.cabeza

        if actual is None:
            print("No hay clientes registrados.")
            return

        print("Clientes registrados:")
        while actual is not None:
            print(f"- DNI: {actual.dni} | Nombre: {actual.nombre}")
            actual = actual.siguiente
