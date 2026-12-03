"""Separa el índice de búsqueda por idioma.

mkdocs-static-i18n reúne las páginas en español y en inglés en un único
``site/search/search_index.json``, así que el buscador mostraría resultados de
los dos idiomas a la vez. Al terminar la compilación, este hook divide ese
índice en dos:

- ``site/search/search_index.json``: solo páginas en español.
- ``site/en/search/search_index.json``: solo páginas en inglés.

Las páginas en inglés cargan su índice gracias a un pequeño script incluido en
``overrides/main.html``.
"""

import json
from pathlib import Path

from mkdocs.plugins import event_priority


# Prioridad -110: se ejecuta después del plugin i18n (-100), cuando el índice
# combinado de ambos idiomas ya está escrito.
@event_priority(-110)
def on_post_build(config):
    # El plugin i18n compila el inglés dentro de la compilación principal.
    # Mientras esa compilación interna está en marcha ("building"), no se hace
    # nada; se actúa una sola vez, al final, cuando el índice ya es definitivo.
    i18n = config.plugins.get("i18n")
    if i18n is None or getattr(i18n, "building", False):
        return

    sitio = Path(config.site_dir)
    indice = sitio / "search" / "search_index.json"
    if not indice.exists():
        return

    datos = json.loads(indice.read_text(encoding="utf-8"))
    docs_es = [d for d in datos["docs"] if not d["location"].startswith("en/")]
    docs_en = [d for d in datos["docs"] if d["location"].startswith("en/")]

    indice.write_text(
        json.dumps({**datos, "docs": docs_es}, ensure_ascii=False), encoding="utf-8"
    )
    indice_en = sitio / "en" / "search" / "search_index.json"
    indice_en.parent.mkdir(parents=True, exist_ok=True)
    indice_en.write_text(
        json.dumps({**datos, "docs": docs_en}, ensure_ascii=False), encoding="utf-8"
    )
