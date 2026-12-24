# Guía de Álgebra Abstracta

Una guía de álgebra abstracta en español, pensada para aprender desde cero, de Sebastián Podlech. También está en inglés.

**Sitio:** https://juaincha.github.io/guia-de-algebra-abstracta/ (en inglés: https://juaincha.github.io/guia-de-algebra-abstracta/en/)

La guía está ordenada en tres niveles:

- **Fundamentos:** lógica proposicional, relaciones y aritmética de los enteros.
- **Álgebra abstracta:** teoría de grupos, de anillos, de cuerpos y de Galois.
- **Álgebra abstracta avanzada:** módulos, representaciones, álgebra conmutativa, categorías, álgebra homológica y teoría algebraica de números.

## Cómo está organizado el repositorio

- `content/`: los artículos en Markdown, una carpeta por sección, y las figuras en SVG.
- `content-en/`: la traducción al inglés, con la misma estructura. Junto con `content/`, es lo único que se publica.
- `traduccion/`: la tabla de páginas español ↔ inglés, el glosario de teoremas, las reglas de traducción y su revisión automática.
- `figuras/`: los scripts de Python que generan las figuras, con un estilo común en `figuras/estilo.py`.
- `scripts/`: la revisión automática del contenido (enlaces, figuras, fórmulas) y el build de los dos idiomas.
- `quartz.config.yaml` y `quartz.ts`: la configuración del sitio y sus ajustes propios.
- `quartz/`: el generador del sitio.

## Versión en inglés

Cada artículo de `content/` tiene su par en `content-en/`, según `traduccion/paginas.tsv`. Al cambiar un artículo en español se cambia también su par en inglés, con las reglas de `traduccion/GUIA.md`. Las figuras no llevan palabras, para que sirvan en los dos idiomas: lo que haya que explicar va en el pie de imagen y en el texto alternativo.

## Construir el sitio en el computador

Se necesita Node 22 o más reciente.

```bash
npm ci
npx quartz build --serve
```

El sitio queda en `http://localhost:8080`. Así se ve solo la versión en español. El sitio completo, con el inglés en `public/en/`, se arma con `bash scripts/construir.sh`.

Cada cambio que llega a `main` se publica solo en GitHub Pages.

## Créditos

El sitio se genera con [Quartz](https://github.com/jackyzha0/quartz), de Jacky Zhao, publicado con la licencia MIT, cuyo texto está en `LICENSE.txt`.
