import { loadQuartzConfig, loadQuartzLayout } from "./quartz/plugins/loader/config-loader"
import { PageTypes } from "./quartz/plugins"
import { componentRegistry } from "./quartz/components/registry"
import { resolveRelative, slugifyFilePath } from "@quartz-community/utils"
import type { FilePath, FullSlug } from "@quartz-community/types"
import type { BuildCtx } from "./quartz/util/ctx"
import { h } from "preact"
import fs from "fs/promises"
import path from "path"

const config = await loadQuartzConfig()
const layoutBase = await loadQuartzLayout()

// ════════════════════════════════════════════════════════════════════════
//  Idioma del build
//
//  El sitio se construye dos veces (ver scripts/construir.sh):
//  - en español, desde content/, en public/
//  - en inglés, con GUIA_IDIOMA=en, desde content-en/, en public/en/
//  Lo que cambia entre los dos está aquí arriba: idioma, URL base, título
//  y los textos que este archivo pone en la página. Los textos del propio
//  Quartz (búsqueda, explorador) siguen al `locale`.
// ════════════════════════════════════════════════════════════════════════

const INGLES = process.env.GUIA_IDIOMA === "en"

const TEXTOS = INGLES
  ? {
      anterior: "Previous",
      siguiente: "Next",
      navegacion: "Article navigation",
      comentarios: "Comments",
      recomendacion: "Recommendation:",
      verdadero: "T",
      otroIdioma: "Español",
      otroIdiomaEtiqueta: "Leer esta página en español",
      otroIdiomaLang: "es",
    }
  : {
      anterior: "Anterior",
      siguiente: "Siguiente",
      navegacion: "Navegación entre artículos",
      comentarios: "Comentarios",
      recomendacion: "Recomendación:",
      verdadero: "V",
      otroIdioma: "English",
      otroIdiomaEtiqueta: "Read this page in English",
      otroIdiomaLang: "en",
    }

if (INGLES) {
  const cfg = config.configuration as unknown as Record<string, unknown>
  cfg.locale = "en-US"
  cfg.pageTitle = "A Guide to Abstract Algebra"
  cfg.baseUrl = `${cfg.baseUrl}/en`
  // El aviso de Google va solo en la raíz del sitio en español.
}

// Pares de páginas español ↔ inglés, de traduccion/paginas.tsv. El slug de
// una página es su ruta sin .md, con guiones por espacios y en minúsculas,
// como el `data-slug` que Quartz pone en el <body>.
function slugDe(ruta: string): string {
  return ruta.replace(/\.md$/, "").replace(/ /g, "-").toLowerCase()
}

const PARES = (await fs.readFile("traduccion/paginas.tsv", "utf-8"))
  .split("\n")
  .filter((linea) => linea.includes("\t"))
  .map((linea) => linea.split("\t").map(slugDe) as [string, string])
const OTRO_IDIOMA = new Map(PARES.map(([es, en]) => (INGLES ? [en, es] : [es, en])))

// ════════════════════════════════════════════════════════════════════════
//  KaTeX autohospedado
//
//  El plugin `@quartz-community/latex` trae las URLs de jsDelivr a fuego en
//  su `externalResources()`: no hay opcion de configuracion para cambiarlas.
//  Si la red del lector bloquea ese CDN (firewall de colegio o universidad)
//  las formulas pierden las fuentes y quedan en sans-serif, ilegibles como
//  matematica. Asi que servimos KaTeX desde el propio sitio.
//
//  Los archivos viven en quartz/static/katex/ (copiados de node_modules a
//  mano, ver la devDependency `katex`, que DEBE ser la misma version que
//  pide el plugin: 0.16.11). quartz/static/ se copia entero a
//  public/static/ en el build.
//
//  La carpeta fonts/ tiene que quedar hermana del .css porque el CSS
//  referencia url(fonts/KaTeX_*.woff2) relativo a si mismo.
// ════════════════════════════════════════════════════════════════════════

const KATEX_CSS = "static/katex/katex.min.css"
const KATEX_COPY_TEX = "static/katex/copy-tex.min.js"

const latex = config.plugins.transformers.find((t) => t.name === "Latex")
if (latex) {
  latex.externalResources = (ctx: BuildCtx) => {
    // El href de un <link> se resuelve contra la URL de la PAGINA, no contra
    // la hoja de estilos, y hay paginas anidadas (/relaciones/particiones).
    // Una ruta relativa se romperia ahi, asi que armamos una absoluta con el
    // basePath, igual que quartz/components/renderPage.tsx. Con --serve el
    // servidor local sirve desde la raiz, sin la subruta de baseUrl.
    const cfg = ctx.cfg.configuration
    const basePath =
      ctx.argv.serve || !cfg.baseUrl
        ? ""
        : new URL(`https://${cfg.baseUrl}`).pathname.replace(/\/$/, "")

    return {
      css: [{ content: `${basePath}/${KATEX_CSS}` }],
      js: [
        {
          src: `${basePath}/${KATEX_COPY_TEX}`,
          loadTime: "afterDOMReady",
          contentType: "external",
        },
      ],
    }
  }
}

// ════════════════════════════════════════════════════════════════════════
//  Figuras SVG insertas con ![[figura.svg|ancho]]
//
//  `@quartz-community/obsidian-flavored-markdown` convierte los embeds .svg
//  en un <object data="figura.svg"> de HTML crudo. Dos problemas:
//  - Como es HTML crudo, crawl-links no le corrige la ruta. Desde
//    /Relaciones/Particiones el navegador la busca en /Relaciones/figura.svg,
//    pero el SVG se publica en la raiz (como en la boveda): no se ve.
//  - Pone height="auto", que no es valido en <object>.
//  Asi que, ANTES de que el plugin procese los wikilinks, cambiamos cada
//  embed .svg por un nodo `image` de Markdown, el mismo que el plugin arma
//  para un .png. De ahi en adelante sigue el camino de los PNG: crawl-links
//  resuelve la ruta relativa ("../figura.svg"), que sirve igual con --serve
//  y bajo /guia-de-algebra-abstracta, y sale un <img width="ancho">.
//  La sintaxis de los articulos no cambia, para que Obsidian los siga viendo.
//
//  Texto alternativo: lo que vaya antes del ancho (![[f.svg|texto|520]]),
//  o, si no hay, el nombre del archivo con espacios en vez de guiones.
// ════════════════════════════════════════════════════════════════════════

// La misma expresion que usa el plugin para separar "texto|ancho" o "anchoxalto".
const embedImagenRegex = /^(?<alt>(?!^\d*x?\d*$).*?)?(\|?\s*?(?<width>\d+)(x(?<height>\d+))?)?$/

type NodoMdast = {
  type: string
  path?: string
  alias?: string
  embedded?: boolean
  children?: NodoMdast[]
  [clave: string]: unknown
}

function embedsSvgComoImagen(nodo: NodoMdast) {
  const hijos = nodo.children
  if (!hijos) return
  for (let i = 0; i < hijos.length; i++) {
    const hijo = hijos[i]
    const ruta = hijo.path?.trim() ?? ""
    if (hijo.type === "wikilink" && hijo.embedded && ruta.toLowerCase().endsWith(".svg")) {
      const grupos = embedImagenRegex.exec(hijo.alias?.trim() ?? "")?.groups ?? {}
      const nombre = ruta
        .split("/")
        .pop()!
        .replace(/\.svg$/i, "")
      const alt = grupos.alt?.trim() || nombre.replace(/[-_]+/g, " ")
      const propiedades: Record<string, string> = { alt }
      if (grupos.width) propiedades.width = grupos.width
      if (grupos.height) propiedades.height = grupos.height
      hijos[i] = {
        type: "image",
        url: slugifyFilePath(ruta as FilePath),
        alt,
        data: { hProperties: propiedades },
      }
    } else {
      embedsSvgComoImagen(hijo)
    }
  }
}

const ofm = config.plugins.transformers.find((t) => t.name === "ObsidianFlavoredMarkdown")
if (ofm?.markdownPlugins) {
  const pluginsOriginales = ofm.markdownPlugins.bind(ofm)
  // Los nodos `wikilink` salen del parser, asi que basta con correr primero.
  ofm.markdownPlugins = (ctx: BuildCtx) => [
    () => (arbol: NodoMdast) => embedsSvgComoImagen(arbol),
    ...pluginsOriginales(ctx),
  ]
}

// ════════════════════════════════════════════════════════════════════════
//  Enlaces a articulos que todavia no existen
//
//  Un wikilink a un archivo que no esta publicado (los marcados con 🚧 en
//  los indices, cuyo borrador vive en private/Borradores/) sale de
//  LinkProcessing como un <a> normal que da 404. Aqui se reemplaza por un
//  <span class="enlace-pendiente"> con el mismo texto: el lector no llega a
//  un 404 y Google no rastrea un enlace roto. El estilo va en custom.scss.
//
//  "Existe" = su slug esta en ctx.allSlugs (todo lo que el build encontro
//  en content/, sin lo que excluyen los ignorePatterns, como private/).
//  Ojo: un archivo con draft: true SI esta en allSlugs, asi que su enlace
//  seguiria saliendo como <a>.
// ════════════════════════════════════════════════════════════════════════

type NodoEnlace = {
  type: string
  tagName?: string
  properties?: Record<string, unknown>
  children?: NodoEnlace[]
}

function desenlazarPendientes(nodo: NodoEnlace, slugs: Set<string>) {
  for (const hijo of nodo.children ?? []) {
    if (hijo.type !== "element") continue
    const clases = hijo.properties?.className
    const esInterno = Array.isArray(clases) && clases.includes("internal")
    const destino = hijo.properties?.["data-slug"]
    if (hijo.tagName === "a" && esInterno && typeof destino === "string" && !slugs.has(destino)) {
      hijo.tagName = "span"
      hijo.properties = { className: ["enlace-pendiente"] }
    }
    desenlazarPendientes(hijo, slugs)
  }
}

const procesadorEnlaces = config.plugins.transformers.find((t) => t.name === "LinkProcessing")
if (procesadorEnlaces?.htmlPlugins) {
  const pluginsOriginales = procesadorEnlaces.htmlPlugins.bind(procesadorEnlaces)
  // Corre DESPUES de los originales, que son los que ponen data-slug.
  procesadorEnlaces.htmlPlugins = (ctx: BuildCtx) => [
    ...pluginsOriginales(ctx),
    () => (arbol: NodoEnlace) => desenlazarPendientes(arbol, new Set<string>(ctx.allSlugs)),
  ]
}

// ════════════════════════════════════════════════════════════════════════
//  Sub-puntos "n.m" dentro de los callouts
//
//  En una demostracion por casos hace falta un segundo nivel: 1.1, 1.2,
//  2.1... Escribirlo como sublista de Markdown funciona, pero es fragil:
//  depende de una sangria exacta de 4 espacios que el editor de Obsidian
//  convierte en tabulador en cuanto tocas la linea, y un tabulador mas
//  espacios pasa de 6 columnas y Markdown lo lee como BLOQUE DE CODIGO.
//  Asi es como se rompio la demostracion de Particiones.
//
//  Aqui la sangria la pone el sitio, no el archivo. Basta con escribir la
//  linea pegada al margen del callout:
//
//      > 1. Enunciado del paso
//      >
//      > 1.1. Primer sub-punto
//      >
//      > 1.2. Segundo sub-punto
//
//  Cualquier parrafo de un callout que EMPIECE por dos enteros separados
//  por un punto (1.1, 9.4, 2.18, con o sin punto final) se marca como
//  sub-punto: el numero se saca a un <span> propio y el parrafo recibe la
//  clase `subpunto`. La sangria y el numero colgante son CSS, en
//  quartz/styles/custom.scss.
//
//  `n.m` nunca es un marcador de lista para Markdown (un marcador exige
//  espacio despues del punto), asi que estas lineas llegan aqui como
//  parrafos normales y no hay nada que deshacer.
//
//  Solo actua dentro de callouts y nunca en su titulo, para no tocar un
//  parrafo del cuerpo que empiece por un decimal ("3.14 es una
//  aproximacion de pi").
// ════════════════════════════════════════════════════════════════════════

const RE_SUBPUNTO = /^(\d+\.\d+)\.?(?:[ \t]+|$)/
const RE_SUBPUNTO_SOLO = /^(\d+\.\d+)\.?$/

type NodoHast = {
  type: string
  tagName?: string
  value?: string
  properties?: Record<string, unknown>
  children?: NodoHast[]
}

function tieneClase(nodo: NodoHast | undefined, clase: string): boolean {
  const cls = nodo?.properties?.className
  return Array.isArray(cls) && cls.includes(clase)
}

function textoPlano(nodo: NodoHast): string {
  if (nodo.type === "text") return nodo.value ?? ""
  return (nodo.children ?? []).map(textoPlano).join("")
}

/** Devuelve la etiqueta ("1.1") si el parrafo empieza por n.m, y la consume. */
function extraerEtiqueta(parrafo: NodoHast): string | undefined {
  const hijos = parrafo.children ?? []
  const primero = hijos[0]
  if (!primero) return undefined

  // Caso normal: "1.1. texto"
  if (primero.type === "text") {
    const m = RE_SUBPUNTO.exec(primero.value ?? "")
    if (!m) return undefined
    primero.value = (primero.value ?? "").slice(m[0].length)
    if (primero.value === "") hijos.shift()
    return m[1]
  }

  // Caso en negrita: "**1.1.** texto"
  if (primero.type === "element" && primero.tagName === "strong") {
    const m = RE_SUBPUNTO_SOLO.exec(textoPlano(primero).trim())
    if (!m) return undefined
    hijos.shift()
    const siguiente = hijos[0]
    if (siguiente?.type === "text") siguiente.value = (siguiente.value ?? "").replace(/^[ \t]+/, "")
    return m[1]
  }

  return undefined
}

function marcarSubpuntos(nodo: NodoHast, dentroDeCallout: boolean): void {
  const hijos = nodo.children
  if (!Array.isArray(hijos)) return

  // El titulo del callout tambien lleva un <p>; ahi no se toca nada.
  if (tieneClase(nodo, "callout-title")) return

  const dentro = dentroDeCallout || tieneClase(nodo, "callout")

  for (const hijo of hijos) {
    if (dentro && hijo.type === "element" && hijo.tagName === "p") {
      const etiqueta = extraerEtiqueta(hijo)
      if (etiqueta !== undefined) {
        const props = (hijo.properties ??= {})
        const cls = props.className
        props.className = Array.isArray(cls) ? [...cls, "subpunto"] : ["subpunto"]
        hijo.children!.unshift({
          type: "element",
          tagName: "span",
          properties: { className: ["subpunto-num"] },
          children: [{ type: "text", value: `${etiqueta}.` }],
        })
      }
    }
    marcarSubpuntos(hijo, dentro)
  }
}

config.plugins.transformers.push({
  name: "SubPuntos",
  htmlPlugins() {
    return [() => (arbol: NodoHast) => marcarSubpuntos(arbol, false)]
  },
} as never)

// ════════════════════════════════════════════════════════════════════════
//  Casillas V y F de las tablas de verdad
//
//  En una tabla, cada casilla cuyo texto sea exactamente "V" o "F" ("T" o
//  "F" en la versión en inglés) recibe
//  la clase `valor-v` o `valor-f`, y custom.scss la pinta de verde o de
//  rojo, con los mismos colores que la figura de los dieciséis conectivos
//  (VERDE y ROJO de figuras/estilo.py). Los encabezados (<th>) no se
//  tocan, ni las casillas con mas texto, como "ambas son V".
//
//  Los articulos no cambian: las tablas se siguen escribiendo con V y F
//  sueltas, y Obsidian las muestra igual que antes, sin color.
// ════════════════════════════════════════════════════════════════════════

function colorearValoresDeVerdad(nodo: NodoHast): void {
  for (const hijo of nodo.children ?? []) {
    if (hijo.type !== "element") continue
    if (hijo.tagName === "td") {
      const texto = textoPlano(hijo).trim()
      if (texto === TEXTOS.verdadero || texto === "F") {
        const props = (hijo.properties ??= {})
        const cls = props.className
        const clase = texto === TEXTOS.verdadero ? "valor-v" : "valor-f"
        props.className = Array.isArray(cls) ? [...cls, clase] : [clase]
      }
      continue
    }
    colorearValoresDeVerdad(hijo)
  }
}

config.plugins.transformers.push({
  name: "TablasDeVerdad",
  htmlPlugins() {
    return [() => (arbol: NodoHast) => colorearValoresDeVerdad(arbol)]
  },
} as never)

// ════════════════════════════════════════════════════════════════════════
//  Recomendaciones de orden
//
//  En los indices, una parte (o un articulo) que se apoya mucho en una
//  seccion posterior lleva al lado de su titulo una cursiva que empieza
//  con "Recomendación:", por ejemplo
//    ### Parte 3: Estructura *Recomendación: volver después de [[...]]*
//  Esa cursiva recibe la clase `recomendacion`, y custom.scss la muestra
//  mas pequena, sin negrita y en gris. El indice de la barra lateral
//  (IndiceEnExplorador) la quita, para que no alargue los titulos.
// ════════════════════════════════════════════════════════════════════════

function marcarRecomendaciones(nodo: NodoHast): void {
  for (const hijo of nodo.children ?? []) {
    if (hijo.type !== "element") continue
    if (hijo.tagName === "em" && textoPlano(hijo).trim().startsWith(TEXTOS.recomendacion)) {
      const props = (hijo.properties ??= {})
      const cls = props.className
      props.className = Array.isArray(cls) ? [...cls, "recomendacion"] : ["recomendacion"]
      continue
    }
    marcarRecomendaciones(hijo)
  }
}

config.plugins.transformers.push({
  name: "Recomendaciones",
  htmlPlugins() {
    return [() => (arbol: NodoHast) => marcarRecomendaciones(arbol)]
  },
} as never)

// ════════════════════════════════════════════════════════════════════════
//  Puntuacion pegada a las formulas
//
//  Entre el final de un $...$ y el signo que va pegado detras hay un
//  punto de corte valido, y en lineas estrechas el navegador manda la
//  coma o el punto solo a la linea siguiente. Medido sobre los
//  articulos: pasaba en decenas de anchuras distintas en cada uno.
//
//  Lo que NO funciona, y esta comprobado:
//
//  - `white-space: nowrap` en un envoltorio que agrupe formula y signo.
//    KaTeX cierra cada trozo de formula en un <span class="base"> que es
//    inline-block, o sea una caja atomica, y el navegador resuelve la
//    juntura contra el `white-space` de .katex, no contra el del
//    envoltorio. Seguian rompiendose 176 casos solo en Grupo diedral.
//  - Anadir U+2060 (WORD JOINER) delante del signo. Ese caracter prohibe
//    el corte entre TEXTOS, pero no junto a una caja atomica.
//  - Hacer el envoltorio `inline-block`. Arregla parte, pero convierte la
//    formula entera en indivisible: las formulas largas dejaban de
//    partirse (de 6245 cortes internos a 424) y aparecian 49 desbordes.
//
//  Lo que si funciona es meter el signo DENTRO del ultimo <span
//  class="base"> de la formula. Al quedar dentro de la misma caja
//  atomica, no hay juntura que romper: el signo viaja siempre con el
//  ultimo trozo. Y como los cortes internos de una formula ocurren ENTRE
//  cajas .base, las formulas largas se siguen partiendo igual.
//  Verificado sobre los articulos, de 320 a 900 px: 0 signos huerfanos,
//  0 desbordes, 8340 cortes internos conservados.
//
//  El signo de apertura pegado por delante ("($x$") va, por el mismo
//  motivo, dentro del PRIMER .base.
//
//  Contrapartida: .katex-html es aria-hidden, asi que el signo deja de
//  leerse en un lector de pantalla. Con `renderEngine: katex` y salida
//  solo-HTML la formula entera ya era invisible para esos lectores, asi
//  que el signo no cambia el panorama; si algun dia se activa la salida
//  con MathML habra que revisarlo.
//
//  El tamano y la tipografia se devuelven al del texto en custom.scss:
//  .katex impone KaTeX_Main a 1.21em y una coma se notaria mas grande.
// ════════════════════════════════════════════════════════════════════════

const RE_CIERRE = /^[,.;:!?)\]}»”…]+/
const RE_APERTURA = /[([{«¿¡“]+$/

function primerHijoConClase(nodo: NodoHast, clase: string): NodoHast | undefined {
  return (nodo.children ?? []).find((h) => tieneClase(h, clase))
}

function basesDe(formula: NodoHast): NodoHast[] {
  const html = primerHijoConClase(formula, "katex-html")
  if (!html) return []
  return (html.children ?? []).filter((h) => tieneClase(h, "base"))
}

function spanPuntuacion(valor: string): NodoHast {
  return {
    type: "element",
    tagName: "span",
    properties: { className: ["puntuacion-pegada"] },
    children: [{ type: "text", value: valor }],
  }
}

function pegarPuntuacion(nodo: NodoHast): void {
  const hijos = nodo.children
  if (!Array.isArray(hijos)) return

  for (const hijo of hijos) pegarPuntuacion(hijo)

  for (let i = 0; i < hijos.length; i++) {
    const formula = hijos[i]
    if (!tieneClase(formula, "katex")) continue

    const bases = basesDe(formula)
    if (bases.length === 0) continue

    const previo = hijos[i - 1]
    if (previo?.type === "text") {
      const m = RE_APERTURA.exec(previo.value ?? "")
      if (m) {
        bases[0].children = [spanPuntuacion(m[0]), ...(bases[0].children ?? [])]
        previo.value = (previo.value ?? "").slice(0, m.index)
      }
    }

    const siguiente = hijos[i + 1]
    if (siguiente?.type === "text") {
      const m = RE_CIERRE.exec(siguiente.value ?? "")
      if (m) {
        const ultima = bases[bases.length - 1]
        ultima.children = [...(ultima.children ?? []), spanPuntuacion(m[0])]
        siguiente.value = (siguiente.value ?? "").slice(m[0].length)
      }
    }
  }
}

config.plugins.transformers.push({
  name: "PuntuacionPegada",
  htmlPlugins() {
    return [() => (arbol: NodoHast) => pegarPuntuacion(arbol)]
  },
} as never)

// ════════════════════════════════════════════════════════════════════════
//  Componente de navegación entre artículos (anterior / siguiente)
//
//  El orden de lectura de cada sección son los wikilinks de su index.md.
//  Quartz guarda esos enlaces, ya ordenados por aparición, en `links` de
//  cada página, así que el "siguiente" se calcula EN EL BUILD: no hay
//  JavaScript en el navegador ni una lista que mantener aparte.
//
//  - Solo aparece en artículos, no en las páginas de índice de sección.
//  - El primer artículo de una sección no lleva "Anterior"; el último
//    no lleva "Siguiente".
//  - Se renderiza antes que los comentarios (ver el orden de afterBody).
//
//  Si reordenas los wikilinks de un index.md, los enlaces se reacomodan
//  solos en el próximo build.
// ════════════════════════════════════════════════════════════════════════

const ES_INDEX = /(^|\/)index$/

/** Los enlaces a carpeta llegan como "carpeta/"; su página real es "carpeta/index". */
function normalizarEnlace(enlace: string): string {
  return enlace.endsWith("/") ? `${enlace.slice(0, -1)}/index` : enlace
}

function tituloDe(archivo: Record<string, unknown> | undefined, slug: string): string {
  const fm = archivo?.frontmatter as { title?: string } | undefined
  const propio = archivo?.title as string | undefined
  return fm?.title ?? propio ?? slug.split("/").pop() ?? slug
}

const SiguienteArticulo = (props: Record<string, unknown>) => {
  const fileData = props.fileData as Record<string, unknown> | undefined
  const allFiles = (props.allFiles ?? []) as Record<string, unknown>[]

  const slug = (fileData?.slug as string | undefined) ?? ""
  if (!slug || ES_INDEX.test(slug)) return null

  const slugIndice = [...slug.split("/").slice(0, -1), "index"].join("/")
  const indice = allFiles.find((f) => f.slug === slugIndice)
  if (!indice) return null

  const orden = ((indice.links ?? []) as string[]).map(normalizarEnlace)
  const pos = orden.indexOf(slug)
  if (pos < 0) return null

  const buscar = (s: string | undefined) => (s ? allFiles.find((f) => f.slug === s) : undefined)
  const slugAnterior = orden[pos - 1]
  const slugSiguiente = orden[pos + 1]
  const anterior = buscar(slugAnterior)
  const siguiente = buscar(slugSiguiente)
  if (!anterior && !siguiente) return null

  const enlace = (
    destinoSlug: string,
    destino: Record<string, unknown>,
    sentido: "anterior" | "siguiente",
  ) => {
    const etiqueta = h(
      "span",
      { class: "nav-articulos-etiqueta" },
      sentido === "anterior" ? TEXTOS.anterior : TEXTOS.siguiente,
    )
    const titulo = h("span", { class: "nav-articulos-titulo" }, tituloDe(destino, destinoSlug))
    const flecha = h(
      "span",
      { class: "nav-articulos-flecha", "aria-hidden": "true" },
      sentido === "anterior" ? "\u2190" : "\u2192",
    )
    return h(
      "a",
      {
        class: `nav-articulos-enlace nav-articulos-${sentido}`,
        href: resolveRelative(slug as FullSlug, destinoSlug as FullSlug),
      },
      // La flecha va del lado hacia donde apunta la navegacion.
      ...(sentido === "anterior" ? [flecha, etiqueta, titulo] : [etiqueta, titulo, flecha]),
    )
  }

  return h(
    "nav",
    { class: "nav-articulos", "aria-label": TEXTOS.navegacion },
    anterior ? enlace(slugAnterior, anterior, "anterior") : null,
    siguiente ? enlace(slugSiguiente, siguiente, "siguiente") : null,
  )
}

// Los estilos viven en quartz/styles/custom.scss, no aca: el CSS de los
// componentes se emite dentro de @layer quartz-base y el tema le gana.

// ════════════════════════════════════════════════════════════════════════
//  Comentarios plegados
//
//  El plugin `comments` no tiene opcion para arrancar cerrado, asi que
//  envolvemos su componente en un <details>. Su script inyecta el cliente
//  de giscus con data-loading="lazy", asi que dentro de un <details>
//  cerrado el iframe NI SIQUIERA se carga hasta que el lector lo abre.
//
//  Hay que reenviar css / beforeDOMLoaded / afterDOMLoaded del componente
//  original: si no, el script que carga giscus nunca se emite.
// ════════════════════════════════════════════════════════════════════════

type Componente = ((props: Record<string, unknown>) => unknown) & {
  css?: unknown
  beforeDOMLoaded?: unknown
  afterDOMLoaded?: unknown
}

function plegarComentarios(componentes: unknown[]): unknown[] {
  return componentes.map((componente) => {
    const original = componente as Componente
    if (original?.name !== "Comments") return componente

    const Plegado = (props: Record<string, unknown>) =>
      h(
        "details",
        { class: "comentarios" },
        h("summary", null, TEXTOS.comentarios),
        h(original as never, props as never),
      )

    Plegado.css = original.css
    Plegado.beforeDOMLoaded = original.beforeDOMLoaded
    Plegado.afterDOMLoaded = original.afterDOMLoaded
    return Plegado
  })
}

// ════════════════════════════════════════════════════════════════════════
//  Indice del articulo dentro del explorador
//
//  Bajo el articulo abierto en la barra izquierda se cuelga un punteo con
//  sus encabezados ## y ###, como si el articulo fuera la raiz. Solo
//  aparece en el articulo abierto, y si no tiene encabezados no se agrega
//  nada. Las paginas de indice no lo llevan: el explorador las muestra como
//  carpetas y no les pone la clase `active`.
//
//  Es JavaScript del navegador porque el explorador tambien lo es: se
//  dibuja (y se redibuja en cada navegacion) a partir de contentIndex.json.
//  Un MutationObserver espera a que termine y entonces cuelga la lista.
//
//  FRAGIL, como el sortFn del explorer: depende de que el explorador marque
//  el articulo abierto con `a.active` dentro de un <li>. Si tras actualizar
//  Quartz el punteo desaparece, revisar eso primero. No usa el plugin
//  table-of-contents (sigue desactivado).
//
//  Los estilos estan en custom.scss (.indice-articulo).
// ════════════════════════════════════════════════════════════════════════

const SCRIPT_INDICE_EXPLORADOR = `
(() => {
  const CLASE = "indice-articulo"
  let encabezados = []
  let enlaces = []

  function marcarActual() {
    if (!encabezados.length) return
    // Con el menu del telefono abierto, Quartz bloquea el scroll y desplaza la
    // pagina: las posiciones no sirven, se conserva la marca anterior.
    if (document.documentElement.classList.contains("mobile-no-scroll")) return
    let actual = 0
    encabezados.forEach((h, i) => {
      if (h.getBoundingClientRect().top <= 120) actual = i
    })
    // Al final de la pagina, la ultima seccion puede ser corta y no llegar
    // arriba: se marca igual.
    const alFinal = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4
    if (alFinal) actual = encabezados.length - 1
    enlaces.forEach((a, i) => a.classList.toggle("actual", i === actual))
  }

  function construir() {
    const activos = [...document.querySelectorAll("a.nav-file-title.active")]
    for (const ul of document.querySelectorAll("." + CLASE)) {
      const sigue = activos.some((a) => a.parentElement === ul.parentElement)
      if (!sigue || ul.dataset.ruta !== location.pathname) ul.remove()
    }
    encabezados = [...document.querySelectorAll(".center > article h2[id], .center > article h3[id]")]
    enlaces = []
    if (!encabezados.length) return
    for (const activo of activos) {
      const li = activo.parentElement
      let ul = li.querySelector(":scope > ." + CLASE)
      if (!ul) {
        ul = document.createElement("ul")
        ul.className = CLASE
        ul.dataset.ruta = location.pathname
        for (const h of encabezados) {
          const copia = h.cloneNode(true)
          copia.querySelectorAll("[role=anchor], .katex-mathml, .recomendacion").forEach((n) => n.remove())
          const item = document.createElement("li")
          item.className = "nivel-" + h.tagName.slice(1)
          const a = document.createElement("a")
          a.href = "#" + h.id
          a.innerHTML = copia.innerHTML
          a.addEventListener("click", (e) => {
            // En el telefono el explorador es un menu que tapa el articulo.
            // Se toma el control del salto (el navegador y el router de Quartz
            // lo calcularian con el menu todavia abierto): se cierra el menu,
            // se espera su animacion (200 ms) y se salta de una vez. El
            // espacio para la barra superior lo deja scroll-margin-top.
            if (!document.documentElement.classList.contains("mobile-no-scroll")) return
            e.preventDefault()
            e.stopPropagation()
            li.closest(".explorer")?.querySelector(".mobile-explorer")?.click()
            setTimeout(() => {
              h.scrollIntoView({ behavior: "instant" })
              history.replaceState(history.state, "", "#" + h.id)
            }, 250)
          })
          item.appendChild(a)
          ul.appendChild(item)
        }
        li.appendChild(ul)
      }
      enlaces.push(...ul.querySelectorAll("a"))
    }
    marcarActual()
  }

  let pendiente = false
  const programar = () => {
    if (pendiente) return
    pendiente = true
    requestAnimationFrame(() => {
      pendiente = false
      construir()
    })
  }
  new MutationObserver(programar).observe(document.body, { childList: true, subtree: true })
  document.addEventListener("nav", programar)
  window.addEventListener("scroll", marcarActual, { passive: true })
  programar()
})()
`

const IndiceEnExplorador = Object.assign(() => null, {
  afterDOMLoaded: SCRIPT_INDICE_EXPLORADOR,
})

type Capa = Record<string, unknown>

function ajustarAfterBody(capa: Capa, conBoton: boolean): Capa {
  const previos = plegarComentarios((capa.afterBody ?? []) as unknown[])
  return {
    ...capa,
    afterBody: conBoton ? [SiguienteArticulo, IndiceEnExplorador, ...previos] : previos,
  }
}

// ════════════════════════════════════════════════════════════════════════
//  Busqueda: orden de los resultados
//
//  El plugin `@quartz-community/search` pide a FlexSearch solo 8 resultados
//  y los muestra en el orden de FlexSearch, que no mira si la frase buscada
//  es un titulo o un encabezado. Con "conjunto cociente" salian 38
//  articulos con las dos palabras, y Particiones, que tiene una seccion
//  "Conjunto cociente", quedaba fuera de los 8 primeros.
//
//  El plugin no tiene opciones para esto, asi que se parcha el script del
//  navegador que trae el componente (su `afterDOMLoaded`):
//  1. Se piden todos los resultados a FlexSearch, no 8.
//  2. Antes de cortar en 8, se ordenan con `ordenarBusqueda`, que premia la
//     frase en el titulo, la frase como linea propia (un encabezado o el
//     titulo de una definicion), las veces que aparece la frase en el texto
//     y las palabras de la busqueda en el titulo.
//  3. Se ignoran las tildes al indexar y al buscar: "logica" encuentra
//     "lógica".
//
//  FRAGIL: depende del texto minificado del plugin (version 0.1.0). Si al
//  actualizarlo deja de calzar, el build falla con un error que lo dice,
//  en vez de publicar una busqueda sin arreglar.
// ════════════════════════════════════════════════════════════════════════

const ORDENAR_BUSQUEDA = String.raw`window.__ordenarBusqueda=(ids,consulta,datos,slugs)=>{
  const sinTildes=(s)=>(s||"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase()
  const q=sinTildes(consulta).trim().replace(/\s+/g," ")
  const palabras=q.split(" ").filter(Boolean)
  if(!palabras.length||!datos)return ids
  const contar=(texto,trozo,tope)=>{let n=0,i=texto.indexOf(trozo);while(i!==-1&&n<tope){n++;i=texto.indexOf(trozo,i+trozo.length)}return n}
  const puntaje=(id)=>{
    const d=datos[slugs[id]]
    if(!d)return 0
    const t=sinTildes(d.title),c=sinTildes(d.content)
    let s=0
    if(t===q)s+=1000
    else if(t.includes(q))s+=400
    const enTitulo=t.split(/[\s,.:;()]+/)
    s+=150*palabras.filter((p)=>enTitulo.some((x)=>x.startsWith(p))).length/palabras.length
    s+=100*palabras.filter((p)=>enTitulo.includes(p)).length/palabras.length
    if(c.split("\n").some((l)=>l.trim().replace(/[.:]+$/,"")===q))s+=200
    const veces=contar(c,q,10)
    s+=20*veces
    if(veces)s+=10*(1-c.indexOf(q)/Math.max(c.length,1))
    for(const p of palabras)s+=(palabras.length>1?1:2)*contar(c,p,20)
    return s
  }
  const notas=new Map(ids.map((id,i)=>[id,puntaje(id)-i*0.001]))
  return [...ids].sort((a,b)=>notas.get(b)-notas.get(a))
};`

const PARCHES_BUSQUEDA: [string, string][] = [
  [`limit:S.tags.length>0?1e4:kn,index:["title","content"]`, `limit:1e4,index:["title","content"]`],
  [
    `he=Nt.map(at=>Bi(ft,at))`,
    `he=(S.query?window.__ordenarBusqueda(Nt,S.query,Z,Ht):Nt).map(at=>Bi(ft,at))`,
  ],
  [
    `i=t.toLowerCase(),s=0;for(let u of i)`,
    String.raw`i=t.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase(),s=0;for(let u of i)`,
  ],
]

function parcharBusqueda(script: string): string {
  let nuevo = script
  for (const [antes, despues] of PARCHES_BUSQUEDA) {
    if (!nuevo.includes(antes)) {
      throw new Error(
        `quartz.ts (busqueda): el script de @quartz-community/search cambio y ya no contiene ${antes}. Revisar PARCHES_BUSQUEDA.`,
      )
    }
    nuevo = nuevo.replace(antes, despues)
  }
  // La etiqueta de la lista de resultados (la leen los lectores de pantalla)
  // viene en inglés a fuego en el plugin.
  if (!INGLES) nuevo = nuevo.replaceAll('"Search results"', '"Resultados de la búsqueda"')
  return ORDENAR_BUSQUEDA + "\n" + nuevo
}

const parchados = new Map<string, string>()

function parcharSiEsBusqueda(script: unknown): unknown {
  if (typeof script !== "string") return script
  if (!script.includes("le.searchAsync") || script.includes("__ordenarBusqueda")) return script
  if (!parchados.has(script)) parchados.set(script, parcharBusqueda(script))
  return parchados.get(script)
}

// El script esta en la instancia del componente (que tambien guarda el
// registro de componentes) y copiado en los grupos Flex que lo contienen.
function recorrerBusqueda(valor: unknown, vistos: Set<unknown>): void {
  if (valor === null || (typeof valor !== "object" && typeof valor !== "function")) return
  if (vistos.has(valor)) return
  vistos.add(valor)
  const objeto = valor as Record<string, unknown>
  const script = objeto.afterDOMLoaded
  if (Array.isArray(script)) objeto.afterDOMLoaded = script.map(parcharSiEsBusqueda)
  else if (script !== undefined) objeto.afterDOMLoaded = parcharSiEsBusqueda(script)
  for (const clave of Object.keys(objeto)) {
    if (clave !== "afterDOMLoaded") recorrerBusqueda(objeto[clave], vistos)
  }
}

const vistosBusqueda = new Set<unknown>()
recorrerBusqueda(layoutBase, vistosBusqueda)
for (const componente of componentRegistry.getAllComponents()) {
  recorrerBusqueda(componente, vistosBusqueda)
}
if (parchados.size === 0) {
  throw new Error("quartz.ts (busqueda): no se encontro el script del componente de busqueda.")
}

// ════════════════════════════════════════════════════════════════════════
//  Enlace al otro idioma
//
//  En la barra izquierda, bajo el título del sitio, cada página enlaza a su
//  traducción ("English" en español, "Español" en inglés), según
//  traduccion/paginas.tsv. Las páginas sin par (la de error, las de
//  etiquetas) no lo llevan. El enlace lleva data-router-ignore para que el
//  navegador cargue la otra versión entera: son dos sitios distintos, cada
//  uno con su propio índice de búsqueda.
//
//  Los <link rel="alternate" hreflang> del <head> y el mapa del sitio los
//  agrega scripts/enlazar_idiomas.mjs después de los dos builds.
// ════════════════════════════════════════════════════════════════════════

const CambioIdioma = (props: Record<string, unknown>) => {
  const fileData = props.fileData as Record<string, unknown> | undefined
  const slug = ((fileData?.slug as string | undefined) ?? "").toLowerCase()
  const destino = OTRO_IDIOMA.get(slug)
  if (destino === undefined) return null

  const raiz = "../".repeat(slug.split("/").length - 1)
  const ruta = destino === "index" ? "" : destino.replace(/(^|\/)index$/, "/")
  const href = `${raiz || "./"}${INGLES ? "../" : "en/"}${ruta}`
  return h(
    "a",
    {
      class: "cambio-idioma",
      href,
      hreflang: TEXTOS.otroIdiomaLang,
      lang: TEXTOS.otroIdiomaLang,
      title: TEXTOS.otroIdiomaEtiqueta,
      "data-router-ignore": "",
    },
    TEXTOS.otroIdioma,
  )
}

function ajustarIzquierda(capa: Capa): Capa {
  const izquierda = (capa.left ?? []) as unknown[]
  if (izquierda.length === 0) return capa
  return { ...capa, left: [izquierda[0], CambioIdioma, ...izquierda.slice(1)] }
}

// `loadQuartzConfig` ya construyo internamente el PageTypeDispatcher con el
// layout tal cual viene del YAML. En Quartz v5 el `export const layout` de este
// archivo NO se usa (es herencia de v4), asi que para inyectar un componente
// propio hay que reemplazar ese emitter por uno con el layout modificado.
const layoutConSiguiente = {
  defaults: ajustarIzquierda(ajustarAfterBody(layoutBase.defaults as Capa, true)),
  byPageType: Object.fromEntries(
    Object.entries(layoutBase.byPageType).map(([tipo, capa]) => [
      tipo,
      // Los comentarios se pliegan en TODOS los tipos de pagina: las de
      // seccion y las de etiqueta tambien los llevan. El boton en cambio
      // solo tiene sentido en articulos.
      ajustarIzquierda(ajustarAfterBody(capa as Capa, tipo === "content")),
    ]),
  ),
}

config.plugins.emitters = config.plugins.emitters.filter((e) => e.name !== "PageTypeDispatcher")
config.plugins.emitters.push(PageTypes.PageTypeDispatcher(layoutConSiguiente as never))

// ════════════════════════════════════════════════════════════════════════
//  Verificacion de Google Search Console
//
//  Google pide servir un archivo exacto en la raiz del sitio:
//  https://juaincha.github.io/guia-de-algebra-abstracta/google20ef52b731812a8b.html
//  Ponerlo en la boveda NO sirve: Quartz le quita el .html al publicarlo.
//  Ponerlo en quartz/static/ tampoco: sale en /static/. Por eso se escribe
//  aqui, igual que hace el plugin cname con su archivo.
//
//  NO BORRAR: Google revisa este archivo cada cierto tiempo, y si
//  desaparece la propiedad deja de estar verificada.
// ════════════════════════════════════════════════════════════════════════

const VERIFICACION_GOOGLE = "google20ef52b731812a8b.html"

if (!INGLES)
  config.plugins.emitters.push({
    name: "VerificacionGoogle",
    async emit(ctx: BuildCtx) {
      const destino = path.join(ctx.argv.output, VERIFICACION_GOOGLE)
      await fs.writeFile(destino, `google-site-verification: ${VERIFICACION_GOOGLE}`)
      return [destino as FilePath]
    },
    async *partialEmit() {},
  } as never)

export default config

// Quartz v5 no lee este export, pero `config-loader.ts` lo referencia en su
// rama de compatibilidad con v4 y `tsc --noEmit` falla si no existe.
export const layout = layoutConSiguiente as typeof layoutBase
