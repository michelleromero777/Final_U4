# ============================================================
#  app/utils/backup.py — Respaldo y restauración Gimnasio
# ============================================================

import json, os
from datetime import datetime, date
from decimal import Decimal
from app.database.connection import obtener_conexion
from app.utils.logger import registrar

BACKUP_DIR = "backups"
TABLAS     = ["entrenadores", "miembros", "membresias"]
os.makedirs(BACKUP_DIR, exist_ok=True)


class _SerializadorJSON(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (date, datetime)):
            return obj.isoformat()
        if isinstance(obj, Decimal):
            return float(obj)
        return super().default(obj)


def generar_respaldo() -> str:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        respaldo = {"_meta": {"fecha": datetime.now().isoformat(), "tablas": TABLAS}}
        for tabla in TABLAS:
            cursor.execute(f"SELECT * FROM `{tabla}`")
            respaldo[tabla] = cursor.fetchall()
        timestamp   = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_arch = os.path.join(BACKUP_DIR, f"backup_{timestamp}.json")
        with open(nombre_arch, "w", encoding="utf-8") as f:
            json.dump(respaldo, f, cls=_SerializadorJSON, ensure_ascii=False, indent=2)
        registrar("BACKUP", f"Respaldo generado: {nombre_arch}")
        return nombre_arch
    finally:
        cursor.close(); conexion.close()


def listar_respaldos() -> list:
    archivos = [os.path.join(BACKUP_DIR, f) for f in os.listdir(BACKUP_DIR) if f.endswith(".json")]
    return sorted(archivos, reverse=True)


def restaurar_respaldo(archivo: str):
    if not os.path.exists(archivo):
        raise FileNotFoundError(f"No se encontró: {archivo}")
    with open(archivo, "r", encoding="utf-8") as f:
        datos = json.load(f)
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        for tabla in reversed(TABLAS):
            cursor.execute(f"TRUNCATE TABLE `{tabla}`")
        for tabla in TABLAS:
            if tabla not in datos or not datos[tabla]:
                continue
            columnas     = list(datos[tabla][0].keys())
            placeholders = ", ".join(["%s"] * len(columnas))
            cols_str     = ", ".join(f"`{c}`" for c in columnas)
            query        = f"INSERT INTO `{tabla}` ({cols_str}) VALUES ({placeholders})"
            for fila in datos[tabla]:
                cursor.execute(query, list(fila.values()))
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        conexion.commit()
        registrar("RESTORE", f"DB restaurada desde: {archivo}")
    except Exception as e:
        conexion.rollback()
        registrar("ERROR", f"Error al restaurar: {e}")
        raise
    finally:
        cursor.close(); conexion.close()
