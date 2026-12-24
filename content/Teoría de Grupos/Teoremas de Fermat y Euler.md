---
description: "El grupo de las unidades módulo n, formado por las clases coprimas con n con la multiplicación, la función φ de Euler, y los teoremas de Euler y el pequeño teorema de Fermat como consecuencias del teorema de Lagrange."
---
¿Cuál es la última cifra de $7^{222}$? ¿Y el resto de $2^{100}$ al dividirlo por $13$? Hay una respuesta rápida, que viene del teorema de Lagrange aplicado a un grupo de números módulo $n$, esta vez con la multiplicación en vez de la suma. En este artículo vemos ese grupo y los dos teoremas que salen de él: el teorema de Euler y el **pequeño teorema de Fermat**, uno de los resultados más usados de la teoría de números, por ejemplo en la criptografía.

## Repaso

Por [[Clases laterales y teorema de Lagrange]], si $G$ es un grupo finito y $a \in G$, entonces $a^{|G|}=e$: es el teorema **el orden de un elemento divide al orden del grupo**.

Por [[Grupo aditivo de enteros mod n]], $\mathbb{Z}_n=\{[0],[1],\dots,[n-1]\}$ es el conjunto de las clases de congruencia módulo $n$, con la suma $[a]+[b]=[a+b]$. Por **las congruencias se suman y se multiplican**, de [[Congruencias]], también se puede multiplicar clases con $[a][b]=[ab]$: si $a \equiv a'$ y $b \equiv b'$, entonces $ab \equiv a'b'$, así que el resultado no depende de los representantes. Esta multiplicación es asociativa y conmutativa, y tiene neutro $[1]$, porque la de $\mathbb{Z}$ lo es. Pero $\mathbb{Z}_n$ no es un grupo con ella, porque $[0]$ no tiene inverso.

## El grupo de las unidades

Por **inversos módulo $n$**, de [[Congruencias]], $[a]$ tiene un inverso para la multiplicación si y solo si $\mathrm{mcd}(a,n)=1$. Esto no depende del representante, porque $\mathrm{mcd}(a+kn,n)=\mathrm{mcd}(a,n)$: los divisores comunes de $a$ y $n$ son los mismos que los de $a+kn$ y $n$.

>[!definicion] Definición
> El **grupo de las unidades módulo $n$** es
> $$
> \mathbb{Z}_n^\times=\{[a] \in \mathbb{Z}_n \mid \mathrm{mcd}(a,n)=1\},
> $$
> con la multiplicación de clases. La cantidad de sus elementos es la **función $\varphi$ de Euler**: $\varphi(n)=|\mathbb{Z}_n^\times|$, la cantidad de enteros entre $1$ y $n$ coprimos con $n$.

>[!general] Las unidades forman un grupo
>>[!teorema] Teorema
>> $\mathbb{Z}_n^\times$ es un grupo abeliano.
>
>>[!demostracion] Demostración
>> Es cerrado: si $[a]$ y $[b]$ tienen inversos $[x]$ y $[y]$, entonces $[ab][xy]=[ax][by]=[1]$, así que $[ab]$ tiene inverso y está en $\mathbb{Z}_n^\times$. La asociatividad y la conmutatividad vienen de $\mathbb{Z}$, el neutro es $[1]$, que está porque $\mathrm{mcd}(1,n)=1$, y cada elemento tiene inverso por la definición. El inverso $[x]$ de $[a]$ también está en $\mathbb{Z}_n^\times$, porque su inverso es $[a]$.

**Ejemplos.**
- $\mathbb{Z}_8^\times=\{[1],[3],[5],[7]\}$ y $\mathbb{Z}_{10}^\times=\{[1],[3],[7],[9]\}$, así que $\varphi(8)=\varphi(10)=4$.
- Si $p$ es primo, todos los $1,\dots,p-1$ son coprimos con $p$, así que $\varphi(p)=p-1$.
- Si $p$ es primo, los números entre $1$ y $p^k$ que no son coprimos con $p^k$ son los múltiplos de $p$, que son $p^{k-1}$. Así, $\varphi(p^k)=p^k-p^{k-1}$. Por ejemplo, $\varphi(8)=8-4=4$ y $\varphi(9)=9-3=6$.

Los dos grupos de $4$ elementos del primer ejemplo no son el mismo grupo con otros nombres, como muestran sus tablas: en uno, todo elemento al cuadrado da $[1]$, y en el otro no. En [[Homomorfismos e isomorfismos]] diremos que no son isomorfos.

![[grupos-unidades-8-y-10.svg|Dos tablas de multiplicación de cuatro por cuatro. La de las unidades módulo 8, con 1, 3, 5 y 7, tiene un 1 en toda la diagonal. La de las unidades módulo 10, en el orden 1, 3, 9 y 7, tiene los colores en franjas diagonales, como la tabla de un grupo cíclico|560]]

*Las tablas de $\mathbb{Z}_8^\times$ y $\mathbb{Z}_{10}^\times$. En $\mathbb{Z}_8^\times$, todo elemento al cuadrado da $[1]$: es como el grupo de Klein. En $\mathbb{Z}_{10}^\times$, las potencias de $[3]$ son $[3],[9],[7],[1]$, así que es cíclico, como $\mathbb{Z}_4$.*

## Los teoremas de Euler y Fermat

>[!general] Teorema de Euler
>>[!teorema] Teorema
>> Si $\mathrm{mcd}(a,n)=1$, entonces $a^{\varphi(n)} \equiv 1 \pmod n$.
>
>>[!demostracion] Demostración
>> $[a]$ está en el grupo $\mathbb{Z}_n^\times$, que tiene $\varphi(n)$ elementos. Por **el orden de un elemento divide al orden del grupo**, $[a]^{\varphi(n)}=[1]$, es decir, $[a^{\varphi(n)}]=[1]$.

>[!general] Pequeño teorema de Fermat
>>[!teorema] Teorema
>> Sea $p$ primo. Si $p \nmid a$, entonces $a^{p-1} \equiv 1 \pmod p$. Para todo entero $a$, $a^p \equiv a \pmod p$.
>
>>[!demostracion] Demostración
>> Si $p \nmid a$, entonces $\mathrm{mcd}(a,p)=1$, y como $\varphi(p)=p-1$, es el **teorema de Euler**. Multiplicando por $a$, $a^p \equiv a$. Si $p \mid a$, los dos lados de $a^p \equiv a$ son $\equiv 0$.

**Ejemplos.**
- **La última cifra de $7^{222}$.** Como $\varphi(10)=4$, $7^4 \equiv 1 \pmod{10}$. Como $222=4·55+2$, $7^{222}=(7^4)^{55}·7^2 \equiv 49 \equiv 9$. La última cifra es $9$.
- **El resto de $2^{100}$ módulo $13$.** Por Fermat, $2^{12} \equiv 1 \pmod{13}$. Como $100=12·8+4$, $2^{100} \equiv 2^4=16 \equiv 3$.
- **Un test de primalidad.** Si $n$ es primo, $2^{n-1} \equiv 1 \pmod n$. Así que si $2^{n-1} \not\equiv 1$, $n$ es compuesto, sin necesidad de encontrar un factor. Por ejemplo, $2^{14} \equiv 4 \pmod{15}$, y $15$ es compuesto. El recíproco es falso: $2^{340} \equiv 1 \pmod{341}$, pero $341=11·31$.

El teorema de Euler es lo que hace funcionar el sistema de cifrado RSA, que protege buena parte de las comunicaciones en internet.

## Otra demostración del teorema de Euler

La demostración con el teorema de Lagrange es corta, pero esconde un poco de dónde sale el resultado. Hay otra forma de verlo, que usa solo que multiplicar por un elemento fijo reordena el grupo. Tomemos $n=7$ y $a=3$. Si multiplicamos cada elemento de $\mathbb{Z}_7^\times=\{[1],[2],\dots,[6]\}$ por $[3]$, obtenemos $[3],[6],[2],[5],[1],[4]$: los mismos seis elementos, en otro orden. Esto es la **biyectividad del producto** de [[Biyectividad del producto y orden]].

![[teoremas-fermat-multiplicar-por-3-mod-7.svg|Dos filas con las clases de uno a seis en cajas de colores, unidas por flechas que llevan cada clase de arriba a su producto por tres abajo|620]]

*Multiplicar por $[3]$ en $\mathbb{Z}_7^\times$. Cada clase de abajo recibe exactamente una flecha: por ejemplo, $[3]·[5]=[15]=[1]$ y $[3]·[6]=[18]=[4]$.*

Como la multiplicación es conmutativa, el producto de los seis elementos no depende del orden en que se multipliquen, así que el producto de la fila de arriba es igual al de la fila de abajo:
$$
([3]·[1])·([3]·[2])\cdots([3]·[6])=[1]·[2]\cdots[6].
$$
Reordenando, el lado izquierdo es $[3]^6·([1]·[2]\cdots[6])$. Como $[1]·[2]\cdots[6]$ es un elemento del grupo, podemos cancelarlo, y obtenemos $[3]^6=[1]$, es decir, $3^6 \equiv 1 \pmod 7$. Efectivamente, $3^6=729=104·7+1$.

El mismo argumento funciona para cualquier $n$ y cualquier $[a] \in \mathbb{Z}_n^\times$. Sea $P$ el producto de los $\varphi(n)$ elementos de $\mathbb{Z}_n^\times$. Multiplicar cada uno por $[a]$ los reordena, así que el producto de los $\varphi(n)$ resultados también es $P$, y por otro lado es $[a]^{\varphi(n)}·P$. Cancelando $P$, se obtiene $[a]^{\varphi(n)}=[1]$, que es el **teorema de Euler**.

## Cómo calcular φ

Por la factorización en primos de [[Números primos y factorización]], para calcular $\varphi(n)$ basta saber $\varphi$ en las potencias de primos, porque $\varphi(mn)=\varphi(m)\varphi(n)$ cuando $m$ y $n$ son coprimos. Eso sale del teorema chino del resto, y se demuestra en [[El grupo de unidades módulo n]]. Con eso, si $n=p_1^{k_1}\cdots p_r^{k_r}$,
$$
\varphi(n)=\prod_{i=1}^r \left(p_i^{k_i}-p_i^{k_i-1}\right)=n\prod_{i=1}^r\left(1-\frac{1}{p_i}\right).
$$
Por ejemplo, $\varphi(10)=\varphi(2)\varphi(5)=1·4=4$ y $\varphi(360)=\varphi(8)\varphi(9)\varphi(5)=4·6·4=96$.

## Ejercicios

>[!ejercicio] Ejercicio
> Escribe los elementos de $\mathbb{Z}_{12}^\times$ y comprueba que todos cumplen $x^2=[1]$. ¿Contradice eso el teorema de Euler?
>>[!demostracion]- Solución
>> $\mathbb{Z}_{12}^\times=\{[1],[5],[7],[11]\}$, y $5^2=25$, $7^2=49$ y $11^2=121$ son todos $\equiv 1 \pmod{12}$. No hay contradicción: Euler dice que $x^4=[1]$, porque $\varphi(12)=4$, y eso es consecuencia de $x^2=[1]$. El orden de un elemento divide a $\varphi(n)$, pero no tiene por qué ser igual.

>[!ejercicio] Ejercicio
> Calcula el resto de $3^{1000}$ al dividirlo por $7$, y las dos últimas cifras de $3^{40}$.
>>[!demostracion]- Solución
>> Por Fermat, $3^6 \equiv 1 \pmod 7$, y $1000=6·166+4$, así que $3^{1000} \equiv 3^4=81 \equiv 4$. Las dos últimas cifras son el resto módulo $100$. Como $\varphi(100)=\varphi(4)\varphi(25)=2·20=40$, por Euler $3^{40} \equiv 1 \pmod{100}$: termina en $01$.

>[!ejercicio] Ejercicio
> Demuestra que $n^5-n$ es múltiplo de $30$ para todo entero $n$.
>>[!demostracion]- Solución
>> Por Fermat con $p=5$, $n^5 \equiv n \pmod 5$. Con $p=3$, $n^3 \equiv n$, así que $n^5=n^3·n^2 \equiv n·n^2=n^3 \equiv n \pmod 3$. Con $p=2$, $n^2 \equiv n$, y de la misma forma $n^5 \equiv n \pmod 2$. Así, $2$, $3$ y $5$ dividen a $n^5-n$, y como son primos distintos, su producto $30$ también, por la factorización única.
