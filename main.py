#!/usr/bin/env python3
# ============================================================
#  main.py — Sistema Gimnasio
# ============================================================

from app.database.connection import inicializar_pool
from app.utils.logger        import registrar


def main():
    # ── Conectar al pool ─────────────────────────────────────
    try:
        inicializar_pool()
        registrar("INFO", "Aplicación iniciada")
    except Exception as e:
        print(f"\n  ✘  Error al conectar con la base de datos:\n     {e}")
        print("\n  Verifica que XAMPP (MySQL) esté corriendo y que la DB 'gimnasio' exista.")
        print("  Ejecuta el archivo sql/gimnasio.sql en phpMyAdmin primero.")
        return

    # ── Seleccionar modo ─────────────────────────────────────
    print("\n")
    print("  ╔══════════════════════════════════╗")
    print("  ║     SISTEMA GIMNASIO  v1.0       ║")
    print("  ╠══════════════════════════════════╣")
    print("  ║  1. Consola (terminal)           ║")
    print("  ║  2. Web  (http://localhost:5000) ║")
    print("  ╚══════════════════════════════════╝")
    modo = input("  Selecciona modo: ").strip()

    if modo == "1":
        from app.console.menu import iniciar_menu
        iniciar_menu()

    elif modo == "2":
        from app.web.app_flask import crear_app
        app = crear_app()
        print("\n  ✔  Servidor en  http://localhost:5000")
        print("     Presiona Ctrl+C para detenerlo.\n")
        app.run(debug=True, use_reloader=False)

    else:
        print("  Opción no válida.")

    registrar("INFO", "Aplicación cerrada")


if __name__ == "__main__":
    main()
