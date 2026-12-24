"""Revisa la carpeta content/ antes de publicar.

Busca enlaces [[...]] a páginas que no existen, imágenes ![[...]] que faltan,
llamadas (callouts) con tipos desconocidos o sin título, signos $ sin cerrar en cada línea
y páginas sin descripción. Termina con código 1 si encuentra errores.
Uso: python3 scripts/verificar_contenido.py [carpeta]
Las figuras se buscan en la carpeta y también en content/, porque la versión
en inglés (content-en/) usa las mismas figuras que la versión en español.
"""
import os
import re
import sys

CARPETA = sys.argv[1] if len(sys.argv) > 1 else "content"
IGNORAR = ("private", "templates")
TIPOS = {"definicion", "teorema", "demostracion", "ejercicio", "general",
         "note", "tip", "warning", "info", "example", "quote", "abstract",
         "todo", "success", "question", "failure", "danger", "bug"}

paginas, archivos = set(), set()
md = []
for raiz, dirs, nombres in os.walk(CARPETA):
    dirs[:] = [d for d in dirs if d not in IGNORAR and not d.startswith(".")]
    for n in nombres:
        ruta = os.path.join(raiz, n)
        rel = os.path.relpath(ruta, CARPETA)
        archivos.add(n)
        if n.endswith(".md"):
            md.append(ruta)
            paginas.add(n[:-3])
            paginas.add(rel[:-3].replace(os.sep, "/"))

# Las figuras viven en content/ y las comparten los dos idiomas.
if os.path.abspath(CARPETA) != os.path.abspath("content") and os.path.isdir("content"):
    archivos |= {n for n in os.listdir("content") if n.endswith(".svg")}

errores, avisos = [], []
for ruta in sorted(md):
    texto = open(ruta, encoding="utf-8").read()
    rel = os.path.relpath(ruta, CARPETA)
    if not re.search(r"^description:\s*\S", texto, re.M):
        avisos.append(f"{rel}: no tiene description en el encabezado")
    for m in re.finditer(r"(!?)\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]", texto):
        imagen, destino = m.group(1), m.group(2).strip()
        if imagen:
            if os.path.basename(destino) not in archivos:
                errores.append(f"{rel}: falta la imagen {destino}")
        elif destino not in paginas:
            linea = texto[:m.start()].count("\n") + 1
            fila = texto.splitlines()[linea - 1]
            (avisos if "🚧" in fila else errores).append(
                f"{rel}:{linea}: enlace a una página que no existe: {destino}")
    for m in re.finditer(r"\[!([a-zA-Z]+)\]", texto):
        if m.group(1).lower() not in TIPOS:
            errores.append(f"{rel}: tipo de llamada desconocido: {m.group(1)}")
    # Una llamada sin título muestra su tipo tal cual ("Ejercicio"), en español
    # también en el sitio en inglés. Por eso siempre lleva título.
    for m in re.finditer(r"^>+ ?\[!([a-zA-Z]+)\][-+]?[ \t]*$", texto, re.M):
        linea = texto[:m.start()].count("\n") + 1
        errores.append(f"{rel}:{linea}: llamada [!{m.group(1)}] sin título")
    en_bloque = False
    for i, linea in enumerate(texto.splitlines(), 1):
        limpia = re.sub(r"\\\$", "", linea)
        if limpia.strip().lstrip(">").strip() == "$$":
            en_bloque = not en_bloque
            continue
        if not en_bloque and limpia.count("$") % 2:
            errores.append(f"{rel}:{i}: número impar de signos $")

for a in avisos:
    print("aviso:", a)
for e in errores:
    print("error:", e)
print(f"{len(md)} páginas revisadas, {len(errores)} errores, {len(avisos)} avisos")
sys.exit(1 if errores else 0)
