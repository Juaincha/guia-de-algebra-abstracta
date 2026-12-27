---
description: Los métodos de demostración que se usan en la guía, demostración directa, por contrarrecíproca, por contradicción, por casos, de una doble implicación, de existencia y unicidad, y por inducción, cada uno justificado con la lógica proposicional.
---
Una demostración es una cadena de pasos que lleva de las hipótesis a la conclusión, donde cada paso está justificado. Hay unas pocas formas típicas de organizar esa cadena, y cada una se apoya en una equivalencia o una tautología de la lógica proposicional. En este artículo las reunimos, con un ejemplo de cada una y con los lugares de la guía donde se usan.

## Demostración directa

Para demostrar $A \Rightarrow B$, se supone que $A$ es verdadera y, con pasos válidos, se llega a que $B$ es verdadera. Esto basta porque $A \Rightarrow B$ solo es falsa cuando $A$ es V y $B$ es F, y la demostración descarta justamente ese caso. Los pasos intermedios se encadenan por la **transitividad de la implicación** de [[Teoremas básicos de la lógica]]: si $A \Rightarrow C_1$, $C_1 \Rightarrow C_2$ y $C_2 \Rightarrow B$, entonces $A \Rightarrow B$.

**Ejemplo.** Si $n$ es par, entonces $n^2$ es par. En efecto, supongamos que $n$ es par, es decir, $n=2k$ con $k \in \mathbb{Z}$. Luego $n^2=4k^2=2(2k^2)$, que es par.

## Por contrarrecíproca

Por la **contrarrecíproca**, $A \Rightarrow B \equiv \neg B \Rightarrow \neg A$. A veces es más fácil suponer que la conclusión es falsa y deducir que la hipótesis también lo es.

**Ejemplo.** Si $n^2$ es par, entonces $n$ es par. Demostrarlo directamente es incómodo, porque de $n^2=2k$ no se ve qué es $n$. Por contrarrecíproca, basta ver que si $n$ es impar, entonces $n^2$ es impar. Si $n=2k+1$, entonces $n^2=4k^2+4k+1=2(2k^2+2k)+1$, que es impar.

En la guía, la **caracterización de los p-grupos** de [[Teorema de Cauchy]] se demuestra así.

## Por contradicción

Para demostrar $A$, se supone $\neg A$ y se deduce algo falso. Esto funciona porque $\neg A \Rightarrow \mathrm{F} \equiv \neg(\neg A) \lor \mathrm{F} \equiv A$, por la definición de $\Rightarrow$, la **doble negación** y el neutro. Es decir, si $\neg A$ implica algo falso, entonces $A$ es verdadera. Este método también se llama **reducción al absurdo**.

**Ejemplo.** $\sqrt{2}$ no es racional. Supongamos que sí lo es, y escribámoslo como fracción reducida, $\sqrt{2}=\frac{p}{q}$ con $p,q$ enteros sin factores comunes. Luego $p^2=2q^2$, así que $p^2$ es par, y por el ejemplo anterior, $p$ es par. Escribiendo $p=2r$, se obtiene $4r^2=2q^2$, es decir, $q^2=2r^2$, así que también $q$ es par. Luego $p$ y $q$ tienen el factor común $2$, lo cual es una contradicción. Por lo tanto $\sqrt{2}$ no es racional.

En la guía, la demostración de que $A_4$ no tiene subgrupos de orden $6$, en [[Signo de una permutación y grupo alternante]], y la de que no hay grupos simples de orden $30$, en [[Grupos simples]], son por contradicción.

## Por casos

Si la hipótesis se puede separar en casos que cubren todas las posibilidades, basta demostrar la conclusión en cada caso. Esto se apoya en la equivalencia $(A \lor B) \Rightarrow C \equiv (A \Rightarrow C) \land (B \Rightarrow C)$.

>[!general] Demostración por casos
>>[!teorema] Teorema
>> $(A \lor B) \Rightarrow C \equiv (A \Rightarrow C) \land (B \Rightarrow C)$.
>
>>[!demostracion] Demostración
>> Por la definición de $\Rightarrow$, **De Morgan** y la distributividad:
>>
>> $$
>> (A \lor B) \Rightarrow C \equiv \neg(A \lor B) \lor C \equiv (\neg A \land \neg B) \lor C \equiv (\neg A \lor C) \land (\neg B \lor C) \equiv (A \Rightarrow C) \land (B \Rightarrow C).
>> $$

**Ejemplo.** Para todo $n \in \mathbb{Z}$, $n^2+n$ es par. Todo entero es par o impar. Si $n=2k$, entonces $n^2+n=2k(2k+1)$, que es par. Si $n=2k+1$, entonces $n^2+n=(2k+1)(2k+2)=2(2k+1)(k+1)$, que es par. En ambos casos $n^2+n$ es par.

En la guía, la clausura de $D_n$ en [[Grupo diedral]] se demuestra separando los productos en cuatro casos, según si cada factor es una rotación o una reflexión.

## Doble implicación

Por **la equivalencia es la doble implicación**, para demostrar $A \Leftrightarrow B$ basta demostrar $A \Rightarrow B$ y $B \Rightarrow A$ por separado. En la guía, estas dos partes se marcan como _Sentido $\Rightarrow$_ y _Sentido $\Leftarrow$_, como en el **criterio del subgrupo** de [[Subgrupos]].

Cuando hay varias afirmaciones equivalentes, $A_1$, $A_2$ y $A_3$, no hace falta demostrar las seis implicaciones entre ellas. Por la **transitividad de la implicación**, basta un ciclo: $A_1 \Rightarrow A_2$, $A_2 \Rightarrow A_3$ y $A_3 \Rightarrow A_1$.

## Existencia y unicidad

Para demostrar $\exists x \in X,\ P(x)$, lo más directo es construir un $x$ concreto y verificar que cumple $P(x)$. Para demostrar que es único, como vimos en [[Cuantificadores]], se toman dos elementos $x$ e $y$ que cumplan $P$ y se demuestra que $x=y$. Así se demostraron la **unicidad del neutro** y la **unicidad del inverso** en [[Propiedades básicas]], y la **unicidad del complemento** en [[Teoremas básicos de la lógica]].

Para demostrar que una afirmación "para todo" es falsa, basta un contraejemplo, porque por la **negación de los cuantificadores**, $\neg(\forall x,\ P(x)) \equiv \exists x,\ \neg P(x)$.

## Inducción

La inducción sirve para demostrar que un predicado $P(n)$ vale para todo $n \in \mathbb{N}$. Se apoya en la siguiente propiedad de los números naturales, que se toma como axioma.

>[!definicion] Principio de inducción
> Sea $P(n)$ un predicado sobre $\mathbb{N}$. Si $P(1)$ es verdadera y, para todo $k \in \mathbb{N}$, $P(k) \Rightarrow P(k+1)$, entonces $P(n)$ es verdadera para todo $n \in \mathbb{N}$.

La idea es la de una fila de fichas de dominó: la primera cae, y cada ficha que cae bota a la siguiente, así que caen todas. La demostración tiene dos partes: el **caso base**, que es demostrar $P(1)$, y el **paso inductivo**, que es suponer $P(k)$, llamada la **hipótesis de inducción**, y deducir $P(k+1)$.

**Ejemplo.** Para todo $n \in \mathbb{N}$, $1+2+\cdots+n=\frac{n(n+1)}{2}$. Sea $P(n)$ esa igualdad. $P(1)$ dice $1=\frac{1·2}{2}$, que es verdadera. Supongamos $P(k)$. Luego:

$$
1+2+\cdots+k+(k+1)=\frac{k(k+1)}{2}+(k+1)=\frac{k(k+1)+2(k+1)}{2}=\frac{(k+1)(k+2)}{2},
$$

que es $P(k+1)$. Por el principio de inducción, $P(n)$ es verdadera para todo $n \in \mathbb{N}$.

**Empezar en otro número.** Si una afirmación vale solo desde cierto $n_0$ en adelante, se demuestra $P(n_0)$ como caso base y $P(k) \Rightarrow P(k+1)$ para todo $k \geq n_0$. Es la misma idea con las fichas: si cae la ficha $n_0$, caen todas las que vienen después. Por ejemplo, $2^n>n^2$ es falsa para $n=2,3,4$ (con $n=4$ da $16>16$), pero vale para todo $n \geq 5$: el caso base es $32>25$, y si $2^k>k^2$ con $k \geq 5$, entonces $2^{k+1}=2·2^k>2k^2=k^2+k·k \geq k^2+5k>k^2+2k+1=(k+1)^2$, usando que $5k>2k+1$.

**Por qué hacen falta las dos partes.** Un paso inductivo sin caso base no demuestra nada: "si $k+1=k$, entonces $(k+1)+1=k+1$" es una implicación verdadera para todo $k$, pero $n+1=n$ es falsa para todo $n$, porque ninguna ficha cae primero. Y el paso inductivo tiene que valer para **todo** $k$. Un ejemplo clásico de error es "todos los caballos tienen el mismo color", por inducción en la cantidad $n$ de caballos de un grupo: el caso $n=1$ es cierto, y para pasar de $k$ a $k+1$ se separan los $k+1$ caballos en los primeros $k$ y los últimos $k$, que por hipótesis de inducción tienen cada grupo un solo color, y como los dos grupos comparten caballos, todos tienen el mismo color. El error está en el paso de $k=1$ a $k+1=2$: los "primeros $k$" son el primer caballo y los "últimos $k$" son el segundo, y no comparten ninguno. La cadena de fichas se corta entre la primera y la segunda.

![[logica-induccion-caballos.svg|Arriba cinco círculos numerados del 1 al 5, con un corchete azul bajo los cuatro primeros y uno naranja sobre los cuatro últimos, y los círculos 2, 3 y 4 en verde; abajo dos círculos, 1 y 2, con un corchete azul bajo el primero y uno naranja sobre el segundo|560]]

*El paso inductivo de los caballos. El corchete azul marca los primeros $k$ caballos y el naranja los últimos $k$. Con $k+1=5$ comparten los caballos verdes, que transmiten el color de un grupo al otro, pero con $k+1=2$ no comparten ninguno, y el argumento no conecta los dos grupos.*

Hay una variante, la **inducción fuerte**, en la que para deducir $P(k+1)$ se puede suponer no solo $P(k)$ sino $P(1),\dots,P(k)$ a la vez. Sirve cuando el caso $k+1$ se apoya en un caso anterior cualquiera, no necesariamente en el inmediatamente anterior.

>[!general] Inducción fuerte
>>[!teorema] Teorema
>> Sea $P(n)$ un predicado sobre $\mathbb{N}$. Si $P(1)$ es verdadera y, para todo $k \in \mathbb{N}$, $(P(1) \land \cdots \land P(k)) \Rightarrow P(k+1)$, entonces $P(n)$ es verdadera para todo $n \in \mathbb{N}$.
>
>>[!demostracion] Demostración
>> Sea $Q(n)$ el predicado "$P(1) \land \cdots \land P(n)$", es decir, "$P$ vale para todos los números de $1$ a $n$". Aplicamos la inducción usual a $Q$. El caso base $Q(1)$ es $P(1)$, que es verdadera. Para el paso inductivo, supongamos $Q(k)$. Por la hipótesis del teorema, $Q(k)$ implica $P(k+1)$, así que $P(1),\dots,P(k),P(k+1)$ son todas verdaderas, que es $Q(k+1)$. Por el principio de inducción, $Q(n)$ es verdadera para todo $n$, y en particular $P(n)$ lo es.

**Ejemplo.** Todo entero $n \geq 2$ es primo o un producto de primos. Si $n=2$, es primo. Supongamos que la afirmación vale para todos los enteros de $2$ a $k$, y veamos $k+1$. Si $k+1$ es primo, ya está. Si no, $k+1=ab$ con $2 \leq a,b \leq k$. Por la hipótesis de inducción, $a$ y $b$ son primos o productos de primos, así que $ab$ también es un producto de primos. Aquí la inducción usual no basta: para $k+1=12=3·4$ hace falta saber la afirmación para $3$ y para $4$, no para $11$. Este es el primer paso del **teorema fundamental de la aritmética** de [[Números primos y factorización]].

En la guía, la inducción se usa en [[Propiedades básicas]] para las leyes de los exponentes, en [[Grupo diedral]] para las potencias de una rotación, y la inducción fuerte en [[Teoremas de Sylow]] para el primer teorema de Sylow y en [[Grupos abelianos finitos]].

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra por contrarrecíproca que, si $a·b$ es impar, entonces $a$ y $b$ son impares.
>>[!demostracion]- Solución
>> La negación de "$a$ y $b$ son impares" es, por **De Morgan**, "$a$ es par o $b$ es par". Luego basta ver que si $a$ es par o $b$ es par, entonces $a·b$ es par. Por casos: si $a=2k$, entonces $a·b=2(kb)$, que es par, y si $b=2k$, entonces $a·b=2(ak)$, que es par. Por la **contrarrecíproca**, si $a·b$ es impar, $a$ y $b$ son impares.

>[!ejercicio] Ejercicio
> Demuestra por inducción que $2^n>n$ para todo $n \in \mathbb{N}$.
>>[!demostracion]- Solución
>> Sea $P(n)$: $2^n>n$. $P(1)$ dice $2>1$, que es verdadera. Supongamos $P(k)$, es decir, $2^k>k$. Luego $2^{k+1}=2·2^k>2k=k+k \geq k+1$, porque $k \geq 1$. Luego $2^{k+1}>k+1$, que es $P(k+1)$. Por el principio de inducción, $2^n>n$ para todo $n \in \mathbb{N}$.

>[!ejercicio] Ejercicio
> Demuestra por contradicción que hay infinitos números primos.
>>[!demostracion]- Solución
>> Supongamos que hay una cantidad finita de primos, $p_1,\dots,p_k$. Sea $N=p_1 \cdots p_k+1$. Como $N>1$, tiene algún factor primo, por el ejemplo de inducción fuerte de este artículo, y ese factor es algún $p_i$. Luego $p_i$ divide a $N$ y a $p_1 \cdots p_k$, así que divide a su diferencia, que es $1$, lo cual es una contradicción. Por lo tanto hay infinitos números primos.
