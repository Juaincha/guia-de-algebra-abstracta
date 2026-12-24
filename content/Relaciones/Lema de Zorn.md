---
description: "El lema de Zorn, que da elementos maximales en órdenes infinitos cuando toda cadena tiene una cota superior, cómo se usa, y sus dos aplicaciones clásicas: todo ideal propio está contenido en un ideal maximal y todo espacio vectorial tiene una base."
---
En [[Elementos maximales y cadenas]] vimos que todo orden finito tiene elementos maximales, y que en uno infinito, como $\mathbb{N}$, puede no haberlos, porque una cadena sube para siempre sin cota superior. El lema de Zorn dice que eso es lo único que puede fallar. En este artículo vemos qué dice, cómo se usa, y dos resultados del álgebra que dependen de él: la existencia de ideales maximales y la de bases en cualquier espacio vectorial.

## Repaso

Sea $(A,\preceq)$ un orden parcial.
- $m \in A$ es **maximal** si no hay ningún $b \in A$ con $m \prec b$.
- Una **cadena** es un $C \subseteq A$ en que todo par de elementos se compara.
- Una **cota superior** de $C$ es un $c \in A$ con $x \preceq c$ para todo $x \in C$.

## El enunciado

>[!general] Lema de Zorn
>>[!teorema] Teorema
>> Sea $(A,\preceq)$ un orden parcial no vacío en que toda cadena tiene una cota superior en $A$. Entonces $A$ tiene un elemento maximal.

A diferencia de casi todo lo demás en esta guía, el lema de Zorn no se demuestra a partir de resultados más simples. Es equivalente al **axioma de elección**, que dice que de una familia de conjuntos no vacíos se puede elegir un elemento de cada uno, aunque la familia sea infinita y no haya una regla para elegir. La matemática usual toma ese axioma como parte de sus reglas, y nosotros también. Que los dos sean equivalentes se demuestra en un curso de teoría de conjuntos.

La idea detrás es la del caso finito: empezar en un elemento y subir mientras se pueda. Si después de infinitos pasos no se ha llegado a un maximal, la cadena que se ha formado tiene una cota superior, y desde ahí se sigue subiendo. El axioma de elección es lo que permite elegir en cada paso hacia dónde subir, y el lema garantiza que el proceso termina.

## Cómo se usa

Casi todas las aplicaciones siguen la misma receta:
1. Se elige un conjunto $A$ de "objetos buenos", cuyos maximales son lo que se busca.
2. Se ordena $A$ por la inclusión $\subseteq$.
3. Se comprueba que $A$ no es vacío.
4. Dada una cadena $C$ en $A$, se toma su unión como cota superior, y se comprueba que la unión sigue siendo un objeto bueno.

El paso 4 es el que tiene contenido. Para la cadena vacía, la unión es $\emptyset$, que puede no estar en $A$, pero en ese caso cualquier elemento de $A$ sirve de cota superior, y por eso se pide el paso 3.

## Todo ideal propio está en un ideal maximal

Recordemos de [[Ideales primos y maximales]] que un ideal $M$ de un anillo $R$ es **maximal** si $M \neq R$ y no hay ningún ideal estrictamente entre $M$ y $R$. En $\mathbb{Z}$ es fácil encontrarlos: los maximales que contienen a $12\mathbb{Z}$ son $2\mathbb{Z}$ y $3\mathbb{Z}$, como en la figura. En un anillo cualquiera no hay una forma de calcularlos, pero el lema de Zorn dice que existen.

![[relaciones-zorn-ideales.svg|Diagrama de Hasse de los ideales propios de Z que contienen a 12Z: abajo 12Z, encima 4Z y 6Z, y arriba 2Z y 3Z, resaltados como maximales; 4Z se une con 2Z, y 6Z se une con 2Z y con 3Z|420]]

*Los ideales propios de $\mathbb{Z}$ que contienen a $12\mathbb{Z}$, ordenados por $\subseteq$. Los maximales del dibujo, en naranjo, $2\mathbb{Z}$ y $3\mathbb{Z}$, son ideales maximales de $\mathbb{Z}$.*

>[!general] Existencia de ideales maximales
>>[!teorema] Teorema
>> Sea $R$ un anillo e $I$ un ideal de $R$ con $I \neq R$. Entonces hay un ideal maximal $M$ con $I \subseteq M$. En particular, todo anillo con $1 \neq 0$ tiene al menos un ideal maximal.
>
>>[!demostracion] Demostración
>> Sea $A$ el conjunto de los ideales $J$ de $R$ con $I \subseteq J$ y $J \neq R$, ordenado por $\subseteq$. No es vacío, porque $I \in A$.
>>
>> Sea $C$ una cadena no vacía en $A$, y sea $U$ la unión de los ideales de $C$. Veamos que $U \in A$.
>> - $U$ es un ideal. Si $a,b \in U$, hay $J_1,J_2 \in C$ con $a \in J_1$ y $b \in J_2$. Como $C$ es una cadena, uno contiene al otro, digamos $J_1 \subseteq J_2$. Entonces $a,b \in J_2$, y como $J_2$ es un ideal, $a-b \in J_2 \subseteq U$. Si además $r \in R$, $ra$ y $ar$ están en $J_1 \subseteq U$.
>> - $I \subseteq U$, porque $U$ contiene a cualquier elemento de $C$, y todos contienen a $I$.
>> - $U \neq R$. Un ideal es todo $R$ justo cuando contiene a $1$. Si $1 \in U$, entonces $1 \in J$ para algún $J \in C$, y $J=R$, lo que no puede ser. Luego $1 \notin U$.
>>
>> Así, $U$ es una cota superior de $C$ en $A$. Por el lema de Zorn, $A$ tiene un maximal $M$. Si $J$ es un ideal con $M \subseteq J \neq R$, entonces $I \subseteq J$, así que $J \in A$, y como $M$ es maximal en $A$, $J=M$. Luego $M$ es un ideal maximal de $R$. La última frase sale de tomar $I=\{0\}$, que es distinto de $R$ porque $1 \neq 0$.

El paso que usa el $1$ es esencial: si se pidiera que $U$ no contenga a un elemento cualquiera, la unión podría contenerlo sin que lo contenga ningún ideal de la cadena. Para el $1$ eso no pasa, porque ser todo el anillo depende de un solo elemento.

## Todo espacio vectorial tiene una base

En [[Espacios vectoriales sobre un cuerpo]] vimos que de un generador finito se obtiene una base. Pero un espacio como $\mathbb{R}$ sobre $\mathbb{Q}$ no tiene ningún generador finito, y ni siquiera uno numerable: las combinaciones lineales con coeficientes racionales de una cantidad numerable de vectores forman un conjunto numerable, y $\mathbb{R}$ no es numerable, como vimos en [[Números trascendentes]]. El lema de Zorn da una base de todas formas.

>[!general] Existencia de bases
>>[!teorema] Teorema
>> Todo espacio vectorial $V$ sobre un cuerpo $K$ tiene una base. Más aún, todo conjunto linealmente independiente $S \subseteq V$ está contenido en una base.
>
>>[!demostracion] Demostración
>> Sea $A$ el conjunto de los subconjuntos linealmente independientes de $V$ que contienen a $S$, ordenado por $\subseteq$. No es vacío, porque $S \in A$.
>>
>> Sea $C$ una cadena no vacía en $A$ y sea $U$ su unión. Contiene a $S$. Para ver que es linealmente independiente, tomemos una combinación $a_1v_1+\cdots+a_nv_n=0$ con $v_1,\dots,v_n \in U$ distintos. Cada $v_i$ está en algún $L_i \in C$, y como $C$ es una cadena, entre $L_1,\dots,L_n$ hay uno que contiene a todos, por el último ejercicio de [[Elementos maximales y cadenas]]. Ese conjunto es linealmente independiente, así que todos los $a_i$ son $0$. Luego $U \in A$ es una cota superior de $C$.
>>
>> Por el lema de Zorn, $A$ tiene un maximal $B$. Veamos que $B$ genera $V$. Si hubiera un $v \in V$ que no es combinación lineal de elementos de $B$, el conjunto $B \cup \{v\}$ sería linealmente independiente: en una combinación $a\,v+\sum a_i b_i=0$, si $a \neq 0$, despejando $v=-a^{-1}\sum a_i b_i$, que no puede ser, así que $a=0$, y entonces todos los $a_i$ son $0$ porque $B$ es linealmente independiente. Eso contradice que $B$ sea maximal. Luego $B$ es una base que contiene a $S$. Para la primera frase, basta tomar $S=\emptyset$.

Este teorema dice que $\mathbb{R}$ tiene una base como espacio vectorial sobre $\mathbb{Q}$, que se llama una **base de Hamel**. Pero nadie puede escribir una: el lema de Zorn dice que existe sin dar ninguna forma de construirla. Es lo típico de los resultados que dependen del axioma de elección.

## Ejercicios

>[!ejercicio] Ejercicio
> En la demostración de **existencia de ideales maximales**, ¿qué falla si se toma el conjunto de todos los ideales que contienen a $I$, incluido $R$?
>>[!demostracion]- Solución
>> Ese conjunto tiene a $R$ como máximo, así que el lema de Zorn da un maximal, pero puede ser $R$ mismo, que no es un ideal maximal. La condición $J \neq R$ es lo que hace que el maximal encontrado sea útil, y es justo la que hay que verificar para la unión.

>[!ejercicio] Ejercicio
> Demuestra que en un anillo conmutativo $R$, un elemento $a$ no es una unidad si y solo si está en algún ideal maximal.
>>[!demostracion]- Solución
>> Si $a$ es una unidad y estuviera en un ideal $M$, entonces $1=a^{-1}a \in M$, así que $M=R$, y $M$ no es maximal. Si $a$ no es una unidad, el ideal $\langle a \rangle=\{ra : r \in R\}$ no contiene a $1$, porque $ra=1$ haría a $a$ una unidad. Por **existencia de ideales maximales**, está contenido en un ideal maximal, que contiene a $a$.

>[!ejercicio] Ejercicio
> Demuestra que todo generador $G$ de un espacio vectorial $V$ contiene una base.
>>[!demostracion]- Solución
>> Sea $A$ el conjunto de los subconjuntos linealmente independientes de $G$, ordenado por $\subseteq$. Contiene a $\emptyset$, y la unión de una cadena está en $A$ por el mismo argumento de **existencia de bases**. Por el lema de Zorn, hay un maximal $B \subseteq G$. Todo $g \in G$ es combinación lineal de $B$, porque si no, $B \cup \{g\}$ sería linealmente independiente, como en la demostración. Así, los elementos de $B$ generan a los de $G$, y como $G$ genera $V$, $B$ también. Luego $B$ es una base.

>[!ejercicio] Ejercicio
> Sea $A$ el conjunto de los subconjuntos finitos de $\mathbb{N}$, ordenado por $\subseteq$. ¿Tiene elementos maximales? ¿Qué hipótesis del lema de Zorn falla?
>>[!demostracion]- Solución
>> No tiene maximales: a un subconjunto finito $F$ se le puede agregar un natural que no esté en $F$, y sigue siendo finito. Falla que toda cadena tenga cota superior: la cadena $\{0\} \subseteq \{0,1\} \subseteq \{0,1,2\} \subseteq \cdots$ tendría como cota superior un conjunto finito que contiene a todos los naturales, que no existe.
