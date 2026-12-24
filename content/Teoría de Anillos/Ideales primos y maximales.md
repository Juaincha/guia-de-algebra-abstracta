---
description: Los ideales primos, cuyo cociente es un dominio de integridad, y los ideales maximales, cuyo cociente es un cuerpo, con su clasificación en Z y en Z_n.
---
En [[Anillos cociente]] vimos que cada ideal $I$ de un anillo $R$ da un anillo nuevo $R/I$. Es natural preguntarse qué propiedad de $I$ hace que el cociente sea un dominio de integridad, o un cuerpo, como $\mathbb{Z}/p\mathbb{Z}$ con $p$ primo. La respuesta son los ideales primos y los ideales maximales. En todo el artículo, $R$ es un anillo conmutativo con $1 \neq 0$.

## Definiciones

>[!definicion] Definición
> Sea $I \trianglelefteq R$ un ideal propio, es decir, $I \neq R$.
> 1. $I$ es **primo** si, para todo $a,b \in R$, $a·b \in I$ implica $a \in I$ o $b \in I$.
> 2. $I$ es **maximal** si no hay ningún ideal estrictamente entre $I$ y $R$. Es decir, si $J \trianglelefteq R$ e $I \subseteq J$, entonces $J=I$ o $J=R$.

Para tener una imagen de la inclusión de ideales, en $\mathbb{Z}$ se cumple $m\mathbb{Z} \subseteq k\mathbb{Z}$ si y solo si $k$ divide a $m$: por ejemplo, $12\mathbb{Z} \subsetneq 6\mathbb{Z} \subsetneq 2\mathbb{Z} \subsetneq \mathbb{Z}$. Un ideal más grande corresponde a un generador con menos factores, y un ideal maximal es uno al que ya no se le puede quitar ningún factor sin llegar a todo $\mathbb{Z}$, como $2\mathbb{Z}$.

El nombre de "primo" viene de los enteros: un entero $p>1$ es primo si y solo si, cada vez que $p$ divide a un producto $a·b$, divide a $a$ o a $b$. En el lenguaje de ideales, eso dice que $a·b \in p\mathbb{Z}$ implica $a \in p\mathbb{Z}$ o $b \in p\mathbb{Z}$.

## Los cocientes

>[!general] Ideales primos y dominios
>>[!teorema] Teorema
>> Sea $I \trianglelefteq R$ propio. Luego $I$ es primo si y solo si $R/I$ es un dominio de integridad.
>
>>[!demostracion] Demostración
>> Como $I$ es propio, $1 \notin I$, así que $1+I \neq 0+I$, y $R/I$ es un anillo conmutativo con $1 \neq 0$. Por la definición del producto en el cociente, y porque $a+I=0+I$ si y solo si $a \in I$:
>>
>> $$
>> (a+I)·(b+I)=0+I \iff a·b \in I, \qquad a+I=0+I \iff a \in I.
>> $$
>>
>> Luego "$R/I$ no tiene divisores de cero", que dice que $(a+I)(b+I)=0+I$ implica $a+I=0+I$ o $b+I=0+I$, es exactamente lo mismo que "$a·b \in I$ implica $a \in I$ o $b \in I$". Por lo tanto $I$ es primo si y solo si $R/I$ es un dominio de integridad.

>[!general] Ideales maximales y cuerpos
>>[!teorema] Teorema
>> Sea $M \trianglelefteq R$ propio. Luego $M$ es maximal si y solo si $R/M$ es un cuerpo.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Sea $a+M \neq 0+M$, es decir, $a \notin M$. Por el ejercicio de [[Subanillos e ideales]] sobre sumas de ideales, $J=M+\langle a \rangle=\{m+r·a \mid m \in M,\ r \in R\}$ es un ideal, y contiene a $M$ y a $a=0+1·a$. Como $a \notin M$, $J \neq M$, y como $M$ es maximal, $J=R$. Luego $1 \in J$, es decir, $1=m+r·a$ para algunos $m \in M$ y $r \in R$. Entonces $1-r·a \in M$, así que $(r+M)·(a+M)=r·a+M=1+M$. Luego $a+M$ es una unidad, y $R/M$ es un cuerpo.
>> - _Sentido $\Leftarrow$_: Sea $J \trianglelefteq R$ con $M \subseteq J$ y $J \neq M$. Sea $a \in J$ con $a \notin M$. Como $a+M \neq 0+M$ y $R/M$ es un cuerpo, existe $b$ con $(a+M)·(b+M)=1+M$, es decir, $a·b-1 \in M \subseteq J$. Como $a \in J$, por la absorción, $a·b \in J$, y entonces $1=a·b-(a·b-1) \in J$. Por **un ideal que contiene una unidad es todo el anillo**, $J=R$. Luego $M$ es maximal.

Como **todo cuerpo es un dominio**, de [[Dominios de integridad y cuerpos]], se obtiene enseguida:

>[!general] Todo ideal maximal es primo
>>[!teorema] Teorema
>> Si $M \trianglelefteq R$ es maximal, entonces es primo.
>
>>[!demostracion] Demostración
>> Por **ideales maximales y cuerpos**, $R/M$ es un cuerpo, así que es un dominio de integridad. Por **ideales primos y dominios**, $M$ es primo.

Antes de ver el recíproco, un ejemplo de un ideal que no es primo fuera de los enteros. En $\mathbb{R}[x]$, el ideal $\langle x^2 \rangle$ de los múltiplos de $x^2$ no es primo: $x·x=x^2$ está en el ideal, pero $x$ no, porque un múltiplo $q·x^2$ distinto de $0$ tiene grado al menos $2$. En el cociente se ve el mismo fenómeno: la clase de $x$ no es $0$, pero su cuadrado sí, así que es un divisor de cero de $\mathbb{R}[x]/\langle x^2 \rangle$.

El recíproco es falso. En $\mathbb{Z}$, el ideal $\{0\}$ es primo, porque $a·b=0$ implica $a=0$ o $b=0$, pero no es maximal, porque $\{0\} \subsetneq 2\mathbb{Z} \subsetneq \mathbb{Z}$. En términos de cocientes, $\mathbb{Z}/\{0\}$ es una copia de $\mathbb{Z}$, que es un dominio pero no un cuerpo.

## Los ideales primos y maximales de Z

>[!general] Ideales primos y maximales de Z
>>[!teorema] Teorema
>> Sea $n \in \mathbb{N}_0$. El ideal $n\mathbb{Z}$ es maximal si y solo si $n$ es primo, y es primo si y solo si $n$ es primo o $n=0$.
>
>>[!demostracion] Demostración
>> Si $n=1$, $n\mathbb{Z}=\mathbb{Z}$ no es propio, así que no es ni primo ni maximal. Si $n \geq 2$, por **ideales maximales y cuerpos**, $n\mathbb{Z}$ es maximal si y solo si $\mathbb{Z}/n\mathbb{Z}=\mathbb{Z}_n$ es un cuerpo, y por **ideales primos y dominios**, es primo si y solo si $\mathbb{Z}_n$ es un dominio. Por **$\mathbb{Z}_n$ es cuerpo si y solo si $n$ es primo**, ambas cosas ocurren si y solo si $n$ es primo. Por último, si $n=0$, vimos que $\{0\}$ es primo pero no maximal.

## Los ideales maximales de Z_n

En $\mathbb{Z}_n$, por **todo dominio finito es un cuerpo**, todo cociente que sea un dominio es un cuerpo, así que los ideales primos y los maximales coinciden. Volvamos a los ideales de $\mathbb{Z}_{12}$:

![[anillos-ideales-z12.svg|Diagrama de los seis ideales de Z12 ordenados por inclusión: arriba Z12, debajo los ideales generados por 2 y por 3 en naranjo, luego los generados por 4 y por 6 en azul, y abajo el ideal cero|440]]

*Los ideales maximales de $\mathbb{Z}_{12}$ son los que están justo debajo de $\mathbb{Z}_{12}$: $\langle [2] \rangle$ y $\langle [3] \rangle$, en naranjo, uno por cada primo que divide a $12$.*

Sus cocientes son $\mathbb{Z}_{12}/\langle [2] \rangle \cong \mathbb{Z}_2$ y $\mathbb{Z}_{12}/\langle [3] \rangle \cong \mathbb{Z}_3$, que son cuerpos. En cambio, $\langle [4] \rangle$ no es primo, porque $[2]·[2]=[4] \in \langle [4] \rangle$ y $[2] \notin \langle [4] \rangle$, y su cociente es $\mathbb{Z}_4$, que tiene el divisor de cero $[2]$. En general, los ideales maximales de $\mathbb{Z}_n$ son los $\langle [p] \rangle$ con $p$ primo que divide a $n$. Para verlo, recordemos de [[Subanillos e ideales]] que todo ideal de $\mathbb{Z}_n$ es $\langle [d] \rangle$ con $d$ un divisor positivo de $n$. Para un tal $d$, la función $\psi: \mathbb{Z}_n \to \mathbb{Z}_d$, $\psi([k]_n)=[k]_d$, está bien definida, porque si $[k]_n=[k']_n$, entonces $n \mid k-k'$, y como $d \mid n$, también $d \mid k-k'$. Respeta la suma, el producto y el uno, porque en ambos lados se opera con representantes, y es sobreyectiva. Su núcleo son las $[k]_n$ con $d \mid k$, es decir, $\langle [d] \rangle$. Por el **primer teorema de isomorfía para anillos** de [[Homomorfismos de anillos]], $\mathbb{Z}_n/\langle [d] \rangle \cong \mathbb{Z}_d$. Este cociente es un cuerpo si y solo si $d$ es primo, así que, por **ideales maximales y cuerpos**, $\langle [d] \rangle$ es maximal si y solo si $d$ es un primo que divide a $n$. Con $d=1$ se obtiene el ideal $\mathbb{Z}_n$, que no es propio, y con $d=n$, el ideal $\{[0]\}$, que es maximal solo si $n$ es primo.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que el ideal $\langle x \rangle$ de $\mathbb{R}[x]$ es maximal.
>>[!demostracion]- Solución
>> En [[Homomorfismos de anillos]] vimos que $\mathbb{R}[x]/\langle x \rangle \cong \mathbb{R}$, usando la evaluación en $0$. Como $\mathbb{R}$ es un cuerpo, por **ideales maximales y cuerpos**, $\langle x \rangle$ es maximal.

>[!ejercicio] Ejercicio
> En $\mathbb{Z} \times \mathbb{Z}$, demuestra que $I=\{(a,0) \mid a \in \mathbb{Z}\}$ es un ideal primo pero no maximal.
>>[!demostracion]- Solución
>> $I$ es un subgrupo aditivo y absorbe, porque $(r,s)·(a,0)=(ra,0) \in I$. Es propio, porque $(1,1) \notin I$. Es primo: si $(a,b)·(c,d)=(ac,bd) \in I$, entonces $bd=0$, así que $b=0$ o $d=0$, es decir, $(a,b) \in I$ o $(c,d) \in I$. No es maximal: $J=\{(a,2k) \mid a,k \in \mathbb{Z}\}$ es un ideal que contiene estrictamente a $I$, porque $(0,2) \in J \setminus I$, y es propio, porque $(1,1) \notin J$.

>[!ejercicio] Ejercicio
> Sea $\varphi: R \to S$ un homomorfismo de anillos sobreyectivo, con $S$ un cuerpo. Demuestra que $\ker \varphi$ es un ideal maximal.
>>[!demostracion]- Solución
>> Por el **primer teorema de isomorfía para anillos**, $R/\ker \varphi \cong S$, que es un cuerpo. Además, $\ker \varphi$ es propio, porque $\varphi(1)=1 \neq 0$. Por **ideales maximales y cuerpos**, $\ker \varphi$ es maximal.
