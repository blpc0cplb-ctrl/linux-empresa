"""Añade las definiciones de abreviaturas al final de cada página según su idioma.

Sustituye a la opción ``auto_append`` de ``pymdownx.snippets``, que solo admite
un archivo para todo el sitio. Las páginas en español reciben
``docs/includes/abreviaturas.md`` y las páginas en inglés
``docs/includes/abreviaturas.en.md``. La extensión ``abbr`` de Markdown
convierte después cada definición en una explicación emergente.
"""

from pathlib import Path

ARCHIVOS = {
    "es": "includes/abreviaturas.md",
    "en": "includes/abreviaturas.en.md",
}


def on_page_markdown(markdown, page, config, files):
    # El plugin i18n fija theme.language al idioma que se está generando.
    idioma = config.theme.get("language", "es")
    ruta = Path(config.docs_dir) / ARCHIVOS.get(idioma, ARCHIVOS["es"])
    if not ruta.exists():
        return markdown
    return markdown + "\n\n" + ruta.read_text(encoding="utf-8")
