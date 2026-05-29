# Archivo: conexion.py
# Require instalacion previa: pip install mysql-connector-python

import mysql.connector
from mysql.connector import Error


def obtener_conexion():
    """Abre y devuelve una conexion a la base de datos soporte_tecnico"""
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="", # Colocar aqui la contraseña configurada en MySQL Workbench
            database="soporte_tecnico",
        )
        return conexion
    except Error as error:
        print("Error al conextar con MySQL:", error)
        return None