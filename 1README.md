# Taller CarUPS - Gestión de Turnos

Programa de consola en Python para gestionar los turnos de atención del taller **CarUPS**.

El proyecto integra tres estructuras lineales implementadas desde nodos:

- Pila
- Cola
- Lista simplemente enlazada

## Cómo ejecutar el programa

1. Tener Python instalado.
2. Abrir una terminal dentro de la carpeta del proyecto.
3. Ejecutar:

```bash
python main.py
```

## Archivos del proyecto

```text
carups_turnos/
│
├── main.py
├── pila.py
├── cola.py
├── lista.py
└── README.md
```

## Estructuras implementadas

### 1. Pila - Historial de acciones

Archivo: `pila.py`

La pila registra las acciones realizadas por el operador, como registrar un turno o atender un cliente.

El principio LIFO es adecuado porque, al deshacer una acción, siempre debe retirarse primero la última acción realizada.

Operaciones:

- `push(accion)`: agrega una acción al historial.
- `pop()`: elimina y devuelve la última acción.
- `mostrar()`: muestra el historial desde el tope.

### 2. Cola - Cola de turnos

Archivo: `cola.py`

La cola administra los turnos pendientes del taller.


Esto permite que los clientes sean atendidos en el mismo orden en que llegaron.

La cola se implementa con lista enlazada y referencias:

- `head`: primer cliente en espera.
- `tail`: último cliente agregado.

Operaciones:

- `enqueue(dni, nombre)`: agrega un cliente al final.
- `dequeue()`: atiende y elimina al cliente del inicio.
- `mostrar()`: muestra los turnos pendientes.

### 3. Lista enlazada - Clientes registrados

Archivo: `lista.py`

La lista simplemente enlazada almacena los clientes registrados.

Cada nodo contiene:

- DNI
- Nombre
- Referencia al siguiente nodo

Operaciones:

- `agregar(dni, nombre)`: agrega un cliente.
- `buscar_por_nombre(nombre)`: busca un cliente por nombre.
- `mostrar()`: recorre la lista desde la cabeza.

## Tabla de complejidades

| Estructura | Operación | Complejidad | Justificación |
|---|---:|---:|---|
| Pila | `push` | O(1) | Inserta el nuevo nodo directamente en el tope. |
| Pila | `pop` | O(1) | Elimina el nodo del tope sin recorrer la estructura. |
| Pila | `mostrar` | O(n) | Debe recorrer todos los nodos del historial. |
| Cola | `enqueue` | O(1) | Usa `tail` para insertar directamente al final. |
| Cola | `dequeue` | O(1) | Usa `head` para retirar directamente el primer nodo. |
| Cola | `mostrar` | O(n) | Debe recorrer todos los turnos pendientes. |
| Lista enlazada | `agregar` | O(n) | Recorre hasta el último nodo para insertar al final. |
| Lista enlazada | `buscar_por_nombre` | O(n) | Puede necesitar recorrer toda la lista. |
| Lista enlazada | `mostrar` | O(n) | Recorre todos los clientes desde la cabeza. |

## Menú del sistema

```text
1. Registrar turno
2. Atender siguiente cliente
3. Mostrar turnos pendientes
4. Mostrar clientes registrados
5. Buscar cliente por nombre
6. Mostrar historial de acciones
7. Deshacer última acción
8. Salir
```
