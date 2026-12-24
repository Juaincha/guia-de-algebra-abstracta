---
description: Los divisores de cero, los dominios de integridad, donde se puede cancelar, y los cuerpos, donde se puede dividir, con la demostración de que Z_n es cuerpo si y solo si n es primo y de que todo dominio finito es un cuerpo.
---
En $\mathbb{Z}$, si $a·b=0$ entonces $a=0$ o $b=0$. Esta propiedad es tan familiar que se usa sin pensar, por ejemplo al resolver $(x-2)(x-3)=0$. Pero en un anillo cualquiera puede fallar: en $\mathbb{Z}_6$, $[2]·[3]=[6]=[0]$, y ni $[2]$ ni $[3]$ son cero. En este artículo estudiamos los anillos donde sí se cumple, que se llaman dominios de integridad, y los anillos donde además se puede dividir, que se llaman cuerpos. En todo el artículo, $R$ es un anillo conmutativo con $1 \neq 0$.

## Divisores de cero y dominios de integridad

>[!definicion] Definición
> Un elemento $a \in R$ con $a \neq 0$ es un **divisor de cero** si existe $b \in R$ con $b \neq 0$ y $a·b=0$. Un **dominio de integridad** es un anillo conmutativo con $1 \neq 0$ que no tiene divisores de cero. Es decir, para todo $a,b \in R$, $a·b=0$ implica $a=0$ o $b=0$.

Por ejemplo, $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$ y $\mathbb{C}$ son dominios de integridad, y $\mathbb{Z}_6$ no lo es, porque $[2]$ y $[3]$ son divisores de cero. Otros ejemplos y no ejemplos:

- **Productos.** Si $R$ y $S$ son anillos no nulos, $R \times S$ nunca es un dominio, porque $(1,0)·(0,1)=(0,0)$ con ambos factores distintos de $(0,0)$. Así, $\mathbb{Z} \times \mathbb{Z}$ no es un dominio aunque $\mathbb{Z}$ lo sea.
- **Funciones.** El anillo de las funciones $\mathbb{R} \to \mathbb{R}$ de [[Definición de anillo]] no es un dominio: dos funciones que se anulan en partes complementarias de la recta tienen producto $0$.
- **Polinomios.** $\mathbb{Z}[x]$ y $\mathbb{R}[x]$ son dominios, porque el coeficiente principal de un producto es el producto de los coeficientes principales, como se ve en [[Anillos de polinomios]]. El nombre viene de que los dominios se parecen a los enteros, en latín _integer_: son los anillos donde la aritmética funciona como en $\mathbb{Z}$, aunque no se pueda dividir.

La propiedad que hace útiles a los dominios es que en ellos se puede cancelar, aunque no se pueda dividir.

>[!general] Cancelación en un dominio
>>[!teorema] Teorema
>> $R$ es un dominio de integridad si y solo si, para todo $a,b,c \in R$ con $a \neq 0$, $a·b=a·c$ implica $b=c$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Sea $a \neq 0$ con $a·b=a·c$. Por la distributividad y las **reglas de los signos** de [[Definición de anillo]], $a·(b-c)=a·b-a·c=0$. Como $R$ no tiene divisores de cero y $a \neq 0$, $b-c=0$, es decir, $b=c$.
>> - _Sentido $\Leftarrow$_: Sean $a,b$ con $a·b=0$ y $a \neq 0$. Por **multiplicar por cero**, $a·b=0=a·0$, y cancelando $a$, $b=0$. Luego no hay divisores de cero.

En $\mathbb{Z}_6$, en cambio, $[2]·[1]=[2]·[4]=[2]$, y no se puede cancelar el $[2]$.

## Cuerpos

>[!definicion] Definición
> Un **cuerpo** es un anillo conmutativo con $1 \neq 0$ en el que todo elemento distinto de $0$ es una unidad. Es decir, para todo $a \neq 0$ existe $a^{-1}$ con $a·a^{-1}=1$.

Por ejemplo, $\mathbb{Q}$, $\mathbb{R}$ y $\mathbb{C}$ son cuerpos, y $\mathbb{Z}$ no lo es, porque $2$ no tiene inverso. En un cuerpo, las unidades son todos los elementos distintos de cero, así que, por **las unidades forman un grupo**, $(K \setminus \{0\},·)$ es un grupo abeliano. Un cuerpo es entonces un conjunto con dos operaciones que forman grupos abelianos, salvo por el $0$ en la multiplicación.

>[!general] Todo cuerpo es un dominio
>>[!teorema] Teorema
>> Todo cuerpo es un dominio de integridad.
>
>>[!demostracion] Demostración
>> Sea $K$ un cuerpo y sean $a,b \in K$ con $a·b=0$ y $a \neq 0$. Multiplicando por $a^{-1}$ y usando **multiplicar por cero**, $b=1·b=(a^{-1}·a)·b=a^{-1}·(a·b)=a^{-1}·0=0$. Luego $K$ no tiene divisores de cero.

El recíproco es falso, como muestra $\mathbb{Z}$. Pero para anillos finitos sí es cierto.

>[!general] Todo dominio finito es un cuerpo
>>[!teorema] Teorema
>> Si $R$ es un dominio de integridad finito, entonces $R$ es un cuerpo.
>
>>[!demostracion] Demostración
>> Sea $a \in R$ con $a \neq 0$, y sea $f: R \to R$ definida por $f(x)=a·x$. Por la **cancelación en un dominio**, si $a·x=a·y$ entonces $x=y$, así que $f$ es inyectiva. Como $R$ es finito, una función inyectiva de $R$ en $R$ es biyectiva, porque sus $|R|$ imágenes son distintas y caben en $R$. Luego $f$ es sobreyectiva, y existe $b \in R$ con $a·b=f(b)=1$. Como $R$ es conmutativo, también $b·a=1$. Por lo tanto todo $a \neq 0$ es una unidad, y $R$ es un cuerpo.

Es el mismo argumento de la **biyectividad del producto** de [[Biyectividad del producto y orden]]: multiplicar por un elemento fijo permuta los elementos.

## Cuándo Z_n es un cuerpo

La figura muestra las tablas de multiplicación de $\mathbb{Z}_5$ y de $\mathbb{Z}_6$, escribiendo $a$ en vez de $[a]$.

![[anillos-producto-z5-y-z6.svg|Dos tablas de multiplicación; la de Z5 tiene un 1 azul en cada fila desde la segunda, y la de Z6 tiene ceros rojos en las filas 2, 3 y 4 fuera de la primera columna, y un 1 azul solo en las filas 1 y 5|620]]

*En $\mathbb{Z}_5$, cada fila salvo la del $0$ tiene un $1$, marcado en azul, así que todo elemento distinto de cero tiene inverso. En $\mathbb{Z}_6$ aparecen ceros fuera de la fila y la columna del $0$, marcados en rojo, que son los divisores de cero, y solo $1$ y $5$ tienen inverso.*

>[!general] Z_n es cuerpo si y solo si n es primo
>>[!teorema] Teorema
>> Sea $n \geq 2$. Las siguientes afirmaciones son equivalentes:
>> 1. $n$ es primo.
>> 2. $\mathbb{Z}_n$ es un dominio de integridad.
>> 3. $\mathbb{Z}_n$ es un cuerpo.
>
>>[!demostracion] Demostración
>> Demostramos el ciclo $1 \Rightarrow 2 \Rightarrow 3 \Rightarrow 1$, como se explica en [[Métodos de demostración]].
>>
>> - $1 \Rightarrow 2$: Sea $n=p$ primo y sean $[a]·[b]=[0]$, es decir, $p$ divide a $a·b$. Como $p$ es primo, $p$ divide a $a$ o a $b$: si $p$ no divide a $a$, entonces $\mathrm{mcd}(p,a)=1$, porque los únicos divisores positivos de $p$ son $1$ y $p$, y por el **lema de Euclides** de [[Grupos cíclicos]], $p$ divide a $b$, es decir, $[a]=[0]$ o $[b]=[0]$. Luego $\mathbb{Z}_p$ no tiene divisores de cero. Además es conmutativo y $[1] \neq [0]$ porque $p \geq 2$.
>> - $2 \Rightarrow 3$: $\mathbb{Z}_n$ tiene $n$ elementos, así que es un dominio finito, y por **todo dominio finito es un cuerpo**, es un cuerpo.
>> - $3 \Rightarrow 1$: Supongamos que $n$ no es primo. Como $n \geq 2$, $n=a·b$ con $1<a,b<n$. Luego $[a] \neq [0]$, $[b] \neq [0]$ y $[a]·[b]=[n]=[0]$, así que $[a]$ es un divisor de cero. Por **todo cuerpo es un dominio**, $\mathbb{Z}_n$ no es un cuerpo. Por contrarrecíproca, si $\mathbb{Z}_n$ es un cuerpo, $n$ es primo.

Así, para cada primo $p$ hay un cuerpo con $p$ elementos, que se suele escribir $\mathbb{F}_p$.

En la tabla de $\mathbb{Z}_6$ se ve algo más: cada elemento distinto de $0$ es una unidad, como $1$ y $5$, o un divisor de cero, como $2$, $3$ y $4$, y ninguno queda fuera de esas dos categorías. Esto pasa en todo anillo finito, con el mismo argumento de **todo dominio finito es un cuerpo**.

>[!general] Unidades y divisores de cero en un anillo finito
>>[!teorema] Teorema
>> Sea $R$ un anillo conmutativo finito. Todo $a \in R$ distinto de $0$ es una unidad o un divisor de cero, y no ambas cosas.
>
>>[!demostracion] Demostración
>> Sea $a \neq 0$ que no es divisor de cero, y sea $f(x)=a·x$. Si $a·x=a·y$, entonces $a·(x-y)=0$, y como $a$ no es divisor de cero, $x-y=0$. Luego $f$ es inyectiva, y por ser $R$ finito, es sobreyectiva, así que $a·b=1$ para algún $b$. Por lo tanto $a$ es una unidad. Por último, una unidad $u$ no es divisor de cero: si $u·b=0$, entonces $b=u^{-1}·u·b=u^{-1}·0=0$.

En un anillo infinito esto falla: en $\mathbb{Z}$, el $2$ no es una unidad ni un divisor de cero. Por ejemplo, en $\mathbb{Z}_{12}$, por el primer ejercicio de este artículo, las unidades son $1,5,7,11$, y cada uno de los demás elementos distintos de $0$ es un divisor de cero, con un compañero que lo anula: en $\mathbb{Z}_{12}$, los productos $2·6$, $3·4$, $4·3$, $6·2$, $8·3$, $9·4$ y $10·6$ son todos $0$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $[a]$ es una unidad de $\mathbb{Z}_n$ si y solo si $\mathrm{mcd}(a,n)=1$. Usa que $\mathrm{mcd}(a,n)=1$ si y solo si existen enteros $x,y$ con $ax+ny=1$. Esta es la identidad de Bézout, que se demuestra en [[Máximo común divisor]]; por ejemplo, $\mathrm{mcd}(5,7)=1$ y $3·5-2·7=1$.
>>[!demostracion]- Solución
>> Si $\mathrm{mcd}(a,n)=1$, existen $x,y$ con $ax+ny=1$. Luego $[a]·[x]=[ax]=[1-ny]=[1]$, así que $[a]$ es una unidad con inverso $[x]$. Recíprocamente, si $[a]·[x]=[1]$, entonces $n$ divide a $ax-1$, es decir, $ax-1=ny$ para algún $y$, y $ax-ny=1$. Luego $\mathrm{mcd}(a,n)=1$. Por ejemplo, las unidades de $\mathbb{Z}_6$ son $[1]$ y $[5]$, como muestra la figura.

>[!ejercicio] Ejercicio
> Demuestra que en un dominio de integridad, si $a^2=a$, entonces $a=0$ o $a=1$.
>>[!demostracion]- Solución
>> Si $a^2=a$, entonces $a·a-a·1=0$, es decir, $a·(a-1)=0$. Como no hay divisores de cero, $a=0$ o $a-1=0$. Por lo tanto $a=0$ o $a=1$.

>[!ejercicio] Ejercicio
> Calcula el inverso de $[7]$ en $\mathbb{Z}_{11}$.
>>[!demostracion]- Solución
>> Buscamos $x$ con $7x \equiv 1 \pmod{11}$. Probando, $7·8=56=5·11+1$, así que $[7]·[8]=[1]$. Por lo tanto $[7]^{-1}=[8]$. Como $11$ es primo, el teorema garantiza que este inverso existe.
