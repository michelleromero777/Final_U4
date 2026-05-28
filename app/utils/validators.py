# ============================================================
#  app/utils/validators.py
# ============================================================

from datetime import datetime
from app.exceptions import ValidacionError


def validar_texto(valor, campo="Campo", min_len=1, max_len=100, solo_letras=True) -> str:
    valor = str(valor).strip()
    if len(valor) < min_len:
        raise ValidacionError(f"'{campo}' no puede estar vacío")
    if len(valor) > max_len:
        raise ValidacionError(f"'{campo}' no puede tener más de {max_len} caracteres")
    if solo_letras and not all(c.isalpha() or c.isspace() for c in valor):
        raise ValidacionError(f"'{campo}' solo puede contener letras y espacios")
    return valor


def validar_decimal(valor, campo="Número") -> float:
    try:
        n = float(str(valor).strip())
        if n <= 0:
            raise ValidacionError(f"'{campo}' debe ser mayor a 0")
        return round(n, 2)
    except (ValueError, TypeError):
        raise ValidacionError(f"'{campo}' debe ser un número decimal válido (ej: 199.99)")


def validar_entero(valor, campo="Número", minimo=0) -> int:
    try:
        n = int(str(valor).strip())
        if n < minimo:
            raise ValidacionError(f"'{campo}' debe ser mayor o igual a {minimo}")
        return n
    except (ValueError, TypeError):
        raise ValidacionError(f"'{campo}' debe ser un número entero válido")


def validar_fecha(valor, campo="Fecha"):
    try:
        return datetime.strptime(str(valor).strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ValidacionError(f"'{campo}' debe tener formato YYYY-MM-DD (ej: 2024-01-15)")


def validar_booleano(valor) -> bool:
    if isinstance(valor, bool):
        return valor
    if str(valor).lower() in ("1", "true", "s", "si", "yes", "on"):
        return True
    if str(valor).lower() in ("0", "false", "n", "no", "off", ""):
        return False
    raise ValidacionError("El valor debe ser verdadero (s/1) o falso (n/0)")
