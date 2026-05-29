# Archivo: crud_clientes.py

from conexion import obtener_conexion


def insertar_cliente(nombre, telefono, correo, direccion):
    conexion = obtener_conexion()
    if conexion is None:
        return False

    sql = """
        INSERT INTO clientes(nombre, telefono, correo, direccion)
        VALUES (%s, %s, %s, %s) \
        """
    datos = (nombre, telefono, correo, direccion)

    cursor = conexion.cursor()
    cursor.execute(sql, datos)
    conexion.commit()
    cursor.close()
    conexion.close()
    return True


def listar_clientes():
    conexion = obtener_conexion()
    if conexion is None:
        return []

    cursor = conexion.cursor()
    cursor.execute("SELECT id_cliente, nombre, telefono, correo, direccion FROM clientes")
    clientes = cursor.fetchall()  #tomar todos los registros
    cursor.close()
    conexion.close()
    return clientes


def buscar_cliente_por_id(id_cliente):
    conexion = obtener_conexion()
    if conexion is None:
        return None

    cursor = conexion.cursor()
    cursor.execute(
        "SELECT id_cliente, nombre, telefono, correo, direccion FROM clientes WHERE id_cliente = %s",
        (id_cliente,)
    )

        cliente = cursor.fetchone()  # selecciona un solo registro
        cursor.close()
        conexion.close()
        return cliente

    def actualizar_cliente(id_cliente, nombre, telefono, correo, direccion):
        conexion = obtener_conexion()
        if conexion is None:
            return 0

        sql = """
            UPDATE clientes
            SET nombre    = %s, \
                telefono  = %s, \
                correo    = %s, \
                direccion = %s
            WHERE id_cliente = %s \
            """
        datos = (nombre, telefono, correo, direccion, id_cliente)

        cursor = conexion.cursor()
        cursor.execute(sql, datos)
        conexion.commit()
        filas = cursor.rowcount  # contar cuantas filas existen en la base de datos, y muestra su contenido
        cursor.close()
        conexion.close()
        return filas

    def eliminar_cliente(id_cliente):
        conexion = obtener_conexion()
        if conexion is None:
            return 0

        cursor = conexion.cursor()
        cursor.execute(
            "DELETE FROM clientes WHERE id_cliente = %s", (id_cliente,))
        conexion.commit()
        filas = cursor.rowcount
        cursor.close()
        conexion.close()
        return filas
        )