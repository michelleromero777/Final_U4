# ============================================================
#  app/models/miembros.py
# ============================================================

from app.database.connection import obtener_conexion
from app.utils.logger import registrar
from app.utils.validators import validar_texto, validar_fecha
from app.exceptions import RegistroNoEncontrado


def obtener_todos() -> list:
    con = obtener_conexion()
    try:
        cur = con.cursor(dictionary=True)
        cur.execute("SELECT * FROM miembros ORDER BY apellido, nombre")
        return cur.fetchall()
    finally:
        cur.close(); con.close()


def obtener_por_id(id_miembro: int) -> dict:
    con = obtener_conexion()
    try:
        cur = con.cursor(dictionary=True)
        cur.execute("SELECT * FROM miembros WHERE id_miembro=%s", (id_miembro,))
        fila = cur.fetchone()
        if not fila:
            raise RegistroNoEncontrado(f"No existe miembro con ID {id_miembro}")
        return fila
    finally:
        cur.close(); con.close()


def insertar(nombre, apellido, email=None, telefono=None, fecha_registro=None) -> int:
    nombre         = validar_texto(nombre,   "Nombre")
    apellido       = validar_texto(apellido, "Apellido")
    email          = str(email).strip() if email else None
    telefono       = str(telefono).strip() if telefono else None
    fecha_registro = validar_fecha(fecha_registro, "Fecha de registro") if fecha_registro else None

    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute(
            "INSERT INTO miembros (nombre,apellido,email,telefono,fecha_registro) VALUES (%s,%s,%s,%s,%s)",
            (nombre, apellido, email, telefono, fecha_registro),
        )
        con.commit()
        nuevo_id = cur.lastrowid
        registrar("INSERT", f"Miembro ID={nuevo_id}: {nombre} {apellido}")
        return nuevo_id
    finally:
        cur.close(); con.close()


def actualizar(id_miembro, nombre, apellido, email=None, telefono=None, fecha_registro=None):
    obtener_por_id(id_miembro)
    nombre         = validar_texto(nombre,   "Nombre")
    apellido       = validar_texto(apellido, "Apellido")
    email          = str(email).strip() if email else None
    telefono       = str(telefono).strip() if telefono else None
    fecha_registro = validar_fecha(fecha_registro, "Fecha de registro") if fecha_registro else None

    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute(
            "UPDATE miembros SET nombre=%s,apellido=%s,email=%s,telefono=%s,fecha_registro=%s WHERE id_miembro=%s",
            (nombre, apellido, email, telefono, fecha_registro, id_miembro),
        )
        con.commit()
        registrar("UPDATE", f"Miembro ID={id_miembro} actualizado")
    finally:
        cur.close(); con.close()


def eliminar(id_miembro):
    m = obtener_por_id(id_miembro)
    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute("DELETE FROM miembros WHERE id_miembro=%s", (id_miembro,))
        con.commit()
        registrar("DELETE", f"Miembro ID={id_miembro}: {m['nombre']} {m['apellido']}")
    finally:
        cur.close(); con.close()


def truncar():
    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute("SET FOREIGN_KEY_CHECKS=0")
        cur.execute("TRUNCATE TABLE miembros")
        cur.execute("SET FOREIGN_KEY_CHECKS=1")
        con.commit()
        registrar("TRUNCATE", "Tabla 'miembros' truncada")
    finally:
        cur.close(); con.close()
