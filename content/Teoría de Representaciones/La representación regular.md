---
description: "La representación regular contiene a cada representación irreducible tantas veces como su grado; por eso un grupo finito tiene finitas irreducibles, y la suma de los cuadrados de sus grados es el orden del grupo."
---
La representación regular parece poco interesante, porque solo permuta los elementos del grupo. Pero su carácter es tan simple que las relaciones de ortogonalidad la descomponen de inmediato, y la respuesta dice que contiene a todas las representaciones irreducibles del grupo a la vez. En todo el artículo, $G$ es un grupo finito y las representaciones son sobre $\mathbb{C}$.

## Repaso

La **representación regular** es la de $G$ actuando sobre sí mismo por la izquierda: su espacio tiene una base $\{e_x \mid x \in G\}$ y $\rho_{\mathrm{reg}}(g)e_x=e_{gx}$, como en [[Definición de representación]]. Su carácter, calculado en [[Caracteres]], es $\chi_{\mathrm{reg}}(e)=|G|$ y $\chi_{\mathrm{reg}}(g)=0$ para $g \neq e$. Por las **multiplicidades**, de [[Relaciones de ortogonalidad]], una irreducible $U$ con carácter $\psi$ aparece $\langle \chi,\psi \rangle$ veces en una representación de carácter $\chi$.

## El teorema

>[!general] Descomposición de la representación regular
>>[!teorema] Teorema
>> Sea $U$ una representación irreducible de grado $d$. Luego $U$ aparece exactamente $d$ veces en la representación regular. En consecuencia:
>> 1. $G$ tiene una cantidad finita de representaciones irreducibles, salvo equivalencia.
>> 2. Si $U_1,\dots,U_k$ son todas ellas, sin repetir equivalentes, y $d_i$ es el grado de $U_i$, entonces
>>
>> $$
>> d_1^2+d_2^2+\cdots+d_k^2=|G|.
>> $$
>
>>[!demostracion] Demostración
>> Sea $\psi$ el carácter de $U$. Como $\chi_{\mathrm{reg}}$ vale $0$ fuera de $e$,
>>
>> $$
>> \langle \chi_{\mathrm{reg}},\psi \rangle=\frac{1}{|G|}\,\chi_{\mathrm{reg}}(e)\,\overline{\psi(e)}=\frac{1}{|G|}·|G|·d=d,
>> $$
>>
>> porque $\psi(e)=d$ es real. Por las **multiplicidades**, $U$ aparece $d \geq 1$ veces en la representación regular.
>> 1. La representación regular tiene grado $|G|$, así que es suma de a lo más $|G|$ irreducibles, y toda irreducible es equivalente a alguna de ellas.
>> 2. La representación regular es equivalente a $d_1U_1 \oplus \cdots \oplus d_kU_k$. Comparando grados, $|G|=d_1·d_1+\cdots+d_k·d_k$.

Una de las $U_i$ es siempre la representación trivial, de grado $1$, así que la suma tiene un término $1$.

Que toda irreducible aparezca al menos una vez también se puede ver sin caracteres. Sea $U$ irreducible y $u \in U$ con $u \neq 0$. La función lineal $T$ de la representación regular en $U$ dada por $T(e_x)=x·u$ es un homomorfismo de representaciones, porque $T(g·e_x)=T(e_{gx})=(gx)·u=g·T(e_x)$. Su imagen es el subespacio generado por los $x·u$, que es todo $U$ por un ejercicio de [[Subrepresentaciones y teorema de Maschke]]. Su núcleo es invariante, y por el **complemento invariante** tiene un complemento invariante $W'$. En $W'$, $T$ es inyectiva y sigue llegando a todo $U$, así que $W'$ es una copia de $U$ dentro de la representación regular. Lo que agregan los caracteres es la cantidad exacta de copias, $d$.

## Ejemplos

- **$S_3$.** Ya conocemos tres irreducibles: la trivial y el signo, de grado $1$, y la del triángulo, de grado $2$, que es irreducible por un ejemplo de [[Relaciones de ortogonalidad]]. Como $1^2+1^2+2^2=6=|S_3|$, no hay más. El teorema dice además que el carácter regular es $\chi_{\mathrm{triv}}+\chi_{\mathrm{sgn}}+2\chi_3$, y se puede comprobar clase por clase: en $e$ da $1+1+2·2=6$, en las transposiciones $1-1+2·0=0$, y en los $3$-ciclos $1+1+2·(-1)=0$, que son los valores de $\chi_{\mathrm{reg}}$.
- **Grupos abelianos.** Por el [[Lema de Schur]], todas las irreducibles tienen grado $1$, así que hay exactamente $|G|$ de ellas.
- **Grupos de orden $8$ no abelianos.** Si $G$ es $D_4$ o $Q_8$, los grados cumplen $\sum d_i^2=8$ con algún $d_i=1$ y no todos $1$, porque si todos fueran $1$, las matrices $\rho(g)$ de cada irreducible conmutarían entre sí, y como la representación regular es fiel y equivale a una suma de ellas, $G$ sería abeliano. La única posibilidad es $1+1+1+1+4=8$: cuatro irreducibles de grado $1$ y una de grado $2$.

![[representaciones-regular-por-bloques.svg|Dos matrices cuadriculadas con bloques de color en la diagonal. La de S sub 3, de 6 por 6, tiene un bloque turquesa de 1 por 1, uno azul de 1 por 1 y dos naranjos de 2 por 2. La de D sub 4, de 8 por 8, tiene cuatro bloques de 1 por 1 en turquesa, azul, verde y morado, y dos naranjos de 2 por 2. Debajo, 1 al cuadrado más 1 al cuadrado más 2 al cuadrado igual a 6, y 1 al cuadrado más 1 al cuadrado más 1 al cuadrado más 1 al cuadrado más 2 al cuadrado igual a 8|640]]

*En una base adecuada, cada matriz de la representación regular es diagonal por bloques. Cada irreducible de grado $1$ ocupa un bloque de $1 \times 1$, en turquesa, azul, verde y morado, y la de grado $2$ aparece dos veces, en los dos bloques naranjos. Una irreducible de grado $d$ aparece en $d$ bloques de $d \times d$, que ocupan $d·d=d^2$ filas; como la matriz tiene $|G|$ filas, los cuadrados de los grados suman $|G|$.*

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Puede un grupo de orden $6$ tener una representación irreducible de grado $3$?
>>[!demostracion]- Solución
>> No: $3^2=9>6$, y la suma de los cuadrados de los grados de las irreducibles es $6$. Más en general, todo grado $d$ de una irreducible cumple $d^2 \leq |G|$, es decir, $d \leq \sqrt{|G|}$.

>[!ejercicio] Ejercicio
> Demuestra que la representación regular de $\mathbb{Z}_n$ es la suma directa de sus $n$ irreducibles, cada una una vez, y encuentra un vector que genere la copia de $\rho_j$.
>>[!demostracion]- Solución
>> Todas las irreducibles tienen grado $1$, así que cada una aparece una vez. Para $\rho_j(k)=\omega^{jk}$, sea $v_j=\sum_{x=0}^{n-1}\omega^{-jx}e_x$. Entonces $\rho_{\mathrm{reg}}(k)v_j=\sum_x\omega^{-jx}e_{x+k}=\sum_y\omega^{-j(y-k)}e_y=\omega^{jk}v_j$, así que la recta generada por $v_j$ es una copia de $\rho_j$. Estos vectores son la base de la transformada de Fourier discreta.

>[!ejercicio] Ejercicio
> Sea $G$ un grupo de orden $12$ con exactamente tres representaciones de grado $1$. ¿Cuáles son los grados de las demás?
>>[!demostracion]- Solución
>> Los grados que faltan cumplen $\sum d_i^2=12-3=9$ con $d_i \geq 2$. Las opciones son $9=3^2$ o sumas de cuadrados de números al menos $2$, como $4+4=8$ o $4+4+4=12$, que no dan $9$. Luego hay una sola más, de grado $3$. Este es el caso de $A_4$.
