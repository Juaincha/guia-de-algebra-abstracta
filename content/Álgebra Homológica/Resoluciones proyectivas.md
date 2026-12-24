---
description: "Los complejos de módulos y su homología, que mide cuánto se aleja un complejo de ser exacto, y las resoluciones proyectivas, que aproximan un módulo por módulos proyectivos, con ejemplos sobre Z y sobre Z_4."
---
En [[Funtores Hom]] vimos que $\mathrm{Hom}$ convierte una sucesión exacta en una que solo es exacta en parte. Para medir esa falla hacen falta dos ideas. La primera es la **homología**, que mide qué tan lejos está una sucesión de ser exacta. La segunda es la **resolución proyectiva**, que reemplaza un módulo por una cadena de módulos proyectivos, sobre los que $\mathrm{Hom}$ se porta bien. Juntas dan los funtores $\mathrm{Ext}$ y $\mathrm{Tor}$.

## Complejos

>[!definicion] Definición
> Un **complejo** es una sucesión de módulos y homomorfismos
> $$
> \cdots \to C_{n+1} \xrightarrow{\ d_{n+1}\ } C_n \xrightarrow{\ d_n\ } C_{n-1} \to \cdots
> $$
> tal que $d_n \circ d_{n+1}=0$ para todo $n$. Los $d_n$ se llaman **diferenciales**.

La condición $d_n \circ d_{n+1}=0$ dice que $\mathrm{Im}\,d_{n+1} \subseteq \ker d_n$: es la mitad fácil de la exactitud. Toda sucesión exacta es un complejo, pero no al revés. Por ejemplo,
$$
0 \to \mathbb{Z} \xrightarrow{\ \cdot 2\ } \mathbb{Z} \xrightarrow{\ 0\ } \mathbb{Z} \to 0
$$
es un complejo, porque cualquier composición con $0$ da $0$, pero no es exacto en el segundo $\mathbb{Z}$: ahí el núcleo es todo $\mathbb{Z}$ y la imagen son solo los pares.

## Homología

>[!definicion] Definición
> La **homología** de un complejo en la posición $n$ es el módulo cociente
> $$
> H_n=\frac{\ker d_n}{\mathrm{Im}\,d_{n+1}}.
> $$

![[homologica-homologia.svg|Tres óvalos C n+1, C n y C n-1; dentro de C n, una región naranja grande rotulada núcleo de d n, y dentro de ella una región turquesa rotulada imagen de d n+1, a la que llegan flechas azules desde C n+1; flechas naranjas llevan el núcleo al punto 0 de C n-1|520]]

*En un complejo, la imagen que llega desde la izquierda, en turquesa, está dentro del núcleo, en naranja. La homología mide la parte naranja que no es turquesa.*

El complejo es exacto en $C_n$ si y solo si $H_n=0$. Así, la homología no solo dice si un complejo es exacto, sino también **cuánto** le falta: en el ejemplo de arriba, la homología en el segundo $\mathbb{Z}$ es $\mathbb{Z}/2\mathbb{Z} \cong \mathbb{Z}_2$, que es pequeña, porque solo faltan los impares. El nombre viene de la topología, donde la homología de ciertos complejos cuenta los agujeros de un espacio.

## Resoluciones proyectivas

>[!definicion] Definición
> Una **resolución proyectiva** de un módulo $M$ es una sucesión exacta
> $$
> \cdots \to P_2 \xrightarrow{\ d_2\ } P_1 \xrightarrow{\ d_1\ } P_0 \xrightarrow{\ \varepsilon\ } M \to 0
> $$
> en la que todos los $P_i$ son [[Módulos proyectivos]]. Si todos son libres, se llama una **resolución libre**.

La idea es aproximar $M$ por módulos que se entienden bien: $P_0$ cubre a $M$, $P_1$ cubre las relaciones que hay en $P_0$, $P_2$ las relaciones entre esas relaciones, y así. Es la misma idea que la presentación de un módulo de [[Sumas directas y módulos libres]], que ya escribía todo módulo finitamente generado como un cociente $R^n/N$, repetida una y otra vez.

>[!general] Existencia de resoluciones
>>[!teorema] Teorema
>> Todo módulo tiene una resolución libre.
>
>>[!demostracion] Demostración
>> Sea $F_0$ el módulo libre con una base $\{e_m\}$ indexada por los elementos de $M$, y sea $\varepsilon: F_0 \to M$ el homomorfismo que manda $e_m$ en $m$, que es sobreyectivo. Sea $K_0=\ker \varepsilon$. Del mismo modo, hay un módulo libre $F_1$ con un homomorfismo sobreyectivo $F_1 \to K_0$, y llamamos $d_1: F_1 \to F_0$ a ese homomorfismo seguido de la inclusión $K_0 \subseteq F_0$. Así $\mathrm{Im}\,d_1=K_0=\ker \varepsilon$. Repitiendo con $K_1=\ker d_1$, y así sucesivamente, se obtiene una sucesión exacta de módulos libres.

## Ejemplos

**$\mathbb{Z}_n$ sobre $\mathbb{Z}$.** La sucesión de [[Sucesiones exactas]]
$$
0 \to \mathbb{Z} \xrightarrow{\ \cdot n\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}_n \to 0
$$
es una resolución libre de $\mathbb{Z}_n$, con $P_0=P_1=\mathbb{Z}$ y $P_k=0$ para $k \geq 2$. Es corta porque las relaciones de $\mathbb{Z}_n$, los múltiplos de $n$, forman un módulo libre, sin relaciones propias.

**$\mathbb{Z}_2$ sobre $\mathbb{Z}_4$.** Ahora el anillo es $R=\mathbb{Z}_4$, y $\mathbb{Z}_2=\mathbb{Z}_4/\{0,2\}$ es un $\mathbb{Z}_4$-módulo. La resolución empieza con la reducción $\mathbb{Z}_4 \to \mathbb{Z}_2$, cuyo núcleo es $\{0,2\}$. Ese núcleo es la imagen de multiplicar por $2$ en $\mathbb{Z}_4$. Pero multiplicar por $2$ tiene a su vez núcleo $\{0,2\}$, que es otra vez la imagen de multiplicar por $2$, y así para siempre:
$$
\cdots \xrightarrow{\ \cdot 2\ } \mathbb{Z}_4 \xrightarrow{\ \cdot 2\ } \mathbb{Z}_4 \xrightarrow{\ \cdot 2\ } \mathbb{Z}_4 \to \mathbb{Z}_2 \to 0.
$$
Es exacta en cada lugar, porque el núcleo y la imagen de multiplicar por $2$ son ambos $\{0,2\}$. Esta resolución no termina nunca: sobre $\mathbb{Z}_4$, las relaciones entre las relaciones nunca se acaban.

![[homologica-resolucion-z4.svg|Cuatro columnas de puntos: tres copias de Z4 con los elementos 0, 1, 2 y 3, y una copia de Z2 con 0 y 1. Flechas azules llevan cada elemento de un Z4 a su doble en el siguiente, y flechas naranjas llevan cada elemento del último Z4 a su resto módulo 2. En cada Z4, el 0 y el 2 están en turquesa|640]]

*Las flechas azules multiplican por $2$ y las naranjas reducen módulo $2$. En cada $\mathbb{Z}_4$, los elementos turquesa, $0$ y $2$, son a la vez los que llegan desde la izquierda y los que la flecha siguiente manda a $0$: por eso la sucesión es exacta en todas partes.*

La diferencia con $\mathbb{Z}_n$ sobre $\mathbb{Z}$ está en el primer núcleo. Sobre $\mathbb{Z}$, el núcleo de la reducción, $n\mathbb{Z}$, es libre, y la resolución se detiene. Sobre $\mathbb{Z}_4$, el núcleo $\{0,2\}$ es una copia de $\mathbb{Z}_2$, el mismo módulo con el que empezamos, y por eso el proceso se repite igual en cada paso.

## Por qué se borra el módulo

Una resolución es exacta, así que su homología es $0$ en todas partes y no dice nada. Lo que se usa es el complejo que queda al **borrar** $M$:
$$
\cdots \to P_2 \xrightarrow{\ d_2\ } P_1 \xrightarrow{\ d_1\ } P_0 \to 0.
$$
Este complejo ya no es exacto en $P_0$, y su homología ahí es $P_0/\mathrm{Im}\,d_1=P_0/\ker \varepsilon \cong M$, por el primer teorema de isomorfía aplicado a $\varepsilon$, que es sobreyectivo. En los demás lugares sigue siendo $0$. Así, el complejo borrado está hecho solo de proyectivos y aun así "recuerda" a $M$: toda la información de $M$ está en su homología en $P_0$. La estrategia de [[Los funtores Ext]] y [[Los funtores Tor]] es aplicarle $\mathrm{Hom}$ o el producto tensorial a este complejo, que tiene la ventaja de estar hecho de módulos que se portan bien, y mirar qué homología aparece.

Por ejemplo, con la resolución de $\mathbb{Z}_n$ sobre $\mathbb{Z}$, el complejo borrado es $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z} \to 0$, cuya homología es $0$ en el primer lugar y $\mathbb{Z}/n\mathbb{Z}=\mathbb{Z}_n$ en el segundo.

Un módulo tiene muchas resoluciones distintas. Lo notable, que usamos en [[Los funtores Ext]] y en [[Los funtores Tor]] sin demostrarlo, es que la homología que se obtiene al aplicarles $\mathrm{Hom}$ o el producto tensorial no depende de la resolución elegida.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula la homología del complejo $0 \to \mathbb{Z} \xrightarrow{\cdot 6} \mathbb{Z} \xrightarrow{\cdot 0} \mathbb{Z} \xrightarrow{\cdot 3} \mathbb{Z} \to 0$ en cada uno de los cuatro lugares.
>>[!demostracion]- Solución
>> Numerando de izquierda a derecha. En el primero, $\ker(\cdot 6)=0$, así que $H=0$. En el segundo, el núcleo de multiplicar por $0$ es todo $\mathbb{Z}$ y la imagen de multiplicar por $6$ es $6\mathbb{Z}$, así que $H \cong \mathbb{Z}_6$. En el tercero, $\ker(\cdot 3)=0$, así que $H=0$. En el cuarto, el núcleo de la flecha a $0$ es todo $\mathbb{Z}$ y la imagen de multiplicar por $3$ es $3\mathbb{Z}$, así que $H \cong \mathbb{Z}_3$.

>[!ejercicio] Ejercicio
> Encuentra una resolución libre de $\mathbb{Z}_2 \oplus \mathbb{Z}_3$ sobre $\mathbb{Z}$ con $P_0=\mathbb{Z}^2$.
>>[!demostracion]- Solución
>> Sea $\varepsilon: \mathbb{Z}^2 \to \mathbb{Z}_2 \oplus \mathbb{Z}_3$ la reducción en cada coordenada. Su núcleo es $2\mathbb{Z} \oplus 3\mathbb{Z}$, que es la imagen de $d_1: \mathbb{Z}^2 \to \mathbb{Z}^2$, $d_1(x,y)=(2x,3y)$, y $d_1$ es inyectiva. Luego $0 \to \mathbb{Z}^2 \xrightarrow{d_1} \mathbb{Z}^2 \xrightarrow{\varepsilon} \mathbb{Z}_2 \oplus \mathbb{Z}_3 \to 0$ es una resolución libre.

>[!ejercicio] Ejercicio
> Demuestra que si $P$ es proyectivo, entonces $0 \to P \xrightarrow{\mathrm{id}} P \to 0$ es una resolución proyectiva de $P$, y que si una resolución proyectiva de $M$ es $0 \to P_0 \to M \to 0$, entonces $M$ es proyectivo.
>>[!demostracion]- Solución
>> La identidad es inyectiva y sobreyectiva, así que la sucesión es exacta, con $P_0=P$ y $P_k=0$ para $k \geq 1$. Al revés, si $0 \to P_0 \xrightarrow{\varepsilon} M \to 0$ es exacta, entonces $\varepsilon$ es inyectiva y sobreyectiva, es decir, un isomorfismo, y un módulo isomorfo a uno proyectivo es proyectivo.
