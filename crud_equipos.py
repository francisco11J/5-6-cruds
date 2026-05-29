# Archivo: crud_equipos.py

from conexion import obtener_conexion


def insertar_equipo(id_cliente, tipo, marca, modelo, serie, estado_equipo="Recibido"):
    conexion = obtener_conexion()
    if conexion is None:
        return False

    sql = """
        INSERT INTO equipos(id_cliente, tipo, marca, modelo, serie, estado_equipo)
        VALUES (%s, %s, %s, %s, %s, %s) \
    """
    datos = (id_cliente, tipo, marca, modelo, serie, estado_equipo)

    cursor = conexion.cursor()
    cursor.execute(sql, datos)
    conexion.commit()
    cursor.close()
    conexion.close()
    return True


def listar_equipos_con_cliente():
    conexion = obtener_conexion()
    if conexion is None:
        return []

    sql = """
        SELECT equipos.id_equipo,
               clientes.nombre AS cliente,
               equipos.tipo,
               equipos.marca,
               equipos.modelo,
               equipos.serie,
               equipos.estado_equipo
        FROM equipos
             INNER JOIN clientes ON equipos.id_cliente = clientes.id_cliente
        ORDER BY equipos.id_equipo DESC \
    """

    cursor = conexion.cursor()
    cursor.execute(sql)
    equipos = cursor.fetchall()
    cursor.close()
    conexion.close()
    return equipos


def actualizar_estado_equipo(id_equipo, nuevo_estado):
    conexion = obtener_conexion()
    if conexion is None:
        return 0

    cursor = conexion.cursor()
    cursor.execute(
        "UPDATE equipos SET estado_equipo = %s WHERE id_equipo = %s",
        (nuevo_estado, id_equipo)
    )
    conexion.commit()
    filas = cursor.rowcount
    cursor.close()
    conexion.close()
    return filas