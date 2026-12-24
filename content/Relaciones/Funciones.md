---
description: "Las funciones vistas como relaciones especiales, las funciones inyectivas, sobreyectivas y biyectivas, la composición, y por qué una función tiene inversa si y solo si es biyectiva."
---
En toda la guía aparecen funciones: homomorfismos de grupos, isomorfismos, permutaciones, acciones. Casi siempre importa si son inyectivas, sobreyectivas o biyectivas. En este artículo vemos qué es una función en el lenguaje de las relaciones, esas tres propiedades, cómo se componen las funciones, y cuándo una función se puede deshacer.

## Funciones como relaciones

En [[Relaciones/index|Relaciones]] vimos que una relación en $A$ es un subconjunto de $A \times A$. Con dos conjuntos distintos, una **relación de $A$ en $B$** es un subconjunto de $A \times B$. Una función es una relación de $A$ en $B$ en que cada elemento de $A$ está relacionado con exactamente un elemento de $B$.

>[!definicion] Definición
> Una **función** $f:A \to B$ es una relación de $A$ en $B$ tal que, para todo $a \in A$, hay un único $b \in B$ con $(a,b)$ en la relación. Ese $b$ se escribe $f(a)$. El conjunto $A$ es el **dominio** de $f$, y $B$ es el **codominio**.

![[relaciones-funciones.svg|Cuatro diagramas de flechas entre dos óvalos. El primero es una función: de cada punto de la izquierda sale exactamente una flecha. El segundo no es función porque de un punto salen dos flechas. El tercero no es función porque de un punto no sale ninguna. El cuarto sí es función aunque dos flechas lleguen al mismo punto|640]]

*Solo el primero y el último, marcados con $\checkmark$, son funciones. Lo que se pide es que de cada punto de la izquierda salga exactamente una flecha. A la derecha pueden llegar varias flechas, o ninguna.*

Dos funciones $f,g:A \to B$ son iguales si $f(a)=g(a)$ para todo $a \in A$, porque entonces son el mismo subconjunto de $A \times B$.

La **imagen** de $f$ es el conjunto de los valores que toma, $\mathrm{Im}\,f=\{f(a) : a \in A\} \subseteq B$. No tiene por qué ser todo $B$.

## Inyectiva, sobreyectiva y biyectiva

>[!definicion] Definición
> Sea $f:A \to B$.
> 1. $f$ es **inyectiva** si elementos distintos van a valores distintos: para todo $a_1,a_2 \in A$, $f(a_1)=f(a_2)$ implica $a_1=a_2$.
> 2. $f$ es **sobreyectiva** si toma todos los valores: para todo $b \in B$ hay un $a \in A$ con $f(a)=b$. Es decir, $\mathrm{Im}\,f=B$.
> 3. $f$ es **biyectiva** si es inyectiva y sobreyectiva.

En los diagramas de flechas: $f$ es inyectiva si a cada punto de la derecha llega **a lo más** una flecha, sobreyectiva si llega **al menos** una, y biyectiva si llega **exactamente** una. Una función biyectiva empareja los elementos de $A$ con los de $B$, uno a uno.

**Ejemplos.**
- $f:\mathbb{Z} \to \mathbb{Z}$, $f(n)=2n$, es inyectiva, porque $2n_1=2n_2$ implica $n_1=n_2$, pero no sobreyectiva, porque $1$ no es par.
- $g:\mathbb{Z} \to \{0,1\}$, que manda cada entero a su resto al dividir por $2$, es sobreyectiva pero no inyectiva: $g(0)=g(2)$.
- $h:\mathbb{R} \to \mathbb{R}$, $h(x)=x^3$, es biyectiva: cada real tiene una única raíz cúbica real.
- $x \mapsto x^2$ no es inyectiva ni sobreyectiva de $\mathbb{R}$ en $\mathbb{R}$, pero sí es biyectiva de $[0,\infty)$ en $[0,\infty)$. Si una función tiene una propiedad o no depende de su dominio y su codominio, no solo de la fórmula.

>[!general] Funciones entre conjuntos finitos del mismo tamaño
>>[!teorema] Teorema
>> Sean $A$ y $B$ conjuntos finitos con la misma cantidad de elementos, y sea $f:A \to B$. Entonces $f$ es inyectiva si y solo si es sobreyectiva.
>
>>[!demostracion] Demostración
>> Sea $n$ la cantidad de elementos de $A$ y de $B$. Si $f$ es inyectiva, los $n$ valores $f(a)$ son distintos, así que $\mathrm{Im}\,f$ tiene $n$ elementos dentro de $B$, que tiene $n$, y es todo $B$. Si $f$ no es inyectiva, dos elementos de $A$ van al mismo valor, así que $\mathrm{Im}\,f$ tiene a lo más $n-1$ elementos, y no es todo $B$.

Con este teorema, en un grupo finito basta ver que una función del grupo en sí mismo es inyectiva para saber que es biyectiva. Por ejemplo, la multiplicación por un elemento fijo, que en [[Biyectividad del producto y orden]] vimos que es biyectiva, es inyectiva por las leyes de cancelación, y con eso ya bastaría. Para conjuntos infinitos es falso: $n \mapsto 2n$ de $\mathbb{Z}$ en $\mathbb{Z}$ es inyectiva y no sobreyectiva.

**Una forma práctica de decidir.** Para ver si $f$ es inyectiva o sobreyectiva, conviene plantear la ecuación $f(a)=b$ con $b$ fijo y preguntar cuántas soluciones $a$ tiene. La función es inyectiva si para cada $b$ hay **a lo más** una solución, sobreyectiva si hay **al menos** una, y biyectiva si hay **exactamente** una. Por ejemplo, para $f:\mathbb{R} \to \mathbb{R}$, $f(x)=3x-2$, la ecuación $3x-2=b$ tiene la única solución $x=\frac{b+2}{3}$ para cada $b$, así que $f$ es biyectiva. Con $f:\mathbb{Z} \to \mathbb{Z}$ y la misma fórmula, la solución $\frac{b+2}{3}$ es entera solo cuando $3 \mid b+2$, así que $f$ sigue siendo inyectiva pero ya no es sobreyectiva: $b=0$ no tiene solución.

## Composición

>[!definicion] Definición
> Si $f:A \to B$ y $g:B \to C$, la **composición** $g \circ f:A \to C$ es la función $(g \circ f)(a)=g(f(a))$.

Se lee de derecha a izquierda: primero $f$, después $g$. La composición es asociativa, $h \circ (g \circ f)=(h \circ g) \circ f$, porque las dos mandan $a$ en $h(g(f(a)))$. La **identidad** $\mathrm{id}_A:A \to A$, $\mathrm{id}_A(a)=a$, es neutra: $f \circ \mathrm{id}_A=f$ y $\mathrm{id}_B \circ f=f$.

>[!general] Composición de inyectivas y sobreyectivas
>>[!teorema] Teorema
>> Sean $f:A \to B$ y $g:B \to C$.
>> 1. Si $f$ y $g$ son inyectivas, $g \circ f$ es inyectiva.
>> 2. Si $f$ y $g$ son sobreyectivas, $g \circ f$ es sobreyectiva.
>> 3. Si $f$ y $g$ son biyectivas, $g \circ f$ es biyectiva.
>
>>[!demostracion] Demostración
>> 1. Si $g(f(a_1))=g(f(a_2))$, como $g$ es inyectiva, $f(a_1)=f(a_2)$, y como $f$ es inyectiva, $a_1=a_2$.
>> 2. Dado $c \in C$, como $g$ es sobreyectiva hay un $b$ con $g(b)=c$, y como $f$ es sobreyectiva hay un $a$ con $f(a)=b$. Entonces $g(f(a))=c$.
>> 3. Sale de los dos puntos anteriores.

## Funciones inversas

>[!definicion] Definición
> Una función $g:B \to A$ es una **inversa** de $f:A \to B$ si $g \circ f=\mathrm{id}_A$ y $f \circ g=\mathrm{id}_B$.

>[!general] Inversa y biyectividad
>>[!teorema] Teorema
>> Una función $f:A \to B$ tiene inversa si y solo si es biyectiva. En ese caso, la inversa es única, y se escribe $f^{-1}$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Sea $g$ una inversa. Si $f(a_1)=f(a_2)$, aplicando $g$ queda $a_1=a_2$, así que $f$ es inyectiva. Dado $b \in B$, el elemento $a=g(b)$ cumple $f(a)=f(g(b))=b$, así que $f$ es sobreyectiva.
>> - _Sentido $\Leftarrow$_: Si $f$ es biyectiva, para cada $b \in B$ hay un único $a$ con $f(a)=b$: existe porque $f$ es sobreyectiva, y es único porque es inyectiva. Sea $g(b)$ ese $a$. Por construcción, $f(g(b))=b$, y para $a \in A$, $g(f(a))$ es el único elemento que $f$ manda en $f(a)$, que es $a$.
>> - _Unicidad_: si $g$ y $g'$ son inversas, $g=g \circ \mathrm{id}_B=g \circ (f \circ g')=(g \circ f) \circ g'=\mathrm{id}_A \circ g'=g'$.

En particular, las biyecciones de un conjunto $A$ en sí mismo, con la composición, forman un grupo: la composición es asociativa, la identidad es neutra, y cada biyección tiene inversa, que también es biyectiva. Ese es el grupo de permutaciones de $A$, que en [[Grupo simétrico]] se llama $S_n$ cuando $A=\{1,\dots,n\}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Decide si $f:\mathbb{Z} \to \mathbb{Z}$, $f(n)=n+5$, y $g:\mathbb{N} \to \mathbb{N}$, $g(n)=n+5$, son inyectivas, sobreyectivas o biyectivas.
>>[!demostracion]- Solución
>> Las dos son inyectivas, porque $n_1+5=n_2+5$ implica $n_1=n_2$. $f$ es sobreyectiva, porque $m=f(m-5)$, así que es biyectiva. $g$ no es sobreyectiva, porque los naturales menores que $6$ no son de la forma $n+5$ con $n \in \mathbb{N}=\{1,2,3,\dots\}$. Si se cuenta el $0$ como natural, el menor valor de $g$ es $5$, y los que faltan son $0,1,2,3,4$. En los dos casos $g$ no es biyectiva.

>[!ejercicio] Ejercicio
> Demuestra que si $g \circ f$ es inyectiva, entonces $f$ es inyectiva, y que si $g \circ f$ es sobreyectiva, entonces $g$ es sobreyectiva.
>>[!demostracion]- Solución
>> Si $f(a_1)=f(a_2)$, aplicando $g$ queda $g(f(a_1))=g(f(a_2))$, y como $g \circ f$ es inyectiva, $a_1=a_2$. Si $c \in C$, hay un $a$ con $g(f(a))=c$, así que $b=f(a)$ cumple $g(b)=c$.

>[!ejercicio] Ejercicio
> ¿Cuántas funciones hay de un conjunto de $3$ elementos en uno de $2$? ¿Cuántas son sobreyectivas? ¿Cuántas inyectivas?
>>[!demostracion]- Solución
>> Cada uno de los $3$ elementos puede ir a cualquiera de los $2$, así que hay $2^3=8$ funciones. Las que no son sobreyectivas son las $2$ constantes, así que $6$ son sobreyectivas. Ninguna es inyectiva: con $3$ elementos y solo $2$ valores, dos van al mismo valor.
