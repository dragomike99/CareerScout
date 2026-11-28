"""Carga perezosa de variables de entorno desde un archivo .env.

Evita dependencias externas: solo usa la librería estándar.
Uso:
    from env_loader import load_env
    load_env()
    API_KEY = os.getenv("GROQ_API_KEY", "")
"""

import os
from pathlib import Path


def load_env() -> None:
    """Lee el .env que esté junto a este archivo y lo carga en os.environ."""
    ruta = Path(__file__).resolve().with_name(".env")
    if not ruta.exists():
        return
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#") or "=" not in linea:
            continue
        clave, valor = linea.split("=", 1)
        os.environ.setdefault(clave.strip(), valor.strip().strip('"').strip("'"))