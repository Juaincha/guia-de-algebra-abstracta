---
description: Los grupos simples, que no tienen subgrupos normales propios, con la clasificación de los abelianos, el uso de los teoremas de Sylow para descartar órdenes y la demostración de que A_5 es simple.
---
Un subgrupo normal $N$ permite partir un grupo $G$ en dos piezas más pequeñas: $N$ y el cociente $G/N$. Los grupos simples son los que no se pueden partir así, y por eso se piensan como los "átomos" de la teoría de grupos finitos. En este artículo vemos cuáles son los grupos simples abelianos, cómo los [[Teoremas de Sylow]] descartan muchos órdenes y por qué $A_5$, el grupo de rotaciones del icosaedro, es simple. En todo el artículo, $(G,·)$ es un grupo con neutro $e$.

## Definición

>[!definicion] Definición
> Un grupo $G$ es **simple** si $G \neq \{e\}$ y sus únicos subgrupos normales son $\{e\}$ y $G$.

Todo grupo tiene a $\{e\}$ y a $G$ como subgrupos normales. Un grupo simple es uno que no tiene ningún otro.

## Los grupos simples abelianos

>[!general] Grupos simples abelianos
>>[!teorema] Teorema
>> Sea $G$ un grupo abeliano. Luego $G$ es simple si y solo si $G \cong \mathbb{Z}_p$ para algún primo $p$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Leftarrow$_: Por el **teorema de Lagrange**, los subgrupos de $\mathbb{Z}_p$ tienen orden $1$ o $p$, así que son $\{[0]\}$ y $\mathbb{Z}_p$. Luego $\mathbb{Z}_p$ es simple.
>> - _Sentido $\Rightarrow$_: Sea $G$ simple y abeliano. En un grupo abeliano todo subgrupo es normal, porque $g·h·g^{-1}=h$. Luego los únicos subgrupos de $G$ son $\{e\}$ y $G$. Como $G \neq \{e\}$, existe $a \neq e$, y $\langle a \rangle$ es un subgrupo distinto de $\{e\}$, así que $\langle a \rangle=G$, y $G$ es cíclico. Si $G$ fuera infinito, sería isomorfo a $\mathbb{Z}$ por la **clasificación de los grupos cíclicos**, y $2\mathbb{Z}$ sería un subgrupo distinto de $\{0\}$ y de $\mathbb{Z}$. Luego $G$ es finito, de orden $n>1$. Sea $q$ un primo que divide a $n$. Por el **teorema de Cauchy**, $G$ tiene un subgrupo de orden $q$, que no es $\{e\}$, así que es $G$ y $n=q$. Por lo tanto $G \cong \mathbb{Z}_q$.

Así, los grupos simples abelianos ya están todos identificados. Los interesantes son los no abelianos.

## Descartar órdenes con Sylow

Por **un subgrupo de Sylow es normal si y solo si es el único**, si para algún primo $p$ que divide a $|G|$ se tiene $n_p=1$ y $|G|$ no es una potencia de $p$, entonces el $p$-subgrupo de Sylow es un subgrupo normal distinto de $\{e\}$ y de $G$, y $G$ no es simple. Además, un $p$-grupo $G$ de orden $p^n$ con $n \geq 2$ tampoco es simple. Por **el centro de un p-grupo no es trivial** de [[Ecuación de clases y centro de un grupo]], $Z(G) \neq \{e\}$, y el centro siempre es normal. Si $Z(G) \neq G$, es un subgrupo normal distinto de $\{e\}$ y de $G$. Si $Z(G)=G$, el grupo es abeliano, y por el teorema anterior solo podría ser simple si fuera $\mathbb{Z}_p$, que tiene orden $p$ y no $p^n$.

>[!general] No hay grupos simples de orden pq
>>[!teorema] Teorema
>> Sean $p<q$ primos y sea $|G|=p·q$. Luego $G$ no es simple.
>
>>[!demostracion] Demostración
>> Por el **tercer teorema de Sylow**, $n_q$ divide a $p$ y $n_q \equiv 1 \pmod q$. Los divisores de $p$ son $1$ y $p$, y como $1<p<q$, $p \not\equiv 1 \pmod q$. Luego $n_q=1$, y el $q$-subgrupo de Sylow, que tiene orden $q$, es normal. Como $1<q<p·q$, es distinto de $\{e\}$ y de $G$. Por lo tanto $G$ no es simple.

Cuando la cuenta de Sylow deja más de una posibilidad, a veces se puede terminar contando elementos.

**Ejemplo: orden 56.** Sea $|G|=56=2^3·7$. Por el **tercer teorema de Sylow**, $n_7$ divide a $8$ y $n_7 \equiv 1 \pmod 7$, así que $n_7 \in \{1,8\}$. Si $n_7=1$, el $7$-subgrupo de Sylow es normal y $G$ no es simple. Supongamos entonces que $n_7=8$. Dos $7$-subgrupos de Sylow distintos solo comparten el neutro, porque su intersección es un subgrupo de ambos y, por el **teorema de Lagrange**, tiene orden $1$ o $7$. Cada uno tiene $6$ elementos de orden $7$, así que $G$ tiene $8·6=48$ elementos de orden $7$, y quedan $56-48=8$ elementos de otros órdenes. Un $2$-subgrupo de Sylow tiene $8$ elementos, y ninguno tiene orden $7$, porque sus órdenes dividen a $8$. Luego cada $2$-subgrupo de Sylow está formado exactamente por esos $8$ elementos, así que hay uno solo, y es normal. En los dos casos, $G$ no es simple.

En el ejercicio de [[Teoremas de Sylow]] vimos que todo grupo de orden $12$ tiene un subgrupo de Sylow normal, así que tampoco hay grupos simples de orden $12$. Con argumentos de este tipo se puede verificar que ningún grupo de orden menor que $60$ es simple, salvo los de orden primo. El primer grupo simple no abeliano tiene orden $60$.

## Los subgrupos normales son uniones de clases

Para demostrar que un grupo es simple conviene mirar sus clases de conjugación, que estudiamos en [[Ecuación de clases y centro de un grupo]].

>[!general] Un subgrupo normal es unión de clases de conjugación
>>[!teorema] Teorema
>> Sea $N \trianglelefteq G$. Si $x \in N$, entonces $\mathrm{cl}(x) \subseteq N$. Es decir, $N$ es la unión de las clases de conjugación de sus elementos.
>
>>[!demostracion] Demostración
>> Sea $x \in N$. Todo elemento de $\mathrm{cl}(x)$ es de la forma $a·x·a^{-1}$ con $a \in G$, y por el **criterio de normalidad**, $a·x·a^{-1} \in N$. Luego $\mathrm{cl}(x) \subseteq N$. Como cada $x \in N$ está en su propia clase, $N$ es la unión de las clases de sus elementos.

Así, si $G$ es finito, el orden de un subgrupo normal es una suma de tamaños de clases de conjugación que incluye a la clase $\{e\}$, y además, por el **teorema de Lagrange**, divide a $|G|$.

## Conjugar permutaciones

Para contar las clases de $A_5$ necesitamos saber cómo se conjugan las permutaciones. Como vimos en [[Clases de conjugación del grupo simétrico]], conjugar es renombrar.

>[!general] Conjugar un ciclo es renombrar sus elementos
>>[!teorema] Teorema
>> Sean $\tau \in S_n$ y $a_1,\dots,a_k$ elementos distintos. Luego $\tau \circ (a_1a_2\cdots a_k) \circ \tau^{-1}=(\tau(a_1)\,\tau(a_2)\cdots\tau(a_k))$.
>
>>[!demostracion] Demostración
>> Sea $\sigma=(a_1\cdots a_k)$ y sea $b \in \{1,\dots,n\}$. Si $b=\tau(a_i)$ con $i<k$, entonces $\tau \circ \sigma \circ \tau^{-1}(b)=\tau(\sigma(a_i))=\tau(a_{i+1})$. Del mismo modo, si $b=\tau(a_k)$, entonces $\tau \circ \sigma \circ \tau^{-1}(b)=\tau(a_1)$. Si $b$ no es ninguno de los $\tau(a_i)$, entonces $\tau^{-1}(b)$ no es ninguno de los $a_i$, así que $\sigma$ lo deja fijo y $\tau \circ \sigma \circ \tau^{-1}(b)=\tau(\tau^{-1}(b))=b$. Estas son exactamente las reglas del ciclo $(\tau(a_1)\cdots\tau(a_k))$. Por lo tanto ambas permutaciones son iguales.

Como $\tau \circ (\alpha \circ \beta) \circ \tau^{-1}=(\tau \circ \alpha \circ \tau^{-1}) \circ (\tau \circ \beta \circ \tau^{-1})$, conjugar una permutación escrita en ciclos disjuntos renombra cada ciclo, y el resultado tiene ciclos del mismo largo. Recíprocamente, si dos permutaciones tienen ciclos disjuntos de los mismos largos, se puede elegir $\tau$ que mande los elementos de una, ciclo por ciclo, a los de la otra. Luego, en $S_n$, dos permutaciones son conjugadas si y solo si sus ciclos disjuntos tienen los mismos largos.

## A₅ es simple

$A_5$ tiene $\frac{5!}{2}=60$ elementos. Según sus ciclos disjuntos, y usando que un ciclo de largo $k$ tiene signo $(-1)^{k-1}$, como vimos en [[Signo de una permutación y grupo alternante]], las permutaciones pares de $S_5$ son:

- La identidad.
- Los productos de dos transposiciones disjuntas, como $(12)(34)$. Hay $15$: se elige el elemento que queda fijo de $5$ maneras, y los otros cuatro se separan en dos pares de $3$ maneras.
- Los ciclos de tres elementos, como $(123)$. Hay $20$: se eligen los tres elementos de $10$ maneras, y con cada elección hay $2$ ciclos.
- Los ciclos de cinco elementos, como $(12345)$. Hay $24$: fijando el $1$ al principio, los otros cuatro se ordenan de $4!=24$ maneras.

Efectivamente, $1+15+20+24=60$. Por lo anterior, cada uno de estos tipos es una clase de conjugación de $S_5$. Pero en $A_5$ solo se puede conjugar por permutaciones pares, así que una clase de $S_5$ podría partirse en varias clases de $A_5$. Para contarlas usamos el **tamaño de una clase de conjugación**, que dice que $|\mathrm{cl}(x)|=[G:C_G(x)]$.

>[!general] Centralizadores en A_n
>>[!teorema] Teorema
>> Sea $\sigma \in A_n$. Si $C_{S_n}(\sigma)$ contiene una permutación impar, entonces la clase de $\sigma$ en $A_n$ es igual a su clase en $S_n$.
>
>>[!demostracion] Demostración
>> Sea $C=C_{S_n}(\sigma)$, y sea $C'=C \cap A_n=C_{A_n}(\sigma)$, que es el núcleo del signo restringido a $C$. Como $C$ contiene una permutación impar, el signo restringido a $C$ es sobreyectivo sobre $\{1,-1\}$, y por la **consecuencia para grupos finitos** del [[Primer teorema de isomorfía]], $|C|=2·|C'|$. Por el **tamaño de una clase de conjugación**, la clase de $\sigma$ en $A_n$ tiene $\frac{n!/2}{|C'|}=\frac{n!/2}{|C|/2}=\frac{n!}{|C|}$ elementos, que es el tamaño de su clase en $S_n$. Como la clase en $A_n$ está contenida en la clase en $S_n$ y ambas tienen el mismo tamaño, son iguales.

Apliquemos esto a cada tipo de permutación par de $S_5$:

- $(12)(34)$ conmuta con la transposición $(12)$, que es impar. Luego sus $15$ conjugados en $S_5$ forman una sola clase en $A_5$.
- $(123)$ conmuta con la transposición $(45)$, porque no comparten elementos. Luego sus $20$ conjugados forman una sola clase en $A_5$.
- Sea $\sigma=(12345)$. Su clase en $S_5$ tiene $24$ elementos, así que $|C_{S_5}(\sigma)|=\frac{120}{24}=5$. Como $\langle \sigma \rangle \subseteq C_{S_5}(\sigma)$ y tiene $5$ elementos, $C_{S_5}(\sigma)=\langle \sigma \rangle$, que solo tiene permutaciones pares. Luego $|C_{A_5}(\sigma)|=5$, y la clase de $\sigma$ en $A_5$ tiene $\frac{60}{5}=12$ elementos. Los $24$ ciclos de cinco elementos se parten en dos clases de $12$, la de $(12345)$ y la de $(12345)^2=(13524)$.

Luego las clases de conjugación de $A_5$ tienen $1$, $15$, $20$, $12$ y $12$ elementos.

La idea de la demostración que sigue es que un subgrupo normal no puede tomar elementos sueltos: si contiene a un elemento, contiene a toda su clase. Así, un subgrupo normal de $A_5$ se arma con clases enteras, y basta ver que ninguna combinación de clases tiene un tamaño compatible con el **teorema de Lagrange**, salvo las dos triviales.

![[simples-clases-a5.svg|Una grilla de sesenta casillas pintadas en cinco colores según las clases de conjugación de A5, con una leyenda que da un representante de cada clase, su tamaño y el giro del icosaedro que le corresponde|660]]

*Las $60$ permutaciones de $A_5$ separadas en sus clases de conjugación. Si se ve $A_5$ como el grupo de rotaciones del icosaedro, cada clase es un tipo de giro: en torno a los ejes que unen aristas opuestas, caras opuestas o vértices opuestos. La leyenda da un representante de cada clase, su tamaño y sus ángulos de giro, con $0^\circ$ para la identidad.*

>[!general] A₅ es simple
>>[!teorema] Teorema
>> El grupo $A_5$ es simple.
>
>>[!demostracion] Demostración
>> Sea $N \trianglelefteq A_5$. Por **un subgrupo normal es unión de clases de conjugación**, $|N|$ es la suma de los tamaños de algunas clases de $A_5$, y como $\mathrm{id} \in N$, la suma incluye a la clase $\{\mathrm{id}\}$. Es decir, $|N|=1+s$, donde $s$ es una suma de algunos de los números $15$, $20$, $12$ y $12$, cada uno usado a lo más una vez. Las sumas posibles son:
>>
>> $$
>> 1,\ 13,\ 16,\ 21,\ 25,\ 28,\ 33,\ 36,\ 40,\ 45,\ 48,\ 60.
>> $$
>>
>> Por el **teorema de Lagrange**, $|N|$ divide a $60$, cuyos divisores son $1,2,3,4,5,6,10,12,15,20,30$ y $60$. Los únicos números que aparecen en ambas listas son $1$ y $60$. Luego $N=\{\mathrm{id}\}$ o $N=A_5$. Como $A_5 \neq \{\mathrm{id}\}$, por lo tanto $A_5$ es simple.

Se puede demostrar, con más trabajo, que $A_n$ es simple para todo $n \geq 5$, y que $A_5$ es, salvo isomorfismo, el único grupo simple de orden $60$. En cambio, $A_4$ no es simple, porque vimos en [[Teoremas de Sylow]] que $V \trianglelefteq A_4$. Esa diferencia entre $A_4$ y $A_5$ es la razón algebraica de que haya fórmulas con raíces para resolver ecuaciones de grado $4$, pero no de grado $5$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que no existe un grupo simple de orden $30$.
>>[!demostracion]- Solución
>> Sea $|G|=30=2·3·5$ y supongamos que $G$ es simple. Por el **tercer teorema de Sylow**, $n_5$ divide a $6$ y $n_5 \equiv 1 \pmod 5$, así que $n_5 \in \{1,6\}$, y $n_3$ divide a $10$ y $n_3 \equiv 1 \pmod 3$, así que $n_3 \in \{1,10\}$. Como $G$ es simple, ningún subgrupo de Sylow es normal, así que $n_5=6$ y $n_3=10$. Dos $5$-subgrupos de Sylow distintos solo comparten el neutro, por el **teorema de Lagrange**, así que los seis aportan $6·4=24$ elementos de orden $5$. Del mismo modo, los diez $3$-subgrupos de Sylow aportan $10·2=20$ elementos de orden $3$. Luego $G$ tendría al menos $24+20=44$ elementos, lo cual es una contradicción con $|G|=30$. Por lo tanto no existe un grupo simple de orden $30$.

>[!ejercicio] Ejercicio
> Sea $\varphi: G \to G'$ un homomorfismo con $G$ simple. Demuestra que $\varphi$ es inyectivo o manda todo $G$ al neutro.
>>[!demostracion]- Solución
>> Como vimos en [[Subgrupos normales y grupos cociente]], $\ker \varphi \trianglelefteq G$. Como $G$ es simple, $\ker \varphi=\{e\}$ o $\ker \varphi=G$. En el primer caso, por **inyectividad y núcleo**, $\varphi$ es inyectivo. En el segundo, $\varphi(g)=e'$ para todo $g \in G$.

>[!ejercicio] Ejercicio
> Calcula las clases de conjugación de $S_4$ y comprueba que su ecuación de clases es $24=1+6+3+8+6$.
>>[!demostracion]- Solución
>> Por **conjugar un ciclo es renombrar sus elementos**, las clases de $S_4$ son los tipos de permutaciones según los largos de sus ciclos disjuntos. La identidad forma una clase. Las transposiciones son $\binom{4}{2}=6$. Los productos de dos transposiciones disjuntas son $3$. Los ciclos de tres elementos son $4·2=8$. Los ciclos de cuatro elementos son $3!=6$, fijando el $1$ al principio. Como $1+6+3+8+6=24=|S_4|$, estas son todas las clases, y la identidad es el único elemento del centro, así que la ecuación de clases es $24=1+6+3+8+6$.
