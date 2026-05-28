# ============================================================
#  app/exceptions.py
# ============================================================

class ValidacionError(Exception):
    def __init__(self, mensaje: str):
        self.mensaje = mensaje
        super().__init__(mensaje)


class RegistroNoEncontrado(Exception):
    def __init__(self, mensaje: str = "Registro no encontrado"):
        self.mensaje = mensaje
        super().__init__(mensaje)
