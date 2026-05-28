# ============================================================
#  app/models/membresias.py
# ============================================================

from app.database.connection import obtener_conexion
from app.utils.logger import registrar
from app.utils.validators import validar_fecha, validar_decimal, validar_booleano
from app.exceptions import ValidacionError, RegistroNoEncontrado

TIPOS_VALIDOS = ("basica", "estandar", "premium")


def obtener_todos() -> list:
    con = obtener_conexion()
    try:
        cur = con.cursor(dictionary=True)
        cur.execute("""
            SELECT m.*,
                   CONCAT(mb.nombre,' ',mb.apellido) AS miembro_nombre,
                   CONCAT(IFNULL(e.nombre,'—'),' ',IFNULL(e.apellido,'')) AS entrenador_nombre
            FROM membresias m
            JOIN miembros      mb ON m.id_miembro    = mb.id_miembro
            LEFT JOIN entrenadores e ON m.id_entrenador = e.id_entrenador
            ORDER BY m.fecha_inicio DESC
        """)
        return cur.fetchall()
    finally:
        cur.close(); con.close()


def obtener_por_id(id_membresia: int) -> dict:
    con = obtener_conexion()
    try:
        cur = con.cursor(dictionary=True)
        cur.execute("SELECT * FROM membresias WHERE id_membresia=%s", (id_membresia,))
        fila = cur.fetchone()
        if not fila:
            raise RegistroNoEncontrado(f"No existe membresía con ID {id_membresia}")
        return fila
    finally:
        cur.close(); con.close()


def insertar(id_miembro, id_entrenador, tipo, fecha_inicio, fecha_fin, costo, activa=True) -> int:
    if tipo not in TIPOS_VALIDOS:
        raise ValidacionError(f"Tipo debe ser: {', '.join(TIPOS_VALIDOS)}")
    fecha_inicio = validar_fecha(fecha_inicio, "Fecha inicio")
    fecha_fin    = validar_fecha(fecha_fin,    "Fecha fin")
    costo        = validar_decimal(costo, "Costo")
    activa       = validar_booleano(activa)
    id_ent       = int(id_entrenador) if id_entrenador else None

    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute(
            "INSERT INTO membresias (id_miembro,id_entrenador,tipo,fecha_inicio,fecha_fin,costo,activa) VALUES (%s,%s,%s,%s,%s,%s,%s)",
            (int(id_miembro), id_ent, tipo, fecha_inicio, fecha_fin, costo, activa),
        )
        con.commit()
        nuevo_id = cur.lastrowid
        registrar("INSERT", f"Membresía ID={nuevo_id}: miembro={id_miembro}, tipo={tipo}")
        return nuevo_id
    finally:
        cur.close(); con.close()


def actualizar(id_membresia, id_miembro, id_entrenador, tipo, fecha_inicio, fecha_fin, costo, activa):
    obtener_por_id(id_membresia)
    if tipo not in TIPOS_VALIDOS:
        raise ValidacionError(f"Tipo debe ser: {', '.join(TIPOS_VALIDOS)}")
    fecha_inicio = validar_fecha(fecha_inicio, "Fecha inicio")
    fecha_fin    = validar_fecha(fecha_fin,    "Fecha fin")
    costo        = validar_decimal(costo, "Costo")
    activa       = validar_booleano(activa)
    id_ent       = int(id_entrenador) if id_entrenador else None

    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute(
            "UPDATE membresias SET id_miembro=%s,id_entrenador=%s,tipo=%s,fecha_inicio=%s,fecha_fin=%s,costo=%s,activa=%s WHERE id_membresia=%s",
            (int(id_miembro), id_ent, tipo, fecha_inicio, fecha_fin, costo, activa, id_membresia),
        )
        con.commit()
        registrar("UPDATE", f"Membresía ID={id_membresia} actualizada")
    finally:
        cur.close(); con.close()


def eliminar(id_membresia):
    obtener_por_id(id_membresia)
    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute("DELETE FROM membresias WHERE id_membresia=%s", (id_membresia,))
        con.commit()
        registrar("DELETE", f"Membresía ID={id_membresia} eliminada")
    finally:
        cur.close(); con.close()


def truncar():
    con = obtener_conexion()
    try:
        cur = con.cursor()
        cur.execute("TRUNCATE TABLE membresias")
        con.commit()
        registrar("TRUNCATE", "Tabla 'membresias' truncada")
    finally:
        cur.close(); con.close()
