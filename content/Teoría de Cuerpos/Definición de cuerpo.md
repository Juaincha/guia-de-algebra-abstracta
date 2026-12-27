---
description: La definición de cuerpo con todos sus axiomas, los ejemplos Q, R, C y Z_p, por qué Z y Z_6 no son cuerpos, y las primeras propiedades, como que en un cuerpo no hay divisores de cero y toda ecuación ax=b tiene una única solución.
---
En los números racionales, reales y complejos se puede sumar, restar, multiplicar y dividir por cualquier número distinto de cero, y las operaciones cumplen las reglas de siempre. Un cuerpo es cualquier conjunto con dos operaciones que se comportan así.

## Definición

>[!definicion] Definición
> Un **cuerpo** es un conjunto $K$ con dos operaciones, una suma $+$ y una multiplicación $·$, tales que:
> 1. $(K,+)$ es un grupo abeliano, cuyo neutro se denota $0$ y en el que el inverso de $a$ se denota $-a$.
> 2. $(K \setminus \{0\},·)$ es un grupo abeliano, cuyo neutro se denota $1$ y en el que el inverso de $a$ se denota $a^{-1}$.
> 3. **Distributividad.** Para todo $a,b,c \in K$, $a·(b+c)=a·b+a·c$ y $(a+b)·c=a·c+b·c$.

La segunda condición pide varias cosas a la vez: que $1 \neq 0$, porque $1$ tiene que estar en $K \setminus \{0\}$; que el producto de dos elementos distintos de $0$ sea distinto de $0$, porque la operación tiene que ser cerrada en $K \setminus \{0\}$; y que todo $a \neq 0$ tenga inverso multiplicativo. La multiplicación está definida en todo $K$, aunque solo se pida que sea un grupo fuera del $0$; más abajo vemos que multiplicar por $0$ siempre da $0$, así que la asociatividad y la conmutatividad valen también cuando algún factor es $0$. Escribimos $a-b$ para $a+(-b)$, $\frac{a}{b}$ para $a·b^{-1}$ y, muchas veces, $ab$ para $a·b$.

En el lenguaje de [[Teoría de Anillos/index|Teoría de Anillos]], un cuerpo es un anillo conmutativo con $1 \neq 0$ en el que todo elemento distinto de $0$ es una unidad, como en [[Dominios de integridad y cuerpos]].

## Ejemplos

- **Los cuerpos de siempre.** $\mathbb{Q}$, $\mathbb{R}$ y $\mathbb{C}$, con la suma y la multiplicación usuales, son cuerpos.
- **Los enteros no.** $\mathbb{Z}$ cumple todo salvo una cosa: $2$ no tiene inverso multiplicativo en $\mathbb{Z}$, porque $2·b=1$ no tiene solución entera.
- **Los enteros módulo un primo.** Sea $p$ primo y sea $\mathbb{Z}_p=\{[0],[1],\dots,[p-1]\}$, con $[a]+[b]=[a+b]$ y $[a]·[b]=[a·b]$, como en [[Grupo aditivo de enteros mod n]]. Entonces $\mathbb{Z}_p$ es un cuerpo, como demostramos abajo.
- **$\mathbb{Z}_6$ no.** En $\mathbb{Z}_6$, $[2]·[3]=[6]=[0]$, así que el producto de dos elementos distintos de $0$ da $0$, y $(\mathbb{Z}_6 \setminus \{[0]\},·)$ ni siquiera es cerrado.

![[cuerpos-tablas-z5-z6.svg|Las tablas de multiplicar de Z5 y de Z6 lado a lado; en la de Z5 cada fila distinta de la del 0 tiene exactamente un 1, marcado en turquesa, y ningún 0 fuera de la fila y la columna del 0; en la de Z6 las filas del 2, del 3 y del 4 no tienen ningún 1 y tienen ceros marcados en rojo|560]]

*Las tablas de multiplicar de $\mathbb{Z}_5$ y de $\mathbb{Z}_6$. En $\mathbb{Z}_5$, cada fila distinta de la del $0$ tiene un $1$, en turquesa, que señala el inverso del elemento de esa fila. En $\mathbb{Z}_6$, las filas del $2$, del $3$ y del $4$ no tienen ningún $1$, y en cambio tienen ceros, en rojo, que vienen de multiplicar dos elementos distintos de $0$.*

>[!general] Z_p es un cuerpo
>>[!teorema] Teorema
>> Si $p$ es primo, $\mathbb{Z}_p$ es un cuerpo.
>
>>[!demostracion] Demostración
>> Por [[Grupo aditivo de enteros mod n]], $(\mathbb{Z}_p,+)$ es un grupo abeliano. La multiplicación está bien definida, porque si $a \equiv a'$ y $b \equiv b'$ módulo $p$, entonces $a'b'-ab=a'(b'-b)+b(a'-a)$ es múltiplo de $p$. Es asociativa, conmutativa, distributiva y tiene neutro $[1]$ porque lo es la multiplicación de enteros. Falta ver que todo $[a] \neq [0]$ tiene inverso. Como $p \nmid a$ y $p$ es primo, $\mathrm{mcd}(a,p)=1$, así que, por la **identidad de Bézout** de [[Máximo común divisor]], existen $x,y \in \mathbb{Z}$ con $ax+py=1$. Luego $[a]·[x]=[1-py]=[1]$, y $[x]$ es el inverso de $[a]$. En particular, el producto de dos clases distintas de $[0]$ es distinto de $[0]$: si $[a][b]=[0]$ con $[a] \neq [0]$, multiplicando por $[a]^{-1}$ se obtiene $[b]=[0]$. Por lo tanto $(\mathbb{Z}_p \setminus \{[0]\},·)$ es un grupo abeliano, y $\mathbb{Z}_p$ es un cuerpo.

Por ejemplo, en $\mathbb{Z}_7$, $[3]·[5]=[15]=[1]$, así que $[3]^{-1}=[5]$. En [[Dominios de integridad y cuerpos]] se ve además que $\mathbb{Z}_n$ es un cuerpo solo cuando $n$ es primo.

**Cómo se calcula un inverso en la práctica.** En $\mathbb{Z}_7$ se puede probar con los seis candidatos, pero en $\mathbb{Z}_{101}$ ya no conviene. La demostración da un método: buscar $x,y$ con $ax+py=1$ usando el algoritmo de Euclides hacia atrás, como en [[Máximo común divisor]]. Por ejemplo, para encontrar $[5]^{-1}$ en $\mathbb{Z}_{17}$, dividimos:

$$
17=3·5+2, \qquad 5=2·2+1.
$$

Despejando los restos de abajo hacia arriba, $1=5-2·2=5-2·(17-3·5)=7·5-2·17$. Leyendo esta igualdad módulo $17$, el término $-2·17$ desaparece y queda $[7]·[5]=[1]$. Efectivamente, $7·5=35=2·17+1$, así que $[5]^{-1}=[7]$.

## Primeras propiedades

En un cuerpo valen todas las reglas del álgebra escolar. Demostramos las que más se usan. En todo lo que sigue, $K$ es un cuerpo.

>[!general] Multiplicar por cero
>>[!teorema] Teorema
>> Para todo $a \in K$, $a·0=0·a=0$.
>
>>[!demostracion] Demostración
>> Por la distributividad, $a·0=a·(0+0)=a·0+a·0$. Sumando $-(a·0)$ a ambos lados, $0=a·0$. Del mismo modo, con la distributividad por la derecha, $0·a=(0+0)·a=0·a+0·a$, y $0·a=0$.

>[!general] No hay divisores de cero
>>[!teorema] Teorema
>> Sean $a,b \in K$. Si $a·b=0$, entonces $a=0$ o $b=0$.
>
>>[!demostracion] Demostración
>> Si $a=0$ no hay nada que demostrar. Si $a \neq 0$, multiplicando $a·b=0$ por $a^{-1}$, y por **multiplicar por cero**, $b=a^{-1}·0=0$.

Esta es la propiedad que se usa al resolver $(x-2)(x-3)=0$: en un cuerpo, si un producto es cero, uno de los factores lo es.

>[!general] Reglas de los signos
>>[!teorema] Teorema
>> Para todo $a,b \in K$, $(-a)·b=-(a·b)$ y $(-a)·(-b)=a·b$.
>
>>[!demostracion] Demostración
>> Por la distributividad y por **multiplicar por cero**, $a·b+(-a)·b=(a+(-a))·b=0·b=0$, así que $(-a)·b$ es el inverso aditivo de $a·b$, es decir, $(-a)·b=-(a·b)$. Aplicando esto dos veces, $(-a)·(-b)=-(a·(-b))=-(-(a·b))=a·b$.

>[!general] Ecuaciones lineales
>>[!teorema] Teorema
>> Sean $a,b \in K$ con $a \neq 0$. Luego la ecuación $a·x=b$ tiene una única solución en $K$, que es $x=a^{-1}·b$. En particular, si $a·x=a·y$ con $a \neq 0$, entonces $x=y$.
>
>>[!demostracion] Demostración
>> El elemento $x=a^{-1}·b$ es solución, porque $a·(a^{-1}·b)=(a·a^{-1})·b=b$. Si $x$ e $y$ son soluciones, entonces $a·(x-y)=b-b=0$, y como $a \neq 0$, por **no hay divisores de cero**, $x-y=0$. Por lo tanto la solución es única.

La segunda parte se llama **cancelación**: en un cuerpo se puede cancelar un factor distinto de cero, cosa que en $\mathbb{Z}_6$ no se puede, porque $[2]·[1]=[2]·[4]$ con $[1] \neq [4]$.

## Ejercicios

>[!ejercicio] Ejercicio
> Escribe la tabla de multiplicación de $\mathbb{Z}_5 \setminus \{[0]\}$ y encuentra el inverso de cada elemento.
>>[!demostracion]- Solución
>> Los productos son $[1][a]=[a]$, $[2][2]=[4]$, $[2][3]=[1]$, $[2][4]=[3]$, $[3][3]=[4]$, $[3][4]=[2]$ y $[4][4]=[1]$. Luego $[1]^{-1}=[1]$, $[2]^{-1}=[3]$, $[3]^{-1}=[2]$ y $[4]^{-1}=[4]$.

>[!ejercicio] Ejercicio
> Resuelve $[4]·x+[3]=[2]$ en $\mathbb{Z}_7$.
>>[!demostracion]- Solución
>> Restando $[3]$, $[4]·x=[2]-[3]=[-1]=[6]$. Como $[4]·[2]=[8]=[1]$, $[4]^{-1}=[2]$, y por **ecuaciones lineales**, $x=[2]·[6]=[12]=[5]$. Efectivamente, $[4]·[5]+[3]=[23]=[2]$.

>[!ejercicio] Ejercicio
> Demuestra que todo cuerpo finito $K$ cumple que $(K \setminus \{0\},·)$ tiene $|K|-1$ elementos, y deduce que $a^{|K|-1}=1$ para todo $a \neq 0$.
>>[!demostracion]- Solución
>> $K \setminus \{0\}$ tiene $|K|-1$ elementos, y es un grupo por definición de cuerpo. Por **el orden de un elemento divide al orden del grupo**, de [[Clases laterales y teorema de Lagrange]], el orden de cada $a \neq 0$ divide a $|K|-1$, así que $a^{|K|-1}=1$. Con $K=\mathbb{Z}_p$, esto es el **pequeño teorema de Fermat**: $a^{p-1} \equiv 1 \pmod p$ si $p \nmid a$.
