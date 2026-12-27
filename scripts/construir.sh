#!/usr/bin/env bash
# Construye el sitio completo en public/: la versión en español desde
# content/ y la versión en inglés desde content-en/ en public/en/. Después
# enlaza cada página con su traducción (hreflang, idioma del comentario y
# mapa del sitio).
#
# Uso: bash scripts/construir.sh [carpeta de salida]   (por defecto: public)
set -euo pipefail
cd "$(dirname "$0")/.."
SALIDA="${1:-public}"

npx quartz build -d content -o "$SALIDA"
GUIA_IDIOMA=en npx quartz build -d content-en -o "$SALIDA/en"

# Las figuras viven solo en content/, porque no dependen del idioma. Las
# páginas en inglés las buscan junto a ellas, en $SALIDA/en/.
cp content/*.svg "$SALIDA/en/"

# Imagen para compartir en inglés: las páginas en inglés apuntan a
# en/static/og-image.png, que el build copió de la española.
cp quartz/static/og-image-en.png "$SALIDA/en/static/og-image.png"
node scripts/enlazar_idiomas.mjs "$SALIDA"
