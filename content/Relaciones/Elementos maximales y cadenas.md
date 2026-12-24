---
description: "Los elementos maximales, minimales, máximo y mínimo de un orden parcial, por qué un maximal no tiene por qué ser máximo, las cotas superiores y las cadenas, y la demostración de que todo orden finito no vacío tiene un elemento maximal."
---
En [[Relaciones de orden]] vimos que en un orden parcial puede haber elementos que no se comparan. Eso cambia lo que significa "estar arriba de todo". En los números reales, el más grande de un conjunto es mayor que todos los demás. En un orden parcial, un elemento puede no tener nada encima y aun así no ser mayor que todos, porque hay elementos con los que no se compara. En este artículo vemos esas dos ideas, maximal y máximo, y las cadenas, que son las partes de un orden donde todo se compara.

En todo el artículo, $(A,\preceq)$ es un conjunto con un orden parcial, y $a \prec b$ significa $a \preceq b$ y $a \neq b$.

## Maximal y máximo

>[!definicion] Definición
> Sea $a \in A$.
> 1. $a$ es **maximal** si no hay ningún $b \in A$ con $a \prec b$. Es decir, nada está estrictamente encima de $a$.
> 2. $a$ es **máximo** si $b \preceq a$ para todo $b \in A$. Es decir, $a$ está encima de todo.
>
> **Minimal** y **mínimo** se definen igual, dando vuelta el orden.

Un máximo siempre es maximal: si $a$ es máximo y $a \preceq b$, entonces también $b \preceq a$, y por la antisimetría $b=a$. Pero un maximal no tiene por qué ser máximo. El ejemplo más simple está en la figura.

![[relaciones-maximales.svg|Dos diagramas de Hasse. A la izquierda, los números 1, 2, 3, 4 y 6 ordenados por divide a, con el 1 abajo, el 2 y el 3 al medio, y el 4 y el 6 arriba, resaltados como maximales. A la derecha, el mismo diagrama con el camino 1, 2, 4 resaltado como una cadena|560]]

*A la izquierda, $\{1,2,3,4,6\}$ ordenado por $\mid$. El $4$ y el $6$ son maximales, porque ningún otro número del conjunto es múltiplo de ellos, pero ninguno es máximo, porque $4 \nmid 6$ y $6 \nmid 4$. A la derecha, la cadena $1 \mid 2 \mid 4$.*

En ese ejemplo, $1$ es mínimo, porque divide a todos, y por lo tanto es el único minimal. En cambio, hay dos maximales y ningún máximo.

>[!general] El máximo es único
>>[!teorema] Teorema
>> Si $A$ tiene un máximo, es único, y es el único elemento maximal.
>
>>[!demostracion] Demostración
>> Sea $a$ un máximo y sea $c$ maximal. Como $a$ es máximo, $c \preceq a$. Como $c$ es maximal, no puede ser $c \prec a$, así que $c=a$. Como todo máximo es maximal, cualquier otro máximo es igual a $a$.

**Más ejemplos.**
- En $(\mathbb{N},\leq)$, $0$ es mínimo y no hay ningún maximal: encima de cada $n$ está $n+1$.
- En los subconjuntos de $X$ ordenados por $\subseteq$, $X$ es máximo y $\emptyset$ es mínimo. Pero si nos quedamos solo con los subconjuntos **propios**, es decir, distintos de $X$, los maximales son los $X \setminus \{x\}$, uno por cada $x \in X$, y si $X$ tiene al menos dos elementos, no hay máximo.
- En $\{2,3,4,5,\dots\}$ ordenado por $\mid$, los minimales son los números primos: un número es minimal justo cuando no tiene divisores en el conjunto distintos de sí mismo.

## En un conjunto finito siempre hay maximales

>[!general] Los órdenes finitos tienen maximales
>>[!teorema] Teorema
>> Si $A$ es finito y no vacío, tiene al menos un elemento maximal. Más aún, para todo $a \in A$ hay un maximal $m$ con $a \preceq m$.
>
>>[!demostracion] Demostración
>> Sea $a_0=a$. Si $a_0$ es maximal, terminamos. Si no, hay un $a_1$ con $a_0 \prec a_1$. Si $a_1$ es maximal, terminamos, y si no, hay un $a_2$ con $a_1 \prec a_2$, y así seguimos.
>>
>> Como $\prec$ es transitiva, por **orden parcial y orden estricto** de [[Relaciones de orden]], de $a_0 \prec a_1 \prec a_2 \prec \cdots$ se obtiene $a_i \prec a_j$ para todo $i<j$. En particular, los $a_i$ son todos distintos: si $a_i=a_j$ con $i<j$, tendríamos $a_i \prec a_j=a_i$, es decir, $a_i \prec a_i$, lo que contradice la irreflexividad de $\prec$. Si $A$ tiene $n$ elementos, entre $a_0,a_1,\dots,a_n$ habría $n+1$ elementos distintos de $A$, lo que es imposible. Luego el proceso termina antes, en algún $a_k$ maximal con $k<n$, y $a=a_0 \preceq a_k$.

En $\mathbb{N}$ el mismo proceso no termina nunca: $0 < 1 < 2 < \cdots$ sube para siempre. Cuando el conjunto es infinito, encontrar un maximal necesita otra herramienta, que es el [[Lema de Zorn]].

## Cotas superiores

>[!definicion] Definición
> Sea $S \subseteq A$. Un elemento $c \in A$ es una **cota superior** de $S$ si $s \preceq c$ para todo $s \in S$.

La cota superior no tiene por qué estar en $S$. Por ejemplo:
- En $(\mathbb{R},\leq)$, el intervalo $(0,1)$ tiene como cotas superiores a $1$, a $2$, y a todo número mayor o igual a $1$. Ninguna está en el intervalo.
- En $\{1,2,3,4,6\}$ ordenado por $\mid$, el conjunto $\{2,3\}$ tiene a $6$ como cota superior, y $\{4,6\}$ no tiene ninguna, porque en el conjunto no hay un múltiplo común de $4$ y $6$.
- En $(\mathbb{N},\leq)$, el mismo $\mathbb{N}$ no tiene cota superior.
- En los subconjuntos de $X$ ordenados por $\subseteq$, cualquier familia de subconjuntos tiene como cota superior a su unión.

## Cadenas

>[!definicion] Definición
> Una **cadena** en $A$ es un subconjunto $C \subseteq A$ en que todos los elementos se pueden comparar: para todo $a,b \in C$, $a \preceq b$ o $b \preceq a$.

En otras palabras, una cadena es un subconjunto donde el orden es total, como en [[Relaciones de orden]]. En un diagrama de Hasse, una cadena es un camino que va siempre hacia arriba, aunque se puede saltar elementos.

**Ejemplos.**
- En la figura, $\{1,2,4\}$, $\{1,6\}$ y $\{3\}$ son cadenas, y $\{2,3\}$ no lo es.
- El conjunto vacío es una cadena, porque no tiene pares que comparar.
- En los subconjuntos de $\mathbb{N}$ ordenados por $\subseteq$, la familia $\{0\} \subseteq \{0,1\} \subseteq \{0,1,2\} \subseteq \cdots$ es una cadena infinita. Su unión, $\mathbb{N}$, es una cota superior.
- En los ideales de $\mathbb{Z}$ ordenados por $\subseteq$, la familia $16\mathbb{Z} \subseteq 8\mathbb{Z} \subseteq 4\mathbb{Z} \subseteq 2\mathbb{Z}$ es una cadena.

Las cadenas sirven para describir qué falla en $\mathbb{N}$: la cadena $0<1<2<\cdots$ no tiene cota superior. El lema de Zorn dice que eso es lo único que puede fallar.

## Ejercicios

>[!ejercicio] Ejercicio
> Dibuja el diagrama de Hasse de $\{2,3,4,5,6,8,9,10\}$ ordenado por $\mid$ y encuentra sus elementos maximales y minimales. ¿Tiene máximo o mínimo?
>>[!demostracion]- Solución
>> Los minimales son $2$, $3$ y $5$, que no tienen divisores en el conjunto aparte de sí mismos. Los maximales son $6$, $8$, $9$ y $10$, que no dividen a ningún otro número del conjunto. Como hay más de un maximal y más de un minimal, no hay máximo ni mínimo.

>[!ejercicio] Ejercicio
> Demuestra que en un orden total, un elemento maximal es máximo.
>>[!demostracion]- Solución
>> Sea $a$ maximal y sea $b \in A$. Como el orden es total, $a \preceq b$ o $b \preceq a$. Si $a \preceq b$, como $a$ es maximal, no puede ser $a \prec b$, así que $a=b$ y en particular $b \preceq a$. En los dos casos, $b \preceq a$, así que $a$ es máximo.

>[!ejercicio] Ejercicio
> Da un orden parcial infinito con exactamente un elemento maximal que no sea máximo.
>>[!demostracion]- Solución
>> Toma $A=\mathbb{N} \cup \{\star\}$, donde $\star$ es un elemento nuevo, con el orden $\leq$ entre naturales y $\star$ sin compararse con nadie más que consigo mismo. Ningún natural es maximal, porque encima de $n$ está $n+1$. El elemento $\star$ es maximal, porque nada está encima, pero no es máximo, porque $0 \not\preceq \star$. En un orden finito eso no puede pasar: por **los órdenes finitos tienen maximales**, cada elemento está debajo de algún maximal, y si hay uno solo, todos están debajo de él.

>[!ejercicio] Ejercicio
> Demuestra que todo subconjunto finito y no vacío de una cadena tiene un máximo.
>>[!demostracion]- Solución
>> Un subconjunto de una cadena también es una cadena, así que su orden es total. Por **los órdenes finitos tienen maximales**, tiene un maximal, y por el ejercicio anterior sobre órdenes totales, ese maximal es máximo.
