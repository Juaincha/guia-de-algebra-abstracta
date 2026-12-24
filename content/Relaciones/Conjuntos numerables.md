---
description: "Cuándo dos conjuntos infinitos tienen el mismo tamaño, los conjuntos numerables, por qué los enteros, los pares de naturales y los racionales son numerables, y por qué los reales no lo son."
---
Para conjuntos finitos, "tener el mismo tamaño" significa tener la misma cantidad de elementos. Para conjuntos infinitos, contar no sirve, pero la idea detrás de contar sí: dos conjuntos tienen el mismo tamaño si sus elementos se pueden emparejar uno a uno. En este artículo vemos qué conjuntos infinitos tienen el tamaño de los naturales, que se llaman numerables, y por qué los números reales son más.

## Repaso

Una función $f:A \to B$ es **biyectiva** si es inyectiva y sobreyectiva, y eso pasa si y solo si tiene inversa, por [[Funciones]]. La composición de biyecciones es una biyección.

## El mismo tamaño

>[!definicion] Definición
> Dos conjuntos $A$ y $B$ son **equipotentes** si hay una biyección $A \to B$. Un conjunto es **numerable** si es finito o equipotente con $\mathbb{N}=\{0,1,2,\dots\}$.

Un conjunto infinito es numerable justo cuando sus elementos se pueden poner en una lista $a_0,a_1,a_2,\dots$ sin repetir, donde aparecen todos: la biyección es $n \mapsto a_n$.

La equipotencia es una relación de equivalencia, como en [[Relaciones de equivalencia]]: la identidad da la reflexividad, la inversa de una biyección da la simetría, y la composición da la transitividad.

**Ejemplos.**
- Los naturales pares son numerables, con $n \mapsto 2n$. Así, un conjunto infinito puede ser equipotente con una parte propia de sí mismo, cosa que con conjuntos finitos no pasa.
- Los enteros son numerables, con la lista $0,1,-1,2,-2,3,-3,\dots$. La biyección $\mathbb{N} \to \mathbb{Z}$ manda $2k$ en $-k$ y $2k-1$ en $k$.

## Pares de naturales

>[!general] N × N es numerable
>>[!teorema] Teorema
>> El conjunto $\mathbb{N} \times \mathbb{N}$ de los pares de naturales es numerable.
>
>>[!demostracion] Demostración
>> Se ordenan los pares por diagonales: primero los que suman $0$, después los que suman $1$, después los que suman $2$, y así. Dentro de cada diagonal, se ordenan por la primera coordenada:
>> $$
>> (0,0),\ (0,1),(1,0),\ (0,2),(1,1),(2,0),\ (0,3),\dots
>> $$
>> La diagonal de suma $s$ tiene $s+1$ pares, así que cada par aparece en un lugar finito de la lista, exactamente una vez. Esa lista es una biyección $\mathbb{N} \to \mathbb{N} \times \mathbb{N}$.

![[relaciones-diagonales.svg|Una cuadrícula de puntos que representan los pares de naturales, con el primer número horizontal y el segundo vertical; una línea naranja recorre cada diagonal, y flechas grises punteadas saltan de una diagonal a la siguiente; los primeros diez puntos llevan su número en la lista|420]]

*La lista recorre la cuadrícula por diagonales. Cada punto queda en alguna diagonal, así que la lista lo alcanza.*

>[!general] Uniones numerables
>>[!teorema] Teorema
>> 1. Un subconjunto de un conjunto numerable es numerable.
>> 2. Si $A_0,A_1,A_2,\dots$ son numerables, su unión también lo es.
>
>>[!demostracion] Demostración
>> 1. Si $A$ es numerable, con lista $a_0,a_1,\dots$, y $S \subseteq A$, se recorre la lista y se borran los elementos que no están en $S$. Lo que queda es una lista de $S$, finita o infinita.
>> 2. Para cada $i$, sea $a_{i,0},a_{i,1},\dots$ una lista de $A_i$, repitiendo elementos si $A_i$ es finito, y sin escribir nada si es vacío. La función $(i,j) \mapsto a_{i,j}$ de un subconjunto de $\mathbb{N} \times \mathbb{N}$ en la unión es sobreyectiva. Recorriendo los pares en el orden de **N × N es numerable** y borrando los elementos que ya aparecieron, queda una lista de la unión sin repeticiones.

## Los racionales son numerables

>[!general] Q es numerable
>>[!teorema] Teorema
>> El conjunto $\mathbb{Q}$ de los números racionales es numerable.
>
>>[!demostracion] Demostración
>> Para cada entero $q \geq 1$, el conjunto $A_q=\big\{\frac{p}{q} : p \in \mathbb{Z}\big\}$ es numerable, porque $p \mapsto \frac{p}{q}$ es una biyección de $\mathbb{Z}$ en $A_q$. Todo racional está en algún $A_q$, así que $\mathbb{Q}$ es la unión de los $A_q$, y por **uniones numerables**, es numerable. Los $A_q$ se superponen, por ejemplo $\frac{1}{2} \in A_2$ y $\frac{2}{4} \in A_4$ son el mismo número, pero eso no importa, porque la demostración de **uniones numerables** borra las repeticiones.

Esto es sorprendente: entre dos racionales cualesquiera hay infinitos racionales, y aun así se pueden poner en una lista. La lista no los ordena de menor a mayor, porque no hay un "siguiente" racional, sino que los recorre en otro orden.

## Los reales no son numerables

>[!general] R no es numerable
>>[!teorema] Teorema
>> El intervalo $[0,1)$, y por lo tanto $\mathbb{R}$, no es numerable.
>
>>[!demostracion] Demostración
>> Supongamos que hay una lista $x_0,x_1,x_2,\dots$ de todos los números de $[0,1)$, y escribamos cada uno en decimal, $x_n=0.d_{n0}d_{n1}d_{n2}\dots$, sin terminar en infinitos $9$. Construimos un número $y=0.e_0e_1e_2\dots$ cambiando la diagonal: $e_n=5$ si $d_{nn} \neq 5$, y $e_n=4$ si $d_{nn}=5$. Entonces $y \in [0,1)$, no termina en $9$, y su $n$-ésimo decimal es distinto del de $x_n$, así que $y \neq x_n$ para todo $n$. Eso contradice que la lista tenga todos los números de $[0,1)$. Si $\mathbb{R}$ fuera numerable, su subconjunto $[0,1)$ también lo sería, por **uniones numerables**.

![[relaciones-diagonal-de-cantor.svg|Una tabla con los decimales de x0 a x5, una fila por número, con el primer dígito de x0, el segundo de x1, el tercero de x2 y así sucesivamente resaltados en naranjo formando una diagonal. Debajo, separado por una línea, el número y con los dígitos 5, 4, 5, 5, 5, 5 en turquesa|520]]

*El comienzo de una lista cualquiera de números de $[0,1)$, con la diagonal en naranjo. El número $y$, en turquesa, tiene en el lugar $n$ un $5$, salvo cuando la diagonal tiene un $5$, donde pone un $4$. Así, $y$ difiere de $x_0$ en el primer decimal, de $x_1$ en el segundo, y en general de $x_n$ en el decimal $n+1$, y no puede estar en ninguna fila.*

Dos detalles de la demostración merecen una explicación. El primero es por qué se piden decimales que no terminen en infinitos $9$: un mismo número puede tener dos escrituras, como $0.1999\ldots=0.2000\ldots$, y si se permitieran las dos, $y$ podría diferir de $x_n$ en un dígito y aun así ser el mismo número. Con la condición, cada número de $[0,1)$ tiene una sola escritura, y dos escrituras distintas son dos números distintos. El segundo es por qué los dígitos nuevos son $4$ y $5$: así $y$ no tiene ningún $9$, ni ningún $0$, y su escritura es de las permitidas, de modo que diferir en un dígito sí significa ser un número distinto.

La demostración no dice que a la lista le falte **un** número: dice que a **cualquier** lista le falta alguno. Si se agrega $y$ al principio de la lista, el argumento aplicado a la lista nueva fabrica otro número que falta.

Esta es la **diagonal de Cantor**. Junto con que los números algebraicos son numerables, da la existencia de números trascendentes, como se ve en [[Números trascendentes]].

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que el conjunto de los polinomios con coeficientes enteros es numerable.
>>[!demostracion]- Solución
>> Para cada grado $d$, un polinomio de grado a lo más $d$ es una lista de $d+1$ enteros. El conjunto $\mathbb{Z}^{d+1}$ es numerable, por inducción en $d$ con **N × N es numerable**, porque $\mathbb{Z}$ es equipotente con $\mathbb{N}$ y $\mathbb{Z}^{d+1}=\mathbb{Z}^d \times \mathbb{Z}$. La unión sobre todos los grados es numerable, por **uniones numerables**.

>[!ejercicio] Ejercicio
> Demuestra que el conjunto de todos los subconjuntos de $\mathbb{N}$ no es numerable.
>>[!demostracion]- Solución
>> Supongamos que $S_0,S_1,S_2,\dots$ es una lista de todos los subconjuntos de $\mathbb{N}$. Sea $T=\{n \in \mathbb{N} : n \notin S_n\}$. Si $T=S_m$ para algún $m$, entonces $m \in T$ si y solo si $m \notin S_m=T$, lo que es imposible. Luego $T$ no está en la lista. Es la misma idea de la diagonal: $T$ difiere de cada $S_n$ en el número $n$.

>[!ejercicio] Ejercicio
> Da una biyección explícita entre $(0,1)$ y $(0,2)$, y otra entre $(0,1)$ y $(1,\infty)$.
>>[!demostracion]- Solución
>> $x \mapsto 2x$ es una biyección de $(0,1)$ en $(0,2)$, con inversa $y \mapsto y/2$. Y $x \mapsto \frac{1}{x}$ es una biyección de $(0,1)$ en $(1,\infty)$, cuya inversa se calcula con la misma fórmula, $y \mapsto \frac{1}{y}$. Así, un intervalo corto y uno infinito tienen el mismo tamaño en este sentido.
