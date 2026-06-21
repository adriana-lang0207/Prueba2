class NodoPila:
    def __init__(self, accion):
        self.accion = accion
        self.siguiente = None


class Pila:
    def __init__(self):
        self.tope = None

    def push(self, accion):
        # push: O(1)
        nuevo = NodoPila(accion)
        nuevo.siguiente = self.tope
        self.tope = nuevo

    def pop(self):
        # pop: O(1)
        if self.esta_vacia():
            return None

        accion = self.tope.accion
        self.tope = self.tope.siguiente
        return accion

    def esta_vacia(self):
        # esta_vacia: O(1)
        return self.tope is None

    def mostrar(self):
        # mostrar: O(n)
        actual = self.tope

        if actual is None:
            print("Historial vacío.")
            return

        print("Historial de acciones:")
        while actual is not None:
            print(f"- {actual.accion}")
            actual = actual.siguiente
