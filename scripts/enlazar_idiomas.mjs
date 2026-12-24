// Enlaza cada página del sitio en español con su traducción al inglés,
// después de los dos builds de scripts/construir.sh:
//
// - En el <head> de cada página con par (según traduccion/paginas.tsv)
//   agrega <link rel="alternate" hreflang="es|en|x-default">, para que los
//   buscadores muestren a cada lector la versión en su idioma.
// - En las páginas en inglés, los comentarios (giscus) pasan a inglés.
// - El mapa del sitio (sitemap.xml) pasa a incluir las páginas de los dos
//   idiomas, cada una con sus alternativas. public/en/sitemap.xml se
//   reescribe igual.
//
// Uso: node scripts/enlazar_idiomas.mjs [carpeta de salida]   (por defecto: public)
// Falla si algo no calza, para no publicar un sitio a medio enlazar.

import fs from "node:fs"
import path from "node:path"

const SALIDA = process.argv[2] ?? "public"
const raizRepo = path.join(path.dirname(new URL(import.meta.url).pathname), "..")

const yaml = fs.readFileSync(path.join(raizRepo, "quartz.config.yaml"), "utf-8")
const baseUrl = yaml.match(/^\s*baseUrl:\s*(\S+)/m)?.[1]
if (!baseUrl) throw new Error("No encontré baseUrl en quartz.config.yaml")
const BASE = `https://${baseUrl.replace(/\/$/, "")}`

const slugDe = (ruta) => ruta.replace(/\.md$/, "").replace(/ /g, "-").toLowerCase()
const pares = fs
  .readFileSync(path.join(raizRepo, "traduccion", "paginas.tsv"), "utf-8")
  .split("\n")
  .filter((l) => l.includes("\t"))
  .map((l) => l.split("\t").map(slugDe))
const esAEn = new Map(pares)
const enAEs = new Map(pares.map(([es, en]) => [en, es]))

// URL pública de un slug, igual que la escribe el sitemap de Quartz.
function url(slug, ingles) {
  const ruta = slug === "index" ? "" : slug.replace(/(^|\/)index$/, "$1")
  return encodeURI(`${BASE}/${ingles ? "en/" : ""}${ruta}`)
}

function alternativas(slugEs, slugEn) {
  return [
    ["es", url(slugEs, false)],
    ["en", url(slugEn, true)],
    ["x-default", url(slugEs, false)],
  ]
}

function htmlDe(carpeta, excluir) {
  const salida = []
  for (const entrada of fs.readdirSync(carpeta, { withFileTypes: true })) {
    const ruta = path.join(carpeta, entrada.name)
    if (ruta === excluir) continue
    if (entrada.isDirectory()) salida.push(...htmlDe(ruta, excluir))
    else if (entrada.name.endsWith(".html")) salida.push(ruta)
  }
  return salida
}

const carpetaEn = path.join(SALIDA, "en")
if (!fs.existsSync(carpetaEn)) throw new Error(`No existe ${carpetaEn}: falta el build en inglés`)

let enlazadas = 0
const vistas = { es: new Set(), en: new Set() }
for (const [archivos, ingles] of [
  [htmlDe(SALIDA, carpetaEn), false],
  [htmlDe(carpetaEn, null), true],
]) {
  for (const archivo of archivos) {
    let html = fs.readFileSync(archivo, "utf-8")
    const slug = html.match(/<body[^>]* data-slug="([^"]*)"/)?.[1]?.toLowerCase()
    if (slug === undefined) continue // redirecciones de alias
    const par = (ingles ? enAEs : esAEn).get(slug)
    if (par === undefined) continue // 404, etiquetas
    const [slugEs, slugEn] = ingles ? [par, slug] : [slug, par]
    const links = alternativas(slugEs, slugEn)
      .map(([lang, href]) => `<link rel="alternate" hreflang="${lang}" href="${href}"/>`)
      .join("")
    if (!html.includes("</head>")) throw new Error(`${archivo}: no tiene </head>`)
    html = html.replace("</head>", `${links}</head>`)
    if (ingles) html = html.replaceAll('data-lang="es"', 'data-lang="en"')
    fs.writeFileSync(archivo, html)
    vistas[ingles ? "en" : "es"].add(slug)
    enlazadas++
  }
}

const faltan = pares.filter(([es, en]) => !vistas.es.has(es) || !vistas.en.has(en))
if (faltan.length) {
  throw new Error(
    `Páginas sin construir en algún idioma:\n${faltan.map((p) => p.join(" ↔ ")).join("\n")}`,
  )
}

// Mapa del sitio: las dos versiones de cada página, con sus alternativas.
function urlSitemap([slugEs, slugEn], ingles, lastmod) {
  const xhtml = alternativas(slugEs, slugEn)
    .map(([lang, href]) => `\n    <xhtml:link rel="alternate" hreflang="${lang}" href="${href}"/>`)
    .join("")
  const fecha = lastmod ? `\n    <lastmod>${lastmod}</lastmod>` : ""
  return `<url>\n    <loc>${url(ingles ? slugEn : slugEs, ingles)}</loc>${fecha}${xhtml}\n  </url>`
}

function fechas(archivo, ingles) {
  const xml = fs.readFileSync(archivo, "utf-8")
  const mapa = new Map()
  for (const m of xml.matchAll(/<loc>([^<]*)<\/loc>\s*(?:<lastmod>([^<]*)<\/lastmod>)?/g)) {
    mapa.set(m[1], m[2])
  }
  return (slug) => mapa.get(url(slug, ingles))
}

const fechaEs = fechas(path.join(SALIDA, "sitemap.xml"), false)
const fechaEn = fechas(path.join(carpetaEn, "sitemap.xml"), true)
const urls = pares.flatMap((par) => [
  urlSitemap(par, false, fechaEs(par[0])),
  urlSitemap(par, true, fechaEn(par[1])),
])
const sitemap =
  `<?xml version="1.0" encoding="UTF-8"?>\n` +
  `<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">` +
  urls.join("") +
  `</urlset>\n`
fs.writeFileSync(path.join(SALIDA, "sitemap.xml"), sitemap)
fs.writeFileSync(path.join(carpetaEn, "sitemap.xml"), sitemap)

console.log(
  `enlazar_idiomas: ${enlazadas} páginas enlazadas, ${urls.length} URLs en el mapa del sitio`,
)
