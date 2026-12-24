---
description: Los subanillos, que son anillos dentro de un anillo, y los ideales, que absorben la multiplicación y juegan para los anillos el papel de los subgrupos normales, con los ideales de Z y de Z_n como ejemplo.
---
En [[Subgrupos]] estudiamos los grupos que viven dentro de otro grupo, y en [[Subgrupos normales y grupos cociente]] vimos que los subgrupos normales son justo los que permiten formar un cociente. Para los anillos pasa algo parecido, pero los dos papeles los cumplen objetos distintos: los subanillos son los anillos dentro de un anillo, y los ideales son los que permiten formar un cociente. En todo el artículo, $R$ es un anillo.

## Subanillos

>[!definicion] Definición
> Un **subanillo** de $R$ es un subconjunto $S \subseteq R$ que es un anillo con las mismas operaciones de $R$ y el mismo $1$.

Como con los subgrupos, no hace falta verificar todos los axiomas: la asociatividad y la distributividad se heredan de $R$.

>[!general] Criterio del subanillo
>>[!teorema] Teorema
>> Sea $S \subseteq R$. Luego $S$ es un subanillo de $R$ si y solo si $1 \in S$ y, para todo $a,b \in S$, $a-b \in S$ y $a·b \in S$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Si $S$ es un subanillo, contiene al $1$ por definición, y como es un anillo con las operaciones de $R$, es cerrado bajo la resta y la multiplicación.
>> - _Sentido $\Leftarrow$_: Como $1 \in S$, $S$ no es vacío, y como es cerrado bajo la resta, por el **criterio en un paso** de [[Subgrupos]] en notación aditiva, $(S,+)$ es un subgrupo de $(R,+)$, que es abeliano porque $R$ lo es. La multiplicación es cerrada en $S$ por hipótesis, y es asociativa y distributiva porque lo es en $R$. Como $1 \in S$, hay neutro multiplicativo. Por lo tanto $S$ es un anillo con las operaciones de $R$.

Por ejemplo, $\mathbb{Z}$ es un subanillo de $\mathbb{Q}$, que es un subanillo de $\mathbb{R}$, que es un subanillo de $\mathbb{C}$. El conjunto $\mathbb{Z}[i]=\{a+bi \mid a,b \in \mathbb{Z}\}$, de los **enteros de Gauss**, es un subanillo de $\mathbb{C}$, porque contiene a $1$ y $(a+bi)(c+di)=(ac-bd)+(ad+bc)i$ tiene coeficientes enteros. En cambio, $2\mathbb{Z}$ no es un subanillo de $\mathbb{Z}$, porque no contiene a $1$.

## Ideales

Los enteros pares no son un subanillo, pero tienen una propiedad más fuerte: cualquier entero multiplicado por un par da un par. Esa es la propiedad que permite formar un cociente.

Para ver por qué, pensemos qué significa formar un cociente $R/I$: es construir un anillo nuevo en el que los elementos de $I$ se vuelven $0$, como en $\mathbb{Z}_n$ los múltiplos de $n$ se vuelven $[0]$. Si $a \in I$ se vuelve $0$, entonces, para cualquier $r \in R$, el producto $r·a$ tiene que volverse $r·0$, que es $0$ por **multiplicar por cero** de [[Definición de anillo]]. Es decir, $r·a$ también tiene que estar en $I$. Del mismo modo, si $a$ y $b$ se vuelven $0$, también $a-b$. Esas dos exigencias son exactamente la definición que sigue, y en [[Anillos cociente]] veremos que bastan.

>[!definicion] Definición
> Sea $R$ un anillo conmutativo. Un **ideal** de $R$ es un subconjunto $I \subseteq R$ tal que:
> 1. $(I,+)$ es un subgrupo de $(R,+)$.
> 2. Para todo $r \in R$ y todo $a \in I$, $r·a \in I$.
>
> Se escribe $I \trianglelefteq R$.

La segunda condición se llama **absorción**: al multiplicar un elemento del ideal por cualquier elemento del anillo, el resultado se queda en el ideal. Es más exigente que ser cerrado bajo la multiplicación: $\mathbb{Z}$ es cerrado bajo la multiplicación dentro de $\mathbb{Q}$, pero no es un ideal de $\mathbb{Q}$, porque $\frac{1}{2}·1=\frac{1}{2} \notin \mathbb{Z}$. En cambio, $2\mathbb{Z}$ sí es un ideal de $\mathbb{Z}$: un entero cualquiera por un par es par. En un anillo no conmutativo se distinguen ideales por la izquierda, por la derecha y bilaterales, pero en esta sección trabajamos con anillos conmutativos.

Todo anillo conmutativo tiene al menos dos ideales: $\{0\}$, por **multiplicar por cero**, y $R$ mismo. Un ideal $I$ es **propio** si $I \neq R$.

Un ejemplo que no viene de los enteros: sea $c \in \mathbb{R}$ y sea $I_c$ el conjunto de los polinomios $p \in \mathbb{R}[x]$ con $p(c)=0$. Es un subgrupo aditivo, porque $0$ se anula en $c$ y si $p(c)=q(c)=0$, entonces $(p-q)(c)=0$. Y absorbe, porque si $p(c)=0$ y $r$ es cualquier polinomio, $(r·p)(c)=r(c)·p(c)=r(c)·0=0$. Luego $I_c$ es un ideal de $\mathbb{R}[x]$. Lo mismo vale para las funciones $\mathbb{R} \to \mathbb{R}$ que se anulan en un punto. En cambio, los polinomios con $p(c)=1$ no forman un ideal: ni siquiera contienen al $0$.

>[!general] Un ideal que contiene una unidad es todo el anillo
>>[!teorema] Teorema
>> Sea $I \trianglelefteq R$. Si $I$ contiene una unidad, entonces $I=R$. En particular, $I$ es propio si y solo si $1 \notin I$.
>
>>[!demostracion] Demostración
>> Sea $u \in I$ una unidad con inverso $v$. Por la absorción, $1=v·u \in I$. Luego, para todo $r \in R$, por la absorción otra vez, $r=r·1 \in I$. Por lo tanto $I=R$. Para la segunda parte, si $1 \in I$, como $1$ es una unidad, $I=R$, y si $1 \notin I$, entonces $I \neq R$.

Por eso un ideal propio nunca es un subanillo: le falta el $1$. Y por la misma razón:

>[!general] Los ideales de un cuerpo
>>[!teorema] Teorema
>> Un anillo conmutativo $R$ con $1 \neq 0$ es un cuerpo si y solo si sus únicos ideales son $\{0\}$ y $R$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Sea $I \trianglelefteq R$ con $I \neq \{0\}$. Luego $I$ contiene algún $a \neq 0$, que en un cuerpo es una unidad, así que, por el teorema anterior, $I=R$.
>> - _Sentido $\Leftarrow$_: Sea $a \neq 0$, y sea $I=\{r·a \mid r \in R\}$. Es un ideal, porque $r·a-s·a=(r-s)·a \in I$ y $s·(r·a)=(s·r)·a \in I$. Como $a=1·a \in I$, $I \neq \{0\}$, así que $I=R$. Luego $1 \in I$, es decir, $1=r·a$ para algún $r$, y $a$ es una unidad. Por lo tanto $R$ es un cuerpo.

Es la versión para anillos de **grupos simples abelianos** de [[Grupos simples]]: así como los $\mathbb{Z}_p$ son los grupos abelianos sin subgrupos normales propios, los cuerpos son los anillos conmutativos sin ideales propios distintos de $\{0\}$.

## Ideales principales

La construcción de la demostración anterior funciona con cualquier elemento.

>[!definicion] Definición
> Sea $R$ un anillo conmutativo y sea $a \in R$. El **ideal generado** por $a$ es $\langle a \rangle=\{r·a \mid r \in R\}$. Un ideal de esta forma se llama **ideal principal**.

Como vimos, $\langle a \rangle$ es un ideal, y es el ideal más pequeño que contiene a $a$: todo ideal que contiene a $a$ contiene, por la absorción, a todos los $r·a$.

>[!general] Los ideales de Z
>>[!teorema] Teorema
>> Los ideales de $\mathbb{Z}$ son exactamente los $n\mathbb{Z}=\langle n \rangle$, con $n \in \mathbb{N}_0$. En particular, todo ideal de $\mathbb{Z}$ es principal.
>
>>[!demostracion] Demostración
>> Cada $n\mathbb{Z}=\langle n \rangle$ es un ideal, como vimos para cualquier ideal principal. Recíprocamente, sea $I \trianglelefteq \mathbb{Z}$. En particular, $I$ es un subgrupo de $(\mathbb{Z},+)$, y por lo visto en [[Grupos cíclicos]], los subgrupos de $\mathbb{Z}$ son los $n\mathbb{Z}$. Por lo tanto $I=n\mathbb{Z}$ para algún $n \in \mathbb{N}_0$.

En $\mathbb{Z}$, entonces, los ideales y los subgrupos aditivos coinciden. Lo mismo pasa en $\mathbb{Z}_n$: por definición, un ideal es un subgrupo aditivo, y recíprocamente, un subgrupo de $(\mathbb{Z}_n,+)$ es cíclico, de la forma $\langle [d] \rangle$, y como $[r]·[kd]=[(rk)d]$, absorbe la multiplicación. Así, los ideales de $\mathbb{Z}_{12}$ son los seis subgrupos $\langle [d] \rangle$ con $d$ divisor de $12$.

![[anillos-ideales-z12.svg|Diagrama de los seis ideales de Z12 ordenados por inclusión: arriba Z12, debajo los ideales generados por 2 y por 3 en naranjo, luego los generados por 4 y por 6 en azul, y abajo el ideal cero|480]]

*Los ideales de $\mathbb{Z}_{12}$ ordenados por inclusión. En naranjo están $\langle [2] \rangle$ y $\langle [3] \rangle$, que son los ideales propios más grandes, y que reaparecen en [[Ideales primos y maximales]].*

## Ejercicios

>[!ejercicio] Ejercicio
> Sean $I,J \trianglelefteq R$, con $R$ conmutativo. Demuestra que $I \cap J$ e $I+J=\{a+b \mid a \in I,\ b \in J\}$ son ideales de $R$.
>>[!demostracion]- Solución
>> $I \cap J$ es un subgrupo aditivo por ser intersección de subgrupos: contiene a $0$, y si $a,b \in I \cap J$, entonces $a-b$ está en $I$ y en $J$. Si $a \in I \cap J$ y $r \in R$, por la absorción en cada uno, $r·a \in I$ y $r·a \in J$. Luego $I \cap J$ es un ideal. Para $I+J$, contiene a $0=0+0$, y $(a+b)-(a'+b')=(a-a')+(b-b') \in I+J$, así que es un subgrupo aditivo. Además, $r·(a+b)=r·a+r·b$, con $r·a \in I$ y $r·b \in J$. Luego $I+J$ es un ideal.

>[!ejercicio] Ejercicio
> En $\mathbb{Z}$, calcula $4\mathbb{Z} \cap 6\mathbb{Z}$ y $4\mathbb{Z}+6\mathbb{Z}$.
>>[!demostracion]- Solución
>> Como vimos en [[Segundo y tercer teoremas de isomorfía]], $4\mathbb{Z} \cap 6\mathbb{Z}=12\mathbb{Z}$, los múltiplos comunes, y $4\mathbb{Z}+6\mathbb{Z}=2\mathbb{Z}$, porque contiene a $6-4=2$ y está formado por pares. En general, $a\mathbb{Z} \cap b\mathbb{Z}$ está generado por $\mathrm{mcm}(a,b)$ y $a\mathbb{Z}+b\mathbb{Z}$ por $\mathrm{mcd}(a,b)$.

>[!ejercicio] Ejercicio
> Demuestra que el conjunto de las matrices de la forma $\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}$ con $a,b,c \in \mathbb{R}$ es un subanillo de $M_2(\mathbb{R})$.
>>[!demostracion]- Solución
>> Contiene a la identidad, con $a=c=1$ y $b=0$. La resta de dos de ellas es $\begin{pmatrix} a-a' & b-b' \\ 0 & c-c' \end{pmatrix}$, que tiene la misma forma. El producto es $\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}\begin{pmatrix} a' & b' \\ 0 & c' \end{pmatrix}=\begin{pmatrix} aa' & ab'+bc' \\ 0 & cc' \end{pmatrix}$, que también la tiene. Por el **criterio del subanillo**, es un subanillo.
