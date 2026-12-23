# Flujo de trabajo de la guía

Este archivo no se publica en el sitio (Quartz solo publica `content/`). Describe cómo se escriben, revisan y publican los artículos, y el estado de cada uno. Claude lo actualiza en cada cambio que propone.

## Cómo llega un cambio al sitio

1. **Se propone en una rama.** Claude (o tú) escribe o revisa artículos en una rama aparte y abre un *pull request* hacia `main`. La descripción del pull request reemplaza a las notas «Revisión –» y «Figuras –» de `private/Ediciones pendientes`: trae la lista de cambios, con los matemáticos marcados con ⚠️.
2. **Se verifica solo.** La acción «Verificar contenido» revisa cada pull request: enlaces `[[…]]` a páginas que no existen, imágenes `![[…]]` que faltan, tipos de llamada desconocidos, signos `$` sin cerrar, fórmulas que KaTeX no compila y que el sitio se construya. Si algo falla, el pull request muestra una cruz roja.
3. **Tú decides.** Lees el pull request y, si te parece, lo fusionas (se puede desde la app de GitHub en el teléfono). Si quieres cambios, basta un comentario en el pull request o un mensaje en el chat.
4. **Se publica solo.** Al fusionar, la acción «Deploy Quartz site to GitHub Pages» construye y publica el sitio.
5. **Tu bóveda se actualiza.** El próximo `npx quartz sync` en tu computador trae los cambios a la bóveda de Obsidian. Conviene hacerlo **antes** de editar en Obsidian, para no chocar con lo que ya se fusionó.

## Figuras

Las figuras nuevas se generan con los scripts de `figuras/`, que usan el mismo estilo que las publicadas (`figuras/estilo.py`). Para ajustar una figura basta cambiar su script y volver a correrlo, en vez de rehacerla a mano.

## Estado de los artículos

☑ revisado y aprobado, ⧗ en un pull request abierto, ☐ pendiente.

| Artículo | Texto | Figuras | Notas |
| --- | :---: | :---: | --- |
| Portada | ☑ | ☑ | Revisión de texto (#15, 2026-12-23). |
| Relaciones (índice) | ☑ | ☑ | Revisión de texto (#15): se agrega la definición de relación binaria. |
| Relaciones de equivalencia | ☑ | ☑ | |
| Particiones | ☑ | ☑ | El texto de sus figuras es algo más chico que el de las demás. |
| Relaciones de orden | ☑ | ☑ | Completado (#16, 2026-12-23), con diagramas de Hasse. |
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
| Homomorfismos e isomorfismos | ☑ | ☑ | Escrito (#18), con la clasificación de los grupos cíclicos. |
| Teorema de Cayley | ☑ | ☑ | Escrito (#19). |
| Subgrupos normales y grupos cociente | ☑ | ☑ | Escrito (#19). Muestra que $\mathbb{Z}_n=\mathbb{Z}/n\mathbb{Z}$. |
| Primer teorema de isomorfía | ☑ | ☑ | Escrito (#19), con $\mathbb{R}/\mathbb{Z} \cong S^1$. |
| Producto directo de grupos | ☑ | ☑ | Escrito (#19). |
| Segundo y tercer teoremas de isomorfía | ☑ | ☑ | Escrito (#20), con el diamante de $4\mathbb{Z}$ y $6\mathbb{Z}$. |
| Signo de una permutación y grupo alternante | ☑ | ☑ | Escrito (#20). Demuestra que $A_4$ no tiene subgrupos de orden $6$. |
| Acciones de grupo y teorema órbita-estabilizador | ☑ | ☑ | Escrito (#20), con las órbitas del cuadrado. |
| Ecuación de clases y centro de un grupo | ☑ | ☑ | Escrito (#21). Incluye los puntos fijos de un $p$-grupo y los grupos de orden $p^2$. |
| Teorema de Cauchy | ☑ | ☑ | Escrito (#21), con la demostración de los collares. |
| Teoremas de Sylow | ☑ | ☑ | Escrito (#21), con $A_4$ y los grupos de orden $15$. |
| Grupos simples | ⧗ | ⧗ | En el pull request de la quinta tanda. Demuestra que $A_5$ es simple. |
| Grupos abelianos finitos | ⧗ | ⧗ | En el pull request de la quinta tanda, con el teorema fundamental demostrado. |
| Grupos de orden pequeño | ⧗ | ⧗ | En el pull request de la quinta tanda: lista hasta orden $10$, con $Q_8$. |

## Próximos pasos

Con la quinta tanda, Teoría de Grupos cierra con la clasificación de los grupos simples, de los abelianos finitos y de los de orden pequeño. Lo que sigue sale de esta sección:

1. **Lógica proposicional:** la portada ya la nombra y aún no tiene sección.
2. **Relaciones de tolerancia:** el índice de Relaciones ya la nombra.
3. **Anillos:** una sección nueva, desde la definición hasta los ideales y los anillos cociente, con $\mathbb{Z}_n$ como ejemplo central.

El pull request #22 oculta las fechas de escritura de los artículos.

Otra idea pendiente de Central: rehacer las figuras de Particiones con el tamaño de letra de las demás. El índice de cada artículo en la barra lateral ya está publicado desde el 21 de noviembre (IndiceEnExplorador en quartz.ts).
