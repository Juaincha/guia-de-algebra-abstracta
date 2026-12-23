// Compila con KaTeX cada fórmula $...$ y $$...$$ de content/, la misma
// librería que usa el sitio, y avisa de las que no compilan.
// Uso: node scripts/verificar_formulas.mjs [carpeta]
import fs from "node:fs"
import path from "node:path"
import katex from "katex"

const carpeta = process.argv[2] ?? "content"
const ignorar = new Set(["private", "templates", "node_modules"])

function* markdown(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name.startsWith(".") || ignorar.has(e.name)) continue
    const ruta = path.join(dir, e.name)
    if (e.isDirectory()) yield* markdown(ruta)
    else if (e.name.endsWith(".md")) yield ruta
  }
}

let errores = 0
for (const archivo of markdown(carpeta)) {
  // Quita los > de las llamadas para que las fórmulas en bloque queden enteras
  const texto = fs
    .readFileSync(archivo, "utf8")
    .split("\n")
    .map((l) => l.replace(/^(>\s?)+/, ""))
    .join("\n")
  const re = /\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g
  let m
  while ((m = re.exec(texto))) {
    const fuente = m[1] ?? m[2]
    try {
      katex.renderToString(fuente, { displayMode: m[1] !== undefined, throwOnError: true, strict: false })
    } catch (e) {
      errores++
      const linea = texto.slice(0, m.index).split("\n").length
      console.log(`error: ${path.relative(carpeta, archivo)}:${linea}: ${e.message}`)
    }
  }
}
console.log(`${errores} fórmulas con errores`)
process.exit(errores ? 1 : 0)
