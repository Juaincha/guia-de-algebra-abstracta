---
description: Los cuantificadores para todo y existe, cómo se niegan, por qué importa su orden y cómo se traducen con ellos las definiciones de la guía.
---
Las proposiciones de la [[Introducción a la lógica proposicional]] son afirmaciones fijas, como "$7$ es primo". Pero casi todas las afirmaciones de la guía hablan de muchos objetos a la vez: "para todo $a \in G$, $a·e=a$" o "existe un $b$ tal que $a·b=e$". Para escribirlas hacen falta los cuantificadores. En todo el artículo, $X$ e $Y$ son conjuntos no vacíos, salvo que se diga lo contrario.

## Predicados

>[!definicion] Definición
> Un **predicado** sobre $X$ es una afirmación $P(x)$ que depende de un elemento $x \in X$ y que, para cada $x$ concreto, es una proposición.

Por ejemplo, si $X=\mathbb{N}$, "$P(x)$: $x$ es primo" es un predicado. $P(7)$ es una proposición verdadera y $P(4)$ es una proposición falsa, pero $P(x)$ solo no es ni verdadera ni falsa hasta que se dice quién es $x$. Los conectivos se aplican a predicados igual que a proposiciones: $P(x) \land Q(x)$, $\neg P(x)$, $P(x) \Rightarrow Q(x)$, etc.

## Para todo y existe

Hay dos formas básicas de convertir un predicado en una proposición sin elegir un $x$ concreto.

>[!definicion] Definición
> 1. $\forall x \in X,\ P(x)$, que se lee "para todo $x$ en $X$, $P(x)$", es verdadera si $P(x)$ es verdadera para cada $x \in X$, y falsa si hay algún $x$ para el que es falsa. El símbolo $\forall$ es el **cuantificador universal**.
> 2. $\exists x \in X,\ P(x)$, que se lee "existe un $x$ en $X$ tal que $P(x)$", es verdadera si $P(x)$ es verdadera para al menos un $x \in X$, y falsa si es falsa para todos. El símbolo $\exists$ es el **cuantificador existencial**.
> 3. $\exists!\, x \in X,\ P(x)$, que se lee "existe un único $x$ en $X$ tal que $P(x)$", es verdadera si hay exactamente un $x$ que cumple $P(x)$.

Cuando $X$ es finito, digamos $X=\{x_1,\dots,x_n\}$, los cuantificadores son conjunciones y disyunciones largas:

$$
\forall x \in X,\ P(x) \equiv P(x_1) \land \cdots \land P(x_n), \qquad \exists x \in X,\ P(x) \equiv P(x_1) \lor \cdots \lor P(x_n).
$$

En conjuntos infinitos no se puede escribir así, pero la idea es la misma: $\forall$ es un "y" sobre todos los elementos, y $\exists$ es un "o".

Dos detalles de notación que se usan sin decirlo en toda la guía:

- **La letra no importa.** En $\forall x \in X,\ P(x)$, la letra $x$ es solo un nombre para "un elemento cualquiera", y se puede cambiar por otra que no esté en uso: $\forall x \in \mathbb{Z},\ x^2 \geq 0$ y $\forall t \in \mathbb{Z},\ t^2 \geq 0$ dicen exactamente lo mismo. Por eso se dice que $x$ es una **variable muda**, como el índice de una suma, $\sum_{i=1}^n i=\sum_{j=1}^n j$. En cambio, en "$x^2 \geq 4$" sin cuantificador, la letra $x$ sí importa: es una incógnita, y la afirmación depende de quién sea.
- **El dominio es parte del cuantificador.** $\forall x \in X,\ P(x)$ es una abreviación de $\forall x,\ (x \in X \Rightarrow P(x))$, y $\exists x \in X,\ P(x)$ es una abreviación de $\exists x,\ (x \in X \land P(x))$. El dominio importa: $\exists x \in \mathbb{Z},\ 2x=1$ es falsa, pero $\exists x \in \mathbb{Q},\ 2x=1$ es verdadera, con $x=\frac{1}{2}$.

La unicidad se puede escribir con los otros dos cuantificadores. "Existe un único $x$ con $P(x)$" dice que existe uno, y que dos que cumplan $P$ son iguales:

$$
\exists!\, x \in X,\ P(x) \equiv \big(\exists x \in X,\ P(x)\big) \land \big(\forall x,y \in X,\ (P(x) \land P(y)) \Rightarrow x=y\big).
$$

Así se demostró, por ejemplo, la **unicidad del neutro** en [[Propiedades básicas]]: se toman dos neutros y se prueba que son iguales.

## Negar un cuantificador

>[!general] Negación de los cuantificadores
>>[!teorema] Teorema
>> $\neg(\forall x \in X,\ P(x)) \equiv \exists x \in X,\ \neg P(x)$ y $\neg(\exists x \in X,\ P(x)) \equiv \forall x \in X,\ \neg P(x)$.
>
>>[!demostracion] Demostración
>> $\forall x \in X,\ P(x)$ es falsa si y solo si hay algún $x$ para el que $P(x)$ es falsa, es decir, para el que $\neg P(x)$ es verdadera. Eso es lo que dice $\exists x \in X,\ \neg P(x)$. Del mismo modo, $\exists x \in X,\ P(x)$ es falsa si y solo si $P(x)$ es falsa para todo $x$, es decir, si $\neg P(x)$ es verdadera para todo $x$. Cuando $X$ es finito, estas son exactamente las **leyes de De Morgan** de [[Teoremas básicos de la lógica]] aplicadas a la conjunción y la disyunción largas.

Combinando este teorema con los teoremas básicos se niega cualquier afirmación, de afuera hacia adentro: cada $\forall$ se cambia por $\exists$, cada $\exists$ por $\forall$, y la negación entra hasta el predicado. Por ejemplo, un grupo $G$ es abeliano si $\forall a,b \in G,\ a·b=b·a$. Luego $G$ **no** es abeliano si

$$
\neg(\forall a,b \in G,\ a·b=b·a) \equiv \exists a,b \in G,\ a·b \neq b·a.
$$

Por eso, para demostrar que una afirmación "para todo" es falsa, basta un **contraejemplo**: un solo elemento para el que falla. Así se demostró en [[Definiciones de grupo]] que el cubo de Rubik no es abeliano, mostrando dos movimientos que no conmutan.

Cuando hay varios cuantificadores, se niega uno por uno, de afuera hacia adentro. Por ejemplo, el axioma del neutro dice que $\exists e \in G\ \forall a \in G,\ (a·e=a \land e·a=a)$. Su negación se calcula así:

$$
\begin{aligned}
\neg\big(\exists e \in G\ \forall a \in G,\ (a·e=a \land e·a=a)\big) &\equiv \forall e \in G\ \neg\big(\forall a \in G,\ (a·e=a \land e·a=a)\big) \\
&\equiv \forall e \in G\ \exists a \in G,\ \neg(a·e=a \land e·a=a) \\
&\equiv \forall e \in G\ \exists a \in G,\ (a·e \neq a \lor e·a \neq a).
\end{aligned}
$$

En el primer paso se niega el $\exists$ de afuera, en el segundo el $\forall$ que queda, y en el tercero se usa **De Morgan**. En palabras: $G$ no tiene neutro si, para cada candidato $e$, hay algún $a$ que lo delata, porque $a·e \neq a$ o $e·a \neq a$. El $a$ que delata a cada candidato puede ser distinto.

Para negar una implicación dentro de un cuantificador se usa que $\neg(A \Rightarrow B) \equiv A \land \neg B$, que es un ejercicio de [[Teoremas básicos de la lógica]]. Por ejemplo, $A \subseteq B$ significa $\forall x,\ (x \in A \Rightarrow x \in B)$, así que $A \not\subseteq B$ significa $\exists x,\ (x \in A \land x \notin B)$: hay un elemento de $A$ que no está en $B$.

## El orden importa

Dos cuantificadores del mismo tipo se pueden intercambiar: $\forall x\, \forall y$ es lo mismo que $\forall y\, \forall x$, y $\exists x\, \exists y$ es lo mismo que $\exists y\, \exists x$. Pero un $\forall$ y un $\exists$ no se pueden intercambiar. Comparemos, en $\mathbb{Z}$:

- $\forall x\ \exists y,\ x<y$: "para cada entero hay uno mayor". Es verdadera, porque dado $x$ basta tomar $y=x+1$.
- $\exists y\ \forall x,\ x<y$: "hay un entero mayor que todos". Es falsa, porque ningún $y$ es mayor que $y+1$.

En la primera, $y$ puede depender de $x$. En la segunda, el mismo $y$ tiene que servir para todos.

Cuando $X$ e $Y$ son finitos, la diferencia se ve en una tabla con una fila por cada $x$ y una columna por cada $y$, donde se pinta la casilla $(x,y)$ si $P(x,y)$ es verdadera. Leyendo $\forall x\ \exists y$ como "para todo $x$, alguno de los $y$", dice que **cada fila** tiene al menos una casilla pintada. En cambio, $\exists y\ \forall x$ dice que **alguna columna** está pintada entera.

![[logica-orden-de-cuantificadores.svg|Dos tablas de cinco por cinco con filas x1 a x5 y columnas y1 a y5. En la de la izquierda cada fila tiene exactamente una casilla verde, cada una en una columna distinta. En la de la derecha la columna y3 está entera verde y marcada con un borde naranjo. Debajo de cada tabla se indica cuál de las dos afirmaciones cuantificadas es verdadera|640]]

*Las casillas verdes son los pares con $P(x,y)$ verdadera. A la izquierda, cada fila tiene una casilla verde, así que $\forall x\ \exists y,\ P(x,y)$ es verdadera, pero ninguna columna está completa, así que $\exists y\ \forall x,\ P(x,y)$ es falsa. A la derecha, la columna de $y_3$, con borde naranjo, está completa, y las dos afirmaciones son verdaderas. Una columna completa siempre da una casilla en cada fila, por eso $\exists y\ \forall x$ implica $\forall x\ \exists y$, pero no al revés.* Esta diferencia aparece en los axiomas de grupo de [[Definiciones de grupo]]:

- **Neutro:** $\exists e \in G\ \forall a \in G,\ a·e=e·a=a$. Hay un mismo $e$ que sirve para todos los elementos.
- **Inverso:** $\forall a \in G\ \exists b \in G,\ a·b=b·a=e$. Cada elemento tiene su propio inverso, que depende de $a$.

## El conjunto vacío

Si $X=\emptyset$, la afirmación $\forall x \in X,\ P(x)$ es verdadera, cualquiera sea $P$, porque no hay ningún $x$ para el que falle. Se dice que es **verdadera por vacuidad**. Por la misma razón, $\exists x \in \emptyset,\ P(x)$ es siempre falsa. Es la misma idea que hace verdadera a $\mathrm{F} \Rightarrow B$: una promesa sobre algo que no ocurre no se rompe. Por ejemplo, el conjunto vacío es subconjunto de cualquier conjunto $A$, porque $\forall x,\ (x \in \emptyset \Rightarrow x \in A)$ es verdadera: la hipótesis $x \in \emptyset$ siempre es falsa.

## Ejercicios

>[!ejercicio] Ejercicio
> Una función $f: X \to Y$ es inyectiva si $\forall a,b \in X,\ f(a)=f(b) \Rightarrow a=b$. Escribe qué significa que $f$ **no** sea inyectiva.
>>[!demostracion]- Solución
>> Por la **negación de los cuantificadores** y porque $\neg(A \Rightarrow B) \equiv A \land \neg B$:
>>
>> $$
>> \neg(\forall a,b \in X,\ f(a)=f(b) \Rightarrow a=b) \equiv \exists a,b \in X,\ f(a)=f(b) \land a \neq b.
>> $$
>>
>> Es decir, $f$ no es inyectiva si hay dos elementos distintos con la misma imagen.

>[!ejercicio] Ejercicio
> Sea $H \subseteq G$. Niega la afirmación "$\forall a,b \in H,\ a·b^{-1} \in H$", que es la condición del **criterio en un paso** de [[Subgrupos]].
>>[!demostracion]- Solución
>> Por la **negación de los cuantificadores**, la negación es $\exists a,b \in H,\ a·b^{-1} \notin H$. Es decir, para mostrar que un $H$ no vacío no es subgrupo, basta encontrar dos elementos $a,b \in H$ con $a·b^{-1} \notin H$.

>[!ejercicio] Ejercicio
> Decide si cada afirmación es verdadera en $\mathbb{R}$, y justifica:
> 1. $\forall x\ \exists y,\ x+y=0$.
> 2. $\exists y\ \forall x,\ x+y=0$.
> 3. $\exists y\ \forall x,\ x·y=0$.
>>[!demostracion]- Solución
>> 1. Verdadera: dado $x$, $y=-x$ cumple $x+y=0$.
>> 2. Falsa: si hubiera tal $y$, con $x=0$ obtendríamos $y=0$, y con $x=1$ obtendríamos $1+0=0$, lo cual es falso.
>> 3. Verdadera: $y=0$ cumple $x·0=0$ para todo $x$. Notemos que en esta el mismo $y$ sirve para todos, mientras que en la primera $y$ depende de $x$.
