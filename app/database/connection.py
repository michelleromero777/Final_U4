# ============================================================
#  app/database/connection.py
# ============================================================

import mysql.connector.pooling as pooling
from app.config import DB_CONFIG, POOL_NAME, POOL_SIZE

_pool = None


def inicializar_pool():
    global _pool
    _pool = pooling.MySQLConnectionPool(
        pool_name=POOL_NAME,
        pool_size=POOL_SIZE,
        **DB_CONFIG,
    )
    print(f"✔  Pool '{POOL_NAME}' listo ({POOL_SIZE} conexiones)")


def obtener_conexion():
    if _pool is None:
        raise RuntimeError("Pool no inicializado. Llama a inicializar_pool() primero.")
    return _pool.get_connection()
