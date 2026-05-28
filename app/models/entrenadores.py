# ============================================================
#  app/models/entrenadores.py
# ============================================================

from app.database.connection import obtener_conexion
from app.utils.logger import registrar
from app.utils.validators import validar_texto, validar_decimal
from app.exceptions import ValidacionError, RegistroNoEncontrado


def obtener_todos() -> list:
    con = obtener_conexion()
    try:
        cur = con.cursor(dictionary=True)
        cur.execute("SELECT * FROM entrenadores ORDER BY apellido, nombre")
        return cur.fetchall()
    finally:
        cur.close(); con.close()


def obtener_por_id(id_entrenador: int) -> dict:
    con = obtener_conexion()
    try:
        cur = con.cursor(dictionary=True)
        cur.execute("SELECT * FROM entrenadores WHERE id_entrenador = %s", (id_entrenador,))
        fila = cur.fetchone()
        if not fila:
            raise RegistroNoEncontrado(f"No existe entrenador con ID {id_entrenador}")
        return fila
    finally:
        cur.close(); con.close()


def insertar(nombre, apellido, especialidad=None, telefono=None, salario=None) -> int:
    nombre       = validar_texto(nombre,   "Nombre")
    apellido     = validar_texto(apellido, "Apellido")
    especialidad = validar_texto(especialidad, "Especialidad", min_len=0, solo_letras=False) if especialidad else None
    telefono     = str(telefono).strip() if telefono else None
    salario      = validar_decimal(salario, "Salario") if salario else None

    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute(
            "INSERT INTO entrenadores (nombre,apellido,especialidad,telefono,salario) VALUES (%s,%s,%s,%s,%s)",
            (nombre, apellido, especialidad, telefono, salario),
        )
        con.commit()
        nuevo_id = cur.lastrowid
        registrar("INSERT", f"Entrenador ID={nuevo_id}: {nombre} {apellido}")
        return nuevo_id
    finally:
        cur.close(); con.close()


def actualizar(id_entrenador: int, nombre, apellido, especialidad=None, telefono=None, salario=None):
    obtener_por_id(id_entrenador)
    nombre       = validar_texto(nombre,   "Nombre")
    apellido     = validar_texto(apellido, "Apellido")
    especialidad = validar_texto(especialidad, "Especialidad", min_len=0, solo_letras=False) if especialidad else None
    telefono     = str(telefono).strip() if telefono else None
    salario      = validar_decimal(salario, "Salario") if salario else None

    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute(
            "UPDATE entrenadores SET nombre=%s,apellido=%s,especialidad=%s,telefono=%s,salario=%s WHERE id_entrenador=%s",
            (nombre, apellido, especialidad, telefono, salario, id_entrenador),
        )
        con.commit()
        registrar("UPDATE", f"Entrenador ID={id_entrenador} actualizado")
    finally:
        cur.close(); con.close()


def eliminar(id_entrenador: int):
    ent = obtener_por_id(id_entrenador)
    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute("DELETE FROM entrenadores WHERE id_entrenador=%s", (id_entrenador,))
        con.commit()
        registrar("DELETE", f"Entrenador ID={id_entrenador}: {ent['nombre']} {ent['apellido']}")
    finally:
        cur.close(); con.close()


def truncar():
    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute("SET FOREIGN_KEY_CHECKS=0")
        cur.execute("TRUNCATE TABLE entrenadores")
        cur.execute("SET FOREIGN_KEY_CHECKS=1")
        con.commit()
        registrar("TRUNCATE", "Tabla 'entrenadores' truncada")
    finally:
        cur.close(); con.close()
