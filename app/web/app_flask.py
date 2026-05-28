# ============================================================
#  app/web/app_flask.py
# ============================================================

from flask import Flask
from app.config import SECRET_KEY
import os


def crear_app() -> Flask:
    template_dir = os.path.join(os.path.dirname(__file__), "templates")
    app = Flask(__name__, template_folder=template_dir)
    app.secret_key = SECRET_KEY

    from app.web.routes import bp
    app.register_blueprint(bp)

    return app
