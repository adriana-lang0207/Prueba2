from pila import Pila
from cola import ColaTurnos
from lista import ListaClientes


def cargar_casos_de_prueba(clientes, turnos, historial):
    # Casos de prueba: O(1), se insertan datos fijos.
    clientes.agregar("1702030405", "Ana Torres")
    clientes.agregar("1703040506", "Luis Pérez")

    turnos.enqueue("1702030405", "Ana Torres")
    turnos.enqueue("1703040506", "Luis Pérez")

    historial.push("Caso de prueba: registrar cliente Ana Torres")
    historial.push("Caso de prueba: registrar cliente Luis Pérez")
    historial.push("Caso de prueba: registrar turnos iniciales")


def registrar_turno(clientes, turnos, historial):
    dni = input("Ingrese DNI del cliente: ").strip()
    nombre = input("Ingrese nombre del cliente: ").strip()

    if dni == "" or nombre == "":
        print("DNI y nombre son obligatorios.")
        return

  # agregar cliente a lista enlazada: O(n)
    clientes.agregar(dni, nombre)

# agregar turno a cola: O(1)
    turnos.enqueue(dni, nombre)

    # registrar acción en pila: O(1)
    historial.push(f"Registrar turno: DNI {dni}, Nombre {nombre}")

    print("Turno registrado correctamente.")


def atender_cliente(turnos, historial):
    # atender cliente con dequeue: O(1)
    cliente = turnos.dequeue()

    if cliente is None:
        print("No hay clientes en espera.")
        return

    # registrar acción en pila: O(1)
    historial.push(f"Atender cliente: DNI {cliente.dni}, Nombre {cliente.nombre}")

    print(f"Cliente atendido: DNI {cliente.dni} | Nombre: {cliente.nombre}")


def buscar_cliente(clientes):
    nombre = input("Ingrese el nombre a buscar: ").strip()

    # buscar en lista enlazada: O(n)
    cliente = clientes.buscar_por_nombre(nombre)

    if cliente is None:
        print("Cliente no encontrado.")
    else:
        print(f"Cliente encontrado: DNI {cliente.dni} | Nombre: {cliente.nombre}")


def deshacer_accion(historial):
    # deshacer última acción con pop: O(1)
    accion = historial.pop()

    if accion is None:
        print("No hay acciones para deshacer.")
    else:
        print(f"Última acción deshecha del historial: {accion}")


def mostrar_menu():
    print("\n=== Taller CarUPS - Gestión de Turnos ===")
    print("1. Registrar turno")
    print("2. Atender siguiente cliente")
    print("3. Mostrar turnos pendientes")
    print("4. Mostrar clientes registrados")
    print("5. Buscar cliente por nombre")
    print("6. Mostrar historial de acciones")
    print("7. Deshacer última acción")
    print("8. Salir")


def main():

    clientes = ListaClientes()
    turnos = ColaTurnos()
    historial = Pila()

    cargar_casos_de_prueba(clientes, turnos, historial)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
    #se ejecuta la acción según la opción elegida
        if opcion == "1":
            registrar_turno(clientes, turnos, historial)
        elif opcion == "2":
            atender_cliente(turnos, historial)
        elif opcion == "3":
            turnos.mostrar()
        elif opcion == "4":
            clientes.mostrar()
        elif opcion == "5":
            buscar_cliente(clientes)
        elif opcion == "6":
            historial.mostrar()
        elif opcion == "7":
            deshacer_accion(historial)
        elif opcion == "8":
            print("Programa finalizado.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
