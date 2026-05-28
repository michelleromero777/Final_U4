# ============================================================
#  app/console/menu.py — Sistema Gimnasio
# ============================================================

from app.models          import entrenadores, miembros, membresias
from app.utils.logger    import registrar, leer_historial, limpiar_historial
from app.utils.backup    import generar_respaldo, listar_respaldos, restaurar_respaldo
from app.exceptions      import ValidacionError, RegistroNoEncontrado


def sep(titulo=""):
    print(f"\n{'─'*56}")
    if titulo:
        print(f"  {titulo}")
        print(f"{'─'*56}")

def pausa():
    input("\n  Presiona ENTER para continuar...")

def confirmar(pregunta: str) -> bool:
    return input(f"  {pregunta} (s/n): ").strip().lower() == "s"


# ════════════════════════════════════════════════════════════
#  ENTRENADORES
# ════════════════════════════════════════════════════════════

def _mostrar_entrenadores():
    datos = entrenadores.obtener_todos()
    if not datos:
        print("  Sin registros."); return
    print(f"\n  {'ID':<5} {'Nombre':<18} {'Apellido':<18} {'Especialidad':<20} {'Teléfono':<12} {'Salario'}")
    print(f"  {'─'*80}")
    for e in datos:
        print(f"  {e['id_entrenador']:<5} {e['nombre']:<18} {e['apellido']:<18} "
              f"{str(e.get('especialidad') or '—'):<20} {str(e.get('telefono') or '—'):<12} "
              f"${float(e['salario'] or 0):,.2f}")

def menu_entrenadores():
    while True:
        sep("ENTRENADORES")
        print("  1. Ver todos       4. Eliminar")
        print("  2. Insertar        5. Truncar tabla")
        print("  3. Actualizar      0. Volver")
        sep()
        op = input("  Opción: ").strip()

        if op == "1":
            sep("LISTADO DE ENTRENADORES"); _mostrar_entrenadores(); pausa()

        elif op == "2":
            sep("INSERTAR ENTRENADOR")
            try:
                nombre       = input("  Nombre             : ").strip()
                apellido     = input("  Apellido           : ").strip()
                especialidad = input("  Especialidad       : ").strip() or None
                telefono     = input("  Teléfono (opcional): ").strip() or None
                salario      = input("  Salario (opcional) : ").strip() or None
                id_ = entrenadores.insertar(nombre, apellido, especialidad, telefono, salario)
                print(f"\n  ✔  Entrenador insertado — ID: {id_}")
            except (ValidacionError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "3":
            sep("ACTUALIZAR ENTRENADOR")
            try:
                _mostrar_entrenadores()
                id_  = int(input("\n  ID a actualizar: "))
                ent  = entrenadores.obtener_por_id(id_)
                nombre       = input(f"  Nombre [{ent['nombre']}]: ").strip()       or ent["nombre"]
                apellido     = input(f"  Apellido [{ent['apellido']}]: ").strip()   or ent["apellido"]
                especialidad = input(f"  Especialidad [{ent.get('especialidad','')}]: ").strip() or ent.get("especialidad")
                telefono     = input(f"  Teléfono [{ent.get('telefono','')}]: ").strip()        or ent.get("telefono")
                salario_raw  = input(f"  Salario [{ent.get('salario','')}]: ").strip()          or str(ent.get("salario") or "")
                entrenadores.actualizar(id_, nombre, apellido, especialidad, telefono, salario_raw or None)
                print("  ✔  Actualizado correctamente")
            except (ValidacionError, RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "4":
            sep("ELIMINAR ENTRENADOR")
            try:
                _mostrar_entrenadores()
                id_ = int(input("\n  ID a eliminar: "))
                ent = entrenadores.obtener_por_id(id_)
                if confirmar(f"¿Eliminar '{ent['nombre']} {ent['apellido']}'?"):
                    entrenadores.eliminar(id_)
                    print("  ✔  Eliminado")
                else:
                    print("  Cancelado.")
            except (RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "5":
            sep("TRUNCAR TABLA ENTRENADORES")
            print("  ⚠️  Se borrarán TODOS los entrenadores.")
            if confirmar("¿Continuar?"):
                entrenadores.truncar(); print("  ✔  Tabla truncada")
            else:
                print("  Cancelado.")
            pausa()

        elif op == "0":
            break


# ════════════════════════════════════════════════════════════
#  MIEMBROS
# ════════════════════════════════════════════════════════════

def _mostrar_miembros():
    datos = miembros.obtener_todos()
    if not datos:
        print("  Sin registros."); return
    print(f"\n  {'ID':<5} {'Nombre':<18} {'Apellido':<18} {'Email':<25} {'Teléfono'}")
    print(f"  {'─'*80}")
    for m in datos:
        print(f"  {m['id_miembro']:<5} {m['nombre']:<18} {m['apellido']:<18} "
              f"{str(m.get('email') or '—'):<25} {str(m.get('telefono') or '—')}")

def menu_miembros():
    while True:
        sep("MIEMBROS")
        print("  1. Ver todos       4. Eliminar")
        print("  2. Insertar        5. Truncar tabla")
        print("  3. Actualizar      0. Volver")
        sep()
        op = input("  Opción: ").strip()

        if op == "1":
            sep("LISTADO DE MIEMBROS"); _mostrar_miembros(); pausa()

        elif op == "2":
            sep("INSERTAR MIEMBRO")
            try:
                nombre   = input("  Nombre              : ").strip()
                apellido = input("  Apellido            : ").strip()
                email    = input("  Email (opcional)    : ").strip() or None
                tel      = input("  Teléfono (opcional) : ").strip() or None
                fecha    = input("  Fecha registro YYYY-MM-DD (opcional): ").strip() or None
                id_ = miembros.insertar(nombre, apellido, email, tel, fecha)
                print(f"\n  ✔  Miembro insertado — ID: {id_}")
            except (ValidacionError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "3":
            sep("ACTUALIZAR MIEMBRO")
            try:
                _mostrar_miembros()
                id_ = int(input("\n  ID a actualizar: "))
                m   = miembros.obtener_por_id(id_)
                nombre   = input(f"  Nombre [{m['nombre']}]: ").strip()   or m["nombre"]
                apellido = input(f"  Apellido [{m['apellido']}]: ").strip() or m["apellido"]
                email    = input(f"  Email [{m.get('email','')}]: ").strip() or m.get("email")
                tel      = input(f"  Teléfono [{m.get('telefono','')}]: ").strip() or m.get("telefono")
                fecha    = input(f"  Fecha registro [{m.get('fecha_registro','')}]: ").strip() or (str(m["fecha_registro"]) if m.get("fecha_registro") else None)
                miembros.actualizar(id_, nombre, apellido, email, tel, fecha)
                print("  ✔  Actualizado correctamente")
            except (ValidacionError, RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "4":
            sep("ELIMINAR MIEMBRO")
            try:
                _mostrar_miembros()
                id_ = int(input("\n  ID a eliminar: "))
                m   = miembros.obtener_por_id(id_)
                if confirmar(f"¿Eliminar '{m['nombre']} {m['apellido']}'?"):
                    miembros.eliminar(id_); print("  ✔  Eliminado")
                else:
                    print("  Cancelado.")
            except (RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "5":
            sep("TRUNCAR TABLA MIEMBROS")
            print("  ⚠️  Se borrarán TODOS los miembros.")
            if confirmar("¿Continuar?"):
                miembros.truncar(); print("  ✔  Tabla truncada")
            else:
                print("  Cancelado.")
            pausa()

        elif op == "0":
            break


# ════════════════════════════════════════════════════════════
#  MEMBRESÍAS
# ════════════════════════════════════════════════════════════

def _mostrar_membresias():
    datos = membresias.obtener_todos()
    if not datos:
        print("  Sin registros."); return
    print(f"\n  {'ID':<5} {'Miembro':<22} {'Entrenador':<22} {'Tipo':<10} {'Inicio':<12} {'Fin':<12} {'Costo':>10} {'Activa'}")
    print(f"  {'─'*100}")
    for mem in datos:
        activa = "✔" if mem["activa"] else "✘"
        print(f"  {mem['id_membresia']:<5} {str(mem.get('miembro_nombre',''))[:21]:<22} "
              f"{str(mem.get('entrenador_nombre','—'))[:21]:<22} {mem['tipo']:<10} "
              f"{str(mem['fecha_inicio']):<12} {str(mem['fecha_fin']):<12} "
              f"${float(mem['costo']):>9,.2f} {activa}")

def menu_membresias():
    while True:
        sep("MEMBRESÍAS")
        print("  1. Ver todas       4. Eliminar")
        print("  2. Insertar        5. Truncar tabla")
        print("  3. Actualizar      0. Volver")
        sep()
        op = input("  Opción: ").strip()

        if op == "1":
            sep("LISTADO DE MEMBRESÍAS"); _mostrar_membresias(); pausa()

        elif op == "2":
            sep("INSERTAR MEMBRESÍA")
            try:
                _mostrar_miembros()
                id_miembro    = input("\n  ID Miembro                     : ").strip()
                print("  Entrenadores:"); _mostrar_entrenadores()
                id_entrenador = input("\n  ID Entrenador (opcional)       : ").strip() or None
                print("  Tipos: basica | estandar | premium")
                tipo          = input("  Tipo                           : ").strip()
                fecha_inicio  = input("  Fecha inicio YYYY-MM-DD        : ").strip()
                fecha_fin     = input("  Fecha fin    YYYY-MM-DD        : ").strip()
                costo         = input("  Costo                          : ").strip()
                id_ = membresias.insertar(id_miembro, id_entrenador, tipo, fecha_inicio, fecha_fin, costo)
                print(f"\n  ✔  Membresía insertada — ID: {id_}")
            except (ValidacionError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "3":
            sep("ACTUALIZAR MEMBRESÍA")
            try:
                _mostrar_membresias()
                id_  = int(input("\n  ID a actualizar: "))
                mem  = membresias.obtener_por_id(id_)
                id_miembro    = input(f"  ID Miembro [{mem['id_miembro']}]: ").strip()      or mem["id_miembro"]
                id_entrenador = input(f"  ID Entrenador [{mem.get('id_entrenador','')}]: ").strip() or mem.get("id_entrenador")
                tipo          = input(f"  Tipo [{mem['tipo']}]: ").strip()                  or mem["tipo"]
                fecha_inicio  = input(f"  Fecha inicio [{mem['fecha_inicio']}]: ").strip()  or str(mem["fecha_inicio"])
                fecha_fin     = input(f"  Fecha fin [{mem['fecha_fin']}]: ").strip()         or str(mem["fecha_fin"])
                costo         = input(f"  Costo [{mem['costo']}]: ").strip()                or str(mem["costo"])
                activa_str    = input(f"  ¿Activa? ({'s' if mem['activa'] else 'n'}): ").strip() or ("s" if mem["activa"] else "n")
                membresias.actualizar(id_, id_miembro, id_entrenador, tipo, fecha_inicio, fecha_fin, costo, activa_str == "s")
                print("  ✔  Actualizada correctamente")
            except (ValidacionError, RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "4":
            sep("ELIMINAR MEMBRESÍA")
            try:
                _mostrar_membresias()
                id_ = int(input("\n  ID a eliminar: "))
                if confirmar(f"¿Eliminar membresía ID {id_}?"):
                    membresias.eliminar(id_); print("  ✔  Eliminada")
                else:
                    print("  Cancelado.")
            except (RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "5":
            sep("TRUNCAR TABLA MEMBRESÍAS")
            print("  ⚠️  Se borrarán TODAS las membresías.")
            if confirmar("¿Continuar?"):
                membresias.truncar(); print("  ✔  Tabla truncada")
            else:
                print("  Cancelado.")
            pausa()

        elif op == "0":
            break


# ════════════════════════════════════════════════════════════
#  HISTORIAL
# ════════════════════════════════════════════════════════════

def menu_historial():
    sep("HISTORIAL DE CAMBIOS (últimas 60 entradas)")
    lineas = leer_historial(60)
    if not lineas:
        print("  El historial está vacío.")
    else:
        for linea in lineas:
            print(" ", linea.rstrip())
    print()
    if confirmar("¿Limpiar historial?"):
        limpiar_historial(); print("  ✔  Historial limpiado")
    pausa()


# ════════════════════════════════════════════════════════════
#  RESPALDOS
# ════════════════════════════════════════════════════════════

def menu_respaldos():
    while True:
        sep("RESPALDOS Y RESTAURACIÓN")
        print("  1. Generar respaldo (.json)")
        print("  2. Listar respaldos disponibles")
        print("  3. Restaurar desde un respaldo")
        print("  0. Volver")
        sep()
        op = input("  Opción: ").strip()

        if op == "1":
            try:
                archivo = generar_respaldo()
                print(f"\n  ✔  Respaldo guardado:\n     {archivo}")
            except Exception as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "2":
            archivos = listar_respaldos()
            sep("RESPALDOS DISPONIBLES")
            if not archivos:
                print("  No hay respaldos.")
            else:
                for i, a in enumerate(archivos, 1):
                    print(f"  {i:>2}. {a}")
            pausa()

        elif op == "3":
            archivos = listar_respaldos()
            if not archivos:
                print("  No hay respaldos disponibles."); pausa(); continue
            sep("SELECCIONAR RESPALDO")
            for i, a in enumerate(archivos, 1):
                print(f"  {i:>2}. {a}")
            try:
                idx = int(input("\n  Número del respaldo: ")) - 1
                if not (0 <= idx < len(archivos)):
                    print("  Número inválido."); pausa(); continue
                print(f"\n  ⚠️  Se sobreescribirán los datos actuales.")
                if confirmar("¿Restaurar?"):
                    restaurar_respaldo(archivos[idx]); print("  ✔  Base de datos restaurada")
                else:
                    print("  Cancelado.")
            except (ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "0":
            break


# ════════════════════════════════════════════════════════════
#  MENÚ PRINCIPAL
# ════════════════════════════════════════════════════════════

def iniciar_menu():
    while True:
        print("\n")
        print("  ╔══════════════════════════════════╗")
        print("  ║     SISTEMA GIMNASIO  v1.0       ║")
        print("  ╠══════════════════════════════════╣")
        print("  ║  1. Entrenadores                 ║")
        print("  ║  2. Miembros                     ║")
        print("  ║  3. Membresías                   ║")
        print("  ║  4. Historial de cambios         ║")
        print("  ║  5. Respaldos y restauración     ║")
        print("  ║  0. Salir                        ║")
        print("  ╚══════════════════════════════════╝")

        op = input("  Opción: ").strip()

        if   op == "1": menu_entrenadores()
        elif op == "2": menu_miembros()
        elif op == "3": menu_membresias()
        elif op == "4": menu_historial()
        elif op == "5": menu_respaldos()
        elif op == "0": print("\n  Hasta luego.\n"); break
        else:           print("  Opción no válida.")
