# ============================================================
#  app/web/routes.py — Sistema Gimnasio
# ============================================================

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models       import entrenadores, miembros, membresias
from app.utils.logger import leer_historial, limpiar_historial
from app.utils.backup import generar_respaldo, listar_respaldos, restaurar_respaldo
from app.exceptions   import ValidacionError, RegistroNoEncontrado

bp = Blueprint("main", __name__)


# ─── Inicio ──────────────────────────────────────────────────
@bp.route("/")
def index():
    stats = {
        "entrenadores": len(entrenadores.obtener_todos()),
        "miembros":     len(miembros.obtener_todos()),
        "membresias":   len(membresias.obtener_todos()),
    }
    return render_template("index.html", stats=stats)


# ════════════════════════════════════════════════════════════
#  ENTRENADORES
# ════════════════════════════════════════════════════════════

@bp.route("/entrenadores")
def lista_entrenadores():
    return render_template("entrenadores/lista.html", entrenadores=entrenadores.obtener_todos())

@bp.route("/entrenadores/nuevo", methods=["GET","POST"])
def nuevo_entrenador():
    if request.method == "POST":
        try:
            entrenadores.insertar(
                request.form["nombre"], request.form["apellido"],
                request.form.get("especialidad") or None,
                request.form.get("telefono") or None,
                request.form.get("salario") or None,
            )
            flash("Entrenador insertado correctamente ✔", "success")
            return redirect(url_for("main.lista_entrenadores"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("entrenadores/form.html", ent=None, accion="Insertar")

@bp.route("/entrenadores/editar/<int:id_entrenador>", methods=["GET","POST"])
def editar_entrenador(id_entrenador):
    try:
        ent = entrenadores.obtener_por_id(id_entrenador)
    except RegistroNoEncontrado as e:
        flash(str(e), "danger"); return redirect(url_for("main.lista_entrenadores"))
    if request.method == "POST":
        try:
            entrenadores.actualizar(
                id_entrenador,
                request.form["nombre"], request.form["apellido"],
                request.form.get("especialidad") or None,
                request.form.get("telefono") or None,
                request.form.get("salario") or None,
            )
            flash("Entrenador actualizado ✔", "success")
            return redirect(url_for("main.lista_entrenadores"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("entrenadores/form.html", ent=ent, accion="Actualizar")

@bp.route("/entrenadores/eliminar/<int:id_entrenador>", methods=["POST"])
def eliminar_entrenador(id_entrenador):
    try:
        entrenadores.eliminar(id_entrenador)
        flash("Entrenador eliminado ✔", "success")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_entrenadores"))

@bp.route("/entrenadores/truncar", methods=["POST"])
def truncar_entrenadores():
    try:
        entrenadores.truncar()
        flash("Tabla 'entrenadores' truncada ✔", "warning")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_entrenadores"))


# ════════════════════════════════════════════════════════════
#  MIEMBROS
# ════════════════════════════════════════════════════════════

@bp.route("/miembros")
def lista_miembros():
    return render_template("miembros/lista.html", miembros=miembros.obtener_todos())

@bp.route("/miembros/nuevo", methods=["GET","POST"])
def nuevo_miembro():
    if request.method == "POST":
        try:
            miembros.insertar(
                request.form["nombre"], request.form["apellido"],
                request.form.get("email") or None,
                request.form.get("telefono") or None,
                request.form.get("fecha_registro") or None,
            )
            flash("Miembro insertado correctamente ✔", "success")
            return redirect(url_for("main.lista_miembros"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("miembros/form.html", miembro=None, accion="Insertar")

@bp.route("/miembros/editar/<int:id_miembro>", methods=["GET","POST"])
def editar_miembro(id_miembro):
    try:
        miembro = miembros.obtener_por_id(id_miembro)
    except RegistroNoEncontrado as e:
        flash(str(e), "danger"); return redirect(url_for("main.lista_miembros"))
    if request.method == "POST":
        try:
            miembros.actualizar(
                id_miembro,
                request.form["nombre"], request.form["apellido"],
                request.form.get("email") or None,
                request.form.get("telefono") or None,
                request.form.get("fecha_registro") or None,
            )
            flash("Miembro actualizado ✔", "success")
            return redirect(url_for("main.lista_miembros"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("miembros/form.html", miembro=miembro, accion="Actualizar")

@bp.route("/miembros/eliminar/<int:id_miembro>", methods=["POST"])
def eliminar_miembro(id_miembro):
    try:
        miembros.eliminar(id_miembro)
        flash("Miembro eliminado ✔", "success")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_miembros"))

@bp.route("/miembros/truncar", methods=["POST"])
def truncar_miembros():
    try:
        miembros.truncar()
        flash("Tabla 'miembros' truncada ✔", "warning")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_miembros"))


# ════════════════════════════════════════════════════════════
#  MEMBRESÍAS
# ════════════════════════════════════════════════════════════

@bp.route("/membresias")
def lista_membresias():
    return render_template("membresias/lista.html",
                           membresias=membresias.obtener_todos(),
                           miembros=miembros.obtener_todos(),
                           entrenadores=entrenadores.obtener_todos())

@bp.route("/membresias/nueva", methods=["GET","POST"])
def nueva_membresia():
    lista_m = miembros.obtener_todos()
    lista_e = entrenadores.obtener_todos()
    if request.method == "POST":
        try:
            membresias.insertar(
                request.form["id_miembro"],
                request.form.get("id_entrenador") or None,
                request.form["tipo"],
                request.form["fecha_inicio"],
                request.form["fecha_fin"],
                request.form["costo"],
                request.form.get("activa") == "on",
            )
            flash("Membresía insertada correctamente ✔", "success")
            return redirect(url_for("main.lista_membresias"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("membresias/form.html", mem=None,
                           miembros=lista_m, entrenadores=lista_e, accion="Insertar")

@bp.route("/membresias/editar/<int:id_membresia>", methods=["GET","POST"])
def editar_membresia(id_membresia):
    try:
        mem = membresias.obtener_por_id(id_membresia)
    except RegistroNoEncontrado as e:
        flash(str(e), "danger"); return redirect(url_for("main.lista_membresias"))
    lista_m = miembros.obtener_todos()
    lista_e = entrenadores.obtener_todos()
    if request.method == "POST":
        try:
            membresias.actualizar(
                id_membresia,
                request.form["id_miembro"],
                request.form.get("id_entrenador") or None,
                request.form["tipo"],
                request.form["fecha_inicio"],
                request.form["fecha_fin"],
                request.form["costo"],
                request.form.get("activa") == "on",
            )
            flash("Membresía actualizada ✔", "success")
            return redirect(url_for("main.lista_membresias"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("membresias/form.html", mem=mem,
                           miembros=lista_m, entrenadores=lista_e, accion="Actualizar")

@bp.route("/membresias/eliminar/<int:id_membresia>", methods=["POST"])
def eliminar_membresia(id_membresia):
    try:
        membresias.eliminar(id_membresia)
        flash("Membresía eliminada ✔", "success")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_membresias"))

@bp.route("/membresias/truncar", methods=["POST"])
def truncar_membresias():
    try:
        membresias.truncar()
        flash("Tabla 'membresias' truncada ✔", "warning")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_membresias"))


# ════════════════════════════════════════════════════════════
#  HISTORIAL
# ════════════════════════════════════════════════════════════

@bp.route("/historial")
def historial():
    return render_template("historial.html", lineas=leer_historial(100))

@bp.route("/historial/limpiar", methods=["POST"])
def limpiar_hist():
    limpiar_historial()
    flash("Historial limpiado ✔", "warning")
    return redirect(url_for("main.historial"))


# ════════════════════════════════════════════════════════════
#  RESPALDOS
# ════════════════════════════════════════════════════════════

@bp.route("/respaldos")
def respaldos():
    return render_template("respaldos.html", archivos=listar_respaldos())

@bp.route("/respaldos/generar", methods=["POST"])
def crear_respaldo():
    try:
        archivo = generar_respaldo()
        flash(f"Respaldo generado: {archivo} ✔", "success")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.respaldos"))

@bp.route("/respaldos/restaurar", methods=["POST"])
def restaurar():
    archivo = request.form.get("archivo")
    if not archivo:
        flash("Selecciona un archivo.", "danger")
        return redirect(url_for("main.respaldos"))
    try:
        restaurar_respaldo(archivo)
        flash(f"Base de datos restaurada ✔", "success")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.respaldos"))
