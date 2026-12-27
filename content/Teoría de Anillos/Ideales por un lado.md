---
description: "Los ideales por la izquierda, por la derecha y bilaterales en un anillo no conmutativo, por qué solo los bilaterales permiten formar un cociente, la caracterización de los anillos con división por sus ideales por la izquierda, y la demostración de que M_n(K) es simple aunque tiene divisores de cero."
---
En [[Subanillos e ideales]] un ideal es un subgrupo de la suma que **absorbe** la multiplicación: si $a \in I$ y $r \in R$, entonces $ra \in I$. En un anillo conmutativo no importa si $r$ multiplica por la izquierda o por la derecha, pero en un anillo no conmutativo sí importa, y la noción de ideal se parte en tres.

## Tres tipos de ideales

>[!definicion] Definición
> Sea $R$ un anillo y sea $I$ un subgrupo de $(R,+)$.
> 1. $I$ es un **ideal por la izquierda** si $ra \in I$ para todo $r \in R$ y $a \in I$.
> 2. $I$ es un **ideal por la derecha** si $ar \in I$ para todo $r \in R$ y $a \in I$.
> 3. $I$ es un **ideal bilateral** si es ideal por la izquierda y por la derecha.

En un anillo conmutativo las tres nociones coinciden con la de ideal. En $M_n(K)$ son distintas, y para verlo sirve recordar que en un producto $AX$, cada columna de $AX$ es $A$ por la columna correspondiente de $X$.

**Un ideal por la izquierda que no es bilateral.** Sea $L \subseteq M_2(K)$ el conjunto de las matrices cuya segunda columna es $0$, de la forma $\begin{pmatrix} * & 0 \\ * & 0 \end{pmatrix}$. Es un subgrupo, y si $X \in L$, la segunda columna de $AX$ es $A$ por la segunda columna de $X$, que es $0$. Luego $L$ es un ideal por la izquierda. Pero no es por la derecha: $E_{11} \in L$ y $E_{11}E_{12}=E_{12} \notin L$, con las unidades matriciales de [[Anillos de matrices]].

![[anillos-ideal-izquierda-columnas.svg|Dos productos de matrices de dos por dos dibujadas como casillas: arriba una matriz cualquiera gris por una con la segunda columna en cero, que da una matriz azul con la segunda columna en cero; abajo la matriz con segunda columna cero por una cualquiera, que da una matriz naranja sin ceros|540]]

*Las casillas con $*$ son entradas cualesquiera. Multiplicar por la izquierda una matriz de $L$, en azul, conserva la columna de ceros, y el resultado sigue en $L$. Multiplicarla por la derecha mezcla las columnas, y en general el resultado, en naranja, ya no tiene la segunda columna nula.*

Del mismo modo, las matrices cuya segunda fila es $0$ forman un ideal por la derecha que no es por la izquierda.

## Los cocientes

En [[Anillos cociente]] vimos que, si $I$ es un ideal de un anillo conmutativo, el producto $(a+I)(b+I)=ab+I$ está bien definido. Sin conmutatividad, la misma cuenta muestra que hace falta absorber por los dos lados.

>[!general] El cociente por un ideal bilateral
>>[!teorema] Teorema
>> Si $I$ es un ideal bilateral de $R$, el producto $(a+I)(b+I)=ab+I$ está bien definido, y con él $R/I$ es un anillo.
>
>>[!demostracion] Demostración
>> Sean $a'=a+x$ y $b'=b+y$ otros representantes, con $x,y \in I$. Entonces
>> $$
>> a'b'=ab+ay+xb+xy.
>> $$
>> El término $ay$ está en $I$ porque $I$ es ideal por la izquierda, y $xb$ y $xy$ están en $I$ porque es ideal por la derecha. Luego $a'b' \in ab+I$. Los axiomas de anillo de $R/I$ salen de los de $R$, igual que en el caso conmutativo.

Con un ideal que es solo por la izquierda, el producto deja de estar bien definido. En el ejemplo de $L$, las clases $0+L$ y $E_{11}+L$ son iguales, porque $E_{11} \in L$. Pero multiplicándolas por $E_{12}+L$,
$$
0·E_{12}=0 \in L, \qquad E_{11}E_{12}=E_{12} \notin L,
$$
así que el producto da dos clases distintas según el representante. Por eso, en un anillo no conmutativo, "ideal" a secas significa ideal bilateral, que es lo que permite formar el cociente.

## Ideales y anillos con división

En [[Subanillos e ideales]] demostramos que un anillo conmutativo es un cuerpo si y solo si sus únicos ideales son $\{0\}$ y $R$. Sin conmutatividad, la versión correcta usa los ideales por un lado.

>[!general] Anillos con división e ideales por la izquierda
>>[!teorema] Teorema
>> Un anillo $R$ con $1 \neq 0$ es un anillo con división si y solo si sus únicos ideales por la izquierda son $\{0\}$ y $R$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Sea $I \neq \{0\}$ un ideal por la izquierda y sea $a \in I$ con $a \neq 0$. Entonces $1=a^{-1}a \in I$, y para todo $r \in R$, $r=r·1 \in I$. Luego $I=R$.
>> - _Sentido $\Leftarrow$_: Sea $a \neq 0$. El conjunto $Ra=\{ra \mid r \in R\}$ es un ideal por la izquierda, porque $ra-sa=(r-s)a$ y $s(ra)=(sr)a$, y contiene a $a=1·a \neq 0$. Luego $Ra=R$, y existe $b$ con $ba=1$. Así, todo elemento distinto de $0$ tiene inverso por la izquierda. Como $b \neq 0$ (si no, $ba=0 \neq 1$), también existe $c$ con $cb=1$. Entonces $c=c(ba)=(cb)a=a$, así que $ab=cb=1$, y $b$ es el inverso de $a$ por los dos lados.

## Los anillos simples

>[!definicion] Definición
> Un anillo $R$ con $1 \neq 0$ es **simple** si sus únicos ideales bilaterales son $\{0\}$ y $R$.

Todo anillo con división es simple, por el teorema anterior. En el caso conmutativo, simple y cuerpo son lo mismo. Pero en general no: los anillos de matrices son simples y, sin embargo, tienen divisores de cero.

>[!general] Las matrices forman un anillo simple
>>[!teorema] Teorema
>> Sea $K$ un cuerpo. Entonces $M_n(K)$ es un anillo simple.
>
>>[!demostracion] Demostración
>> Sea $I \neq \{0\}$ un ideal bilateral, y sea $A \in I$ con alguna entrada $a_{kl} \neq 0$. Escribiendo $A=\sum_{r,s}a_{rs}E_{rs}$ y usando la **regla de las unidades matriciales**, para cualquier $i,j$,
>> $$
>> E_{ik}AE_{lj}=\sum_{r,s}a_{rs}E_{ik}E_{rs}E_{lj}=a_{kl}E_{ij},
>> $$
>> porque $E_{ik}E_{rs}E_{lj}$ es $0$ salvo cuando $r=k$ y $s=l$. Como $I$ es bilateral, $a_{kl}E_{ij} \in I$, y multiplicando por la matriz escalar $a_{kl}^{-1}I$, también $E_{ij} \in I$. Luego $I$ contiene a $E_{11}+E_{22}+\cdots+E_{nn}=I_n$, la identidad, y entonces $I=M_n(K)$.

Así, en $M_n(K)$ hay muchos ideales por la izquierda, como $L$, pero ningún ideal bilateral propio salvo $\{0\}$. Un teorema de Wedderburn y Artin dice que, en cierto sentido, estos son todos los ejemplos: todo anillo simple que cumple una condición de finitud, como tener dimensión finita sobre un cuerpo, es isomorfo a un $M_n(D)$, con $D$ un anillo con división. No lo demostramos aquí.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $L_1 \subseteq M_2(K)$ el conjunto de las matrices cuya primera columna es $0$. Demuestra que es un ideal por la izquierda y que $L \cap L_1=\{0\}$ y $L+L_1=M_2(K)$, con $L$ el ideal de las matrices con segunda columna $0$.
>>[!demostracion]- Solución
>> Es un ideal por la izquierda por el mismo argumento que $L$: la primera columna de $AX$ es $A$ por la primera columna de $X$. Una matriz en $L \cap L_1$ tiene sus dos columnas iguales a $0$. Y toda matriz es la suma de su primera columna, con la segunda en $0$, que está en $L$, y de su segunda columna, con la primera en $0$, que está en $L_1$.

>[!ejercicio] Ejercicio
> Demuestra que $Z(R)$ es un subanillo de $R$, y que si $R$ es un anillo con división, $Z(R)$ es un cuerpo.
>>[!demostracion]- Solución
>> $0$ y $1$ conmutan con todo. Si $z,w \in Z(R)$, entonces $(z-w)r=zr-wr=rz-rw=r(z-w)$ y $(zw)r=z(rw)=r(zw)$, así que $Z(R)$ es un subanillo, y es conmutativo por definición. Si $R$ es un anillo con división y $z \in Z(R)$ con $z \neq 0$, de $zr=rz$ sale, multiplicando por $z^{-1}$ a ambos lados, $rz^{-1}=z^{-1}r$. Luego $z^{-1} \in Z(R)$, y $Z(R)$ es un cuerpo.

>[!ejercicio] Ejercicio
> Demuestra que el conjunto de las matrices triangulares superiores estrictas $\begin{pmatrix} 0 & b \\ 0 & 0 \end{pmatrix}$ es un ideal bilateral del anillo de las matrices triangulares superiores $\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}$. ¿Por qué esto no contradice que $M_2(K)$ sea simple?
>>[!demostracion]- Solución
>> Es un subgrupo, y multiplicando,
>> $$
>> \begin{pmatrix} a & b \\ 0 & c \end{pmatrix}\begin{pmatrix} 0 & y \\ 0 & 0 \end{pmatrix}=\begin{pmatrix} 0 & ay \\ 0 & 0 \end{pmatrix}, \qquad \begin{pmatrix} 0 & y \\ 0 & 0 \end{pmatrix}\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}=\begin{pmatrix} 0 & yc \\ 0 & 0 \end{pmatrix},
>> $$
>> que vuelven a ser de esa forma. No contradice nada, porque es un ideal del anillo de las triangulares superiores, que es más chico que $M_2(K)$. Dentro de $M_2(K)$ no es un ideal: $E_{21}E_{12}=E_{22}$ no es triangular estricta.
