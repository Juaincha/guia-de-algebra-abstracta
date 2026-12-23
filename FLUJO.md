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
| Segundo y tercer teoremas de isomorfía | ⧗ | ⧗ | En el pull request de la tercera tanda, con el diamante de $4\mathbb{Z}$ y $6\mathbb{Z}$. |
| Signo de una permutación y grupo alternante | ⧗ | ⧗ | En el pull request de la tercera tanda. Demuestra que $A_4$ no tiene subgrupos de orden $6$. |
| Acciones de grupo y teorema órbita-estabilizador | ⧗ | ⧗ | En el pull request de la tercera tanda, con las órbitas del cuadrado. |

## Próximos pasos

Ya están escritos los temas hasta el producto directo, y en la tercera tanda el signo y el grupo alternante, las acciones de grupo y los teoremas de isomorfía segundo y tercero. Siguen, en orden:

1. **Teoremas de Sylow:** el recíproco parcial de Lagrange para potencias de primos, demostrado con acciones de grupo. Incluye el teorema de Cauchy.
2. **Ecuación de clases y centro de un grupo:** la acción por conjugación, con la consecuencia de que un grupo de orden $p^2$ es abeliano.
3. **Grupos simples:** por qué $A_5$ no tiene subgrupos normales propios, ligado a las rotaciones del icosaedro.

Fuera de Teoría de Grupos quedan dos temas que la portada y el índice de Relaciones ya nombran: **lógica proposicional** y **relaciones de tolerancia**.

Otra idea pendiente de Central: rehacer las figuras de Particiones con el tamaño de letra de las demás. El índice de cada artículo en la barra lateral ya está publicado desde el 21 de noviembre (IndiceEnExplorador en quartz.ts).
