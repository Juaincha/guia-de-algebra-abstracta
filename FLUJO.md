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
| Subgrupos | ⧗ | ⧗ | Escrito en el pull request de temas nuevos, con diagramas de subgrupos de $\mathbb{Z}_{12}$ y $D_3$. |
| Grupos cíclicos | ⧗ | ⧗ | Escrito en el pull request de temas nuevos. |
| Clases laterales y teorema de Lagrange | ⧗ | ⧗ | Escrito en el pull request de temas nuevos. |
| Homomorfismos e isomorfismos | ⧗ | ⧗ | Escrito en el pull request de temas nuevos, con la clasificación de los grupos cíclicos. |

## Próximos pasos

En orden, para que cada artículo se apoye en los anteriores. Los primeros cuatro de la lista anterior (subgrupos, grupos cíclicos, Lagrange e isomorfismos) ya están escritos.

1. **Teorema de Cayley:** todo grupo es isomorfo a un grupo de permutaciones. Usa la biyectividad del producto, el grupo simétrico y los isomorfismos.
2. **Subgrupos normales y grupos cociente:** cuándo las clases laterales izquierdas y derechas coinciden, y cómo se opera con ellas. Muestra que $\mathbb{Z}_n$ es el cociente $\mathbb{Z}/n\mathbb{Z}$.
3. **Primer teorema de isomorfía:** $G/\ker \varphi \cong \mathrm{Im}\,\varphi$, con el ejemplo de $\mathbb{Z} \to \mathbb{Z}_n$.
4. **Producto directo de grupos:** $\mathbb{Z}_2 \times \mathbb{Z}_2 \cong V$ y $\mathbb{Z}_2 \times \mathbb{Z}_3 \cong \mathbb{Z}_6$.
5. **Signo de una permutación y grupo alternante:** para presentar $A_4$, el grupo de las rotaciones del tetraedro que aparece en Lagrange.
6. **Acciones de grupo y teorema órbita-estabilizador:** explica por qué el tetraedro tiene $12=4·3$ rotaciones.

Fuera de Teoría de Grupos quedan dos temas que la portada y el índice de Relaciones ya nombran: **lógica proposicional** y **relaciones de tolerancia**.

Otras ideas pendientes de Central: rehacer las figuras de Particiones con el tamaño de letra de las demás y activar el índice de cada artículo en la barra lateral.
