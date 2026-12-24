---
description: Qué es un orden parcial (reflexivo, antisimétrico y transitivo) y un orden estricto, con el menor o igual, la inclusión de conjuntos y la divisibilidad como ejemplos, y cómo se dibujan en diagramas de Hasse.
---
Las relaciones de orden permiten definir un sentido de orden en una estructura. Antes de la relación de orden, no se sabe bien qué va antes de qué. En general, se entiende que una relación de orden $\preceq$ relaciona dos elementos $a$ y $b$, de forma que $a \preceq b$ significa que $a$ precede a $b$, y que $b$ sucede a $a$. Por ejemplo, si en una familia establecemos que Max nació primero, Martina después y Nicolás último y los tres son hermanos, luego podemos establecer que Max precede a Martina, Martina precede a Nicolás y Max precede a Nicolás. Simbólicamente, Max $\preceq$ Martina, Martina $\preceq$ Nicolás y Max $\preceq$ Nicolás. Formalizando esta idea:

>[!definicion] Definición
> Un **orden parcial** en un conjunto $A$ es una relación $\preceq$ que satisface:
> 1. Para todo $a \in A$, $a\preceq a$. Esta propiedad se conoce como **reflexividad**.
> 2. Para todo $a,b \in A$, $(a \preceq b$ y $b \preceq a) \implies a=b$. Esta propiedad se llama **antisimetría**.
> 3. Para todo $a,b,c \in A$, $(a \preceq b$ y $b \preceq c) \implies a \preceq c$. Esto es **transitividad**.

Comparada con las [[Relaciones de equivalencia]], la única diferencia está en el segundo punto: en vez de simetría, pedimos antisimetría. La antisimetría dice que dos elementos **distintos** nunca están relacionados en los dos sentidos: si $a \neq b$, a lo más uno de $a \preceq b$ y $b \preceq a$ es verdadero. Es lo que hace que un orden tenga una dirección, de abajo hacia arriba.

Ojo, "antisimétrica" no significa "no simétrica". Una relación puede ser las dos cosas a la vez: la igualdad es simétrica y también antisimétrica, porque $a=b$ y $b=a$ implican $a=b$. Y puede no ser ninguna: en $\{1,2,3\}$, la relación con los pares $1 \sim 2$, $2 \sim 1$ y $2 \sim 3$ no es simétrica, porque falta $3 \sim 2$, ni antisimétrica, porque $1 \sim 2$ y $2 \sim 1$ con $1 \neq 2$. La idea de que el orden sea parcial significa que no necesariamente todos los elementos son comparables. Manteniendo el ejemplo de la familia, si introducimos a Otto, que no es hermano del resto porque es un perro, no podemos establecer Otto $\preceq$ Max o Max $\preceq$ Otto. Aun así, Otto y Max viven en la misma familia.

## Ejemplos

Los órdenes parciales viven en amplias ramas de las matemáticas. Algunas de las más comunes son las relaciones "menor o igual" $\leq$, "mayor o igual" $\geq$, "subconjunto" $\subseteq$ y "divide a" $\mid$. Te invito a demostrar que son efectivamente relaciones de orden parcial, y la demostración está a continuación.

>[!general] Menor o igual $\leq$
>
>>[!teorema] Teorema
>>La relación menor o igual $\leq$ en $\mathbb{Z}$ es una relación de orden parcial.
>
>>[!demostracion] Demostración
>>Definimos $a \leq b \iff$ existe un $k \in \mathbb{N}_0$ tal que $a+k=b$.
>>
>> 1. Sea $a\in \mathbb{Z}$. Luego, con $k=0$, existe un $k \in \mathbb{N}_0$ tal que $a+k=a$. Por definición, $a\leq a$. Por lo tanto para todo $a\in \mathbb{Z}$, $a\leq a$.
>>
>> 2. Sean $a,b\in \mathbb{Z}$. Supongamos que $a\leq b$ y $b\leq a$. Luego, existen $k_1,k_2 \in \mathbb{N}_0$ tales que $a+k_1=b$ y $b+k_2=a$. Sustituyendo $a$ de la segunda ecuación en la primera, obtenemos $b+k_2+k_1=b$, es decir $k_1+k_2=0$. Como $k_1,k_2 \in \mathbb{N}_0$, la única forma de que su suma sea 0 es que $k_1=k_2=0$. Sustituyendo $k_1=0$ en la primera ecuación, obtenemos $a=b$. Por lo tanto para todo $a,b\in \mathbb{Z}$, $(a\leq b$ y $b\leq a) \implies a=b$.
>>
>> 3. Sean $a,b,c\in \mathbb{Z}$. Supongamos que $a\leq b$ y $b\leq c$. Luego, existen $k_1,k_2 \in \mathbb{N}_0$ tales que $a+k_1=b$ y $b+k_2=c$. Sustituyendo $b$ de la primera ecuación en la segunda, obtenemos $a+k_1+k_2=c$. Como $k_1,k_2 \in \mathbb{N}_0$, $k_3=k_1+k_2 \in \mathbb{N}_0$. Luego tenemos $a+k_3=c$ con $k_3 \in \mathbb{N}_0$. Por definición, $a \leq c$. Por lo tanto para todo $a,b,c\in \mathbb{Z}$, $(a\leq b$ y $b\leq c) \implies a \leq c$.
>>
>> Al cumplir las tres propiedades definitorias, $\leq$ es una relación de orden parcial en $\mathbb{Z}$.

>[!general] Mayor o igual $\geq$
>
>>[!ejercicio] Ejercicio
>>Demuestra que la relación mayor o igual $\geq$ en $\mathbb{Z}$ es una relación de orden parcial.
>
>>[!demostracion]- Solución
>> Definimos $a \geq b \iff$ existe un $k \in \mathbb{N}_0$ tal que $b+k=a$.
>>
>> 1. Sea $a\in \mathbb{Z}$. Luego, con $k=0$, existe un $k \in \mathbb{N}_0$ tal que $a+k=a$. Por definición, $a\geq a$. Por lo tanto para todo $a\in \mathbb{Z}$, $a\geq a$.
>>
>> 2. Sean $a,b\in \mathbb{Z}$. Supongamos que $a\geq b$ y $b\geq a$. Luego, existen $k_1,k_2 \in \mathbb{N}_0$ tales que $b+k_1=a$ y $a+k_2=b$. Sustituyendo $b$ de la segunda ecuación en la primera, obtenemos $a+k_2+k_1=a$, es decir $k_1+k_2=0$. Como $k_1,k_2 \in \mathbb{N}_0$, la única forma de que su suma sea 0 es que $k_1=k_2=0$. Sustituyendo $k_1=0$ en la primera ecuación, obtenemos $a=b$. Por lo tanto para todo $a,b\in \mathbb{Z}$, $(a\geq b$ y $b\geq a) \implies a=b$.
>>
>> 3. Sean $a,b,c\in \mathbb{Z}$. Supongamos que $a\geq b$ y $b\geq c$. Luego, existen $k_1,k_2 \in \mathbb{N}_0$ tales que $b+k_1=a$ y $c+k_2=b$. Sustituyendo $b$ de la segunda ecuación en la primera, obtenemos $c+k_1+k_2=a$. Como $k_1,k_2 \in \mathbb{N}_0$, $k_3=k_1+k_2 \in \mathbb{N}_0$. Luego tenemos $c+k_3=a$ con $k_3 \in \mathbb{N}_0$. Por definición, $a \geq c$. Por lo tanto para todo $a,b,c\in \mathbb{Z}$, $(a\geq b$ y $b\geq c) \implies a \geq c$.
>>
>> Al cumplir las tres condiciones, $\geq$ es una relación de orden parcial en $\mathbb{Z}$.

>[!general] Subconjunto $\subseteq$
>
>>[!teorema] Teorema
>>Sea $X$ un conjunto. La relación subconjunto $\subseteq$ en el conjunto $\mathcal{P}(X)$ de los subconjuntos de $X$ es una relación de orden parcial.
>
>>[!demostracion] Demostración
>> Definimos $P \subseteq Q \iff$ para todo $x \in X$ se cumple $x \in P \implies x \in Q$.
>>
>>1. Sea $P \in \mathcal{P}(X)$. Como para todo $x \in X$ se cumple $x \in P \implies x \in P$, obtenemos $P \subseteq P$. Por lo tanto para todo $P \in \mathcal{P}(X)$, $P \subseteq P$.
>>
>>2. Sean $P,Q \in \mathcal{P}(X)$. Supongamos que $P \subseteq Q$ y $Q \subseteq P$. Luego, para todo $x \in X$, $x \in P \implies x \in Q$ y $x \in Q \implies x \in P$. Es decir, para todo $x \in X$ se cumple $x \in P \iff x \in Q$. Luego $P=Q$. Por lo tanto para todo $P,Q \in \mathcal{P}(X)$, $(P \subseteq Q$ y $Q \subseteq P) \implies P=Q$.
>>
>> 3. Sean $P,Q,R \in \mathcal{P}(X)$. Supongamos que $P \subseteq Q$ y $Q \subseteq R$. Luego, para todo $x \in X$, $x \in P \implies x \in Q$ y $x \in Q \implies x \in R$. Por transitividad de la implicación lógica, para todo $x \in X$, $x \in P \implies x \in R$. Por definición, $P \subseteq R$. Por lo tanto para todo $P,Q,R \in \mathcal{P}(X)$, $(P \subseteq Q$ y $Q \subseteq R) \implies P \subseteq R$.
>>
>> Reunidas las tres condiciones, $\subseteq$ es una relación de orden parcial en $\mathcal{P}(X)$.

>[!general] Divide a $\mid$
>
>>[!teorema] Teorema
>>La relación divide a $\mid$ en $\mathbb{N}$ es una relación de orden parcial.
>
>>[!demostracion] Demostración
>> Definimos $a \mid b \iff$ existe un $k\in \mathbb{N}$ tal que $b=ak$.
>>
>>1. Sea $a \in \mathbb{N}$. Como $a=a·1$ y $1\in \mathbb{N}$, existe un $k\in \mathbb{N}$ tal que $a=ak$, con $k=1$. Luego para todo $a\in \mathbb{N}$, $a \mid a$.
>>
>> 2. Sean $a,b \in \mathbb{N}$. Supongamos que $a \mid b$ y $b \mid a$. Luego por definición, existen $k_1,k_2 \in \mathbb{N}$ tales que $b=ak_1$ y $a=bk_2$. Sustituyendo la segunda en la primera, obtenemos $b=bk_1k_2$. Como $b \in \mathbb{N}$, $b$ no es cero y por lo tanto podemos dividir a ambos lados, obteniendo $k_1k_2=1$, es decir $k_1=\frac{1}{k_2}$. Como $k_1 \in \mathbb{N}$, necesariamente $\frac{1}{k_2} \in \mathbb{N}$. Como $k_2 \in \mathbb{N}$, el único valor para $k_2$ tal que la fracción sea un número natural es $k_2=1$, de lo cual obtenemos $k_1=1$. Volviendo a la ecuación original, obtenemos $a=b$. De este modo, para todo $a,b \in \mathbb{N}$, ($a \mid b$ y $b \mid a$) $\implies a=b$.
>>
>> 3. Sean $a,b,c \in \mathbb{N}$. Supongamos que $a \mid b$ y $b \mid c$. Por definición, existen $k_1,k_2 \in \mathbb{N}$ tales que $b=ak_1$ y $c=bk_2$. Sustituyendo la primera en la segunda, obtenemos $c=ak_1k_2$. Como $k_1,k_2 \in \mathbb{N}$ y el producto de dos números naturales es natural, podemos llamar $k_3=k_1k_2$ con $k_3 \in \mathbb{N}$. De este modo, $c=ak_3$. Por definición, $a \mid c$. Por lo tanto para todo $a,b,c \in \mathbb{N}$, ($a \mid b$ y $b \mid c$) $\implies a \mid c$.
>>
>> Reunidas las tres condiciones, $\mid$ es una relación de orden parcial en $\mathbb{N}$.

Es importante que la divisibilidad esté definida en $\mathbb{N}$ y no en $\mathbb{Z}$. En $\mathbb{Z}$, con la misma definición pero con $k \in \mathbb{Z}$, tenemos $2 \mid -2$ y $-2 \mid 2$, pero $2 \neq -2$, así que falla la antisimetría.

## Órdenes estrictos

Por otro lado, tenemos las relaciones de orden parcial estricto $\prec$. La diferencia más importante es que no se cumple $a\prec a$. En general todas las relaciones que se mencionaron antes tienen una versión estricta. En la familia, Max $\prec$ Martina, Martina $\prec$ Nicolás y Max $\prec$ Nicolás. Pero antes podíamos decir Max $\preceq$ Max, lo cual es falso cuando hablamos del orden de nacimiento de hermanos. Para resolver este problema definimos el orden parcial estricto.

>[!definicion] Definición
> Un **orden parcial estricto** en un conjunto $A$ es una relación $\prec$ que satisface:
> 1. Para todo $a \in A$, $a\prec a$ es falso. Esta propiedad se conoce como **irreflexividad**.
> 2. Para todo $a,b,c \in A$, $(a \prec b$ y $b \prec c) \implies a \prec c$. Esto es **transitividad**.

>[!ejercicio] Ejercicio
> Demuestra que para todo $a,b \in A$, $a \prec b \implies$ no $b \prec a$. Esta propiedad se llama **asimetría**, que no se debe confundir con **antisimetría**.
>>[!demostracion]- Solución
>> Sean $a,b \in A$ con $a \prec b$. Ahora, supongamos $b \prec a$. Por transitividad, $a \prec a$, pero por irreflexividad esto es falso. Como llegamos a una contradicción, la segunda hipótesis es falsa asumiendo que la primera es verdadera. Es decir, para todo $a,b \in A$, $a \prec b \implies$ no $b \prec a$.

Podemos pensar que $\prec$ es el mismo tipo de relación que $<$, al igual que $\preceq$ con $\leq$. Esto es efectivamente verdad, y lo mismo se cumple para $\subset$, que aquí significa subconjunto propio: $P \subset Q$ si $P \subseteq Q$ y $P \neq Q$. Todas estas son relaciones de orden parcial estricto, junto con $>$ y $\supset$. De hecho, todo orden parcial tiene un orden estricto asociado, y viceversa:

>[!general] Orden parcial y orden estricto
>>[!teorema] Teorema
>> Sea $A$ un conjunto. Luego:
>> 1. Si $\preceq$ es un orden parcial en $A$, la relación $\prec$ definida por $a \prec b \iff (a \preceq b$ y $a \neq b)$ es un orden parcial estricto.
>> 2. Si $\prec$ es un orden parcial estricto en $A$, la relación $\preceq$ definida por $a \preceq b \iff (a \prec b$ o $a = b)$ es un orden parcial.
>
>>[!demostracion] Demostración
>> 1. Sea $\preceq$ un orden parcial en $A$ y $\prec$ definida como en el enunciado.
>>
>> 1.1. Sea $a \in A$. Como $a=a$, no se cumple $a \neq a$, así que $a \prec a$ es falso. Luego hay **irreflexividad**.
>>
>> 1.2. Sean $a,b,c \in A$ con $a \prec b$ y $b \prec c$. Por definición, $a \preceq b$, $a \neq b$, $b \preceq c$ y $b \neq c$. Por **transitividad** de $\preceq$, $a \preceq c$. Falta ver que $a \neq c$. Supongamos que $a=c$. Sustituyendo en $b \preceq c$, obtenemos $b \preceq a$. Como también $a \preceq b$, por **antisimetría**, $a=b$, lo cual contradice $a \neq b$. Luego $a \neq c$, y por definición, $a \prec c$. Luego hay **transitividad**.
>>
>> Verificadas las dos condiciones, $\prec$ es un orden parcial estricto.
>>
>> 2. Sea $\prec$ un orden parcial estricto en $A$ y $\preceq$ definida como en el enunciado.
>>
>> 2.1. Sea $a \in A$. Como $a=a$, por definición $a \preceq a$. Luego hay **reflexividad**.
>>
>> 2.2. Sean $a,b \in A$ con $a \preceq b$ y $b \preceq a$. Supongamos que $a \neq b$. Luego, por definición, $a \prec b$ y $b \prec a$. Por **transitividad** de $\prec$, $a \prec a$, lo cual contradice la **irreflexividad**. Luego $a=b$, y hay **antisimetría**.
>>
>> 2.3. Sean $a,b,c \in A$ con $a \preceq b$ y $b \preceq c$. Si $a=b$, sustituyendo en $b \preceq c$ obtenemos $a \preceq c$. Si $b=c$, sustituyendo en $a \preceq b$ obtenemos $a \preceq c$. Si no, $a \prec b$ y $b \prec c$, y por **transitividad** de $\prec$, $a \prec c$, así que $a \preceq c$. En todos los casos, $a \preceq c$. Luego hay **transitividad**.
>>
>> Verificadas las tres condiciones, $\preceq$ es un orden parcial.

Con este teorema, para demostrar que $<$ es un orden parcial estricto, basta notar que $a<b \iff (a \leq b$ y $a \neq b)$ y aplicar el punto 1 a $\leq$.

## Órdenes totales

En el ejemplo de la familia, Otto no se puede comparar con sus hermanos. En cambio, dos números enteros siempre se pueden comparar. Esta propiedad tiene nombre:

>[!definicion] Definición
> Un orden parcial $\preceq$ en un conjunto $A$ es un **orden total** si, para todo $a,b \in A$, se cumple $a \preceq b$ o $b \preceq a$.

>[!general] Menor o igual es total
>>[!teorema] Teorema
>> La relación $\leq$ en $\mathbb{Z}$ es un orden total.
>
>>[!demostracion] Demostración
>> Ya sabemos que $\leq$ es un orden parcial. Sean $a,b \in \mathbb{Z}$. Como $b-a \in \mathbb{Z}$, tenemos $b-a \geq 0$ o $b-a<0$. Si $b-a\geq 0$, sea $k=b-a \in \mathbb{N}_0$. Luego $a+k=b$, y por definición, $a \leq b$. Si $b-a<0$, sea $k=a-b$, que es un natural. Luego $b+k=a$, y por definición, $b \leq a$. En ambos casos, $a \leq b$ o $b \leq a$, así que $\leq$ es un orden total.

En cambio, $\subseteq$ y $\mid$ no son órdenes totales. En $\mathcal{P}(\{a,b\})$, ni $\{a\} \subseteq \{b\}$ ni $\{b\} \subseteq \{a\}$. En $\mathbb{N}$, ni $2 \mid 3$ ni $3 \mid 2$. Por eso se dice que estos órdenes son *parciales*: algunos pares de elementos simplemente no se comparan.

## Diagramas de Hasse

Cuando el conjunto es finito, un orden parcial se puede dibujar. Así como las relaciones de [[Relaciones/index|Relaciones]] se representan con flechas, para los órdenes se usan los **diagramas de Hasse**, que aprovechan las propiedades del orden para dibujar mucho menos:

1. No se dibuja la reflexividad, porque todo elemento está relacionado consigo mismo.
2. En vez de flechas, se dibujan líneas, y si $a \prec b$, $b$ se dibuja más arriba que $a$.
3. Solo se une $a$ con $b$ si $a \prec b$ y no hay ningún $c$ tal que $a \prec c \prec b$. Las demás relaciones se deducen por transitividad, siguiendo las líneas hacia arriba.

![[relaciones-de-orden-diagramas-de-hasse.svg|Dos diagramas de nodos unidos por líneas: a la izquierda los divisores de 12, del 1 abajo al 12 arriba, y a la derecha los subconjuntos de a, b y c, del vacío abajo al conjunto completo arriba|620]]

*A la izquierda, los divisores de $12$ ordenados por $\mid$. A la derecha, los subconjuntos de $\{a,b,c\}$ ordenados por $\subseteq$. Por ejemplo, $2 \mid 12$ se lee subiendo de $2$ a $4$ o a $6$, y luego a $12$.*

En el diagrama de los divisores de $12$, no hay línea entre $2$ y $12$, aunque $2 \mid 12$, porque se puede llegar subiendo por $4$ o por $6$. Además, $4$ y $6$ están a la misma altura sin línea entre ellos, lo que muestra que no son comparables. Si un orden es total, su diagrama de Hasse es una sola línea vertical, porque todos los elementos son comparables.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que la relación menor que $<$ en $\mathbb{Z}$ es una relación de orden parcial estricto.
>>[!demostracion]- Solución
>> Por definición, $a<b$ significa $a \leq b$ y $a \neq b$. Como $\leq$ es un orden parcial, por el punto 1 de **orden parcial y orden estricto**, $<$ es un orden parcial estricto.

>[!ejercicio] Ejercicio
> Demuestra que la relación mayor que $>$ en $\mathbb{Z}$ es una relación de orden parcial estricto.
>>[!demostracion]- Solución
>> $a>b$ significa $a \geq b$ y $a \neq b$. Como $\geq$ es un orden parcial, por el ejercicio de **mayor o igual**, el punto 1 de **orden parcial y orden estricto** dice que $>$ es un orden parcial estricto.

>[!ejercicio] Ejercicio
> Demuestra que la relación subconjunto propio $\subset$ en $\mathcal{P}(X)$ es una relación de orden parcial estricto.
>>[!demostracion]- Solución
>> Por definición, $P \subset Q$ significa $P \subseteq Q$ y $P \neq Q$. Como $\subseteq$ es un orden parcial en $\mathcal{P}(X)$, por el punto 1 de **orden parcial y orden estricto**, $\subset$ es un orden parcial estricto. Directamente: nunca $P \subset P$, porque $P=P$; y si $P \subset Q \subset R$, entonces $P \subseteq R$ por transitividad, y $P \neq R$, porque si fuera $P=R$, de $R \subseteq Q \subseteq R$ saldría $Q=R=P$, contra $P \neq Q$.

>[!ejercicio] Ejercicio
> Demuestra que la relación $\supset$ en $\mathcal{P}(X)$, donde $P \supset Q$ significa que $Q \subset P$, es una relación de orden parcial estricto.
>>[!demostracion]- Solución
>> Irreflexividad: $P \supset P$ significaría $P \subset P$, que es falso por el ejercicio anterior. Transitividad: si $P \supset Q$ y $Q \supset R$, entonces $R \subset Q$ y $Q \subset P$, y por la transitividad de $\subset$, $R \subset P$, es decir, $P \supset R$. En general, dar vuelta un orden estricto, leyendo $a \succ b$ como $b \prec a$, da otro orden estricto, con el mismo argumento.

>[!ejercicio] Ejercicio
> Dibuja el diagrama de Hasse de los divisores de $30$ ordenados por $\mid$. ¿Se parece a alguno de los diagramas anteriores?
>>[!demostracion]- Solución
>> Los divisores de $30$ son $1,2,3,5,6,10,15$ y $30$. Abajo va el $1$. En el segundo nivel van $2$, $3$ y $5$, cada uno unido al $1$. En el tercer nivel van $6$, $10$ y $15$: el $6$ unido a $2$ y $3$, el $10$ a $2$ y $5$, y el $15$ a $3$ y $5$. Arriba va el $30$, unido a $6$, $10$ y $15$.
>>
>> El diagrama tiene exactamente la misma forma que el de los subconjuntos de $\{a,b,c\}$: basta cambiar $2$ por $\{a\}$, $3$ por $\{b\}$ y $5$ por $\{c\}$, y cada divisor por el conjunto de primos que lo forman. Por ejemplo, $10=2·5$ corresponde a $\{a,c\}$ y $30$ corresponde a $\{a,b,c\}$. Dividir a otro número se convierte en estar incluido en otro conjunto.
