---
description: "Los conjuntos y sus operaciones básicas: pertenencia, subconjuntos, igualdad por doble inclusión, unión, intersección, diferencia y complemento, las leyes de De Morgan para conjuntos, el producto cartesiano y el conjunto de las partes."
---
Toda la guía habla de conjuntos: un grupo es un conjunto con una operación, una relación es un subconjunto de un producto, un ideal es un subconjunto de un anillo. En este artículo reunimos el vocabulario básico de los conjuntos y las operaciones entre ellos, y vemos que sus reglas son las mismas que las de la lógica de [[Teoremas básicos de la lógica]].

## Conjuntos y pertenencia

Un **conjunto** es una colección de objetos, llamados sus **elementos**. Si $a$ es un elemento de $A$, se escribe $a \in A$, y si no, $a \notin A$. Un conjunto queda determinado por sus elementos: el orden y las repeticiones no importan, así que $\{1,2,3\}=\{3,1,2\}=\{1,1,2,3\}$.

Hay dos formas de describir un conjunto: listando sus elementos, como $\{1,2,3\}$, o dando una propiedad, como $\{n \in \mathbb{Z} : n \text{ es par}\}$, que se lee "los enteros $n$ tales que $n$ es par". El **conjunto vacío** $\emptyset$ no tiene elementos.

>[!definicion] Definición
> $A$ es un **subconjunto** de $B$, y se escribe $A \subseteq B$, si todo elemento de $A$ es elemento de $B$: para todo $x$, $x \in A \Rightarrow x \in B$.

El vacío es subconjunto de todo conjunto, porque la implicación $x \in \emptyset \Rightarrow x \in B$ es verdadera para todo $x$, ya que su hipótesis es falsa. Y todo conjunto es subconjunto de sí mismo.

>[!general] Doble inclusión
>>[!teorema] Teorema
>> $A=B$ si y solo si $A \subseteq B$ y $B \subseteq A$.
>
>>[!demostracion] Demostración
>> Dos conjuntos son iguales si tienen los mismos elementos, es decir, si para todo $x$, $x \in A \Leftrightarrow x \in B$. Por **la equivalencia es la doble implicación** de [[Teoremas básicos de la lógica]], eso es lo mismo que $x \in A \Rightarrow x \in B$ y $x \in B \Rightarrow x \in A$ para todo $x$, que son las dos inclusiones.

Casi todas las igualdades de conjuntos de la guía se demuestran así: se prueba cada inclusión por separado, tomando un elemento de un lado y viendo que está en el otro.

## Operaciones

>[!definicion] Definición
> Sean $A$ y $B$ subconjuntos de un conjunto $X$.
> 1. La **unión** es $A \cup B=\{x : x \in A \text{ o } x \in B\}$.
> 2. La **intersección** es $A \cap B=\{x : x \in A \text{ y } x \in B\}$.
> 3. La **diferencia** es $A \setminus B=\{x : x \in A \text{ y } x \notin B\}$.
> 4. El **complemento** de $A$ en $X$ es $A^c=X \setminus A$.
>
> Si $A \cap B=\emptyset$, se dice que $A$ y $B$ son **disjuntos**.

![[relaciones-conjuntos-venn.svg|Cuatro diagramas de Venn con dos círculos A y B dentro de un rectángulo X. En el primero está pintada la unión, en el segundo la intersección, en el tercero la parte de A fuera de B, y en el cuarto todo lo que está fuera de A|640]]

*La unión, la intersección, la diferencia y el complemento, pintados en naranja.*

Cada operación corresponde a un conectivo: la unión al "o", la intersección al "y", y el complemento al "no". Por eso las reglas de la lógica se traducen a reglas de conjuntos.

>[!general] Leyes de De Morgan para conjuntos
>>[!teorema] Teorema
>> Para $A,B \subseteq X$,
>> $$
>> (A \cup B)^c=A^c \cap B^c, \qquad (A \cap B)^c=A^c \cup B^c.
>> $$
>
>>[!demostracion] Demostración
>> Para $x \in X$, $x \in (A \cup B)^c$ significa $\neg(x \in A \lor x \in B)$, que por las **leyes de De Morgan** de [[Teoremas básicos de la lógica]] es lo mismo que $\neg(x \in A) \land \neg(x \in B)$, es decir, $x \in A^c \cap B^c$. La segunda es igual, con la otra ley de De Morgan.

Del mismo modo, la unión y la intersección son conmutativas y asociativas, cada una distribuye sobre la otra, y $(A^c)^c=A$. En [[Álgebra de Boole]] se ve que esto no es casualidad: los subconjuntos de $X$ forman un álgebra de Boole, con las mismas leyes que las proposiciones.

## Producto cartesiano

>[!definicion] Definición
> El **producto cartesiano** de $A$ y $B$ es el conjunto de los pares ordenados
> $$
> A \times B=\{(a,b) : a \in A,\ b \in B\}.
> $$

En un par ordenado sí importa el orden: $(1,2) \neq (2,1)$. Si $A$ tiene $m$ elementos y $B$ tiene $n$, el producto tiene $mn$, porque hay $m$ opciones para la primera coordenada y $n$ para la segunda. El plano $\mathbb{R}^2=\mathbb{R} \times \mathbb{R}$ es el ejemplo más conocido. Una relación en $A$, como en [[Relaciones/index|Relaciones]], es un subconjunto de $A \times A$.

## El conjunto de las partes

>[!definicion] Definición
> El **conjunto de las partes** de $X$ es el conjunto de todos sus subconjuntos, $\mathcal{P}(X)=\{A : A \subseteq X\}$.

Por ejemplo, $\mathcal{P}(\{a,b\})=\{\emptyset,\{a\},\{b\},\{a,b\}\}$.

Aquí conviene no confundir $\in$ con $\subseteq$. El símbolo $\in$ relaciona un elemento con un conjunto, y $\subseteq$ relaciona dos conjuntos. Con $X=\{a,b\}$:

- $a \in X$, pero $a \not\subseteq X$, porque $a$ no es un conjunto de elementos de $X$.
- $\{a\} \subseteq X$, pero $\{a\} \notin X$, porque los elementos de $X$ son $a$ y $b$, no $\{a\}$.
- $\{a\} \in \mathcal{P}(X)$, porque los elementos de $\mathcal{P}(X)$ son justamente los subconjuntos de $X$. En general, $A \in \mathcal{P}(X)$ es otra forma de escribir $A \subseteq X$.
- $\emptyset \subseteq X$, como vimos, pero $\emptyset \notin X$. Y $\emptyset$ no es lo mismo que $\{\emptyset\}$: el primero no tiene elementos, y el segundo tiene uno, que es el vacío. Una caja vacía no es lo mismo que una caja que contiene una caja vacía.

>[!general] Cantidad de subconjuntos
>>[!teorema] Teorema
>> Si $X$ tiene $n$ elementos, $\mathcal{P}(X)$ tiene $2^n$ elementos.
>
>>[!demostracion] Demostración
>> Para armar un subconjunto, se decide para cada uno de los $n$ elementos si está o no. Son $n$ decisiones de dos opciones cada una, así que hay $2^n$ formas, y cada una da un subconjunto distinto.

Para un conjunto infinito como $\mathbb{N}$, el conjunto de las partes es "más grande" que $\mathbb{N}$, como se ve en [[Conjuntos numerables]].

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $A \cap (B \cup C)=(A \cap B) \cup (A \cap C)$ por doble inclusión.
>>[!demostracion]- Solución
>> Si $x \in A \cap (B \cup C)$, entonces $x \in A$ y $x$ está en $B$ o en $C$. En el primer caso $x \in A \cap B$, y en el segundo $x \in A \cap C$, así que $x$ está en la unión. Al revés, si $x \in A \cap B$, entonces $x \in A$ y $x \in B \subseteq B \cup C$, y lo mismo si $x \in A \cap C$. En los dos casos $x \in A \cap (B \cup C)$.

>[!ejercicio] Ejercicio
> Demuestra que $A \subseteq B$ si y solo si $A \cap B=A$, y si y solo si $A \cup B=B$.
>>[!demostracion]- Solución
>> Si $A \subseteq B$, todo elemento de $A$ está en $B$, así que $A \cap B=A$. Si $A \cap B=A$, todo elemento de $A$ está en $A \cap B \subseteq B$. Del mismo modo, si $A \subseteq B$, agregar $A$ a $B$ no agrega nada, así que $A \cup B=B$, y si $A \cup B=B$, entonces $A \subseteq A \cup B=B$.

>[!ejercicio] Ejercicio
> ¿Cuántos elementos tiene $\{1,2\} \times \{a,b,c\}$? Escríbelos. ¿Es igual a $\{a,b,c\} \times \{1,2\}$?
>>[!demostracion]- Solución
>> Tiene $2·3=6$ elementos: $(1,a),(1,b),(1,c),(2,a),(2,b),(2,c)$. No es igual a $\{a,b,c\} \times \{1,2\}$, cuyos elementos son pares como $(a,1)$, con la letra primero, aunque los dos tienen $6$ elementos.
