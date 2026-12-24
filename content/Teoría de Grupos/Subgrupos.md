---
description: Qué es un subgrupo, cómo reconocerlo con los criterios del subgrupo y qué es el subgrupo generado por un elemento, con ejemplos en Z, Z_n y D_n.
---
Dentro de $D_n$, las rotaciones $\{e,r,\dots,r^{n-1}\}$ forman un grupo por sí solas: componer dos rotaciones da otra rotación, $e$ es una rotación y el inverso de una rotación también lo es. Lo mismo pasa con los números pares dentro de $(\mathbb{Z},+)$. Cuando un subconjunto de un grupo es, a su vez, un grupo con la misma operación, decimos que es un subgrupo. En todo el artículo, $(G,·)$ es un grupo con neutro $e$.

## Definición

>[!definicion] Definición
> Sea $H \subseteq G$. Decimos que $H$ es un **subgrupo** de $G$, y escribimos $H \leq G$, si $H$ es un grupo con la operación de $G$.

Todo grupo tiene al menos dos subgrupos: $\{e\}$, llamado **subgrupo trivial**, y $G$ mismo. Un subgrupo distinto de $G$ se llama **subgrupo propio**.

Lo primero que hay que aclarar es que un subgrupo no tiene un neutro ni inversos propios: usa los mismos de $G$.

>[!general] Neutro e inversos de un subgrupo
>>[!teorema] Teorema
>> Sea $H \leq G$. Luego:
>> 1. El neutro de $H$ es $e$.
>> 2. Para todo $a \in H$, el inverso de $a$ en $H$ es $a^{-1}$, su inverso en $G$.
>
>>[!demostracion] Demostración
>> 1. Sea $e_H$ el neutro de $H$. Como $e_H \in H$, $e_H·e_H=e_H$. Por otro lado, como $e$ es el neutro de $G$ y $e_H \in G$, $e·e_H=e_H$. Por transitividad, $e_H·e_H=e·e_H$, y por **cancelación por la derecha**, $e_H=e$.
>> 2. Sea $a \in H$ y sea $b \in H$ su inverso en $H$, es decir, $b·a=e_H$. Por el punto anterior, $b·a=e$. Como $b \in G$, por la **unicidad del inverso** en $G$, $b=a^{-1}$.

## Criterios del subgrupo

Para demostrar que un subconjunto es un subgrupo no hace falta verificar los cuatro axiomas desde cero. La asociatividad, por ejemplo, se hereda de $G$ sin hacer nada. Esto da los siguientes criterios:

>[!general] Criterio del subgrupo
>>[!teorema] Teorema
>> Sea $H \subseteq G$. Luego $H \leq G$ si y solo si:
>> 1. $e \in H$.
>> 2. Para todo $a,b \in H$, $a·b \in H$.
>> 3. Para todo $a \in H$, $a^{-1} \in H$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Sea $H \leq G$. Por el teorema anterior, el neutro de $H$ es $e$, así que $e \in H$. Como $H$ es un grupo con la operación de $G$, cumple **clausura**, y se tiene el punto 2. Por el teorema anterior, el inverso de cada $a \in H$ dentro de $H$ es $a^{-1}$, así que $a^{-1} \in H$.
>> - _Sentido $\Leftarrow$_: Supongamos los tres puntos. El punto 2 es la **clausura** en $H$. Para todo $a,b,c \in H$, como también están en $G$, $(a·b)·c=a·(b·c)$, así que hay **asociatividad**. Por el punto 1, $e \in H$, y para todo $a \in H$, $e·a=a$, así que hay **neutro**. Por el punto 3, para todo $a \in H$, $a^{-1} \in H$ y $a^{-1}·a=e$, así que hay **inverso**. Reunidos los cuatro axiomas, $H \leq G$.

Las tres condiciones se pueden juntar en una sola:

>[!general] Criterio en un paso
>>[!teorema] Teorema
>> Sea $H \subseteq G$ no vacío. Luego $H \leq G$ si y solo si, para todo $a,b \in H$, $a·b^{-1} \in H$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Si $H \leq G$ y $a,b \in H$, por el **criterio del subgrupo** $b^{-1} \in H$, y luego $a·b^{-1} \in H$.
>> - _Sentido $\Leftarrow$_: Como $H$ no es vacío, existe algún $x \in H$. Con $a=b=x$, obtenemos $x·x^{-1}=e \in H$. Ahora, sea $b \in H$. Con $a=e$, obtenemos $e·b^{-1}=b^{-1} \in H$. Por último, sean $a,b \in H$. Como $b^{-1} \in H$, aplicando la hipótesis a $a$ y $b^{-1}$, obtenemos $a·(b^{-1})^{-1} \in H$, y por **inverso del inverso**, $a·b \in H$. Se cumplen los tres puntos del **criterio del subgrupo**, así que $H \leq G$.

Cuando $H$ es finito, basta con la clausura:

>[!general] Criterio para subconjuntos finitos
>>[!teorema] Teorema
>> Sea $H \subseteq G$ finito y no vacío tal que, para todo $a,b \in H$, $a·b \in H$. Luego $H \leq G$.
>
>>[!demostracion] Demostración
>> Sea $a \in H$. Por clausura, todas las potencias $a,a^2,a^3,\dots$ están en $H$. Como $H$ es finito, el mismo argumento del **orden finito en grupos finitos** de [[Biyectividad del producto y orden]] muestra que existe un $n \in \mathbb{N}$ tal que $a^n=e$. Luego $e=a^n \in H$. Además, si $n=1$, $a=e$ y $a^{-1}=e \in H$. Si $n \geq 2$, $a^{n-1} \in H$ y $a^{n-1}·a=a^n=e$, así que $a^{-1}=a^{n-1} \in H$. Se cumplen los tres puntos del **criterio del subgrupo**, así que $H \leq G$.

La hipótesis de que $H$ sea finito es necesaria. En $(\mathbb{Z},+)$, el conjunto $\mathbb{N}_0=\{0,1,2,\dots\}$ no es vacío y es cerrado bajo la suma, pero no es un subgrupo, porque $1$ no tiene inverso dentro de $\mathbb{N}_0$. Lo que falla en la demostración es que las potencias de $1$, que en notación aditiva son $1,2,3,\dots$, nunca se repiten, así que nunca se vuelve al neutro.

## Ejemplos

>[!ejercicio] Ejercicio
> Sea $n \in \mathbb{N}$ y sea $n\mathbb{Z}=\{nk \mid k \in \mathbb{Z}\}$. Demuestra que $n\mathbb{Z} \leq \mathbb{Z}$.
>>[!demostracion]- Solución
>> En notación aditiva, el **criterio en un paso** dice que basta ver que $n\mathbb{Z}$ no es vacío y que, para todo $a,b \in n\mathbb{Z}$, $a-b \in n\mathbb{Z}$. Primero, $0=n·0 \in n\mathbb{Z}$. Ahora, sean $a,b \in n\mathbb{Z}$, es decir, $a=np$ y $b=nq$ con $p,q \in \mathbb{Z}$. Luego $a-b=n(p-q)$, con $p-q \in \mathbb{Z}$, así que $a-b \in n\mathbb{Z}$. Por lo tanto $n\mathbb{Z} \leq \mathbb{Z}$.

Otros ejemplos:

- En $D_n$, las rotaciones $R_n=\{e,r,\dots,r^{n-1}\}$ forman un subgrupo. En [[Grupo diedral]] vimos que $r^p \circ r^q=r^c$ con $c \in [0,n-1]$, así que $R_n$ es cerrado, y como es finito, basta el **criterio para subconjuntos finitos**. También $\{e,s\}$ es un subgrupo de $D_n$, porque $s^2=e$.
- En $\mathbb{Z}_6$, $\{[0],[2],[4]\}$ y $\{[0],[3]\}$ son subgrupos: los dos son cerrados bajo la suma y finitos.
- Los impares no son un subgrupo de $\mathbb{Z}$, porque no contienen al $0$. Tampoco lo es $\mathbb{N}_0$, porque, como vimos en [[Definiciones de grupo]], sus elementos no tienen inverso dentro de $\mathbb{N}_0$.

## Subgrupo generado por un elemento

Dado un elemento $a \in G$, ¿cuál es el subgrupo más pequeño que lo contiene? Tiene que contener a $a$, a sus potencias, por clausura, y a sus inversos. Esto lleva a la siguiente definición:

>[!definicion] Definición
> Sea $a \in G$. El **subgrupo generado** por $a$ es $\langle a \rangle \coloneqq \{a^k \mid k \in \mathbb{Z}\}$. En notación aditiva, $\langle a \rangle=\{ka \mid k \in \mathbb{Z}\}$.

>[!general] El subgrupo generado
>>[!teorema] Teorema
>> Sea $a \in G$. Luego $\langle a \rangle \leq G$, y si $H \leq G$ con $a \in H$, entonces $\langle a \rangle \subseteq H$. Es decir, $\langle a \rangle$ es el menor subgrupo de $G$ que contiene a $a$.
>
>>[!demostracion] Demostración
>> Como $a=a^1$, $\langle a \rangle$ no es vacío. Sean $a^i,a^j \in \langle a \rangle$. Por **suma de exponentes**, $a^i·(a^j)^{-1}=a^i·a^{-j}=a^{i-j}$, con $i-j \in \mathbb{Z}$, así que $a^i·(a^j)^{-1} \in \langle a \rangle$. Por el **criterio en un paso**, $\langle a \rangle \leq G$.
>>
>> Ahora, sea $H \leq G$ con $a \in H$. Por clausura e inducción, $a^k \in H$ para todo $k \in \mathbb{N}$. Por el **criterio del subgrupo**, $a^0=e \in H$ y, para todo $k \in \mathbb{N}$, $a^{-k}=(a^k)^{-1} \in H$. Luego $a^k \in H$ para todo $k \in \mathbb{Z}$, es decir, $\langle a \rangle \subseteq H$.

>[!general] Tamaño del subgrupo generado
>>[!teorema] Teorema
>> Sea $a \in G$. Si $\mathrm{ord}(a)=n$, entonces $\langle a \rangle=\{e,a,\dots,a^{n-1}\}$ y $|\langle a \rangle|=n$. Si $a$ tiene orden infinito, $\langle a \rangle$ es infinito.
>
>>[!demostracion] Demostración
>> Supongamos que $\mathrm{ord}(a)=n$. Sea $a^m \in \langle a \rangle$. Por el algoritmo de la división, $m=qn+r$ con $0 \leq r \leq n-1$, así que $m \equiv r \pmod{n}$, y por **potencias iguales**, $a^m=a^r$. Luego $\langle a \rangle \subseteq \{e,a,\dots,a^{n-1}\}$, y la otra inclusión es directa. Por **potencias iguales**, estos $n$ elementos son distintos, así que $|\langle a \rangle|=n$.
>>
>> Si $a$ tiene orden infinito, supongamos que $a^i=a^j$ con $i<j$. Multiplicando por $a^{-i}$, $a^{j-i}=e$ con $j-i \in \mathbb{N}$, lo cual contradice que el orden sea infinito. Luego las potencias $a^k$, con $k \in \mathbb{Z}$, son todas distintas, y $\langle a \rangle$ es infinito.

Este teorema le da otro sentido al orden de un elemento: es la cantidad de elementos del subgrupo que genera. Por ejemplo, en $\mathbb{Z}_{12}$, $\langle [4] \rangle=\{[0],[4],[8]\}$ tiene $3$ elementos, igual que $\mathrm{ord}([4])=3$.

## Diagramas de subgrupos

Los subgrupos de un grupo están ordenados por la inclusión $\subseteq$, que es un orden parcial, como vimos en [[Relaciones de orden]]. Por eso se pueden dibujar con un diagrama de Hasse:

![[subgrupos-reticulos-z12-y-d3.svg|Dos diagramas de Hasse: a la izquierda los seis subgrupos de Z12, con la misma forma que los divisores de 12, y a la derecha los seis subgrupos de D3, con cuatro subgrupos entre el trivial y el grupo completo|640]]

*A la izquierda, los subgrupos de $\mathbb{Z}_{12}$. A la derecha, los de $D_3$. Un subgrupo está unido a otro más arriba si está contenido en él, sin otro subgrupo en medio.*

El diagrama de $\mathbb{Z}_{12}$ tiene exactamente la forma del diagrama de los divisores de $12$, solo que dado vuelta: $\langle [k] \rangle$ tiene $\frac{12}{\mathrm{mcd}(12,k)}$ elementos, y cada divisor de $12$ aparece una vez como tamaño de un subgrupo. Veremos por qué en [[Grupos cíclicos]].

## Ejercicios

>[!ejercicio] Ejercicio
> Sean $H,K \leq G$. Demuestra que $H \cap K \leq G$.
>>[!demostracion]- Solución
>> Como $e \in H$ y $e \in K$, $e \in H \cap K$, así que $H \cap K$ no es vacío. Sean $a,b \in H \cap K$. Como $a,b \in H$ y $H \leq G$, por el **criterio en un paso**, $a·b^{-1} \in H$. Del mismo modo, $a·b^{-1} \in K$. Luego $a·b^{-1} \in H \cap K$, y por el **criterio en un paso**, $H \cap K \leq G$.

>[!ejercicio] Ejercicio
> Demuestra que la unión de dos subgrupos no siempre es un subgrupo.
>>[!demostracion]- Solución
>> Basta un contraejemplo. En $\mathbb{Z}$, $2\mathbb{Z}$ y $3\mathbb{Z}$ son subgrupos. Pero $2 \in 2\mathbb{Z} \cup 3\mathbb{Z}$ y $3 \in 2\mathbb{Z} \cup 3\mathbb{Z}$, mientras que $2+3=5$ no es múltiplo de $2$ ni de $3$. Como falla la clausura, $2\mathbb{Z} \cup 3\mathbb{Z}$ no es un subgrupo de $\mathbb{Z}$.

>[!ejercicio] Ejercicio
> El **centro** de $G$ es $Z(G)=\{z \in G \mid z·g=g·z \text{ para todo } g \in G\}$, es decir, el conjunto de elementos que conmutan con todos. Demuestra que $Z(G) \leq G$.
>>[!demostracion]- Solución
>> Como $e·g=g=g·e$ para todo $g \in G$, $e \in Z(G)$. Sean $a,b \in Z(G)$. Primero, $b^{-1} \in Z(G)$: sea $g \in G$. Como $b·g=g·b$, multiplicando por $b^{-1}$ a ambos lados por la izquierda y por la derecha, obtenemos $g·b^{-1}=b^{-1}·g$. Ahora, para todo $g \in G$, $(a·b^{-1})·g=a·(g·b^{-1})=(g·a)·b^{-1}=g·(a·b^{-1})$, usando primero que $b^{-1}$ conmuta con $g$ y después que $a$ conmuta con $g$. Luego $a·b^{-1} \in Z(G)$, y por el **criterio en un paso**, $Z(G) \leq G$.
>>
>> Por ejemplo, el ejercicio de [[Grupo diedral]] muestra que, si $n$ es par, $r^{n/2} \in Z(D_n)$. Además, $G$ es abeliano si y solo si $Z(G)=G$.
