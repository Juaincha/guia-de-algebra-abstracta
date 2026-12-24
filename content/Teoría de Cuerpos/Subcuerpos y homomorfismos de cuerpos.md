---
description: Los subcuerpos, con un criterio para reconocerlos y Q(√2) como ejemplo, la intersección de subcuerpos, y los homomorfismos de cuerpos, que siempre son inyectivos, con la conjugación como ejemplo.
---
Así como en [[Subgrupos]] estudiamos los grupos que viven dentro de otro grupo, aquí estudiamos los cuerpos que viven dentro de otro cuerpo, y las funciones entre cuerpos que respetan las dos operaciones. En todo el artículo, $K$ y $L$ son cuerpos, como en [[Definición de cuerpo]].

## Subcuerpos

>[!definicion] Definición
> Un **subcuerpo** de $L$ es un subconjunto $K \subseteq L$ que es un cuerpo con la misma suma y la misma multiplicación de $L$.

Por ejemplo, $\mathbb{Q}$ es un subcuerpo de $\mathbb{R}$, y $\mathbb{R}$ es un subcuerpo de $\mathbb{C}$. Como con los subgrupos, no hace falta verificar todos los axiomas, porque la asociatividad, la conmutatividad y la distributividad se heredan de $L$.

>[!general] Criterio del subcuerpo
>>[!teorema] Teorema
>> Sea $K \subseteq L$. Luego $K$ es un subcuerpo de $L$ si y solo si:
>> 1. $1 \in K$.
>> 2. Para todo $a,b \in K$, $a-b \in K$.
>> 3. Para todo $a,b \in K$ con $b \neq 0$, $a·b^{-1} \in K$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Si $K$ es un subcuerpo, su $1$ es un neutro multiplicativo dentro de $L$, así que, por la unicidad del neutro en el grupo $(L \setminus \{0\},·)$, es el $1$ de $L$. Como $K$ es un cuerpo con las operaciones de $L$, es cerrado bajo la resta y bajo la división por elementos distintos de $0$.
>> - _Sentido $\Leftarrow$_: Por la condición 2 y el **criterio en un paso** de [[Subgrupos]], en notación aditiva, $(K,+)$ es un subgrupo de $(L,+)$, porque $K$ no es vacío. Como $1 \in K$ y $1 \neq 0$, el conjunto $K \setminus \{0\}$ no es vacío, y por la condición 3 y el mismo criterio, $(K \setminus \{0\},·)$ es un subgrupo de $(L \setminus \{0\},·)$. Ambos son abelianos porque los de $L$ lo son, y la distributividad se hereda. Por lo tanto $K$ es un cuerpo con las operaciones de $L$.

En el criterio no aparece el producto, pero se deduce: si $a,b \in K$ con $b \neq 0$, por la condición 3, $b^{-1}=1·b^{-1} \in K$, y otra vez por la condición 3, $a·b=a·(b^{-1})^{-1} \in K$. Si $b=0$, $a·b=0=1-1 \in K$.

**Dos no-ejemplos.** El criterio sirve también para ver que algo **no** es un subcuerpo, mostrando qué condición falla.

El primero es $\mathbb{Z} \subseteq \mathbb{Q}$, que cumple las condiciones 1 y 2, pero no la 3: $1·2^{-1}=\frac{1}{2} \notin \mathbb{Z}$.

El segundo es más sutil. Sea $\alpha=\sqrt[3]{2}$ y sea $S=\{a+b\alpha \mid a,b \in \mathbb{Q}\} \subseteq \mathbb{R}$. Contiene a $1$ y es cerrado bajo restas, pero no bajo productos, así que, por lo anterior, tampoco cumple la condición 3. En efecto, $\alpha·\alpha=\sqrt[3]{4}$, y si fuera $\alpha^2=a+b\alpha$ con $a,b \in \mathbb{Q}$, multiplicando por $\alpha$ y usando $\alpha^3=2$,

$$
2=a\alpha+b\alpha^2=a\alpha+b(a+b\alpha)=ab+(a+b^2)\alpha.
$$

El número $\alpha$ es irracional, por un argumento como el de $\sqrt{2}$ más abajo, así que tiene que ser $a+b^2=0$, porque si no, $\alpha=\frac{2-ab}{a+b^2}$ sería racional. Entonces $a=-b^2$ y $2=ab=-b^3$, así que $(-b)^3=2$ y $\alpha=-b$ sería racional, una contradicción. Para tener un cuerpo hay que agregar también $\sqrt[3]{4}$, como veremos en [[Elementos algebraicos y polinomio mínimo]].

## El ejemplo de Q(√2)

Sea $\mathbb{Q}(\sqrt{2})=\{a+b\sqrt{2} \mid a,b \in \mathbb{Q}\} \subseteq \mathbb{R}$. Es un subcuerpo de $\mathbb{R}$, y es el ejemplo más sencillo de un cuerpo estrictamente entre $\mathbb{Q}$ y $\mathbb{R}$.

>[!general] Q(√2) es un cuerpo
>>[!teorema] Teorema
>> $\mathbb{Q}(\sqrt{2})$ es un subcuerpo de $\mathbb{R}$.
>
>>[!demostracion] Demostración
>> Usemos el **criterio del subcuerpo**. Contiene a $1=1+0\sqrt{2}$. La resta de dos de sus elementos es $(a-c)+(b-d)\sqrt{2}$, que está en él. Para la división, basta ver que el inverso de un $a+b\sqrt{2} \neq 0$ está en $\mathbb{Q}(\sqrt{2})$, porque el producto de dos elementos de $\mathbb{Q}(\sqrt{2})$ también está: $(a+b\sqrt{2})(c+d\sqrt{2})=(ac+2bd)+(ad+bc)\sqrt{2}$. Multiplicando por el **conjugado** $a-b\sqrt{2}$:
>>
>> $$
>> (a+b\sqrt{2})(a-b\sqrt{2})=a^2-2b^2.
>> $$
>>
>> Este número es racional, y es distinto de $0$: si $a^2=2b^2$ con $b \neq 0$, entonces $\left(\frac{a}{b}\right)^2=2$, lo cual es imposible porque $\sqrt{2}$ es irracional, y si $b=0$, entonces $a \neq 0$ y $a^2 \neq 0$. Luego
>>
>> $$
>> (a+b\sqrt{2})^{-1}=\frac{a}{a^2-2b^2}-\frac{b}{a^2-2b^2}\sqrt{2} \in \mathbb{Q}(\sqrt{2}).
>> $$
>>
>> Por lo tanto $\mathbb{Q}(\sqrt{2})$ es un subcuerpo de $\mathbb{R}$.

Recordemos por qué $\sqrt{2}$ es irracional: si $\sqrt{2}=\frac{m}{n}$ con la fracción simplificada, entonces $m^2=2n^2$, así que $m^2$ es par y $m$ también, $m=2k$; luego $4k^2=2n^2$, $n^2=2k^2$ y $n$ también es par, lo que contradice que la fracción estaba simplificada. Esta es una demostración por contradicción, como en [[Métodos de demostración]].

Por ejemplo, $\frac{1}{1+\sqrt{2}}=\frac{1-\sqrt{2}}{1-2}=-1+\sqrt{2}$. Del mismo modo, $\mathbb{Q}(i)=\{a+bi \mid a,b \in \mathbb{Q}\}$ es un subcuerpo de $\mathbb{C}$, con $(a+bi)^{-1}=\frac{a-bi}{a^2+b^2}$.

## Intersecciones

>[!general] Intersección de subcuerpos
>>[!teorema] Teorema
>> Sea $\{K_j\}_{j \in J}$ una familia no vacía de subcuerpos de $L$. Luego $\bigcap_{j \in J} K_j$ es un subcuerpo de $L$.
>
>>[!demostracion] Demostración
>> Sea $F=\bigcap_j K_j$. Como $1 \in K_j$ para todo $j$, $1 \in F$. Si $a,b \in F$, entonces $a,b \in K_j$ para todo $j$, y como cada $K_j$ es un subcuerpo, $a-b \in K_j$ y, si $b \neq 0$, $a·b^{-1} \in K_j$. Luego $a-b \in F$ y $a·b^{-1} \in F$. Por el **criterio del subcuerpo**, $F$ es un subcuerpo.

Esto permite hablar del subcuerpo **más pequeño** que contiene a un conjunto dado: la intersección de todos los subcuerpos que lo contienen. Lo usaremos en [[Característica y cuerpo primo]] y en [[Extensiones y grado]].

## Homomorfismos de cuerpos

>[!definicion] Definición
> Un **homomorfismo de cuerpos** es una función $\varphi: K \to L$ tal que, para todo $a,b \in K$:
> 1. $\varphi(a+b)=\varphi(a)+\varphi(b)$.
> 2. $\varphi(a·b)=\varphi(a)·\varphi(b)$.
> 3. $\varphi(1)=1$.
>
> Un homomorfismo biyectivo es un **isomorfismo**, y un isomorfismo de $K$ en sí mismo es un **automorfismo**.

Por la primera condición, $\varphi$ es un homomorfismo de los grupos aditivos, así que, por las **propiedades de los homomorfismos** de [[Homomorfismos e isomorfismos]], $\varphi(0)=0$ y $\varphi(-a)=-\varphi(a)$.

>[!general] Los homomorfismos de cuerpos son inyectivos
>>[!teorema] Teorema
>> Sea $\varphi: K \to L$ un homomorfismo de cuerpos. Luego $\varphi(a^{-1})=\varphi(a)^{-1}$ para todo $a \neq 0$, y $\varphi$ es inyectivo.
>
>>[!demostracion] Demostración
>> Sea $a \neq 0$. Luego $\varphi(a)·\varphi(a^{-1})=\varphi(a·a^{-1})=\varphi(1)=1$. En particular, $\varphi(a) \neq 0$, porque si fuera $0$, por **multiplicar por cero**, el producto sería $0 \neq 1$. Así, $\varphi(a)$ tiene inverso, y es $\varphi(a^{-1})$. Para la inyectividad, si $\varphi(a)=\varphi(b)$, entonces $\varphi(a-b)=0$, y por lo anterior, $a-b=0$. Por lo tanto $\varphi$ es inyectivo.

Así, un homomorfismo de cuerpos $\varphi: K \to L$ siempre identifica a $K$ con una copia suya dentro de $L$, la imagen $\varphi(K)$, que es un subcuerpo de $L$, como se pide demostrar en un ejercicio. En [[Homomorfismos de anillos]] se ve el mismo resultado desde los ideales: el núcleo es un ideal, y un cuerpo no tiene ideales distintos de $\{0\}$ y de sí mismo.

## Ejemplos

- **Conjugación compleja.** La función $\mathbb{C} \to \mathbb{C}$, $z \mapsto \overline{z}$, es un automorfismo de $\mathbb{C}$, porque $\overline{z+w}=\overline{z}+\overline{w}$, $\overline{zw}=\overline{z}·\overline{w}$, $\overline{1}=1$, y es su propia inversa.
- **Conjugación en $\mathbb{Q}(\sqrt{2})$.** La función $\sigma(a+b\sqrt{2})=a-b\sqrt{2}$ es un automorfismo de $\mathbb{Q}(\sqrt{2})$, como se verifica abajo.

Antes de verificar nada, hay que ver que $\sigma$ está bien definida: la fórmula lee los números $a$ y $b$ de la escritura $a+b\sqrt{2}$, así que esa escritura tiene que ser única. Lo es: si $a+b\sqrt{2}=c+d\sqrt{2}$ con $b \neq d$, entonces $\sqrt{2}=\frac{a-c}{d-b}$ sería racional; luego $b=d$, y entonces $a=c$. Con eso, $\sigma$ respeta la suma, porque

$$
\sigma\big((a+b\sqrt{2})+(c+d\sqrt{2})\big)=(a+c)-(b+d)\sqrt{2}=(a-b\sqrt{2})+(c-d\sqrt{2}),
$$

y también el producto:

$$
\sigma\big((a+b\sqrt{2})(c+d\sqrt{2})\big)=(ac+2bd)-(ad+bc)\sqrt{2}=(a-b\sqrt{2})(c-d\sqrt{2}).
$$

Además $\sigma(1)=1$ y $\sigma(\sigma(x))=x$, así que es biyectiva. Notemos que $\sigma$ intercambia $\sqrt{2}$ y $-\sqrt{2}$, las dos raíces de $x^2-2$: desde $\mathbb{Q}$, son indistinguibles.

**Los homomorfismos mandan raíces en raíces.** Esto no es una casualidad de $\sigma$. Sea $\varphi: \mathbb{Q}(\sqrt{2}) \to \mathbb{R}$ cualquier homomorfismo de cuerpos. Con la misma demostración del segundo ejercicio de abajo, $\varphi$ deja fijo a cada racional: $\varphi(1)=1$ obliga a $\varphi(n)=n$ para los enteros, y luego $\varphi\left(\frac{m}{n}\right)=\frac{m}{n}$. Entonces

$$
\varphi(\sqrt{2})^2=\varphi(\sqrt{2}·\sqrt{2})=\varphi(2)=2,
$$

así que $\varphi(\sqrt{2})$ es una raíz de $x^2-2$, es decir, $\sqrt{2}$ o $-\sqrt{2}$. Y como $\varphi(a+b\sqrt{2})=a+b\,\varphi(\sqrt{2})$, el homomorfismo queda determinado por esa elección: es la identidad o es $\sigma$. Así, hay exactamente dos homomorfismos de $\mathbb{Q}(\sqrt{2})$ en $\mathbb{R}$. Contar los homomorfismos de un cuerpo mirando a dónde pueden ir las raíces es la idea de partida de la [[Teoría de Galois/index|Teoría de Galois]].

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $\varphi: K \to L$ un homomorfismo de cuerpos. Demuestra que la imagen $\varphi(K)$ es un subcuerpo de $L$.
>>[!demostracion]- Solución
>> Contiene a $\varphi(1)=1$. Si $\varphi(a),\varphi(b) \in \varphi(K)$, entonces $\varphi(a)-\varphi(b)=\varphi(a-b) \in \varphi(K)$, y si $\varphi(b) \neq 0$, entonces $b \neq 0$, porque $\varphi(0)=0$, y $\varphi(a)·\varphi(b)^{-1}=\varphi(a)·\varphi(b^{-1})=\varphi(a·b^{-1}) \in \varphi(K)$. Por el **criterio del subcuerpo**, es un subcuerpo.

>[!ejercicio] Ejercicio
> Demuestra que el único homomorfismo de cuerpos $\varphi: \mathbb{Q} \to \mathbb{Q}$ es la identidad.
>>[!demostracion]- Solución
>> Como $\varphi(1)=1$ y $\varphi$ respeta la suma, para todo $n \in \mathbb{N}$, $\varphi(n)=\varphi(1+\cdots+1)=n$, y $\varphi(-n)=-\varphi(n)=-n$. Así, $\varphi(m)=m$ para todo entero $m$. Para $\frac{m}{n}$ con $n \neq 0$, por **los homomorfismos de cuerpos son inyectivos**, $\varphi\left(\frac{m}{n}\right)=\varphi(m)·\varphi(n)^{-1}=\frac{m}{n}$. Por lo tanto $\varphi$ es la identidad.

>[!ejercicio] Ejercicio
> Calcula $\frac{3}{2-\sqrt{2}}$ como un elemento $a+b\sqrt{2}$ de $\mathbb{Q}(\sqrt{2})$.
>>[!demostracion]- Solución
>> Multiplicando arriba y abajo por el conjugado $2+\sqrt{2}$: $\frac{3(2+\sqrt{2})}{4-2}=\frac{6+3\sqrt{2}}{2}=3+\frac{3}{2}\sqrt{2}$.
