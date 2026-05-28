# ============================================================
#  app/config.py
# ============================================================

DB_CONFIG = {
    "user":              "root",
    "password":          "",          # vacío en XAMPP por defecto
    "host":              "localhost",
    "port":              3306,
    "database":          "gimnasio",
    "raise_on_warnings": True,
}

POOL_NAME = "gimnasio_pool"
POOL_SIZE  = 5

SECRET_KEY = "gimnasio_2024_secreto"
