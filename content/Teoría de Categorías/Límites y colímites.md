---
description: "Los límites y colímites, que reúnen en una sola definición el producto, el objeto terminal, el igualador, el pullback y sus duales: el coproducto, el coigualador y el pushout, con sus descripciones en conjuntos, grupos y módulos, y los núcleos y conúcleos como casos particulares."
---
En [[Productos y coproductos]] vimos dos construcciones definidas por una propiedad universal. Hay muchas más con la misma forma: el núcleo de un homomorfismo, el conjunto donde dos funciones coinciden, el producto fibrado de dos funciones con el mismo destino. Todas son casos de una sola idea, el **límite** de un diagrama, y sus versiones con las flechas al revés son los **colímites**.

## Diagramas y conos

Un **diagrama** en una categoría $\mathcal{C}$ es una colección de objetos y de flechas entre ellos, como dos objetos $A,B$ sin flechas, o dos flechas $f,g: A \to B$, o dos flechas $f: A \to C$ y $g: B \to C$ con el mismo destino.

>[!definicion] Definición
> Un **cono** sobre un diagrama es un objeto $X$ con una flecha $x_D: X \to D$ hacia cada objeto $D$ del diagrama, tales que para cada flecha $d: D \to D'$ del diagrama, $d \circ x_D=x_{D'}$. Un **límite** del diagrama es un cono $(L,\ell_D)$ tal que, para todo cono $(X,x_D)$, existe una **única** flecha $h: X \to L$ con $\ell_D \circ h=x_D$ para todo $D$.

Es decir, el límite es el cono "más grande": todos los demás conos pasan por él de una única manera. Con la misma demostración que la **unicidad del producto**, dos límites del mismo diagrama son isomorfos por un único isomorfismo compatible con las flechas.

## Ejemplos de límites

**El producto.** Para el diagrama de dos objetos $A$ y $B$ sin flechas, un cono es un objeto con flechas a $A$ y a $B$, y el límite es el [[Productos y coproductos|producto]].

**El objeto terminal.** Para el diagrama vacío, un cono es simplemente un objeto, y el límite es un objeto $T$ con una única flecha $X \to T$ desde cada $X$. En $\mathbf{Set}$ es un conjunto de un elemento, y en $\mathbf{Grp}$ es el grupo trivial.

**El igualador.** Para dos flechas $f,g: A \to B$, un cono es una flecha $x: X \to A$ con $f \circ x=g \circ x$. En $\mathbf{Set}$, el límite es el subconjunto $E=\{a \in A \mid f(a)=g(a)\}$ con la inclusión: una función $x$ con $f \circ x=g \circ x$ tiene su imagen dentro de $E$, y la única forma de verla como función a $E$ es la misma $x$. En $\mathbf{Grp}$ y en los módulos, $E$ es además un subgrupo o submódulo.

**El núcleo.** En los grupos o los módulos, el igualador de $f: A \to B$ y del homomorfismo $0$ es $\{a \mid f(a)=0\}=\ker f$. Así, el núcleo es un límite.

**El pullback.** Para dos flechas $f: A \to C$ y $g: B \to C$ con el mismo destino, el límite se llama **pullback** o **producto fibrado**.

![[categorias-pullback.svg|Un cuadrado con P arriba a la izquierda, A arriba a la derecha, B abajo a la izquierda y C abajo a la derecha, con flechas f de A a C y g de B a C; flechas p A y p B salen de P; un objeto X arriba a la izquierda, fuera del cuadrado, con flechas u a A y v a B, y una flecha punteada h de X a P|360]]

*La propiedad universal del pullback: para todo par $u,v$ con $f \circ u=g \circ v$ hay una única $h$ que hace conmutar el dibujo.*

En $\mathbf{Set}$, el pullback es $P=\{(a,b) \in A \times B \mid f(a)=g(b)\}$, con las dos proyecciones. Por ejemplo, si $f: A \to C$ y $g$ es la inclusión de un subconjunto $B \subseteq C$, el pullback es la preimagen $f^{-1}(B)$: los pares son los $(a,b)$ con $f(a)=b$, y cada uno queda determinado por $a$, que solo tiene que cumplir $f(a) \in B$. Si las dos flechas son inclusiones de subconjuntos $A,B \subseteq C$, los pares son los $(a,a)$ con $a \in A \cap B$, y el pullback es la intersección. Del mismo modo, en $\mathbf{Grp}$, el pullback de las inclusiones de dos subgrupos $H,K \leq G$ es el subgrupo $H \cap K$.

## Todos los límites en conjuntos

Los ejemplos anteriores siguen un mismo patrón: en $\mathbf{Set}$, un límite es el conjunto de las maneras de elegir un elemento en cada objeto del diagrama, de forma compatible con las flechas.

>[!general] Límites en conjuntos
>>[!teorema] Teorema
>> Sea un diagrama en $\mathbf{Set}$ cuyos objetos forman un conjunto, por ejemplo, con una cantidad finita de objetos. Sea $L$ el conjunto de las familias $(x_D)_D$, con un $x_D \in D$ para cada objeto $D$, tales que $d(x_D)=x_{D'}$ para cada flecha $d: D \to D'$ del diagrama, y sea $\ell_D: L \to D$ la función que toma la coordenada $D$. Entonces $(L,\ell_D)$ es un límite del diagrama.
>
>>[!demostracion] Demostración
>> Es un cono, porque $d(\ell_D(x))=d(x_D)=x_{D'}=\ell_{D'}(x)$ para toda familia $x \in L$. Si $(X,x_D)$ es otro cono, sea $h(t)=(x_D(t))_D$ para $t \in X$. Esa familia está en $L$, porque $d(x_D(t))=x_{D'}(t)$ por ser un cono, y cumple $\ell_D \circ h=x_D$. Es la única, porque la condición $\ell_D \circ h=x_D$ fija cada coordenada de $h(t)$.

Con dos objetos sin flechas, las familias son los pares $(a,b)$ y sale el producto cartesiano. Con el diagrama vacío hay exactamente una familia, la vacía, y sale un conjunto de un elemento. Con $f,g: A \to B$, las familias son los pares $(a,b)$ con $f(a)=b$ y $g(a)=b$, que quedan determinados por un $a$ con $f(a)=g(a)$, y sale el igualador. Con $f: A \to C$ y $g: B \to C$, son las ternas $(a,b,c)$ con $f(a)=c=g(b)$, que quedan determinadas por los pares con $f(a)=g(b)$, y sale el pullback. En grupos y en módulos, el mismo conjunto, con la operación coordenada a coordenada, es el límite.

## Colímites

Dando vuelta todas las flechas se obtienen los **colímites**: un **cocono** tiene flechas desde los objetos del diagrama hacia $X$, y el colímite es el cocono por el que todos los demás pasan de forma única.

- **El coproducto** es el colímite de dos objetos sin flechas. En $\mathbf{Set}$ es la unión disjunta, y en los módulos es la suma directa, como en [[Productos y coproductos]].
- **El objeto inicial** es el colímite del diagrama vacío: un objeto con una única flecha hacia cada $X$. En $\mathbf{Set}$ es el conjunto vacío, en $\mathbf{Grp}$ es el grupo trivial, y en $\mathbf{Ring}$ es $\mathbb{Z}$.
- **El coigualador** de $f,g: A \to B$ es una flecha $q: B \to Q$ universal con $q \circ f=q \circ g$. Mientras que los límites eligen elementos compatibles, los colímites **pegan**: en $\mathbf{Set}$, el coigualador es el cociente de $B$ por la relación de equivalencia más pequeña que cumple $f(a) \sim g(a)$ para todo $a \in A$. Por ejemplo, con $A=B=\mathbb{R}$, $f(t)=t$ y $g(t)=t+1$, se identifica cada $t$ con $t+1$, y por lo tanto con todos los $t+n$ con $n \in \mathbb{Z}$: el cociente es $\mathbb{R}/\mathbb{Z}$, que se puede ver como una circunferencia, el intervalo $[0,1]$ con los extremos pegados. En los módulos, el coigualador es el cociente $B/\mathrm{Im}(f-g)$. Con $g=0$, es el **conúcleo** $B/\mathrm{Im}\,f$ de [[Sucesiones exactas]].
- **El pushout** de $f: C \to A$ y $g: C \to B$ es el colímite del diagrama con el mismo origen. En $\mathbf{Grp}$ es el **producto amalgamado**, que pega $A$ y $B$ a lo largo de $C$, y que se construye con [[Generadores y relaciones]].

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que en $\mathbf{Set}$ el pullback de $f: A \to C$ y $g: B \to C$ es $P=\{(a,b) \mid f(a)=g(b)\}$.
>>[!demostracion]- Solución
>> Con las proyecciones $p_A(a,b)=a$ y $p_B(a,b)=b$, se cumple $f \circ p_A=g \circ p_B$ por la definición de $P$. Si $u: X \to A$ y $v: X \to B$ cumplen $f \circ u=g \circ v$, entonces $h(x)=(u(x),v(x))$ está en $P$, y cumple $p_A \circ h=u$ y $p_B \circ h=v$. Es la única, porque las dos coordenadas de $h(x)$ están obligadas a ser $u(x)$ y $v(x)$.

>[!ejercicio] Ejercicio
> En $\mathbf{Ring}$, demuestra que $\mathbb{Z}$ es el objeto inicial y que el anillo $\{0\}$ es el objeto terminal.
>>[!demostracion]- Solución
>> Un homomorfismo de anillos $\mathbb{Z} \to R$ tiene que mandar $1$ en $1$, y entonces $n \mapsto n·1$; es único, como en [[Característica y cuerpo primo]]. Hacia $\{0\}$ hay exactamente una función desde cualquier anillo, la constante $0$, y es un homomorfismo porque en $\{0\}$ se cumple $1=0$.

>[!ejercicio] Ejercicio
> Describe el igualador de $f,g: \mathbb{Z} \to \mathbb{Z}_6$, con $f(n)=n \bmod 6$ y $g(n)=3n \bmod 6$, en la categoría de los grupos abelianos.
>>[!demostracion]- Solución
>> Es $\{n \mid n \equiv 3n \pmod 6\}=\{n \mid 2n \equiv 0 \pmod 6\}=\{n \mid 3 \mid n\}=3\mathbb{Z}$, con la inclusión en $\mathbb{Z}$. Es también el núcleo de $f-g$, que es $n \mapsto -2n \bmod 6$.
