---
description: La definición de grupo con sus cuatro axiomas, la bilateralidad del neutro y del inverso y las versiones lateral izquierda, derecha y bilateral, con ejercicios resueltos.
---
## Definición

> [!definicion] Definición
> Un grupo es un conjunto $G$ junto a una operación binaria $·$ que satisface:
> 1. Para todo $a,b \in G$ tenemos $a·b \in G$. Esta propiedad se conoce como **clausura**.
> 2. Para todo $a,b,c \in G$ se cumple $(a·b)·c=a·(b·c)$. Esta propiedad se llama **asociatividad**.
> 3. Existe un $e \in G$ tal que, para todo $a \in G$, $e·a=a$. A $e$ se le conoce como **elemento neutro**.
> 4. Para todo $a \in G$ existe un $b \in G$ tal que $b·a=e$, donde $e$ está dado por el axioma anterior. $b$ se denota $a^{-1}$ y se conoce como **inverso**. En [[Propiedades básicas]] demostraremos que este $b$ es único, lo que justifica darle un nombre propio.

Una operación binaria es simplemente una operación que toma dos elementos y entrega un resultado. Dicho con más precisión, es una regla que a cada par ordenado $(a,b)$ de elementos le asigna un único resultado, que escribimos $a·b$. El orden del par importa: $a·b$ y $b·a$ son, en principio, dos resultados distintos. Cuando el grupo es $G$ y la operación es $·$, el grupo se denota $(G,·)$. Generalmente, cuando el grupo es abstracto, $·$ se llama multiplicación o simplemente operación. De esta definición se desprenden varias propiedades. Es muy importante considerar que si $a=b$, entonces podemos aplicar la regla de sustitución ya que son exactamente el mismo objeto, y también podemos realizar la misma operación a ambos lados.

Antes de seguir, vale la pena notar algo extraño de esta definición: el neutro y el inverso se piden solo por la izquierda, con $e·a=a$ y $b·a=e$. En los números estamos acostumbrados a que el orden no importe, pero en las simetrías del triángulo sí importa: hacer $r$ y después $s$ no es lo mismo que hacer $s$ y después $r$. Entonces cabe la duda de si un $b$ con $b·a=e$ también cumple $a·b=e$. Los dos teoremas que siguen muestran que sí, usando solo los cuatro axiomas. La idea clave es aplicar el axioma del inverso dos veces: una vez a $a$, para obtener $b$, y otra vez a $b$, para obtener un $c$ con $c·b=e$.

>[!general] Bilateralidad del inverso
>>[!teorema] Teorema
>> Para todo $a \in G$ existe un $a^{-1} \in G$ tal que $a^{-1}·a=a·a^{-1}=e$.
>
>>[!demostracion] Demostración
>>Por el axioma de **neutro**, existe un $e_1 \in G$ tal que para todo $a \in G$, $e_1·a=a$. Sea $a \in G$. El axioma de **inverso** asegura que existe un $b\in G$ tal que $b·a=e_1$. Tengamos $(b·a)·b$, que existe por el axioma de **clausura**. Como $b·a=e_1$, sustituyendo obtenemos $(b·a)·b= e_1·b=b$. Por lo tanto $(b·a)·b=b$. Por el axioma de **inverso**, existe un $c \in G$ tal que $c·b=e_1$. Multiplicando a ambos lados de $(b·a)·b=b$ por $c$ por la izquierda, obtenemos $c·((b·a)·b)=c·b$. Por el axioma de **asociatividad**, $c·((b·a)·b)=(c·(b·a))·b=((c·b)·a)·b$. Como $c·b=e_1$, sustituyendo obtenemos $((c·b)·a)·b=(e_1·a)·b=a·b$, y todo esto era igual a $c·b$. Luego, $a·b=c·b$. Como $c·b=e_1$, $a·b=e_1$. Además ya habíamos establecido que $b·a=e_1$. Por lo tanto el inverso $b=a^{-1}$ cumple $a^{-1}·a=a·a^{-1}=e_1$. Como $a \in G$ es arbitrario y $e_1$ es el neutro $e$ de la definición, para todo $a \in G$ existe un $a^{-1} \in G$ tal que $a^{-1}·a=a·a^{-1}=e$.

>[!general] Bilateralidad del neutro
>>[!teorema] Teorema
>> Existe un $e \in G$ tal que, para todo $a \in G$, $e·a=a·e=a$.
>
>>[!demostracion] Demostración
>> Por el axioma del **neutro**, existe un $e_1 \in G$ tal que, para todo $a \in G$, $e_1·a=a$. Sea $a \in G$. Por el axioma de **inverso**, existe un $b\in G$ tal que $b·a=e_1$. Tengamos $a·e_1$. Sustituyendo $e_1=b·a$, $a·e_1=a·(b·a)$. Por axioma de **asociatividad**, $a·(b·a)=(a·b)·a$. Por el teorema de **bilateralidad del inverso**, $a·b=e_1$. Sustituyendo, $(a·b)·a=e_1·a=a$. Por transitividad, $a·e_1=a$. Además, por axioma del **neutro** $e_1·a=a$. Como $a\in G$ es arbitrario, existe un $e_1 \in G$ tal que para todo $a\in G$, $e_1·a=a·e_1=a$.

## Tres definiciones equivalentes

En la definición de grupo presentada anteriormente, se definieron el inverso y el neutro por la izquierda. Acabamos de mostrar que con esa definición se puede demostrar la bilateralidad tanto del inverso como del neutro, y es trivial que dada la bilateralidad del inverso y del neutro se obtiene la propiedad lateral del inverso y del neutro. Luego, podemos afirmar que definir los grupos con inverso y neutro por la izquierda es **equivalente** a definir los grupos con inverso y neutro bilateral.

Nos falta el caso de la derecha, es decir, que la axiomatización con inverso y neutro por la derecha también permite demostrar la bilateralidad. El argumento es idéntico, pero haciendo todo en espejo: cada vez que antes multiplicábamos por la izquierda, ahora multiplicamos por la derecha. Te invito a intentarlo antes de leer la solución.

>[!ejercicio] Ejercicio
> Defínase un grupo como un conjunto $G$ junto a una operación binaria $·$ en $G$ que satisface:
> 1. Para todo $a,b \in G$, $a·b \in G$.
> 2. Para todo $a,b,c \in G$, $(a·b)·c=a·(b·c)$.
> 3. Existe un $e \in G$ tal que, para todo $a \in G$, $a·e=a$.
> 4. Para todo $a \in G$ existe un $b \in G$ tal que $a·b=e$.
>
> Demuestra que bajo esta definición se puede demostrar la bilateralidad del inverso y del neutro.
>
>>[!demostracion]- Solución
>> Sea $e$ el neutro por la derecha del axioma 3. Sea $a \in G$, y sea $b \in G$ tal que $a·b=e$, que existe por el axioma 4. Aplicando el axioma 4 a $b$, existe un $c \in G$ tal que $b·c=e$.
>>
>> Primero, el inverso. Por el axioma 3, $b·e=b$, y sustituyendo $e=a·b$, obtenemos $b·(a·b)=b$. Multiplicando a ambos lados por $c$ por la derecha, $(b·(a·b))·c=b·c=e$. Por otro lado, usando la asociatividad dos veces, $(b·(a·b))·c=b·((a·b)·c)=b·(a·(b·c))$, y como $b·c=e$, esto es $b·(a·e)=b·a$. Luego $b·a=e$. Como ya sabíamos que $a·b=e$, el inverso por la derecha también lo es por la izquierda.
>>
>> Ahora, el neutro. Sustituyendo $e=a·b$ y usando la asociatividad, $e·a=(a·b)·a=a·(b·a)$. Por lo recién demostrado, $b·a=e$, así que $a·(b·a)=a·e=a$. Luego $e·a=a$, y junto con $a·e=a$, el neutro por la derecha también lo es por la izquierda. Como $a$ es arbitrario, se tiene la bilateralidad del inverso y del neutro.

Una vez sacado esto de encima, podemos establecer que estas tres definiciones de grupo son equivalentes, donde la equivalencia con la definición por la derecha es justamente el ejercicio anterior:

> [!definicion] Definición lateral izquierda
> Un grupo es un conjunto $G$ junto a una operación binaria $·$ en $G$ que satisface:
> 1. Para todo $a,b \in G$, $a·b \in G$.
> 2. Para todo $a,b,c \in G$, $(a·b)·c=a·(b·c)$.
> 3. Existe un $e \in G$ tal que, para todo $a \in G$, $e·a=a$.
> 4. Para todo $a \in G$ existe un $b \in G$ tal que $b·a=e$.

> [!definicion] Definición lateral derecha
> Un grupo es un conjunto $G$ junto a una operación binaria $·$ en $G$ que satisface:
> 1. Para todo $a,b \in G$, $a·b \in G$.
> 2. Para todo $a,b,c \in G$, $(a·b)·c=a·(b·c)$.
> 3. Existe un $e \in G$ tal que, para todo $a \in G$, $a·e=a$.
> 4. Para todo $a \in G$ existe un $b \in G$ tal que $a·b=e$.

> [!definicion] Definición bilateral
> Un grupo es un conjunto $G$ junto a una operación binaria $·$ en $G$ que satisface:
> 1. Para todo $a,b \in G$, $a·b \in G$.
> 2. Para todo $a,b,c \in G$, $(a·b)·c=a·(b·c)$.
> 3. Existe un $e \in G$ tal que, para todo $a \in G$, $e·a=a·e=a$.
> 4. Para todo $a \in G$ existe un $b \in G$ tal que $b·a=a·b=e$.

A veces puede ser útil usar ya sea la definición por la izquierda o la definición por la derecha para identificar un grupo, ya que en ocasiones puede ser más fácil identificar propiedades por un lado que por el otro.

Lo que no se puede hacer es mezclar los lados, pidiendo el neutro por la izquierda y el inverso por la derecha. Veamos un ejemplo. Sea $G=\{p,q\}$ con la operación $x·y=y$, es decir, el resultado es siempre el segundo factor:

$$
\begin{array}{c|cc}
· & p & q \\
\hline
p & p & q \\
q & p & q
\end{array}
$$

Esta operación es asociativa, porque $(x·y)·z=z$ y $x·(y·z)=y·z=z$. El elemento $p$ es neutro por la izquierda, porque $p·y=y$ para todo $y$. Y todo elemento tiene un inverso por la derecha respecto a $p$, porque $x·p=p$ para todo $x$. Sin embargo, no es un grupo: si lo fuera, tendría un neutro bilateral $e$, que cumpliría $q·e=q$. Pero $q·e=e$, así que $e=q$, y entonces $p·e=p·q=q \neq p$, por lo que $e$ no sería neutro por la derecha. Las demostraciones de bilateralidad funcionan justamente porque el neutro y el inverso están del mismo lado.

## Ejemplos de demostraciones de grupo

Ahora vamos a practicar cómo demostrar si ciertos conjuntos con una operación son grupos o no. Para demostrar que una estructura es un grupo se deben verificar los cuatro axiomas, y para demostrar que no es un grupo se debe refutar al menos un axioma.

>[!ejercicio] Ejercicio
> Demostrar si $(\mathbb{N}_0,+)$ es un grupo o no.
>
>>[!demostracion]- Solución
>>Sabemos que los números naturales con el cero son cerrados bajo suma, ya que la suma de números positivos y el cero siempre resulta en un número positivo o cero. También, sabemos que la suma es asociativa, ya que $(a+b)+c=a+(b+c)$. Además, existe un $e\in \mathbb{N}_0$ tal que, para todo $a \in \mathbb{N}_0$, $a+e=a$, con $e=0$ ya que $a+0=a$. Pero el último axioma falla: no es cierto que para todo $a \in \mathbb{N}_0$ exista un $b \in \mathbb{N}_0$ tal que $a+b=0$. El único número que cumple esto es $b=-a$, pero si $a>0$, entonces $-a<0$ y por lo tanto no está en $\mathbb{N}_0$. El único que tiene inverso es $0$, ya que $0+0=0$. Pero como no todos tienen inverso, $(\mathbb{N}_0,+)$ no es un grupo.

>[!ejercicio] Ejercicio
> Demostrar si $(\mathbb{Q},·)$ es un grupo o no.
>>[!demostracion]- Solución
>> Primero, sabemos que el producto de dos números racionales resulta en otro número racional. Luego, sabemos que en los racionales $(a·b)·c=a·(b·c)$. Ahora, sabemos que existe un $e \in \mathbb{Q}$ tal que, para todo $a \in \mathbb{Q}$, $e·a=a$, con $e=1$ ya que $1·a=a$. Pero nuevamente falla el inverso. Sabemos que para todo $a \in \mathbb{Q} \setminus \{0\}$ existe un $b \in \mathbb{Q}$ tal que $b·a=1$, donde $b=\frac{1}{a}$. El problema es $0$: no existe un $b \in \mathbb{Q}$ tal que $b·0=1$. De hecho, sabemos que para todo $b \in \mathbb{Q}$ tenemos $b·0=0$. Como $0$ no tiene inverso multiplicativo, $(\mathbb{Q},·)$ no es un grupo.

>[!ejercicio] Ejercicio
> Demostrar si $(\mathbb{N},\star)$ es un grupo o no, donde $a \star b=a^b$.
>>[!demostracion]- Solución
>> Primero, para todo $a,b\in \mathbb{N}$ tenemos $a \star b=a^b \in \mathbb{N}$, por lo que hay clausura. Pero probemos la asociatividad: por un lado, $(a \star b) \star c=(a^b)^c=a^{bc}$. Por otro lado, $a \star (b \star c)=a^{(b^c)}$. Estas dos expresiones no siempre coinciden. Por ejemplo, con $a=b=2$ y $c=3$, $(2 \star 2) \star 3=2^{2·3}=2^6=64$, mientras que $2 \star (2 \star 3)=2^{(2^3)}=2^8=256$. Como falla la asociatividad, $(\mathbb{N},\star)$ no es un grupo.

>[!ejercicio] Ejercicio
> Demostrar si $(\mathbb{Z},+)$ es un grupo o no.
>>[!demostracion]- Solución
>> Sabemos que si $a,b,c \in \mathbb{Z}$ tenemos $a+b \in \mathbb{Z}$, por lo que se cumple la clausura, y $(a+b)+c=a+(b+c)$, por lo que hay asociatividad. Ahora, al igual que con $\mathbb{N}_0$, existe un $e \in \mathbb{Z}$ tal que, para todo $a \in \mathbb{Z}$, $a+e=a$ con $e=0$. De este modo, existe el neutro. Por último, para todo $a \in \mathbb{Z}$, $-a \in \mathbb{Z}$ por lo que para todo $a \in \mathbb{Z}$ existe un $b \in \mathbb{Z}$ tal que $a+b=0$, con $b=-a$, de modo que existe el inverso. Al satisfacer los axiomas, $(\mathbb{Z},+)$ es un grupo.

## Grupos abelianos

Una propiedad adicional que suele ser interesante de estudiar es la **conmutatividad**.

>[!definicion] Definición
> Un grupo $G$ se dice **abeliano** o conmutativo si para todo $a,b\in G$ se cumple que $a·b=b·a$.
>
> Se dice que $a\in G$ conmuta con $b\in G$ si $a·b=b·a$.

![[definiciones-de-grupo-cubo-no-abeliano.svg|Cinco cubos de tres por tres, uno a la izquierda y dos filas de dos unidas por flechas R y U, que terminan con colores distintos|600]]

*En el cubo de Rubik, girar $R$ y luego $U$ no deja el cubo igual que girar $U$ y luego $R$. Por eso el grupo del cubo **no** es abeliano.*

>[!ejercicio] Ejercicio
> Demuestra que $(\mathbb{R} \setminus \{0\},·)$ es un grupo abeliano.
>>[!demostracion]- Solución
>> Primero hay que demostrar que $(\mathbb{R} \setminus \{0\},·)$ es un grupo. Para todo $a,b\in\mathbb{R} \setminus \{0\}$ su producto es real no nulo. Por lo tanto, $a·b \in\mathbb{R} \setminus \{0\}$ y tenemos **clausura**. Además, para todo $a,b,c\in\mathbb{R} \setminus \{0\}$ tenemos $(a·b)·c=a·(b·c)$, por lo tanto tenemos **asociatividad**. Sabemos que para todo $a\in \mathbb{R}$ se cumple $1·a=a$, y como $1 \neq 0$, $1 \in\mathbb{R} \setminus \{0\}$. Por lo tanto existe el **neutro**, con $e=1$. Por último, sabemos que para todo $a\in \mathbb{R}$ distinto de cero, existe un $\frac{1}{a}$ distinto de cero tal que $\frac{1}{a}·a=1$. Luego existe el **inverso**.
>>
>> Cumplidos los cuatro axiomas, $(\mathbb{R} \setminus \{0\},·)$ es un grupo. Por último, para todo $a,b\in \mathbb{R} \setminus \{0\}$ tenemos $a·b=b·a$. Por lo tanto $(\mathbb{R} \setminus \{0\},·)$ es un grupo abeliano.
