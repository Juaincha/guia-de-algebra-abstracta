---
description: Las leyes de cancelación, por qué multiplicar por un elemento fijo es una biyección y qué es el orden de un grupo y de sus elementos, con ejemplos en D_n, S_n y Z_n.
---
En los números reales, la ecuación $2x=6$ tiene una única solución, que se obtiene dividiendo por $2$. En cambio, $0x=0$ tiene infinitas soluciones y $0x=1$ no tiene ninguna. En un grupo nunca pasa lo segundo: como todo elemento tiene inverso, las ecuaciones de la forma $a·x=b$ siempre tienen exactamente una solución. En este artículo veremos esta idea y una consecuencia importante: multiplicar todos los elementos de un grupo por un elemento fijo solo los cambia de lugar. Después estudiaremos el orden de un grupo y de sus elementos. En todo el artículo, $(G,·)$ es un grupo y, como en [[Propiedades básicas]], se obvian la clausura, la asociatividad y los paréntesis.

## Leyes de cancelación

>[!general] Leyes de cancelación
>>[!teorema] Teorema
>> Para todo $a,b,c \in G$:
>> 1. $a·b=a·c \implies b=c$. Esta propiedad se conoce como **cancelación por la izquierda**.
>> 2. $b·a=c·a \implies b=c$. Esta propiedad se conoce como **cancelación por la derecha**.
>
>>[!demostracion] Demostración
>> 1. Sean $a,b,c \in G$ con $a·b=a·c$. Multiplicando a ambos lados por $a^{-1}$ por la izquierda, obtenemos $a^{-1}·a·b=a^{-1}·a·c$. Como $a^{-1}·a=e$, obtenemos $e·b=e·c$, es decir, $b=c$.
>> 2. Sean $a,b,c \in G$ con $b·a=c·a$. Multiplicando a ambos lados por $a^{-1}$ por la derecha, obtenemos $b·a·a^{-1}=c·a·a^{-1}$. Por **bilateralidad del inverso**, $a·a^{-1}=e$, así que $b·e=c·e$, es decir, $b=c$.

Sin inversos, la cancelación puede fallar. Por ejemplo, en $(\mathbb{Q},·)$, que vimos en [[Definiciones de grupo]] que no es un grupo, $0·1=0·2$ pero $1 \neq 2$. El problema es que $0$ no tiene inverso.

## Ecuaciones en un grupo

>[!general] Solución única de ecuaciones
>>[!teorema] Teorema
>> Para todo $a,b \in G$:
>> 1. La ecuación $a·x=b$ tiene una única solución en $G$, que es $x=a^{-1}·b$.
>> 2. La ecuación $x·a=b$ tiene una única solución en $G$, que es $x=b·a^{-1}$.
>
>>[!demostracion] Demostración
>> 1. Sean $a,b \in G$. Primero, $a^{-1}·b \in G$ y $a·(a^{-1}·b)=e·b=b$, así que $x=a^{-1}·b$ es solución. Ahora, sean $x_1,x_2 \in G$ dos soluciones, es decir, $a·x_1=b$ y $a·x_2=b$. Luego $a·x_1=a·x_2$, y por **cancelación por la izquierda**, $x_1=x_2$. Por lo tanto la solución es única.
>> 2. Sean $a,b \in G$. Primero, $(b·a^{-1})·a=b·e=b$, así que $x=b·a^{-1}$ es solución. Si $x_1·a=b$ y $x_2·a=b$, entonces $x_1·a=x_2·a$, y por **cancelación por la derecha**, $x_1=x_2$. Por lo tanto la solución es única.

En un grupo que no es abeliano, las dos soluciones pueden ser distintas, así que importa de qué lado se multiplica. Por ejemplo, en $D_3$, con sus elementos $\{e,r,r^2,s,rs,r^2s\}$, la solución de $r·x=s$ es $x=r^{-1}s=r^2s$, mientras que la solución de $x·r=s$ es $x=sr^{-1}=sr^2=rs$, usando que $sr^k=r^{-k}s$, como vimos en [[Grupo diedral]].

## Biyectividad del producto

Fijemos un elemento $a \in G$ y multipliquemos por $a$ a todos los elementos del grupo. Esto define dos funciones.

>[!definicion] Definición
> Para cada $a \in G$, definimos la **multiplicación por la izquierda** por $a$ como la función $L_a: G \to G$ tal que $L_a(x)=a·x$, y la **multiplicación por la derecha** por $a$ como la función $R_a: G \to G$ tal que $R_a(x)=x·a$.

>[!general] Biyectividad del producto
>>[!teorema] Teorema
>> Para todo $a \in G$, $L_a$ y $R_a$ son biyecciones.
>
>>[!demostracion] Demostración
>> Sea $a \in G$. Para ver que $L_a$ es inyectiva, sean $x_1,x_2 \in G$ con $L_a(x_1)=L_a(x_2)$, es decir, $a·x_1=a·x_2$. Por **cancelación por la izquierda**, $x_1=x_2$. Para ver que $L_a$ es sobreyectiva, sea $y \in G$. Por la **solución única de ecuaciones**, $x=a^{-1}·y$ cumple $a·x=y$, es decir, $L_a(x)=y$. Como $L_a$ es inyectiva y sobreyectiva, es una biyección.
>>
>> Para $R_a$ el argumento es idéntico, usando la **cancelación por la derecha** para la inyectividad y $x=y·a^{-1}$ para la sobreyectividad.

Si $G$ es finito, esto quiere decir que al multiplicar todos sus elementos por $a$ se obtienen otra vez todos los elementos de $G$, cada uno una sola vez, aunque en otro orden. Es decir, $L_a$ es una **permutación** de $G$, en el sentido de [[Grupo simétrico]]. Esta observación es la base del [[Teorema de Cayley]].

![[biyectividad-multiplicar-por-r.svg|Dos filas con los seis elementos de D3 en cajas de colores, unidas por flechas que llevan cada elemento de arriba a su producto por r abajo|620]]

*En $D_3$, $L_r$ lleva cada elemento $x$ a $r\,x$. Cada elemento de abajo recibe exactamente una flecha, así que $L_r$ es una biyección. Por ejemplo, $r·r^2=r^3=e$ y $r·r^2s=r^3s=s$.*

Esta propiedad tiene varias consecuencias. La más visible está en las [[Tablas de Cayley]]: cada elemento aparece exactamente una vez en cada fila y en cada columna de la tabla de un grupo finito.

## Orden de un grupo y de un elemento

>[!definicion] Definición
> El **orden** de un grupo $G$, que se denota $|G|$, es la cantidad de elementos de $G$. Si $G$ tiene infinitos elementos, decimos que tiene orden infinito.

Por ejemplo, $|D_n|=2n$, $|S_n|=n!$ y $|\mathbb{Z}_n|=n$, mientras que $(\mathbb{Z},+)$ tiene orden infinito. La palabra orden también se usa para los elementos:

>[!definicion] Definición
> Sea $a \in G$. Si existe un $n \in \mathbb{N}$ tal que $a^n=e$, el **orden** de $a$, que se denota $\mathrm{ord}(a)$, es el menor $n \in \mathbb{N}$ que cumple $a^n=e$. Si no existe ninguno, decimos que $a$ tiene orden infinito.

El menor $n$ existe por el **principio del buen orden**: todo subconjunto no vacío de $\mathbb{N}$ tiene un elemento mínimo. Veamos algunos ejemplos:

- En cualquier grupo, $\mathrm{ord}(e)=1$, porque $e^1=e$. Además, $e$ es el único elemento de orden $1$, ya que $a^1=a$.
- En $D_n$, $\mathrm{ord}(r)=n$, porque $r^n=e$ y, para $1 \leq k \leq n-1$, $r^k$ mueve cada vértice $k$ posiciones, así que $r^k \neq e$. En cambio, $\mathrm{ord}(sr^k)=2$, porque en [[Grupo diedral]] vimos que $(sr^k)^2=e$, y $sr^k \neq e$.
- En $S_3$, $\mathrm{ord}((12))=2$ y $\mathrm{ord}((123))=3$, ya que, como vimos en el ejercicio de [[Grupo simétrico]], $(123)^2=(132) \neq \mathrm{id}$ y $(123)^3=\mathrm{id}$.
- En $\mathbb{Z}_n$, en notación aditiva, $\mathrm{ord}([1])=n$: por lo visto en [[Grupo aditivo de enteros mod n]], $k[1]=[k] \neq [0]$ para $1 \leq k \leq n-1$, y $n[1]=[n]=[0]$.
- En $(\mathbb{Z},+)$, $1$ tiene orden infinito, porque $k·1=k \neq 0$ para todo $k \in \mathbb{N}$. En $(\mathbb{R}\setminus\{0\},·)$, $\mathrm{ord}(-1)=2$, mientras que $2$ tiene orden infinito, porque $2^k>1$ para todo $k \in \mathbb{N}$.

Conocer el orden de dos elementos no basta para conocer el orden de su producto. En $D_n$, $s$ y $sr$ tienen orden $2$, pero su producto es $s·sr=s^2r=r$, que tiene orden $n$. Es decir, multiplicando dos elementos de orden $2$ se puede obtener un elemento de cualquier orden. Del mismo modo, en $S_3$, $(12)$ y $(23)$ tienen orden $2$, mientras que $(12)(23)=(123)$ tiene orden $3$.

Los elementos de orden infinito solo aparecen en grupos infinitos:

>[!general] Orden finito en grupos finitos
>>[!teorema] Teorema
>> Si $G$ es finito, todo elemento de $G$ tiene orden finito, y $\mathrm{ord}(a) \leq |G|$.
>
>>[!demostracion] Demostración
>> Sea $m=|G|$ y sea $a \in G$. Consideremos las $m+1$ potencias $a^1,a^2,\dots,a^{m+1}$. Todas están en $G$, que tiene solo $m$ elementos, así que al menos dos de ellas son iguales. Es decir, existen $i,j \in \mathbb{N}$ con $1 \leq i < j \leq m+1$ tales que $a^i=a^j$. Por **suma de exponentes**, $a^j=a^i·a^{j-i}$. Luego $a^i·e=a^i·a^{j-i}$, y por **cancelación por la izquierda**, $a^{j-i}=e$, con $j-i \in \mathbb{N}$. Como existe un $n \in \mathbb{N}$ tal que $a^n=e$, $a$ tiene orden finito. Además, $\mathrm{ord}(a) \leq j-i \leq m$, es decir, $\mathrm{ord}(a) \leq |G|$.

El orden de un elemento controla todas sus potencias:

>[!general] Potencias que dan el neutro
>>[!teorema] Teorema
>> Sea $a \in G$ con $\mathrm{ord}(a)=n$. Para todo $m \in \mathbb{Z}$, $a^m=e \iff n \mid m$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Leftarrow$_: Supongamos que $n \mid m$, es decir, $m=kn$ con $k \in \mathbb{Z}$. Por **producto de exponentes**, $a^m=a^{nk}=(a^n)^k=e^k=e$.
>> - _Sentido $\Rightarrow$_: Supongamos que $a^m=e$. Por el algoritmo de la división, existen $q,r \in \mathbb{Z}$ tales que $m=qn+r$ y $0 \leq r \leq n-1$. Por **suma** y **producto de exponentes**, $a^m=a^{qn}·a^r=(a^n)^q·a^r=e·a^r=a^r$. Luego $a^r=e$. Como $n$ es el menor natural que cumple $a^n=e$ y $0 \leq r < n$, $r$ no puede ser natural, así que $r=0$. Por lo tanto $m=qn$, es decir, $n \mid m$.

>[!general] Potencias iguales
>>[!teorema] Teorema
>> Sea $a \in G$ con $\mathrm{ord}(a)=n$. Para todo $i,j \in \mathbb{Z}$, $a^i=a^j \iff i \equiv j \pmod{n}$. En particular, $e,a,a^2,\dots,a^{n-1}$ son distintos entre sí.
>
>>[!demostracion] Demostración
>> Sean $i,j \in \mathbb{Z}$. Si $a^i=a^j$, multiplicando por $a^{-i}$ por la izquierda obtenemos $e=a^{j-i}$. Recíprocamente, si $a^{j-i}=e$, multiplicando por $a^i$ por la izquierda obtenemos $a^i=a^j$. Luego $a^i=a^j \iff a^{j-i}=e$. Por el teorema anterior, $a^{j-i}=e \iff n \mid j-i$, y por definición de congruencia, $n \mid j-i \iff i \equiv j \pmod{n}$. Por lo tanto $a^i=a^j \iff i \equiv j \pmod{n}$.
>>
>> Si $0 \leq i < j \leq n-1$, entonces $0<j-i<n$, así que $n \nmid j-i$ y $a^i \neq a^j$. Por lo tanto $e=a^0,a,a^2,\dots,a^{n-1}$ son distintos entre sí.

Este teorema dice que las potencias de un elemento de orden $n$ se comportan igual que $\mathbb{Z}_n$: el exponente solo importa módulo $n$. Es la misma idea que vimos con las rotaciones en [[Grupo aditivo de enteros mod n]].

![[biyectividad-orden-en-z12.svg|Las doce clases de Z12 en un círculo, con un triángulo de flechas naranjas que une 0, 4 y 8, y un cuadrado de flechas azules que une 0, 3, 6 y 9|420]]

*En $\mathbb{Z}_{12}$, sumar $[4]$ una y otra vez recorre $[0]$, $[4]$ y $[8]$ y vuelve a $[0]$ en tres pasos, así que $\mathrm{ord}([4])=3$. Con $[3]$ se vuelve en cuatro pasos, así que $\mathrm{ord}([3])=4$.*

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que para todo $a \in G$, $\mathrm{ord}(a^{-1})=\mathrm{ord}(a)$.
>>[!demostracion]- Solución
>> Sea $a \in G$ y sea $n \in \mathbb{N}$. Por **inversos con exponentes**, $(a^{-1})^n=(a^n)^{-1}$. Si $a^n=e$, entonces $(a^{-1})^n=e^{-1}=e$. Recíprocamente, si $(a^{-1})^n=e$, entonces $(a^n)^{-1}=e$, y tomando inversos, por **inverso del inverso**, $a^n=e^{-1}=e$. Luego, para todo $n \in \mathbb{N}$, $a^n=e \iff (a^{-1})^n=e$. Como ambos conjuntos de naturales son el mismo, tienen el mismo mínimo, o ambos son vacíos. Por lo tanto $\mathrm{ord}(a^{-1})=\mathrm{ord}(a)$, incluido el caso en que ambos son infinitos.

>[!ejercicio] Ejercicio
> Encuentra el orden de cada elemento de $\mathbb{Z}_{12}$.
>>[!demostracion]- Solución
>> Para cada $[k]$, buscamos el menor $m \in \mathbb{N}$ tal que $m[k]=[mk]=[0]$, es decir, tal que $12 \mid mk$. Por ejemplo, para $[4]$: $1[4]=[4]$, $2[4]=[8]$ y $3[4]=[12]=[0]$, así que $\mathrm{ord}([4])=3$. Haciendo lo mismo con cada clase:
>> - $\mathrm{ord}([0])=1$.
>> - $\mathrm{ord}([1])=\mathrm{ord}([5])=\mathrm{ord}([7])=\mathrm{ord}([11])=12$.
>> - $\mathrm{ord}([2])=\mathrm{ord}([10])=6$.
>> - $\mathrm{ord}([3])=\mathrm{ord}([9])=4$.
>> - $\mathrm{ord}([4])=\mathrm{ord}([8])=3$.
>> - $\mathrm{ord}([6])=2$.
>>
>> Notemos que $[k]$ y su inverso $[12-k]$ siempre tienen el mismo orden, como dice el ejercicio anterior, y que todos los órdenes dividen a $12$. Lo segundo no es casualidad: es el **teorema de Lagrange**, que veremos en [[Clases laterales y teorema de Lagrange]].

>[!ejercicio] Ejercicio
> Demuestra que si todo elemento de $G$ cumple $a^2=e$, entonces $G$ es abeliano.
>>[!demostracion]- Solución
>> Sean $a,b \in G$. Como $a·a=e$, $a$ es su propio inverso, es decir, $a^{-1}=a$, y lo mismo ocurre con $b$ y con $a·b$. Luego, por **inverso del producto**, $a·b=(a·b)^{-1}=b^{-1}·a^{-1}=b·a$. Como $a$ y $b$ son arbitrarios, $G$ es abeliano.
