# Guía para traducir la guía al inglés

La versión en inglés vive en `content-en/`, con la misma estructura que `content/`. Cada archivo en español tiene su par en inglés, según `traduccion/paginas.tsv` (ruta en español, tabulador, ruta en inglés). Esta carpeta `traduccion/` no se publica.

## Qué se traduce y qué no

- **Se traduce:** todo el texto, la descripción del frontmatter (entre comillas dobles, igual que en español), el campo `title:` de las páginas de índice, los títulos de las secciones (`##`, `###`), los títulos de las llamadas, los textos alternativos de las figuras (lo que va después del `|` en `![[archivo.svg|texto|ancho]]`) y los pies de figura en cursiva.
- **No se traduce:** las fórmulas entre `$...$` y `$$...$$` (se copian exactamente, salvo palabras en español dentro de `\text{...}` o `\mathrm{...}`, que se traducen), los nombres de archivo de las figuras (`![[grupos-ejes-cubo.svg|...]]` conserva `grupos-ejes-cubo.svg`) y el ancho final de la figura.
- **No se agrega ni se quita contenido.** Es una traducción fiel: las mismas secciones, las mismas llamadas, los mismos ejercicios, en el mismo orden. Si algo en español parece un error matemático, se traduce igual y se anota en el informe.

## Formato de Obsidian y Quartz

- Las llamadas conservan su tipo en minúsculas y en español, porque es una clase de CSS: `>[!definicion]`, `>[!general]`, `>[!teorema]`, `>[!demostracion]`, `>[!ejercicio]`. Solo se traduce el título visible que va después:
  - `>[!definicion] Definición` → `>[!definicion] Definition`
  - `>>[!teorema] Teorema` → `>>[!teorema] Theorem`
  - `>>[!demostracion] Demostración` → `>>[!demostracion] Proof`
  - `>[!ejercicio] Ejercicio` → `>[!ejercicio] Exercise`
  - `>>[!demostracion]- Solución` → `>>[!demostracion]- Solution` (se conserva el `-`)
  - `Lema` → `Lemma`, `Ejemplo` → `Example`, `Principio de inducción` y los demás títulos de `>[!general] ...` según `traduccion/glosario.tsv`.
- Los títulos de las llamadas `>[!general] Título` se traducen **exactamente** como dice `traduccion/glosario.tsv`, porque otros artículos los citan en negrita. Cuando el texto cita uno de esos resultados en negrita, como `por el **teorema de Lagrange**`, se usa la misma traducción del glosario, con mayúscula inicial solo si va al principio de la oración o si es un nombre propio: `by **Lagrange's theorem**`.
- Los enlaces `[[Nombre del artículo]]` se cambian por el nombre en inglés del archivo según `traduccion/paginas.tsv` (solo el nombre del archivo, sin la carpeta ni `.md`): `[[Clases laterales y teorema de Lagrange]]` → `[[Cosets and Lagrange's Theorem]]`. Si el enlace tiene texto, `[[Grupos cíclicos|los grupos cíclicos]]` → `[[Cyclic Groups|cyclic groups]]`.
- Los enlaces a índices de sección usan la carpeta en inglés: `[[Teoría de Grupos/index|Teoría de Grupos]]` → `[[Group Theory/index|Group Theory]]`.
- Las notas de recomendación: `*Recomendación: volver después de [[Teoría de Anillos/index|Teoría de Anillos]]*` → `*Recommendation: come back after [[Ring Theory/index|Ring Theory]]*`. Debe empezar exactamente con `Recommendation:` porque el sitio la detecta por esa palabra.
- Las partes de los índices: `### Parte 3: Estructura` → `### Part 3: Structure`.
- `R[\![x]\!]` se copia tal cual (es para que `[[x]]` no se lea como enlace).
- Las comillas «» o "" del español pasan a comillas dobles inglesas "".

## Estilo

- El tono es el mismo que en español: claro, cercano, para alguien que aprende desde cero, ni genio ni tonto. Inglés estadounidense, natural, como un buen libro de texto, no una traducción palabra por palabra.
- "En este artículo vemos…" → "In this article we see…" o "In this article we look at…", y se conserva esa frase donde aparece.
- Se usa "we" donde el español usa "vemos", "demostramos", etc.
- Términos: cuerpo → field; anillo → ring; dominio de integridad → integral domain; dominio de ideales principales → principal ideal domain; dominio euclidiano → Euclidean domain; ideal → ideal; módulo (algebraico) → module; módulo n (aritmética) → modulo n; grupo cociente → quotient group; clase lateral → coset; subgrupo normal → normal subgroup; anillo con división → division ring; cuerpo de descomposición → splitting field; extensión → extension; grado → degree; polinomio mínimo → minimal polynomial; raíz primitiva → primitive root; resto → remainder; máximo común divisor → greatest common divisor (gcd); mínimo común múltiplo → least common multiple (lcm); coprimos → coprime; regla y compás → straightedge and compass; sucesión exacta → exact sequence; funtor → functor; carácter → character; representación → representation; demostración → proof; llamadas "Teorema" → Theorem.
- En fórmulas, `\mathrm{mcd}` → `\gcd` y `\mathrm{mcm}` → `\operatorname{lcm}`, y en el texto "mcd" → "gcd".
- Los nombres de los colores en los pies de figura se traducen: naranjo → orange, azul → blue, verde → green, morado → purple, turquesa → turquoise, rojo → red, gris → gray.

## Al terminar un archivo

- La ruta es la de `traduccion/paginas.tsv`, dentro de `content-en/`.
- El frontmatter queda igual en forma: `---`, `description: "..."` (y `title:` en los índices), `---`.
