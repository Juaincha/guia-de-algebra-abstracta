---
description: Las álgebras de Boole, que tienen los mismos axiomas que la lógica proposicional, con las proposiciones y los subconjuntos de un conjunto como ejemplos, y por qué todos los teoremas de la lógica valen también para los conjuntos.
---
Los axiomas de la [[Introducción a la lógica proposicional]] no hablan de qué es una proposición: solo dicen cómo se comportan $\neg$, $\land$ y $\lor$. Cualquier otro objeto con tres operaciones que cumplan las mismas reglas cumplirá también todos los [[Teoremas básicos de la lógica]], sin demostrarlos de nuevo. A esos objetos se les llama álgebras de Boole, en honor a George Boole, que en el siglo XIX fue el primero en tratar la lógica como un álgebra. En este artículo vemos dos ejemplos: las proposiciones mismas y los subconjuntos de un conjunto.

## Definición

>[!definicion] Definición
> Un **álgebra de Boole** es un conjunto $\mathcal{B}$ con dos operaciones binarias $\lor$ y $\land$, una operación unaria $\neg$ y dos elementos $0,1 \in \mathcal{B}$, tales que para todo $a,b,c \in \mathcal{B}$:
> 1. **Conmutatividad:** $a \lor b=b \lor a$ y $a \land b=b \land a$.
> 2. **Asociatividad:** $(a \lor b) \lor c=a \lor (b \lor c)$ y $(a \land b) \land c=a \land (b \land c)$.
> 3. **Distributividad:** $a \land (b \lor c)=(a \land b) \lor (a \land c)$ y $a \lor (b \land c)=(a \lor b) \land (a \lor c)$.
> 4. **Elementos neutros:** $a \lor 0=a$ y $a \land 1=a$.
> 5. **Complementos:** $a \land \neg a=0$ y $a \lor \neg a=1$.
>
> Se denota $(\mathcal{B},\lor,\land,\neg)$.

Son exactamente los axiomas de la lógica proposicional, cambiando $\equiv$ por $=$, $\mathrm{F}$ por $0$ y $\mathrm{V}$ por $1$. Las demostraciones de [[Teoremas básicos de la lógica]] solo usan esos axiomas y que $\equiv$ es una relación de equivalencia con la propiedad de sustitución, y la igualdad $=$ cumple ambas cosas. Luego:

>[!general] Los teoremas de la lógica valen en toda álgebra de Boole
>>[!teorema] Teorema
>> En toda álgebra de Boole se cumplen la idempotencia, el complemento de las constantes, la dominación, la absorción, la unicidad del complemento, la doble negación y las leyes de De Morgan, cambiando $\equiv$ por $=$, $\mathrm{F}$ por $0$ y $\mathrm{V}$ por $1$.
>
>>[!demostracion] Demostración
>> Cada demostración de [[Teoremas básicos de la lógica]] es una cadena de pasos, y cada paso es un axioma, un teorema anterior o la transitividad y la sustitución de $\equiv$. Haciendo los mismos cambios en cada paso se obtiene una cadena válida en $\mathcal{B}$, porque los axiomas de $\mathcal{B}$ son los mismos y la igualdad es transitiva y permite sustituir. Por lo tanto cada teorema vale en $\mathcal{B}$.

Esta es la misma idea que la de [[Definiciones de grupo]]: lo que se demuestra a partir de los axiomas vale para todos los objetos que los cumplen.

## Las proposiciones forman un álgebra de Boole

Sea $\mathcal{F}$ el conjunto de todas las proposiciones. La equivalencia $\equiv$ es una [[Relaciones de equivalencia|relación de equivalencia]] en $\mathcal{F}$, así que podemos agrupar las proposiciones en clases de proposiciones equivalentes. Para cada $A \in \mathcal{F}$, sea $[A]=\{B \in \mathcal{F} \mid B \equiv A\}$ su clase, y sea $\mathcal{F}/{\equiv}=\{[A] \mid A \in \mathcal{F}\}$ el conjunto de las clases. Como vimos en [[Particiones]], dos clases son iguales o disjuntas, y $[A]=[B]$ si y solo si $A \equiv B$.

Definimos las operaciones sobre las clases operando representantes:

$$
[A] \lor [B] \coloneqq [A \lor B], \qquad [A] \land [B] \coloneqq [A \land B], \qquad \neg[A] \coloneqq [\neg A],
$$

y elegimos $0 \coloneqq [\mathrm{F}]$ y $1 \coloneqq [\mathrm{V}]$. Como en [[Grupo aditivo de enteros mod n]], hay que verificar que el resultado no depende del representante.

>[!general] Las operaciones están bien definidas
>>[!teorema] Teorema
>> Si $[A]=[A']$ y $[B]=[B']$, entonces $[A \lor B]=[A' \lor B']$, $[A \land B]=[A' \land B']$ y $[\neg A]=[\neg A']$.
>
>>[!demostracion] Demostración
>> Como $[A]=[A']$ y $[B]=[B']$, $A \equiv A'$ y $B \equiv B'$. Por la propiedad de sustitución, reemplazando $A$ por $A'$ y luego $B$ por $B'$, $A \lor B \equiv A' \lor B \equiv A' \lor B'$. Luego $[A \lor B]=[A' \lor B']$. Del mismo modo con $\land$ y con $\neg$.

>[!general] Álgebra de las proposiciones
>>[!teorema] Teorema
>> $(\mathcal{F}/{\equiv},\lor,\land,\neg)$ es un álgebra de Boole.
>
>>[!demostracion] Demostración
>> Sean $P=[A]$, $Q=[B]$ y $R=[C]$. Cada axioma se obtiene del axioma correspondiente de la lógica. Por ejemplo:
>>
>> - $P \lor (Q \lor R)=[A] \lor [B \lor C]=[A \lor (B \lor C)]=[(A \lor B) \lor C]=[A \lor B] \lor [C]=(P \lor Q) \lor R$.
>> - $P \land (Q \lor R)=[A] \land [B \lor C]=[A \land (B \lor C)]=[(A \land B) \lor (A \land C)]=[A \land B] \lor [A \land C]=(P \land Q) \lor (P \land R)$.
>> - $P \lor 0=[A] \lor [\mathrm{F}]=[A \lor \mathrm{F}]=[A]=P$, y $P \land 1=[A \land \mathrm{V}]=[A]=P$.
>> - $P \land \neg P=[A] \land [\neg A]=[A \land \neg A]=[\mathrm{F}]=0$, y $P \lor \neg P=[A \lor \neg A]=[\mathrm{V}]=1$.
>>
>> En cada caso, el paso del medio es el axioma de la lógica, y los demás son la definición de las operaciones. Los axiomas restantes se verifican de la misma forma. Por lo tanto $\mathcal{F}/{\equiv}$ es un álgebra de Boole.

¿Cuántos elementos tiene esta álgebra? Depende de qué se entienda por proposición:

- Si las proposiciones son afirmaciones concretas, como "$7$ es primo", cada una es verdadera o falsa, así que cada una es equivalente a $\mathrm{V}$ o a $\mathrm{F}$. Como $\mathrm{V} \not\equiv \mathrm{F}$, hay exactamente dos clases, $[\mathrm{V}]$ y $[\mathrm{F}]$, y el álgebra es $\{0,1\}$, el álgebra de Boole más pequeña.
- Si las proposiciones son fórmulas con letras $A$ y $B$, cuyo valor depende de los valores de $A$ y $B$, dos fórmulas son equivalentes cuando tienen la misma tabla de verdad. Luego hay una clase por cada columna posible de una tabla de cuatro filas, y el álgebra tiene $16$ elementos, uno por cada conectivo de [[Los dieciséis conectivos]].

## Los subconjuntos forman un álgebra de Boole

Sea $X$ un conjunto y sea $\mathcal{P}(X)$ el conjunto de sus subconjuntos. Para $A,B \in \mathcal{P}(X)$ definimos:

$$
A \cup B \coloneqq \{x \in X \mid x \in A \lor x \in B\}, \quad A \cap B \coloneqq \{x \in X \mid x \in A \land x \in B\}, \quad A^c \coloneqq \{x \in X \mid \neg(x \in A)\}.
$$

Es decir, la unión, la intersección y el complemento se definen con los conectivos $\lor$, $\land$ y $\neg$ aplicados a la afirmación "$x$ pertenece".

>[!general] Álgebra de los subconjuntos
>>[!teorema] Teorema
>> $(\mathcal{P}(X),\cup,\cap,{}^c)$ es un álgebra de Boole, con $0=\emptyset$ y $1=X$.
>
>>[!demostracion] Demostración
>> Sean $A,B,C \in \mathcal{P}(X)$. Dos conjuntos son iguales si tienen los mismos elementos, así que basta comparar, para cada $x$, las proposiciones que definen la pertenencia. Usando cada vez el axioma correspondiente de la lógica:
>>
>> - $A \cup (B \cup C)=\{x \in X \mid x \in A \lor (x \in B \lor x \in C)\}=\{x \in X \mid (x \in A \lor x \in B) \lor x \in C\}=(A \cup B) \cup C$.
>> - $A \cup B=\{x \in X \mid x \in A \lor x \in B\}=\{x \in X \mid x \in B \lor x \in A\}=B \cup A$.
>> - $A \cup (B \cap C)=\{x \in X \mid x \in A \lor (x \in B \land x \in C)\}=\{x \in X \mid (x \in A \lor x \in B) \land (x \in A \lor x \in C)\}=(A \cup B) \cap (A \cup C)$.
>> - Como $x \in \emptyset$ es siempre falsa, $A \cup \emptyset=\{x \in X \mid x \in A \lor \mathrm{F}\}=\{x \in X \mid x \in A\}=A$. Como $x \in X$ es siempre verdadera, $A \cap X=\{x \in X \mid x \in A \land \mathrm{V}\}=A$.
>> - $A \cup A^c=\{x \in X \mid x \in A \lor \neg(x \in A)\}=\{x \in X \mid \mathrm{V}\}=X$, y $A \cap A^c=\{x \in X \mid x \in A \land \neg(x \in A)\}=\{x \in X \mid \mathrm{F}\}=\emptyset$.
>>
>> Las versiones con $\cap$ y $\cup$ intercambiados de la asociatividad, la conmutatividad y la distributividad se obtienen igual. Por lo tanto $\mathcal{P}(X)$ es un álgebra de Boole.

Por **los teoremas de la lógica valen en toda álgebra de Boole**, en $\mathcal{P}(X)$ se cumplen, sin demostrarlos de nuevo:

| Propiedad | En conjuntos |
| --- | --- |
| Idempotencia | $A \cup A=A$ y $A \cap A=A$ |
| Dominación | $A \cup X=X$ y $A \cap \emptyset=\emptyset$ |
| Complemento de las constantes | $X^c=\emptyset$ y $\emptyset^c=X$ |
| Absorción | $A \cup (A \cap B)=A$ y $A \cap (A \cup B)=A$ |
| Doble negación | $(A^c)^c=A$ |
| De Morgan | $(A \cup B)^c=A^c \cap B^c$ y $(A \cap B)^c=A^c \cup B^c$ |

![[logica-venn-de-morgan.svg|Tres diagramas de Venn con dos círculos A y B dentro de un rectángulo X; en el primero está pintado todo menos A, en el segundo todo menos B, y en el tercero todo menos la unión de A y B|660]]

*Una de las leyes de De Morgan con diagramas de Venn. Lo que está fuera de $A$ y a la vez fuera de $B$, que es la intersección de las dos primeras zonas pintadas, es lo que está fuera de $A \cup B$.*

## La inclusión y la implicación

En $\mathcal{P}(X)$ también se puede traducir la implicación. Decimos que $A \subseteq B$ si $\forall x \in X,\ (x \in A \Rightarrow x \in B)$. La **monotonía** de [[Teoremas básicos de la lógica]] dice que $A \Rightarrow B$ es lo mismo que $A \land B \equiv A$ y que $A \lor B \equiv B$. Lo mismo ocurre con los conjuntos.

>[!general] Formas de la inclusión
>>[!teorema] Teorema
>> Sean $A,B \in \mathcal{P}(X)$. Las siguientes afirmaciones son equivalentes:
>> 1. $A \subseteq B$.
>> 2. $A^c \cup B=X$.
>> 3. $A \cap B=A$.
>> 4. $A \cup B=B$.
>
>>[!demostracion] Demostración
>> Como $x \in A \Rightarrow x \in B$ es por definición $\neg(x \in A) \lor x \in B$, que es la condición para que $x \in A^c \cup B$, tenemos que $A \subseteq B$ si y solo si todo $x \in X$ está en $A^c \cup B$, es decir, si y solo si $A^c \cup B=X$. Luego $1 \Leftrightarrow 2$.
>>
>> Para $1 \Leftrightarrow 3$, por la **monotonía**, para cada $x$, $(x \in A \Rightarrow x \in B) \equiv (x \in A \land x \in B \equiv x \in A)$. La afirmación de la izquierda vale para todo $x$ si y solo si $A \subseteq B$, y la de la derecha vale para todo $x$ si y solo si $A \cap B$ y $A$ tienen los mismos elementos, es decir, $A \cap B=A$. Del mismo modo, usando la otra forma de la **monotonía**, se obtiene $1 \Leftrightarrow 4$.

Así, la teoría de conjuntos y la lógica proposicional son, en el fondo, la misma álgebra: $\cup$ es $\lor$, $\cap$ es $\land$, el complemento es $\neg$ y la inclusión es la implicación.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $\mathcal{B}$ un álgebra de Boole y sean $a,b \in \mathcal{B}$. Demuestra que $a \land b=a$ si y solo si $a \lor b=b$.
>>[!demostracion]- Solución
>> Si $a \land b=a$, entonces, por la conmutatividad y la **absorción**, $a \lor b=(a \land b) \lor b=b \lor (b \land a)=b$. Recíprocamente, si $a \lor b=b$, entonces $a \land b=a \land (a \lor b)=a$ por la **absorción**. Por lo tanto ambas condiciones son equivalentes.

>[!ejercicio] Ejercicio
> Sea $D_{30}=\{1,2,3,5,6,10,15,30\}$, el conjunto de los divisores de $30$. Para $a,b \in D_{30}$, sean $a \lor b=\mathrm{mcm}(a,b)$, $a \land b=\mathrm{mcd}(a,b)$ y $\neg a=\frac{30}{a}$. Comprueba los axiomas de neutros y complementos, con $0=1$ y $1=30$.
>>[!demostracion]- Solución
>> Para los neutros, $\mathrm{mcm}(a,1)=a$ y $\mathrm{mcd}(a,30)=a$, porque $a$ divide a $30$. Para los complementos, como $30=2·3·5$ no tiene factores repetidos, $a$ y $\frac{30}{a}$ no comparten ningún primo, así que $\mathrm{mcd}(a,\frac{30}{a})=1$, y juntos contienen los tres primos, así que $\mathrm{mcm}(a,\frac{30}{a})=30$. Luego $a \land \neg a=1$, que es el $0$ del álgebra, y $a \lor \neg a=30$, que es el $1$. Con más trabajo se verifican también los demás axiomas, y $D_{30}$ resulta ser un álgebra de Boole con $8$ elementos, que se comporta igual que $\mathcal{P}(\{2,3,5\})$.

>[!ejercicio] Ejercicio
> Usando las leyes de De Morgan y la doble negación en $\mathcal{P}(X)$, demuestra que $(A^c \cup B)^c=A \cap B^c$, e interpreta el resultado con la inclusión.
>>[!demostracion]- Solución
>> Por **De Morgan** y la **doble negación**, $(A^c \cup B)^c=(A^c)^c \cap B^c=A \cap B^c$. Como $A \subseteq B$ si y solo si $A^c \cup B=X$, por **formas de la inclusión**, y tomando complementos, si y solo si $A \cap B^c=\emptyset$. Es decir, $A \subseteq B$ si y solo si no hay ningún elemento de $A$ fuera de $B$, que es la traducción de $\neg(A \Rightarrow B) \equiv A \land \neg B$.

>[!ejercicio] Ejercicio
> Sea $D_{12}=\{1,2,3,4,6,12\}$, con $a \lor b=\mathrm{mcm}(a,b)$ y $a \land b=\mathrm{mcd}(a,b)$, y con $0=1$ y $1=12$ como en el ejercicio anterior. Demuestra que no existe ninguna operación $\neg$ que haga de $D_{12}$ un álgebra de Boole. ¿Qué tiene $30$ que no tenga $12$?
>>[!demostracion]- Solución
>> Un complemento de $2$ tendría que ser un $b \in D_{12}$ con $\mathrm{mcd}(2,b)=1$ y $\mathrm{mcm}(2,b)=12$. La primera condición obliga a que $b$ sea impar, así que $b=1$ o $b=3$. Pero $\mathrm{mcm}(2,1)=2$ y $\mathrm{mcm}(2,3)=6$, ninguno es $12$. Luego $2$ no tiene complemento, y falla el axioma de los complementos, cualquiera sea $\neg$. El problema es el factor repetido: $12=2^2·3$, y para llegar a $12$ con el mínimo común múltiplo hace falta el $4$, que comparte el factor $2$ con el $2$. En $30=2·3·5$ ningún primo se repite, y por eso cada divisor tiene complemento.
