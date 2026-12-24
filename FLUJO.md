# Flujo de trabajo de la guía

Este archivo no se publica en el sitio (Quartz solo publica `content/` y `content-en/`). Describe cómo se escriben, revisan y publican los artículos, y el estado de cada uno. Claude lo actualiza en cada cambio que propone.

## Cómo llega un cambio al sitio

1. **Se propone en una rama.** Claude (o tú) escribe o revisa artículos en una rama aparte y abre un *pull request* hacia `main`. La descripción del pull request reemplaza a las notas «Revisión –» y «Figuras –» de `private/Ediciones pendientes`: trae la lista de cambios, con los matemáticos marcados con ⚠️.
2. **Se verifica solo.** La acción «Verificar contenido» revisa cada pull request: enlaces `[[…]]` a páginas que no existen, imágenes `![[…]]` que faltan, tipos de llamada desconocidos, signos `$` sin cerrar, fórmulas que KaTeX no compila y que el sitio se construya. Si algo falla, el pull request muestra una cruz roja.
3. **Tú decides.** Lees el pull request y, si te parece, lo fusionas (se puede desde la app de GitHub en el teléfono). Si quieres cambios, basta un comentario en el pull request o un mensaje en el chat.
4. **Se publica solo.** Al fusionar, la acción «Deploy Quartz site to GitHub Pages» construye y publica el sitio.
5. **Tu bóveda se actualiza.** El próximo `npx quartz sync` en tu computador trae los cambios a la bóveda de Obsidian. Conviene hacerlo **antes** de editar en Obsidian, para no chocar con lo que ya se fusionó.

## Figuras

Las figuras nuevas se generan con los scripts de `figuras/`, que usan el mismo estilo que las publicadas (`figuras/estilo.py`). Para ajustar una figura basta cambiar su script y volver a correrlo, en vez de rehacerla a mano.

Las figuras no llevan palabras, solo fórmulas, letras, números y símbolos, para que sirvan igual en español y en inglés. Lo que haga falta explicar va en el pie de imagen y en el texto alternativo.

## Versión en inglés

El sitio se publica en dos idiomas: en español en la raíz y en inglés bajo `/en/`. Cada página enlaza a su traducción con el botón «English» o «Español» de la barra izquierda, y los buscadores ven los pares por los enlaces `hreflang` y el mapa del sitio.

- **Dónde está:** `content-en/` tiene la misma estructura que `content/`, con nombres en inglés. La tabla `traduccion/paginas.tsv` dice qué archivo en inglés corresponde a cada uno en español, y `traduccion/glosario.tsv` cómo se traduce el título de cada teorema.
- **Cómo se traduce:** con las reglas de `traduccion/GUIA.md`. Las figuras no se duplican: el build en inglés usa las de `content/`.
- **Al cambiar un artículo en español:** se cambia también su par en inglés, en el mismo pull request. Un artículo nuevo agrega su fila a `traduccion/paginas.tsv`, y un teorema nuevo la suya a `traduccion/glosario.tsv`.
- **Se verifica solo:** «Verificar contenido» compara cada página en inglés con su original (mismas llamadas, fórmulas, figuras, enlaces y encabezados) y construye los dos idiomas.
- **Construir en el computador:** `bash scripts/construir.sh` arma el sitio completo en `public/`. Para ver solo el inglés: `GUIA_IDIOMA=en npx quartz build -d content-en --serve` (sin figuras: esas se copian al armar el sitio completo).

## Estado de los artículos

☑ revisado y aprobado, ⧗ en un pull request abierto, ☐ pendiente.

Desde el pull request 51, los artículos de Presentaciones de Grupos y Estructura de Grupos, Grupos resolubles y Clases de conjugación del grupo simétrico están en Teoría de Grupos; los de Anillos no Conmutativos y Cuerpo de fracciones, en Teoría de Anillos. Sus filas siguen abajo con el mismo nombre.

| Artículo | Texto | Figuras | Notas |
| --- | :---: | :---: | --- |
| Portada | ☑ | ☑ | Revisión de texto (#15, 2026-12-23). |
| Lógica proposicional (índice) | ☑ | ☑ | Sección nueva, antes de Relaciones. Basada en tus apuntes «Lógica proposicional» (PDF), con correcciones y artículos agregados. |
| Introducción a la lógica proposicional | ☑ | ☑ | Lenguaje, tablas de verdad y axiomas, como pediste. Las casillas V y F se pintan de verde y rojo en el sitio. |
| Teoremas básicos de la lógica | ☑ | — | Tus teoremas, demostrados desde los axiomas. Se corrigió la unicidad del complemento. |
| Los dieciséis conectivos | ☑ | ☑ | Nuevo: NAND, NOR, XOR, forma normal disyuntiva y conjuntos completos. |
| Cuantificadores | ☑ | — | Nuevo. |
| Métodos de demostración | ☑ | — | Nuevo, con enlaces a las demostraciones de la guía que usa cada método. |
| Álgebra de Boole | ☑ | ☑ | Tus apuntes de Boole y conjuntos, completados con la inclusión. |
| Relaciones (índice) | ☑ | ☑ | Revisión de texto (#15): se agrega la definición de relación binaria. |
| Conjuntos | ☑ | ☑ | Pertenencia, subconjuntos, doble inclusión, operaciones (figura de Venn), De Morgan, producto cartesiano, partes. |
| Relaciones de equivalencia | ☑ | ☑ | |
| Particiones | ☑ | ☑ | El texto de sus figuras es algo más chico que el de las demás. |
| Relaciones de orden | ☑ | ☑ | Completado (#16, 2026-12-23), con diagramas de Hasse. |
| Elementos maximales y cadenas | ☑ | ☑ | Maximal y máximo, cotas superiores, cadenas, todo orden finito tiene maximales (figura). |
| Lema de Zorn | ☑ | ☑ | Enunciado como axioma, receta de uso, existencia de ideales maximales (figura) y de bases. |
| Relaciones de tolerancia | ☑ | ☑ | Escrito (#25): bloques, cuándo una tolerancia es equivalencia y clausura transitiva. |
| Funciones | ☑ | ☑ | Funciones como relaciones (figura), inyectiva, sobreyectiva, biyectiva, composición, inversa. |
| Conjuntos numerables | ☑ | ☑ | Equipotencia, Z, N×N por diagonales (figura), uniones numerables, Q numerable, diagonal de Cantor. |
| Aritmética de los enteros (índice) | ⧗ | ⧗ | Sección nueva de Fundamentos, después de Relaciones. Figura del rectángulo de Euclides. |
| Divisibilidad y división con resto | ⧗ | ⧗ | Reglas de divisibilidad, buen orden, división con resto con demostración (figura de la recta), casos por resto. |
| Máximo común divisor | ⧗ | ⧗ | Algoritmo de Euclides (figura del rectángulo 42×30), Bézout por buen orden, coeficientes hacia atrás, lema de Euclides, mcm. |
| Números primos y factorización | ⧗ | ⧗ | Divisor primo ≤ √n, criba (figura hasta 100), infinitud, lema de Euclides para primos, teorema fundamental, divisores, mcd por exponentes. |
| Congruencias | ⧗ | — | Mismo resto, suma y producto, potencias, regla del 9, inversos por Bézout, ax ≡ b, chino para dos módulos. |
| Teoría de Grupos (índice) | ☑ | ☑ | Revisión de texto (#15). |
| Introducción | ☑ | ☑ | |
| Definiciones de grupo | ☑ | ☑ | Revisión de texto (#15). |
| Propiedades básicas | ☑ | ☑ | Revisión de texto (#15). |
| Grupo diedral | ☑ | ☑ | Revisión de texto (#15). |
| Grupo simétrico | ☑ | ☑ | |
| Grupo aditivo de enteros mod n | ☑ | ☑ | Escrito (#16). |
| Biyectividad del producto y orden | ☑ | ☑ | Escrito (#16). |
| Tablas de Cayley | ☑ | ☑ | Escrito (#16). |
| Subgrupos | ☑ | ☑ | Escrito (#18), con diagramas de subgrupos de $\mathbb{Z}_{12}$ y $D_3$. |
| Grupos cíclicos | ☑ | ☑ | Escrito (#18). |
| Clases laterales y teorema de Lagrange | ☑ | ☑ | Escrito (#18). |
| Teoremas de Fermat y Euler | ⧗ | ⧗ | Producto en Z_n, grupo de unidades, φ, tablas de Z_8^× y Z_10^× (figura), Euler y Fermat por Lagrange, test de primalidad, fórmula de φ. |
| Homomorfismos e isomorfismos | ☑ | ☑ | Escrito (#18), con la clasificación de los grupos cíclicos. |
| Teorema de Cayley | ☑ | ☑ | Escrito (#19). |
| Subgrupos normales y grupos cociente | ☑ | ☑ | Escrito (#19). Muestra que $\mathbb{Z}_n=\mathbb{Z}/n\mathbb{Z}$. |
| Primer teorema de isomorfía | ☑ | ☑ | Escrito (#19), con $\mathbb{R}/\mathbb{Z} \cong S^1$. |
| Producto directo de grupos | ☑ | ☑ | Escrito (#19). |
| Segundo y tercer teoremas de isomorfía | ☑ | ☑ | Escrito (#20), con el diamante de $4\mathbb{Z}$ y $6\mathbb{Z}$. |
| Signo de una permutación y grupo alternante | ☑ | ☑ | Escrito (#20). Demuestra que $A_4$ no tiene subgrupos de orden $6$. |
| Acciones de grupo y teorema órbita-estabilizador | ☑ | ☑ | Escrito (#20), con las órbitas del cuadrado. |
| Lema de Burnside | ☑ | ☑ | Collares de 4 cuentas a mano (figura), demostración por doble conteo, collares con 3 colores, pulseras con $D_4$. |
| Contar coloraciones | ☑ | ☑ | $k^{\mathrm{cic}(g)}$ coloraciones fijas, collares de $n$ cuentas con mcd y Fermat, caras del cubo (figura de ejes), cantidad fija de cada color. |
| Ecuación de clases y centro de un grupo | ☑ | ☑ | Escrito (#21). Incluye los puntos fijos de un $p$-grupo y los grupos de orden $p^2$. |
| Teorema de Cauchy | ☑ | ☑ | Escrito (#21), con la demostración de los collares. |
| Teoremas de Sylow | ☑ | ☑ | Escrito (#21), con $A_4$ y los grupos de orden $15$. |
| Automorfismos internos | ☑ | ☑ | Conjugación, Inn(G) ≅ G/Z(G), Inn normal en Aut, Aut del grupo de Klein (figura), S_3 y D_4. |
| Subgrupos característicos | ☑ | ☑ | Característico ⇒ normal, ejemplos, normal de normal no es normal en D_4 (figura), característico de normal. |
| Grupos simples | ☑ | ☑ | Escrito (#23). Demuestra que $A_5$ es simple. |
| Grupos abelianos finitos | ☑ | ☑ | Escrito (#23), con el teorema fundamental demostrado. |
| Grupos de orden pequeño | ☑ | ☑ | Escrito (#23): lista hasta orden $10$, con $Q_8$. |
| Teoría de Anillos (índice) | ☑ | — | Sección nueva (#26), después de Teoría de Grupos. |
| Definición de anillo | ☑ | — | Anillos con uno, ejemplos, reglas de los signos y grupo de unidades. |
| Dominios de integridad y cuerpos | ☑ | ☑ | $\mathbb{Z}_n$ es cuerpo si y solo si $n$ es primo, con las tablas de $\mathbb{Z}_5$ y $\mathbb{Z}_6$. |
| Subanillos e ideales | ☑ | ☑ | Ideales de $\mathbb{Z}$ y de $\mathbb{Z}_{12}$; un anillo es cuerpo si solo tiene los ideales triviales. |
| Anillos cociente | ☑ | — | $\mathbb{Z}/n\mathbb{Z}=\mathbb{Z}_n$ como anillo, con la regla de los nueves. |
| Homomorfismos de anillos | ☑ | — | Primer teorema de isomorfía para anillos. |
| Ideales primos y maximales | ☑ | ☑ | Cocientes que son dominios o cuerpos. |
| Anillos de polinomios | ☑ | — | División con resto, teorema del factor, cantidad de raíces y $\mathbb{C}=\mathbb{R}[x]/\langle x^2+1 \rangle$. |
| Teorema chino del resto | ☑ | ☑ | Como isomorfismo de anillos, con sistemas de congruencias y unidades. |
| Polinomios simétricos | ☑ | ☑ | Vieta, orden lexicográfico, teorema fundamental con algoritmo y ejemplo $x^3+y^3+z^3$, figura de los monomios de grado 3. |
| Series de potencias formales | ☑ | ☑ | Unidades, serie geométrica y Fibonacci, forma x^m·u, ideales de las series sobre un cuerpo (figura). |
| Divisibilidad en un dominio | ☑ | — | Asociados, irreducibles y primos, con $6$ factorizado de dos maneras en $\mathbb{Z}[\sqrt{-5}]$. |
| Dominios euclidianos | ☑ | ☑ | $\mathbb{Z}$, $K[x]$ y $\mathbb{Z}[i]$, con el algoritmo de Euclides. |
| Dominios de ideales principales | ☑ | — | Máximo común divisor e identidad de Bézout demostrada; $\mathbb{Z}[x]$ no es DIP. |
| Factorización única | ☑ | — | Todo DIP es DFU; teorema fundamental de la aritmética. |
| Enteros de Gauss | ☑ | ☑ | Teorema de Fermat de las sumas de dos cuadrados y clasificación de los primos de Gauss. |
| Polinomios irreducibles | ☑ | ☑ | Lema de Gauss, criterio de Eisenstein y el cuerpo de cuatro elementos. |
| Anillos de matrices | ☑ | ☑ | Unidades matriciales, nilpotentes, inverso por un solo lado con sucesiones, centro de $M_n(K)$. |
| Anillos con división y cuaterniones | ☑ | ☑ | $\mathbb{H}$ como matrices complejas, norma, $q^2=-1$ con infinitas soluciones. |
| Ideales por un lado | ☑ | — | Ideales por la izquierda, derecha y bilaterales; cociente; $M_n(K)$ simple. |
| Teorema de Wedderburn | ☑ | — | Demostración de Witt con la ecuación de clases y los polinomios ciclotómicos. |
| Teoría de Cuerpos (índice) | ☑ | ☑ | Sección nueva (#29). Se sostiene sola: parte desde la definición de cuerpo y repite en corto, con enlaces, lo que ya está en anillos. |
| Definición de cuerpo | ☑ | — | Axiomas, $\mathbb{Z}_p$, primeras propiedades. |
| Subcuerpos y homomorfismos de cuerpos | ☑ | — | $\mathbb{Q}(\sqrt{2})$ y conjugación. |
| Característica y cuerpo primo | ☑ | — | Incluye el homomorfismo de Frobenius. |
| Espacios vectoriales sobre un cuerpo | ☑ | ☑ | Lema del intercambio y dimensión, demostrados. |
| Polinomios sobre un cuerpo | ☑ | — | Resumen corto de anillos, con la combinación que da uno. |
| Extensiones y grado | ☑ | — | |
| Elementos algebraicos y polinomio mínimo | ☑ | — | Base de $K(\alpha)$ y $\mathbb{Q}(\sqrt[3]{2})$. |
| Ley de la torre | ☑ | ☑ | $\mathbb{Q}(\sqrt{2},\sqrt{3})$ de grado $4$. |
| Construcciones con regla y compás | ☑ | ☑ | Duplicar el cubo y trisecar $60°$, imposibles. |
| Cuerpos finitos | ☑ | ☑ | Tamaño $p^n$, $\mathbb{F}_8$, $\mathbb{F}_9$ y grupo multiplicativo cíclico. |
| Existencia y unicidad de los cuerpos finitos | ☑ | — | Un cuerpo donde un polinomio se factoriza, raíces de $x^q-x$ forman un cuerpo y son distintas, existencia y unicidad. |
| Polinomios irreducibles sobre cuerpos finitos | ☑ | ☑ | Factorización de $x^{p^n}-x$, conteo $\sum d N_d=p^n$, hay irreducibles de todo grado; figura de $\mathbb{F}_{16}$. |
| Los números algebraicos | ☑ | ☑ | Sumas y productos con la ley de la torre, $\overline{\mathbb{Q}}$ cuerpo de grado infinito (figura), algebraico sobre algebraicos, algebraicamente cerrado. |
| Números trascendentes | ☑ | ☑ | $\overline{\mathbb{Q}}$ numerable, diagonal de Cantor, teorema de Liouville, $L=\sum 10^{-k!}$ (figura). |
| Teorema fundamental del álgebra | ☑ | ☑ | Demostración de d'Alembert y Argand: crecimiento, mínimo, lema de d'Alembert (figura). |
| Polinomios con coeficientes reales | ☑ | ☑ | Raíces conjugadas (figura), irreducibles reales, factorización real, grado impar. |
| Teoría de Galois (índice) | ☑ | ☑ | Sección nueva (#30). Todos los cuerpos son subcuerpos de $\mathbb{C}$. |
| Automorfismos de cuerpos | ☑ | — | |
| Cuerpo de descomposición | ☑ | ☑ | Incluye que los irreducibles no tienen raíces repetidas. |
| Homomorfismos hacia los complejos | ☑ | — | Hay exactamente $[L:K]$ homomorfismos en $\mathbb{C}$. |
| Teorema del elemento primitivo | ☑ | — | |
| Extensiones de Galois | ☑ | — | Caracterización y teorema de Artin. |
| Teorema fundamental de Galois | ☑ | ☑ | Con $\mathbb{Q}(\sqrt{2},\sqrt{3})$ y el grupo de Klein. |
| El grupo de Galois de x³-2 | ☑ | ☑ | $S_3$ y sus seis cuerpos intermedios. |
| El discriminante | ☑ | ☑ | $\Delta\in K$, $\sigma(\delta)=\mathrm{sgn}\,\delta$, $G\le A_n$ ssi $\delta\in K$, cúbica $-4p^3-27q^2$, $A_3$ o $S_3$, signo y raíces reales (figura). |
| Grupos resolubles | ☑ | — | $S_n$ no es resoluble para $n \geq 5$. |
| Resolubilidad por radicales | ☑ | ☑ | Teorema de Galois (una dirección) y $x^5-6x+3$ con grupo $S_5$. |
| Extensiones ciclotómicas | ☑ | ☑ | $\mathrm{Gal}\cong\mathbb{Z}_n^\times$; $\Phi_p$ irreducible demostrado, $\Phi_n$ en general sin demostrar; $\mathbb{Q}(\zeta_5)$ con figura y $\mathbb{Q}(\zeta_8)$. |
| Polígonos regulares construibles | ☑ | — | Gauss-Wantzel completo salvo la irreducibilidad de $\Phi_n$; primos de Fermat; fórmula del 17-ágono. |
| El automorfismo de Frobenius | ☑ | ☑ | $\mathrm{Aut}(\mathbb{F}_{p^n})\cong\mathbb{Z}_n$, subcuerpos uno por divisor, correspondencia con figura de $\mathbb{F}_{p^{12}}$. |
| Teoría de Módulos (índice) | ☑ | ☑ | Sección nueva (#31). Se sostiene sola; todos los anillos son conmutativos. |
| Definición de módulo | ☑ | — | Espacios vectoriales, grupos abelianos, ideales y el $K[x]$-módulo de un operador; torsión. |
| Submódulos y cocientes de módulos | ☑ | — | Criterio del submódulo, generadores y $\mathbb{Q}$ no finitamente generado. |
| Homomorfismos de módulos | ☑ | — | Primer teorema de isomorfía y módulos cíclicos como cocientes de $R$. |
| Sumas directas y módulos libres | ☑ | — | Bases, presentación de un módulo y la invariancia del rango. |
| Forma normal de Smith | ☑ | — | Operaciones elementales y diagonal $d_1 \mid d_2 \mid \cdots$ sobre un dominio euclidiano. |
| Teorema de estructura de módulos | ☑ | ☑ | $R^r \oplus R/\langle d_1 \rangle \oplus \cdots$, con la red de $\mathbb{Z}^2/N \cong \mathbb{Z}_5$. |
| Grupos abelianos finitamente generados | ☑ | — | Factores invariantes, divisores elementales y un cálculo con Smith. |
| Matrices y formas canónicas | ☑ | — | Forma canónica racional y forma de Jordan. |
| Factores invariantes de una matriz | ☑ | — | $V_T \cong K[x]^n/\mathrm{col}(xI-A)$ con demostración, Smith de $xI-A$, $\chi_A=\prod d_i$, Cayley-Hamilton, semejanza; ejemplo de la matriz de unos. |
| Cálculo de la forma de Jordan | ☑ | ☑ | Divisores elementales, $r_k-r_{k-1}$ bloques de tamaño $\ge k$ (figura de cadenas), base de Jordan de un $4\times 4$, potencias y recurrencia con raíz doble. |
| Módulos noetherianos | ⧗ | ⧗ | Correspondencia, cadena ascendente, por partes, sumas, f.g. sobre noetheriano; artinianos y grupo de Prüfer (figura de cadenas). |
| Módulos semisimples | ⧗ | ⧗ | Simples = R/m, homomorfismos entre simples, ley modular, caracterización (noetheriano), Z_n semisimple ⟺ libre de cuadrados (figura de retículos), Maschke. |
| Álgebra Homológica (índice) | ☑ | ☑ | Sección nueva, en el nivel avanzado. Figuras en figuras/homologica.py. |
| Sucesiones exactas | ☑ | ☑ | Exactitud, sucesiones cortas, $\mathbb{Z}_4$ y $\mathbb{Z}_2 \times \mathbb{Z}_2$ con las mismas piezas. |
| Sucesiones exactas que se parten | ☑ | — | Lema de partición; las que terminan en un libre se parten. |
| Funtores Hom | ☑ | — | Exactitud a la izquierda de $\mathrm{Hom}(M,-)$ y $\mathrm{Hom}(-,N)$, con contraejemplos a la derecha. |
| Módulos proyectivos | ☑ | ☑ | Levantamiento, sumandos de libres, $\{0,3\}$ proyectivo no libre sobre $\mathbb{Z}_6$. |
| Resoluciones proyectivas | ☑ | ☑ | Complejos, homología (con figura), resoluciones de $\mathbb{Z}_n$ y de $\mathbb{Z}_2$ sobre $\mathbb{Z}_4$. |
| Los funtores Ext | ☑ | — | $\mathrm{Ext}^0=\mathrm{Hom}$, $\mathrm{Ext}^1(\mathbb{Z}_n,B)=B/nB$, si $\mathrm{Ext}^1=0$ todo se parte. Independencia de la resolución sin demostrar. |
| Producto tensorial | ☑ | — | Construcción, propiedad universal, $\mathbb{Z}_m \otimes \mathbb{Z}_n$, exactitud a la derecha demostrada. |
| Los funtores Tor | ☑ | — | $\mathrm{Tor}_1(\mathbb{Z}_n,B)$ es la $n$-torsión; módulos planos; $\mathbb{Q}$ plano (sin demostrar) y no proyectivo. |
| Módulos inyectivos | ☑ | — | Extensión, sucesiones que empiezan en un inyectivo se parten, inyectivo ⇒ divisible; criterio de Baer sin demostrar. |
| Grupos divisibles | ☑ | ☑ | $\mathbb{Q}$, $\mathbb{Q}/\mathbb{Z}$ y Prüfer (con figura), inmersión en un divisible. |
| El lema de la serpiente | ☑ | ☑ | Conúcleos, conexión, demostración, lema de los cinco corto, multiplicación por n (figura). |
| La sucesión exacta larga de homología | ☑ | ☑ | Homomorfismos de complejos, demostración con dos serpientes, ejemplo, Ext y Tor (figura). |
| Teoría de Representaciones (índice) | ☑ | ☑ | Sección nueva (#32). Grupos finitos y espacios de dimensión finita sobre $\mathbb{C}$. |
| Definición de representación | ☑ | ☑ | Trivial, signo, permutación, regular y triángulo; equivalencia y $\mathbb{C}[G]$-módulos. |
| Subrepresentaciones y teorema de Maschke | ☑ | — | Complemento invariante por promedio. |
| Lema de Schur | ☑ | — | Irreducibles de grupos abelianos y de $\mathbb{Z}_n$. |
| Caracteres | ☑ | — | Diagonalización con interpolación de Lagrange y los caracteres de $S_3$. |
| Relaciones de ortogonalidad | ☑ | — | Multiplicidades y criterio de irreducibilidad. |
| La representación regular | ☑ | — | $\sum d_i^2=\lvert G \rvert$. |
| Tablas de caracteres | ☑ | ☑ | Irreducibles = clases; tablas de $\mathbb{Z}_3$, $S_3$, $D_4$ y $Q_8$. |
| Clases de conjugación del grupo simétrico | ☑ | ☑ | Conjugar renombra; clases por tipo de ciclos; tamaños; diagramas de Young de 4. |
| La tabla de caracteres de S4 | ☑ | ☑ | Las cinco irreducibles, con $S_4 \to S_3$ por las particiones en pares; tabla con colores. |
| Diagramas de Young | ☑ | ☑ | Correspondencia y fórmula de los ganchos enunciadas sin demostración, comprobadas en $S_3$, $S_4$ y $S_5$. |
| La tabla de caracteres de A4 | ☑ | ☑ | Clases, tres de grado 1 por A4/V, la de grado 3 (figura del tetraedro), valores no reales. |
| La tabla de caracteres de A5 | ☑ | ☑ | Una sola de grado 1, grado 4 por permutación, grado 3 por el icosaedro (figura) y un automorfismo externo, grado 5 por la regular. |
| Representaciones inducidas | ☑ | — | Construcción, fórmula del carácter, reciprocidad de Frobenius, $S_3$ desde $\mathbb{Z}_3$. |
| El grupo dual | ☑ | ☑ | Tablas de $\mathbb{Z}_4$ (figura de flechas) y $\mathbb{Z}_2^2$, $\widehat G$ grupo, $\widehat G\cong G$, ortogonalidad de filas y columnas, caracteres módulo 5 y Dirichlet. |
| La transformada de Fourier finita | ☑ | ☑ | Definición, inversión, convolución, polinomios mod $x^n-1$, circulantes, ciclo $C_6$ (figura), Parseval. |
| Representaciones de los grupos diedrales | ☑ | ☑ | Grado 1 según la paridad, ρ_k de grado 2 (figura del pentágono), todas las irreducibles, tabla de D_5 con φ. |
| Producto tensorial de representaciones | ☑ | ☑ | Producto de Kronecker (figura), carácter producto, tensorizar por grado 1, S_3 y D_4. |
| Álgebra Conmutativa (índice) | ☑ | ☑ | Sección nueva (#33). Anillos conmutativos con uno; puntos en $\mathbb{C}^n$. |
| Anillos noetherianos | ☑ | — | Cadena ascendente, elementos maximales y existencia de ideales maximales sin Zorn. |
| Teorema de la base de Hilbert | ☑ | — | $R$ noetheriano implica $R[x]$ noetheriano. |
| Conjuntos algebraicos | ☑ | ☑ | $V$, $I$ y radicales. |
| Teorema de los ceros de Hilbert | ☑ | — | Forma débil por el argumento de dimensión numerable; forma fuerte con la variable extra. |
| Componentes irreducibles | ☑ | — | Irreducibles y primos; descomposición finita y única. |
| Cuerpo de fracciones | ☑ | — | Construcción, propiedad universal, $K(x)$, $\mathbb{Q}(i)$; falla en $\mathbb{Z}_6$. |
| Localización | ☑ | — | $D[1/f]$, $D_P$, $\mathbb{Z}_{(p)}$; localizar conserva noetheriano. |
| Anillos locales y lema de Nakayama | ☑ | — | Caracterización (Zorn sin demostrar para el caso general), $D_P$ local, Nakayama y generadores mínimos. |
| Elementos enteros | ☑ | ☑ | Definición y ejemplos, criterio de los módulos con la adjunta, clausura entera, cúspide $K[t^2,t^3]$ (figura). |
| Anillos íntegramente cerrados | ☑ | ☑ | DFU ⇒ íntegramente cerrado, $\mathbb{Z}[\sqrt{-3}]$ y $4=2·2$ (figura), entero sobre enteros, clausura entera íntegramente cerrada. |
| Teoría de Categorías (índice) | ☑ | ☑ | Sección nueva (#34). Ejemplos tomados de las secciones anteriores. |
| Definición de categoría | ☑ | — | Set, Grp, Ring, módulos, conjuntos ordenados y grupos como categorías; isomorfismos. |
| Funtores | ☑ | — | Olvido, unidades, $GL_n$, abelianizado, representaciones; contravariantes: dual y Galois. |
| Transformaciones naturales | ☑ | ☑ | Determinante, abelianizado y doble dual. |
| Productos y coproductos | ☑ | ☑ | Propiedad universal y unicidad; mcd y mcm; suma directa; producto libre. |
| Objetos iniciales y terminales | ☑ | ☑ | Definición (figura), ejemplos en Set, Grp, Ring y órdenes, unicidad, el producto como terminal. |
| Monomorfismos y epimorfismos | ☑ | ☑ | Definición (figura), Set y módulos, Z→Q epi en Ring, monos y epis que se parten. |
| Objetos libres y adjunciones | ☑ | — | Módulos libres, polinomios, grupos libres; lo libre es adjunto del olvido. |
| Lema de Yoneda | ☑ | — | Representables (olvido de grupos y anillos, $\mathbb{Z}_n$), demostración completa, objetos con los mismos Hom. |
| Límites y colímites | ☑ | ☑ | Conos, producto, terminal, igualador, núcleo, pullback (figura), y los duales. |
| Los adjuntos preservan límites | ☑ | ☑ | Demostración general, olvido y productos, libre y producto libre, olvido de $\mathbf{Ab}$ sin adjunto derecho (figura). |
| Equivalencias de categorías | ☑ | ☑ | $\mathbf{Vect}_{\mathrm{fd}} \simeq \mathbf{Mat}$ (figura), criterio pleno, fiel y esencialmente sobreyectivo con demostración. |
| Teoría Algebraica de Números (índice) | ☑ | ☑ | Sección nueva, en el nivel avanzado. |
| Enteros algebraicos | ☑ | — | Criterio del módulo; forman un anillo. |
| Cuerpos cuadráticos | ☑ | ☑ | Norma, traza y anillo de enteros según $d$ módulo $4$. |
| Unidades y factorización | ☑ | — | Unidades imaginarias, Pell y $6$ en $\mathbb{Z}[\sqrt{-5}]$. |
| Ideales y norma | ☑ | — | Índice finito, norma de un principal con la forma de Smith, primos maximales. |
| Factorización de ideales | ☑ | — | $\langle 6 \rangle=P^2QQ'$, Dedekind y grupo de clases (enunciados). |
| Residuos cuadráticos | ☑ | ☑ | Mitad son residuos, Legendre, criterio de Euler, $(-1/p)$; figura módulo 11. |
| Reciprocidad cuadrática | ☑ | ☑ | Lema de Gauss, regla del 2, demostración de Eisenstein con figura de la red. |
| Primos en anillos cuadráticos | ☑ | — | Inerte, se parte, se ramifica en $\mathbb{Z}[\sqrt d]$; $\mathbb{Z}[i]$ y $\mathbb{Z}[\sqrt{-5}]$. |
| La ecuación de Pell | ☑ | ☑ | $d=2$ con figura de la hipérbola, aproximación de Dirichlet, existencia con el palomar, soluciones = potencias de la fundamental, tabla. |
| El número de clases es finito | ☑ | ☑ | Elemento de norma $\le M·N(I)$ (palomar, con figura), $I\bar I=\langle N(I)\rangle$ sin demostración, cota de clases, $h=1$ para $\mathbb{Z}[\sqrt{-2}]$ y $h=2$ para $\mathbb{Z}[\sqrt{-5}]$. |
| Raíces primitivas | ☑ | ☑ | Existencia y cantidad, criterio, índices, ecuaciones x^k ≡ a (figura), Diffie-Hellman. |
| El grupo de unidades módulo n | ☑ | ☑ | Teorema chino, potencias de primo impar cíclicas, potencias de 2 (figura), cuándo hay raíces primitivas. |
| Sumas de dos cuadrados | ⧗ | ⧗ | Repaso de Z[i], exponentes pares de primos 3 mod 4, r₂(n)=4∏(e+1) (figura de círculos 21, 25, 65). |
| Teorema de los cuatro cuadrados | ⧗ | ⧗ | Repaso de cuaterniones, identidad de Euler, x²+y²+1 ≡ 0 por palomar, descenso par e impar con ejemplos 7 y 17, tres cuadrados enunciado (figura de 1 a 48). |
| Grupos libres | ☑ | ☑ | Palabras reducidas, asociatividad con la acción sobre las palabras, propiedad universal; figura del árbol de $F_2$. |
| Generadores y relaciones | ☑ | — | Subgrupo normal generado, teorema de von Dyck, presentaciones de $\mathbb{Z}_n$, $\mathbb{Z}^2$ y $D_n$. |
| Grafos de Cayley | ☑ | ☑ | Relaciones como caminos cerrados; figuras de $D_4$ y $\mathbb{Z}^2$. |
| Trabajar con presentaciones | ☑ | — | Presentación de $Q_8$, un grupo trivial disfrazado, contar homomorfismos y el problema de la palabra. |
| Productos semidirectos | ☑ | — | Interno y externo, $\mathrm{Aut}(\mathbb{Z}_n)$, $D_n$ y orden $21$. |
| Grupos de orden pq | ☑ | — | Clasificación completa; criterio de cambiar la acción por un automorfismo. |
| Grupos de orden 12 | ☑ | — | Los cinco grupos, con $n_3=4 \Rightarrow A_4$. |
| Series de composición y teorema de Jordan-Hölder | ☑ | ☑ | Existencia, demostración completa, resolubles = factores $\mathbb{Z}_p$. |
| Grupos nilpotentes | ☑ | ☑ | Serie central ascendente, $p$-grupos, productos, nilpotente ⇒ resoluble; caracterización por Sylow sin demostrar. |

## Próximos pasos

Las diez secciones están publicadas (las últimas, #30 a #34), y Teoría Algebraica de Números está en un pull request abierto. Desde el 24 de diciembre la portada agrupa las secciones en tres niveles: Fundamentos (lógica y relaciones), Álgebra abstracta (grupos, anillos, cuerpos y Galois) y Álgebra abstracta avanzada (módulos, representaciones, álgebra conmutativa, categorías y lo que venga). Cada sección nueva se agrega al nivel que le corresponde, con una línea de descripción. Desde el 24 de diciembre pediste que Claude siga avanzando sección tras sección hasta dejar cada pull request listo, sin esperar tu visto bueno al plan; la fusión sigue siendo tuya. Regla que pediste para las secciones nuevas: cada una se sostiene sola, partiendo desde las definiciones, y lo que repite de otra sección va en versión corta con enlaces.

Las fechas de escritura de los artículos están ocultas desde #22.

Desde el 24 de diciembre, cuando una parte de una sección (o un artículo de un índice sin partes) se apoya mucho en una sección que viene más adelante, su título lleva al lado una cursiva que empieza con "Recomendación:", con enlaces, por ejemplo `### Parte 3: Estructura *Recomendación: volver después de [[Relaciones/index|Relaciones]] y [[Teoría de Grupos/index|Teoría de Grupos]]*`. Quartz la muestra pequeña y en gris, y la quita del índice de la barra lateral. Hoy la llevan: Lógica, Parte 3; Relaciones, Lema de Zorn; Teoría de Anillos, Parte 5; Álgebra Conmutativa, Parte 4.

Los artículos y los índices no llevan notas sobre su propia estructura: nada de "la sección se sostiene sola", "lo repetimos en corto", "usamos tal artículo" ni encabezados como "Lo que se usa" (el repaso de definiciones previas va bajo "Repaso"). Las convenciones matemáticas, como "todos los anillos son conmutativos", sí se mantienen.

Otra idea pendiente de Central: rehacer las figuras de Particiones con el tamaño de letra de las demás. El índice de cada artículo en la barra lateral ya está publicado desde el 21 de noviembre (IndiceEnExplorador en quartz.ts).
