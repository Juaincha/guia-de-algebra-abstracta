---
description: Las relaciones de tolerancia, que son reflexivas y simétricas pero no necesariamente transitivas, sus bloques, que cubren el conjunto pero pueden superponerse, y cómo se obtiene de ellas una relación de equivalencia.
---
Una [[Relaciones de equivalencia|relación de equivalencia]] es reflexiva, simétrica y transitiva. Muchas relaciones de la vida diaria cumplen las dos primeras propiedades pero no la tercera. Por ejemplo, "estar a menos de un metro de distancia": $x$ está a menos de un metro de sí mismo, y si $x$ está a menos de un metro de $y$, también $y$ lo está de $x$. Pero si $x$ está a $0{,}8$ metros de $y$ e $y$ a $0{,}8$ metros de $z$, puede que $x$ y $z$ estén a $1{,}6$ metros. Lo mismo pasa con dos colores tan parecidos que el ojo no los distingue: al comparar uno con el siguiente en una escala de grises, cada paso parece igual, pero el primero y el último son muy distintos. Estas relaciones se llaman relaciones de tolerancia. En todo el artículo, $A$ es un conjunto no vacío.

## Definición

>[!definicion] Definición
> Una **relación de tolerancia** en $A$ es una relación binaria $\sim$ que satisface:
> 1. Para todo $a \in A$, $a \sim a$. Es decir, es **reflexiva**.
> 2. Para todo $a,b \in A$, $a \sim b \implies b \sim a$. Es decir, es **simétrica**.

Toda relación de equivalencia es una relación de tolerancia, pero no al revés, porque no se pide transitividad.

## Ejemplos

**Números cercanos.** En $\mathbb{R}$, sea $x \sim y$ si $|x-y| \leq 1$. Es reflexiva, porque $|x-x|=0 \leq 1$, y simétrica, porque $|x-y|=|y-x|$. No es transitiva: $0 \sim 1$ y $1 \sim 2$, pero $|0-2|=2>1$, así que $0 \not\sim 2$.

**Palabras con una letra en común.** En un conjunto de palabras, sea $p \sim q$ si $p$ y $q$ tienen al menos una letra en común. Toda palabra comparte letras consigo misma, y compartir una letra es simétrico. Pero "sol" y "luna" comparten la "l", "luna" y "mar" comparten la "a", y "sol" y "mar" no comparten ninguna.

**Conjuntos que se intersecan.** En la colección de subconjuntos no vacíos de un conjunto $X$, sea $S \sim T$ si $S \cap T \neq \emptyset$. Es reflexiva, porque $S \cap S=S \neq \emptyset$, y simétrica, porque $S \cap T=T \cap S$. No es transitiva en general: si $X=\{1,2,3\}$, entonces $\{1\} \sim \{1,2\}$ y $\{1,2\} \sim \{2\}$, pero $\{1\} \cap \{2\}=\emptyset$.

## Representación con grafos

Como una tolerancia es simétrica, no hace falta dibujar flechas como en [[Relaciones/index|Relaciones]]: basta unir con una línea los elementos relacionados. Como es reflexiva, todo elemento está relacionado consigo mismo, y esos lazos se omiten. El dibujo que queda es un **grafo**: puntos unidos por líneas.

![[relaciones-de-tolerancia-bloques.svg|Cinco puntos a, b, c, d y e unidos por líneas: a, b y c forman un triángulo dentro de un círculo azul, c y d están unidos dentro de una elipse verde, y d y e dentro de una elipse naranja|560]]

*Una tolerancia en $\{a,b,c,d,e\}$, donde dos elementos están relacionados si hay una línea entre ellos. Sus bloques son $\{a,b,c\}$, $\{c,d\}$ y $\{d,e\}$. A diferencia de las clases de equivalencia, se superponen: $c$ está en dos bloques y $d$ también.*

En la figura, $a \sim c$ y $c \sim d$, pero $a \not\sim d$, así que la relación no es transitiva.

## Bloques

En una relación de equivalencia, las clases agrupan elementos que están todos relacionados entre sí. Para una tolerancia, el análogo son los bloques.

>[!definicion] Definición
> Sea $\sim$ una relación de tolerancia en $A$. Un **bloque** de $\sim$ es un subconjunto $B \subseteq A$ no vacío tal que:
> 1. Para todo $x,y \in B$, $x \sim y$.
> 2. Ningún conjunto que contenga estrictamente a $B$ cumple la condición anterior.
>
> Es decir, un bloque es un conjunto de elementos todos relacionados entre sí, al que no se le puede agregar ningún otro elemento sin perder esa propiedad.

En la figura, $\{a,b\}$ cumple la primera condición pero no es un bloque, porque se le puede agregar $c$. En cambio, $\{a,b,c\}$ sí es un bloque, porque $d$ y $e$ no están relacionados con $a$.

>[!general] Todo elemento está en algún bloque
>>[!teorema] Teorema
>> Sea $\sim$ una relación de tolerancia en un conjunto finito $A$, y sea $C \subseteq A$ no vacío tal que $x \sim y$ para todo $x,y \in C$. Luego existe un bloque $B$ con $C \subseteq B$. En particular, todo $a \in A$ está en algún bloque.
>
>>[!demostracion] Demostración
>> Consideremos la familia de todos los subconjuntos $S \subseteq A$ que contienen a $C$ y cuyos elementos están todos relacionados entre sí. No es vacía, porque $C$ está en ella, y como $A$ es finito, tiene un elemento $B$ con la mayor cantidad de elementos posible. Veamos que $B$ es un bloque. Cumple la primera condición por estar en la familia. Si un conjunto $B'$ contuviera estrictamente a $B$ y cumpliera la primera condición, como $C \subseteq B \subseteq B'$, $B'$ estaría en la familia y tendría más elementos que $B$, lo cual es una contradicción. Luego $B$ es un bloque que contiene a $C$. Para la segunda parte, sea $a \in A$. Por la reflexividad, $C=\{a\}$ cumple la hipótesis, así que $a$ está en algún bloque.

Así, los bloques cubren todo $A$, igual que las clases de equivalencia. La diferencia es que pueden superponerse. El siguiente teorema dice que la superposición es exactamente lo que se pierde al no pedir transitividad.

>[!general] Tolerancias que son equivalencias
>>[!teorema] Teorema
>> Sea $\sim$ una relación de tolerancia en un conjunto finito $A$. Luego $\sim$ es una relación de equivalencia si y solo si sus bloques son disjuntos dos a dos. En ese caso, los bloques son las clases de equivalencia.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Supongamos que $\sim$ es de equivalencia. Sea $a \in A$ y sea $[a]$ su clase. Dos elementos $x,y \in [a]$ cumplen $x \sim a$ y $a \sim y$, así que, por la transitividad, $x \sim y$. Luego los elementos de $[a]$ están todos relacionados entre sí. Además, si $z$ está relacionado con todos los elementos de $[a]$, en particular $z \sim a$, así que $z \in [a]$. Luego no se le puede agregar ningún elemento a $[a]$, y $[a]$ es un bloque. Recíprocamente, si $B$ es un bloque que contiene a $a$, todos sus elementos están relacionados con $a$, así que $B \subseteq [a]$, y como $B$ es un bloque y $[a]$ cumple la primera condición, $B=[a]$. Luego los bloques son las clases de equivalencia, que por lo visto en [[Particiones]] son disjuntas dos a dos.
>> - _Sentido $\Leftarrow$_: Supongamos que los bloques son disjuntos dos a dos. Sean $a,b,c \in A$ con $a \sim b$ y $b \sim c$. Por la simetría y la reflexividad, $\{a,b\}$ tiene todos sus elementos relacionados entre sí, así que, por el teorema anterior, está contenido en un bloque $B_1$. Del mismo modo, $\{b,c\}$ está contenido en un bloque $B_2$. Como $b \in B_1 \cap B_2$ y los bloques son disjuntos, $B_1=B_2$. Luego $a$ y $c$ están en el mismo bloque, así que $a \sim c$. Por lo tanto $\sim$ es transitiva, y es una relación de equivalencia.

## De una tolerancia a una equivalencia

Aunque una tolerancia no sea transitiva, se puede obtener de ella una relación de equivalencia agregando todo lo que la transitividad exige.

>[!definicion] Definición
> Sea $\sim$ una relación de tolerancia en $A$. Decimos que $a \approx b$ si existe una cadena de elementos $a=x_0,x_1,\dots,x_k=b$, con $k \geq 0$, tal que $x_{i-1} \sim x_i$ para todo $i$ entre $1$ y $k$. La relación $\approx$ se llama la **clausura transitiva** de $\sim$.

>[!general] La clausura transitiva es una equivalencia
>>[!teorema] Teorema
>> Sea $\sim$ una relación de tolerancia en $A$. Luego $\approx$ es una relación de equivalencia, y si $a \sim b$ entonces $a \approx b$. Además, si $\sim'$ es cualquier relación de equivalencia en $A$ tal que $a \sim b$ implica $a \sim' b$, entonces $a \approx b$ implica $a \sim' b$.
>
>>[!demostracion] Demostración
>> Sean $a,b,c \in A$.
>> 1. **Reflexividad:** la cadena $a=x_0$, con $k=0$, muestra que $a \approx a$.
>> 2. **Simetría:** si $a=x_0 \sim x_1 \sim \dots \sim x_k=b$, por la simetría de $\sim$, la cadena recorrida al revés, $b=x_k \sim \dots \sim x_0=a$, muestra que $b \approx a$.
>> 3. **Transitividad:** si hay una cadena de $a$ a $b$ y otra de $b$ a $c$, juntándolas se obtiene una cadena de $a$ a $c$, así que $a \approx c$.
>>
>> Si $a \sim b$, la cadena $a=x_0 \sim x_1=b$ muestra que $a \approx b$. Por último, sea $\sim'$ como en el enunciado y sea $a=x_0 \sim x_1 \sim \dots \sim x_k=b$. Cada paso cumple $x_{i-1} \sim' x_i$, y por la transitividad de $\sim'$, aplicada $k-1$ veces, $a \sim' b$.

Es decir, $\approx$ es la relación de equivalencia más pequeña que contiene a $\sim$. En el grafo, sus clases son los pedazos del dibujo que no están unidos entre sí, que se llaman **componentes conexas**. En la figura, todos los puntos están unidos por algún camino de líneas, así que $\approx$ tiene una sola clase: $\{a,b,c,d,e\}$.

## Ejercicios

>[!ejercicio] Ejercicio
> En $A=\{0,1,2,3\}$, sea $x \sim y$ si $|x-y| \leq 1$. Encuentra los bloques de $\sim$ y las clases de su clausura transitiva.
>>[!demostracion]- Solución
>> Los pares relacionados de elementos distintos son $0 \sim 1$, $1 \sim 2$ y $2 \sim 3$. Ningún conjunto de tres elementos tiene todos sus elementos relacionados, porque entre tres enteros distintos de $A$ hay dos que se diferencian en al menos $2$. Luego los bloques son $\{0,1\}$, $\{1,2\}$ y $\{2,3\}$. Como la cadena $0 \sim 1 \sim 2 \sim 3$ une todos los elementos, la clausura transitiva tiene una sola clase, $A$.

>[!ejercicio] Ejercicio
> ¿Cuántas relaciones de tolerancia hay en un conjunto de $n$ elementos?
>>[!demostracion]- Solución
>> Una relación en $A$ es un conjunto de pares $(a,b)$. Por la reflexividad, todos los pares $(a,a)$ están obligados. Por la simetría, para dos elementos distintos $a$ y $b$, o están los dos pares $(a,b)$ y $(b,a)$, o no está ninguno. Luego una tolerancia queda determinada por la elección, para cada par $\{a,b\}$ de elementos distintos, de si están relacionados o no. Hay $\binom{n}{2}=\frac{n(n-1)}{2}$ pares, así que hay $2^{n(n-1)/2}$ relaciones de tolerancia. Por ejemplo, en un conjunto de $3$ elementos hay $2^3=8$, de las cuales solo $5$ son de equivalencia, una por cada partición de un conjunto de $3$ elementos.

>[!ejercicio] Ejercicio
> Sea $\sim$ una relación de tolerancia en $A$ que además es transitiva. Demuestra, sin usar bloques, que es una relación de equivalencia y que coincide con su clausura transitiva.
>>[!demostracion]- Solución
>> Por definición, una relación reflexiva, simétrica y transitiva es de equivalencia. Por **la clausura transitiva es una equivalencia**, $a \sim b$ implica $a \approx b$, y como $\sim$ es una relación de equivalencia que contiene a $\sim$, $a \approx b$ implica $a \sim b$. Luego $\sim$ y $\approx$ coinciden.
