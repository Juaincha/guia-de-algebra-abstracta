"""Revisa archivos traducidos de content-en/ contra su original en content/.

Uso: python3 traduccion/revisar.py "content-en/Group Theory/Subgroups.md" ...
     python3 traduccion/revisar.py --todo     (revisa todo content-en/)
Muestra los problemas de cada archivo y termina con error si hay alguno.
Revisa la forma (llamadas, fórmulas, figuras, enlaces, encabezados), no la calidad
de la traducción.
"""
import os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pares = [l.rstrip("\n").split("\t") for l in open(os.path.join(RAIZ, "traduccion", "paginas.tsv"), encoding="utf-8") if l.strip()]
en_a_es = {b: a for a, b in pares}
nombres_en = set()
for a, b in pares:
    base = b[:-3]
    if base.endswith("/index"):
        nombres_en.add(base)
    elif base != "index":
        nombres_en.add(os.path.basename(base))
nombres_en.add("index")
glosario = {}
ruta_glos = os.path.join(RAIZ, "traduccion", "glosario.tsv")
if os.path.exists(ruta_glos):
    for l in open(ruta_glos, encoding="utf-8"):
        if "\t" in l:
            a, b = l.rstrip("\n").split("\t")
            glosario[a] = b
# Para revisar una traducción a medias: un glosario extra con los títulos nuevos.
for extra in filter(os.path.exists, os.environ.get("GLOSARIO_EXTRA", "").split(os.pathsep)):
    for l in open(extra, encoding="utf-8"):
        if "\t" in l:
            a, b = l.rstrip("\n").split("\t")
            glosario[a] = b
glos_en = set(glosario.values())

TIPOS = {"definicion", "general", "teorema", "demostracion", "ejercicio"}
ESPANOL = re.compile(r"\b(Definición|Teorema|Demostración|Ejercicio|Solución|Lema|Recomendación|Parte \d)\b")


def contar(patron, texto):
    return len(re.findall(patron, texto))


def revisar(ruta_en):
    rel = os.path.relpath(ruta_en, os.path.join(RAIZ, "content-en"))
    probs = []
    if rel not in en_a_es:
        return [f"no está en paginas.tsv: {rel}"]
    es = open(os.path.join(RAIZ, "content", en_a_es[rel]), encoding="utf-8").read()
    en = open(ruta_en, encoding="utf-8").read()
    if not en.startswith("---\n") or "\ndescription: \"" not in en.split("\n---", 1)[0] + "\n":
        probs.append("frontmatter: falta `---` o `description: \"...\"`")
    for m in re.finditer(r"(?<!!)\[\[([^\]|#]+)(#[^\]|]*)?(\|[^\]]*)?\]\]", en):
        dest = m.group(1).strip()
        if dest not in nombres_en:
            probs.append(f"enlace a una página que no existe en inglés: [[{dest}]]")
    for m in re.finditer(r"!\[\[([^\]|]+)", en):
        if not os.path.exists(os.path.join(RAIZ, "content", m.group(1).strip())):
            probs.append(f"figura que no existe: {m.group(1)}")
    for m in re.finditer(r"^>+ ?\[!([a-zA-Z]+)\]", en, re.M):
        if m.group(1) not in TIPOS:
            probs.append(f"tipo de llamada desconocido: {m.group(1)}")
    for m in re.finditer(r"^>\[!general\][-+]? ?(.+)$", en, re.M):
        t = m.group(1).strip()
        if glos_en and t not in glos_en and t not in ("Theorem", "Lemma", "Proof", "Solution", "Example", "Definition"):
            probs.append(f"título de llamada que no está en el glosario: {t}")
    for m in ESPANOL.finditer(en):
        probs.append(f"palabra en español: {m.group(0)}")
        break
    for nombre, patron in [("llamadas", r"^>+ ?\[!"), ("fórmulas $$", r"\$\$"), ("figuras", r"!\[\["),
                           ("enlaces", r"(?<!!)\[\["), ("encabezados", r"^#{2,3} ")]:
        a, b = contar(patron, es if nombre != "llamadas" else es), contar(patron, en)
        a = contar(patron, es) if nombre != "llamadas" else len(re.findall(patron, es, re.M))
        b = contar(patron, en) if nombre != "llamadas" else len(re.findall(patron, en, re.M))
        if nombre == "encabezados":
            a, b = len(re.findall(patron, es, re.M)), len(re.findall(patron, en, re.M))
        if a != b:
            probs.append(f"cantidad de {nombre} distinta: {a} en español, {b} en inglés")
    dolar_es = es.replace("$$", "").count("$")
    dolar_en = en.replace("$$", "").count("$")
    if dolar_es != dolar_en:
        probs.append(f"cantidad de $ distinta: {dolar_es} en español, {dolar_en} en inglés")
    if "Recomendación:" in es and "*Recommendation:" not in en:
        probs.append("falta la nota *Recommendation: ...*")
    return probs


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--todo"]:
        args = []
        for d, _, fs in os.walk(os.path.join(RAIZ, "content-en")):
            args += [os.path.join(d, f) for f in fs if f.endswith(".md")]
    total = 0
    for a in sorted(args):
        p = revisar(a)
        total += len(p)
        for x in p:
            print(f"{os.path.relpath(a, RAIZ)}: {x}")
    print(f"{len(args)} archivos, {total} problemas")
    sys.exit(1 if total else 0)
