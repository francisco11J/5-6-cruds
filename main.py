# Archivo: main.py

from crud_clientes import insertar_cliente, listar_clientes, buscar_cliente_por_id
from crud_clientes import actualizar_cliente, eliminar_cliente
from crud_equipos import insertar_equipo, listar_equipos_con_cliente, actualizar_estado_equipo
from reportes import reporte_tickets


def pedir_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe ingresar un número entero.")


def mostrar_clientes():
    print('\nLISTADO DE CLIENTES')
    print("=" * 60)
    for c in listar_clientes():
        print(f"ID: {c[0]} | Nombre: {c[1]} | Tel: {c[2]} | Correo: {c[3]} | Dirección: {c[4]}")


def registrar_cliente():
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    correo = input("Correo: ")
    direccion = input("Dirección: ")

    if insertar_cliente(nombre, telefono, correo, direccion):
        print("Cliente registrado correctamente.")
    else:
        print("No se pudo registrar el cliente.")


def editar_cliente():
    id_cliente = pedir_entero("ID del cliente a modificar: ")
    cliente = buscar_cliente_por_id(id_cliente)

    if cliente is None:
        print("No existe un cliente con ese ID.")
        return

print("Cliente actual:", cliente)
nombre = input("Nuevo nombre: ")
telefono = input("Nuevo teléfono: ")
correo = input("Nuevo correo: ")
direccion = input("Nueva dirección: ")

filas = actualizar_cliente(id_cliente, nombre, telefono, correo, direccion)

if filas > 0:
    print("Cliente actualizado correctamente.")
else:
    print("No se actualizó ningún registro.")


def borrar_cliente():
    id_cliente = pedir_entero("ID del cliente a eliminar: ")
    filas = eliminar_cliente(id_cliente)

    if filas > 0:
        print("Cliente eliminado correctamente.")
    else:
        print("No se eliminó ningún registro. Revise si el cliente tiene equipos asociados.")


def registrar_equipo():
    id_cliente = pedir_entero("ID del cliente dueño del equipo: ")
    tipo = input("Tipo de equipo: ")
    marca = input("Marca: ")
    modelo = input("Modelo: ")
    serie = input("Serie: ")

    if insertar_equipo(id_cliente, tipo, marca, modelo, serie):
        print("Equipo registrado correctamente.")
    else:
        print("No se pudo registrar el equipo.")


def mostrar_equipos():
    print("\nEQUIPOS REGISTRADOS")
    print("=" * 60)
    for e in listar_equipos_con_cliente():
        print(f"ID: {e[0]} | Cliente: {e[1]} | Equipo: {e[2]} {e[3]} {e[4]} | Serie: {e[5]} | Estado: {e[6]}")


def mostrar_reporte_tickets():
    print("\nREPORTE DE TICKETS")
    print("=" * 60)
    for t in reporte_tickets():
        print(f"Ticket #{t[0]} | Cliente: {t[1]} | Tel: {t[2]}")
        print(f"Equipo: {t[3]} {t[4]} {t[5]} | Técnico: {t[6]}")
        print(f"Problema: {t[7]} | Diagnóstico: {t[8]} | Estado: {t[9]} | Costo: Q{t[10]}")
        print("-" * 60)


def menu():
    while True:
        print("\nSISTEMA DE SOPORTE TÉCNICO")
        print("1. Registrar cliente")
        print("2. Mostrar clientes")
        print("3. Modificar cliente")
        print("4. Eliminar cliente")
        print("5. Registrar equipo")
        print("6. Mostrar equipos con cliente")
        print("7. Mostrar reporte de tickets")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_cliente()
        elif opcion == "2":
            mostrar_clientes()
        elif opcion == "3":
            editar_cliente()
        elif opcion == "4":
            borrar_cliente()
        elif opcion == "5":
            registrar_equipo()
        elif opcion == "6":
            mostrar_equipos()
        elif opcion == "7":
            mostrar_reporte_tickets()
        elif opcion == "0":
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    menu()