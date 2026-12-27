---
description: "Las propiedades básicas de un grupo, demostradas paso a paso: unicidad del neutro y del inverso, inverso del producto, inverso del inverso y leyes de exponentes."
---
Una vez demostradas las propiedades bilaterales del neutro y del inverso, es momento de describir el resto de propiedades. En todo el artículo, $(G,·)$ es un grupo.

## Unicidad del neutro y del inverso

>[!general] Unicidad del neutro
>>[!teorema] Teorema
>> Existe un único $e \in G$ tal que, para todo $a \in G$, $e·a=a$.
>
>>[!demostracion] Demostración
>> Sea $e_1$ el neutro dado por el axioma, que por la **bilateralidad del neutro** también cumple $a·e_1=a$ para todo $a \in G$. Sea $e_2 \in G$ tal que, para todo $a \in G$, $e_2·a=a$. Sea $a=e_1$. Luego, por la propiedad de $e_2$, $e_2·e_1=e_1$. Por otro lado, como $e_1$ también es neutro por la derecha, $e_2·e_1=e_2$. Por transitividad, $e_1=e_2$. Como cualquier neutro por la izquierda es igual a $e_1$, existe un único $e \in G$ tal que, para todo $a \in G$, $e·a=a$.

>[!general] Unicidad del inverso
>>[!teorema] Teorema
>>Para todo $a \in G$, existe un único $a^{-1} \in G$ tal que $a^{-1}·a=e$.
>
>>[!demostracion] Demostración
>> Sea $a \in G$. Sean $b_1,b_2 \in G$ tales que $b_1·a=e$ y $b_2·a=e$. Como ambos productos son iguales a $e$, obtenemos $b_1·a=b_2·a$. Multiplicando a ambos lados por $b_1$ por la derecha, obtenemos $(b_1·a)·b_1=(b_2·a)·b_1$. Por el axioma de **asociatividad**, $(b_1·a)·b_1=b_1·(a·b_1)$ y $(b_2·a)·b_1=b_2·(a·b_1)$. Por **bilateralidad del inverso**, $a·b_1=e$, $a·b_2=e$. Sustituyendo, obtenemos $b_1·(a·b_1)=b_1·e=b_1$ y $b_2·(a·b_1)=b_2·e=b_2$. Por transitividad, $b_1=b_2$. Como dos inversos cualesquiera son iguales, existe un único $a^{-1}$ tal que $a^{-1}·a=e$.

## Propiedades del inverso

De ahora en adelante, se obviarán la clausura y la asociatividad, y no se pondrán paréntesis para separar operaciones de grupo. También se obviará que $a^{-1}$ es inverso de $a$, y no se citará cada axioma. Ahora añadimos un par de propiedades del inverso:

>[!general] Inverso del inverso
>>[!teorema] Teorema
>> Para todo $a\in G$, $(a^{-1})^{-1}=a$.
>
>>[!demostracion] Demostración
>> Sea $a \in G$. Tengamos $(a^{-1})^{-1}$. Sabemos que $(a^{-1})^{-1}=(a^{-1})^{-1}·e$. Como $e=a^{-1}·a$, obtenemos $(a^{-1})^{-1}·e=(a^{-1})^{-1}·a^{-1}·a$. Como $(a^{-1})^{-1}·a^{-1}=e$, obtenemos $(a^{-1})^{-1}·a^{-1}·a=e·a=a$. Por transitividad, $(a^{-1})^{-1}=a$. Como $a \in G$ es arbitrario, para todo $a \in G$, $(a^{-1})^{-1}=a$.

>[!general] Inverso del producto
>>[!teorema] Teorema
>> Para todo $a,b\in G$, $(a·b)^{-1}=b^{-1}·a^{-1}$.
>
>>[!demostracion] Demostración
>> Sean $a,b \in G$. Como $(a·b)^{-1}$ es inverso de $a·b$, tenemos $(a·b)^{-1}·a·b=e$. Multiplicando a ambos lados por $b^{-1}$ por la derecha: $(a·b)^{-1}·a·b·b^{-1}=e·b^{-1}$, luego $(a·b)^{-1}·a=b^{-1}$. Multiplicando a ambos lados por $a^{-1}$ por la derecha: $(a·b)^{-1}·a·a^{-1}=b^{-1}·a^{-1}$, luego $(a·b)^{-1}=b^{-1}·a^{-1}$. Por lo tanto, para todo $a,b \in G$, $(a·b)^{-1}=b^{-1}·a^{-1}$.

![[propiedades-basicas-inverso-del-producto.svg|Tres cubos en fila, con flechas R y U de ida, flechas naranjas U prima y R prima de vuelta e íconos de giro|600]]

*Para deshacer $R$ seguido de $U$, primero se aplica $U'$ y luego $R'$, es decir, se deshace primero el último giro.*

El orden invertido no es un detalle. Es lo mismo que pasa al vestirse: si uno se pone primero los calcetines y después los zapatos, para desvestirse se saca primero los zapatos. En un grupo que no es abeliano, $(a·b)^{-1}$ y $a^{-1}·b^{-1}$ pueden ser distintos. En el cubo de Rubik, el inverso de "$R$ y luego $U$" es "$U'$ y luego $R'$". Si también fuera "$R'$ y luego $U'$", entonces "$U'$ y luego $R'$" y "$R'$ y luego $U'$" serían el mismo movimiento, y tomando el inverso de ambos, también lo serían "$R$ y luego $U$" y "$U$ y luego $R$". Pero en [[Definiciones de grupo]] vimos que estos dos movimientos dejan el cubo distinto.

## Potencias

Para hablar de una multiplicación iterada de un mismo elemento, podemos definir exponentes de la siguiente manera:

>[!definicion] Definición
> Para todo $a \in G$, $n \in \mathbb{N}$, definimos $a^1=a$ y $a^{n+1}=a·a^n$.

De esta forma, $a^n=a·a···a$, con $n$ factores. Para demostrar las propiedades de esta operación, utilizamos el [[Métodos de demostración#Inducción|principio de inducción]].

>[!general] Suma de exponentes
>>[!teorema] Teorema
>> Para todo $a \in G$, $m,n \in \mathbb{N}$, $a^m·a^n=a^{m+n}$.
>
>>[!demostracion] Demostración
>> Sean $a \in G$ y $n \in \mathbb{N}$, y para cada $m \in \mathbb{N}$ consideremos $P(m): a^m·a^n=a^{m+n}$. $P(1): a^1·a^n=a^{1+n}$, y por definición $a^1=a$. Luego $P(1): a^1·a^n=a·a^n=a^{1+n}$. Como $1+n=n+1$, $a·a^n=a^{n+1}$. Luego por definición, $P(1)$ es verdadera. Ahora, sea $P(k)$ verdadera, con $k \in \mathbb{N}$. Luego, $a^k·a^n=a^{k+n}$. Multiplicando a ambos lados por $a$ por la izquierda, obtenemos $a·a^k·a^n=a·a^{k+n}$. Por definición, $a·a^k=a^{k+1}$ y $a·a^{k+n}=a^{k+n+1}$. Como $k+n+1=k+1+n$, obtenemos $a·a^{k+n}=a^{k+1+n}$. Sustituyendo en la ecuación: $a^{k+1}·a^n=a^{k+1+n}$, y justamente $P(k+1): a^{k+1}·a^n=a^{k+1+n}$. Por lo tanto $P(k+1)$ es verdadera. Como $P(1)$ es verdadera y $P(k) \implies P(k+1)$, por inducción, para todo $m \in \mathbb{N}$, $a^m·a^n=a^{m+n}$. Como $a$ y $n$ son arbitrarios, para todo $a \in G$, $m,n \in \mathbb{N}$, $a^m·a^n=a^{m+n}$.

![[propiedades-basicas-suma-de-exponentes.svg|Dos rectas numéricas, arriba tres saltos turquesa y dos azules de 0 a 10, y abajo cinco saltos verdes de 0 a 10|600]]

*En $(\mathbb{Z},+)$, con $a=2$, la potencia $a^n$ es sumar $2$ consigo mismo $n$ veces. Tres saltos y luego dos llegan al mismo punto que cinco saltos, así que $a^3·a^2=a^5$.*

>[!general] Inversos con exponentes
>>[!teorema] Teorema
>> Para todo $a\in G$, $n \in \mathbb{N}$, ${(a^{-1})}^n={(a^n)}^{-1}$.
>
>>[!demostracion] Demostración
>>Sean $a\in G$ y $P(n):{(a^{-1})}^n={(a^n)}^{-1}$. Luego, $P(1): {(a^{-1})}^1={(a^1)}^{-1}$. Por definición, $a^1=a$, ${(a^{-1})}^1=a^{-1}$. Luego $P(1): a^{-1}=a^{-1}$. Por lo tanto, $P(1)$ es verdadera.
>>
>> Sea $P(k)$ verdadera, con $k\in \mathbb{N}$. Tengamos ${(a^{-1})}^{k+1}$. Por definición, ${(a^{-1})}^{k+1}=a^{-1}·{(a^{-1})}^k$. Como $P(k)$ es verdadera, ${(a^{-1})}^k={(a^k)}^{-1}$. Sustituyendo, obtenemos $a^{-1}·{(a^k)}^{-1}$. Por el inverso del producto, $a^{-1}·{(a^k)}^{-1}={(a^k·a)}^{-1}$. Por suma de exponentes, ${(a^k·a)}^{-1}={(a^{k+1})}^{-1}$. Por lo tanto obtenemos ${(a^{-1})}^{k+1}={(a^{k+1})}^{-1}$, por lo que $P(k+1)$ es verdadera. Como $P(1)$ es verdadera y $P(k) \implies P(k+1)$, por inducción, para todo $n \in \mathbb{N}$, ${(a^{-1})}^n={(a^n)}^{-1}$. Como $a\in G$ es arbitrario, para todo $a\in G$, $n \in \mathbb{N}$, ${(a^{-1})}^n={(a^n)}^{-1}$.

## Potencias con exponente entero

Con estas dos propiedades es natural extender los exponentes a todos los enteros de la siguiente forma:

>[!definicion] Definición
> Para todo $a \in G$, $n \in \mathbb{Z}$, definimos $a^1=a$, $a^{n+1}=a·a^n$, y para $n>0$, $a^{-n}={(a^n)}^{-1}={(a^{-1})}^n$.

![[propiedades-basicas-potencias-enteras.svg|Semirrecta que parte de un punto blanco en 0, con saltos azules que se alargan desde 1 y naranjas que se acortan hacia 0|640]]

*Las potencias de $a=2$ en $(\mathbb{R}^+,·)$. Cada salto azul multiplica por $a$ y cada salto naranja multiplica por $a^{-1}=\frac{1}{2}$, así que los saltos naranjas se acercan al $0$ sin llegar nunca a él.*

De este modo, con $n=-1$, obtenemos $a^{-1+1}=a·a^{-1}$, por lo que $a^0=e$. Es decir, $a^n$ con $n>0$ es multiplicar $n$ veces por $a$, $a^{-n}$ es multiplicar $n$ veces por $a^{-1}$, y $a^0$ es no multiplicar nada. Por ejemplo, $a^{-3}=a^{-1}·a^{-1}·a^{-1}$, y la definición dice que esto coincide con $(a^3)^{-1}$, como ya demostramos en **inversos con exponentes**.

Las propiedades anteriores se extienden a todo $n \in \mathbb{Z}$. La idea es que multiplicar por $a$ sube el exponente en $1$, y multiplicar por $a^{-1}$ lo baja en $1$, también cuando el exponente es negativo. Por ejemplo, $a^2·a^{-3}=a·a·a^{-1}·a^{-1}·a^{-1}=a^{-1}$, porque cada $a$ se cancela con un $a^{-1}$, y efectivamente $2+(-3)=-1$. Lo demostramos en dos pasos.

>[!general] Subir y bajar un exponente
>>[!teorema] Teorema
>> Para todo $a \in G$, $n \in \mathbb{Z}$, se cumple $a·a^n=a^{n+1}$ y $a^{-1}·a^n=a^{n-1}$.
>
>>[!demostracion] Demostración
>> Sean $a \in G$ y $n \in \mathbb{Z}$. Para $n \geq 1$, $a·a^n=a^{n+1}$ es la definición. Para $n=0$, $a·a^0=a·e=a=a^1$. Para $n<0$, escribamos $n=-k$ con $k \in \mathbb{N}$. Por definición, $a^{-k}=(a^{-1})^k$. Si $k=1$, $a·a^{-1}=e=a^0$. Si $k \geq 2$, por definición de potencia, $(a^{-1})^k=a^{-1}·(a^{-1})^{k-1}$, así que $a·a^{-k}=a·a^{-1}·(a^{-1})^{k-1}=(a^{-1})^{k-1}=a^{-(k-1)}=a^{n+1}$. Luego $a·a^n=a^{n+1}$ para todo $n \in \mathbb{Z}$.
>>
>> Para la segunda igualdad, sea $m=n-1$. Por la primera, $a·a^{m}=a^{m+1}=a^n$. Multiplicando a ambos lados por $a^{-1}$ por la izquierda, $a^{m}=a^{-1}·a^n$, es decir, $a^{-1}·a^n=a^{n-1}$.

>[!general] Suma de exponentes enteros
>>[!teorema] Teorema
>> Para todo $a \in G$, $m,n \in \mathbb{Z}$, $a^m·a^n=a^{m+n}$.
>
>>[!demostracion] Demostración
>> Sean $a \in G$ y $n \in \mathbb{Z}$, y sea $P(m): a^m·a^n=a^{m+n}$. Haremos inducción hacia arriba y hacia abajo desde $m=0$. Primero, $P(0)$ es verdadera, porque $a^0·a^n=e·a^n=a^n=a^{0+n}$.
>>
>> Sea $P(k)$ verdadera, con $k \in \mathbb{Z}$. Por **subir y bajar un exponente**, $a^{k+1}=a·a^k$, así que $a^{k+1}·a^n=a·a^k·a^n=a·a^{k+n}=a^{k+n+1}$, donde en el último paso usamos de nuevo **subir y bajar un exponente**. Luego $P(k+1)$ es verdadera. Del mismo modo, $a^{k-1}=a^{-1}·a^k$, así que $a^{k-1}·a^n=a^{-1}·a^k·a^n=a^{-1}·a^{k+n}=a^{k+n-1}$, y $P(k-1)$ es verdadera.
>>
>> Como $P(0)$ es verdadera y cada $P(k)$ implica $P(k+1)$, por inducción $P(m)$ vale para todo $m \geq 0$. Como además cada $P(k)$ implica $P(k-1)$, partiendo de $P(0)$ y bajando de a uno, $P(m)$ vale para todo $m<0$. Por lo tanto, para todo $m,n \in \mathbb{Z}$, $a^m·a^n=a^{m+n}$.

De la misma forma, **inversos con exponentes** vale para todo $n \in \mathbb{Z}$: para $n>0$ es el teorema que ya demostramos, para $n=0$ ambos lados son $e$, y para $n=-k$ con $k>0$, $(a^{-1})^{-k}=((a^{-1})^k)^{-1}=((a^k)^{-1})^{-1}=a^k=(a^{-k})^{-1}$, usando la definición, **inversos con exponentes** e **inverso del inverso**. Seguimos con las propiedades:

>[!general] Producto de exponentes
>> [!teorema] Teorema
>> Para todo $a \in G$, $m,n \in \mathbb{Z}$, se cumple $(a^m)^n=a^{mn}$.
>
>> [!demostracion] Demostración
>> Sean $a\in G$, $m \in \mathbb{Z}$. Sea $P(n): (a^m)^n=a^{mn}$. $P(1): (a^m)^1=a^{m·1}$, es decir, $a^m=a^m$. Luego $P(1)$ es verdadera. Ahora, sea $P(k)$ verdadera. Luego $(a^m)^k=a^{mk}$. Multiplicando por $a^m$ por la izquierda a ambos lados: $a^m·(a^m)^k=a^m·a^{mk}$. Por **suma de exponentes enteros**: $a^m·(a^m)^k=(a^m)^1·(a^m)^k=(a^m)^{k+1}$ en la izquierda, $a^m·a^{mk}=a^{mk+m}=a^{m(k+1)}$ en la derecha. Luego obtenemos $(a^m)^{k+1}= a^{m(k+1)}$, es decir, $P(k+1)$ es verdadera. Como $P(1)$ es verdadera y $P(k) \implies P(k+1)$, por inducción, para todo $n\in \mathbb{N}$ se cumple $(a^m)^n=a^{mn}$.
>>
>> Ahora, sea $s \in \mathbb{Z}^-$ tal que $s=-n$, donde $n\in \mathbb{N}$. Luego, $(a^m)^s=(a^m)^{-n}=((a^m)^n)^{-1}$. Como ya se demostró $(a^m)^n=a^{mn}$, sustituyendo: $((a^m)^n)^{-1}=(a^{mn})^{-1}=a^{-mn}$. Sustituyendo $-n=s$: $a^{-mn}=a^{ms}$. Por lo tanto $(a^m)^s=a^{ms}$, por lo que la propiedad se cumple para los exponentes negativos. Para incluir el $0$, notamos que $(a^m)^0=e=a^0=a^{m0}$, por lo que $(a^m)^0=a^{m0}$ y por lo tanto la propiedad se cumple para todo $n \in \mathbb{Z}$. Como $a\in G$ y $m\in \mathbb{Z}$ son arbitrarios, para todo $a\in G$, $m,n\in \mathbb{Z}$ se cumple $(a^m)^n=a^{mn}$.

Estas propiedades básicas son suficientes para trabajar con grupos. A partir del próximo capítulo veremos grupos importantes en los que aplicar las propiedades que hemos aprendido hasta ahora.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que, para todo $a,b,c \in G$, $(a·b·c)^{-1}=c^{-1}·b^{-1}·a^{-1}$.
>>[!demostracion]- Solución
>> Sean $a,b,c \in G$. Agrupando $a·b·c=(a·b)·c$ y usando el **inverso del producto** con los elementos $a·b$ y $c$, obtenemos $(a·b·c)^{-1}=c^{-1}·(a·b)^{-1}$. Usando otra vez el **inverso del producto**, ahora con $a$ y $b$, $(a·b)^{-1}=b^{-1}·a^{-1}$. Sustituyendo, $(a·b·c)^{-1}=c^{-1}·b^{-1}·a^{-1}$. Como en el ejemplo de vestirse, para deshacer tres pasos se deshace primero el último.

>[!ejercicio] Ejercicio
> Sea $a \in G$ tal que $a·a=a$. Demuestra que $a=e$.
>>[!demostracion]- Solución
>> Multiplicando $a·a=a$ a ambos lados por $a^{-1}$ por la izquierda, obtenemos $a^{-1}·a·a=a^{-1}·a$. Como $a^{-1}·a=e$, el lado izquierdo es $e·a=a$ y el lado derecho es $e$. Por lo tanto $a=e$. Es decir, el neutro es el único elemento de un grupo que no cambia al multiplicarlo por sí mismo.

>[!ejercicio] Ejercicio
> Supongamos que $a·a=e$ para todo $a \in G$. Demuestra que $G$ es abeliano.
>>[!demostracion]- Solución
>> Si $a·a=e$, entonces $a$ es un inverso de sí mismo, y por la **unicidad del inverso**, $a^{-1}=a$. Esto vale para todo elemento de $G$. Sean $a,b \in G$. Como $a·b$ también es un elemento de $G$, $(a·b)^{-1}=a·b$. Por el **inverso del producto**, $(a·b)^{-1}=b^{-1}·a^{-1}=b·a$. Por transitividad, $a·b=b·a$. Como $a$ y $b$ son arbitrarios, $G$ es abeliano.
