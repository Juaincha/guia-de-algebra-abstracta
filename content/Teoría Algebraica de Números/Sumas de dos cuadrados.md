---
description: "Qué números enteros positivos son suma de dos cuadrados, según la factorización en primos, y de cuántas maneras, usando la factorización única en los enteros de Gauss."
---
En [[Enteros de Gauss]] vimos el **teorema de Fermat**: un primo $p \equiv 1 \pmod 4$ es suma de dos cuadrados. En este artículo vemos la respuesta para todos los enteros: qué números son suma de dos cuadrados y de cuántas maneras. Por ejemplo, $25=0^2+5^2=3^2+4^2$ y $65=1^2+8^2=4^2+7^2$, pero $21$ no es suma de dos cuadrados. La herramienta es la misma: la factorización única en $\mathbb{Z}[i]$.

## Repaso

Los **enteros de Gauss** son los números $a+bi$ con $a,b \in \mathbb{Z}$, y forman el anillo $\mathbb{Z}[i]$. La **norma** de $\alpha=a+bi$ es
$$
N(\alpha)=\alpha\overline{\alpha}=(a+bi)(a-bi)=a^2+b^2,
$$
y es multiplicativa: $N(\alpha\beta)=N(\alpha)N(\beta)$, porque la conjugación respeta productos. Las **unidades** son $\pm 1$ y $\pm i$, las de norma $1$. Por [[Dominios euclidianos]] y [[Factorización única]], en $\mathbb{Z}[i]$ todo elemento distinto de $0$ y que no es unidad se escribe como producto de primos, de manera única salvo el orden y las unidades. Y por la **clasificación de los primos de Gauss**, de [[Enteros de Gauss]], salvo asociados, los primos de $\mathbb{Z}[i]$ son:
1. $1+i$, de norma $2$.
2. $\pi=a+bi$ y su conjugado $\overline{\pi}=a-bi$, con $N(\pi)=a^2+b^2=p$ un primo $p \equiv 1 \pmod 4$. Estos dos no son asociados.
3. Los primos $q$ de $\mathbb{Z}$ con $q \equiv 3 \pmod 4$, de norma $q^2$.

La observación que lo conecta todo es que, para $n \geq 1$,
$$
n \text{ es suma de dos cuadrados} \iff n=N(\alpha) \text{ para algún } \alpha \in \mathbb{Z}[i].
$$
Escribir $n=a^2+b^2$ es lo mismo que encontrar $\alpha=a+bi$ con norma $n$.

Así, la multiplicatividad de la norma dice que **el producto de dos sumas de dos cuadrados es una suma de dos cuadrados**. Escrita en coordenadas, con $(a+bi)(c+di)=(ac-bd)+(ad+bc)i$, es la identidad

$$
(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2,
$$

que se puede comprobar expandiendo, pero que con $\mathbb{Z}[i]$ no hay que adivinar. Por ejemplo, $5=1^2+2^2$ y $13=2^2+3^2$, y la identidad da $65=(2-6)^2+(3+4)^2=4^2+7^2$. Usando $c-di$ en lugar de $c+di$, que también tiene norma $13$, se obtiene otra: $65=(2+6)^2+(4-3)^2=8^2+1^2$. Esta es la razón de fondo por la que un número con varios factores primos tiene varias representaciones, como veremos al contarlas.

## Cuáles son sumas de dos cuadrados

>[!general] Los números que son suma de dos cuadrados
>>[!teorema] Teorema
>> Un entero $n \geq 1$ es suma de dos cuadrados si y solo si cada primo $q \equiv 3 \pmod 4$ aparece en la factorización de $n$ con exponente par.
>
>>[!demostracion] Demostración
>> _Si los exponentes son pares._ Escribamos
>> $$
>> n=2^a\,p_1^{e_1}\cdots p_r^{e_r}\,q_1^{2f_1}\cdots q_s^{2f_s},
>> $$
>> con $p_i \equiv 1 \pmod 4$ y $q_j \equiv 3 \pmod 4$. Cada factor es una norma: $2=N(1+i)$, $p_i=N(\pi_i)$ por el **teorema de Fermat**, y $q_j^2=N(q_j)$. Como la norma es multiplicativa,
>> $$
>> n=N\left((1+i)^a\,\pi_1^{e_1}\cdots\pi_r^{e_r}\,q_1^{f_1}\cdots q_s^{f_s}\right).
>> $$
>>
>> _Si $n$ es suma de dos cuadrados._ Sea $n=a^2+b^2$ y sea $q \equiv 3 \pmod 4$ un primo que divide a $n$. En $\mathbb{Z}[i]$, $q \mid (a+bi)(a-bi)$, y como $q$ es primo de Gauss, divide a uno de los factores, digamos $q \mid a+bi$ (el otro caso es igual). Entonces $\frac{a}{q}+\frac{b}{q}i \in \mathbb{Z}[i]$, es decir, $q \mid a$ y $q \mid b$. Luego $q^2 \mid n$, y
>> $$
>> \frac{n}{q^2}=\left(\frac{a}{q}\right)^2+\left(\frac{b}{q}\right)^2
>> $$
>> es otra vez suma de dos cuadrados. Repitiendo el argumento con $n/q^2$, el factor $q$ sale de a dos, hasta que no queda ninguno. Luego el exponente de $q$ en $n$ es par.

El argumento de la segunda parte dice algo más: si $q \equiv 3 \pmod 4$ divide a $a^2+b^2$, entonces divide a $a$ y a $b$. Por ejemplo, como $21=3·7$, con $3$ y $7$ con exponente $1$, $21$ no es suma de dos cuadrados. En cambio $45=3^2·5$ sí lo es: $45=36+9=6^2+3^2$, y ambos números son múltiplos de $3$, como dice la demostración.

## De cuántas maneras

Contemos las representaciones con signos y orden: sea $r_2(n)$ la cantidad de pares $(a,b) \in \mathbb{Z}^2$ con $a^2+b^2=n$. Por ejemplo, $5=(\pm 1)^2+(\pm 2)^2=(\pm 2)^2+(\pm 1)^2$, así que $r_2(5)=8$. En el plano, $r_2(n)$ es la cantidad de puntos de coordenadas enteras sobre el círculo de radio $\sqrt{n}$ centrado en el origen.

![[numeros-sumas-dos-cuadrados.svg|Tres círculos centrados en el origen dibujados sobre una cuadrícula: el de radio raíz de 21 no pasa por ningún punto entero, el de radio 5 pasa por 12 puntos enteros y el de radio raíz de 65 pasa por 16, marcados en colores|560]]

*Los puntos enteros sobre los círculos $a^2+b^2=21$, $a^2+b^2=25$ y $a^2+b^2=65$. En el de $25$, los cuatro puntos naranjos son los de la forma $(0,\pm 5)$ y $(\pm 5,0)$.*

>[!general] Cantidad de representaciones
>>[!teorema] Teorema
>> Sea $n=2^a\,p_1^{e_1}\cdots p_r^{e_r}\,q_1^{2f_1}\cdots q_s^{2f_s}$, con $p_i \equiv 1 \pmod 4$ y $q_j \equiv 3 \pmod 4$. Luego
>> $$
>> r_2(n)=4(e_1+1)(e_2+1)\cdots(e_r+1).
>> $$
>
>>[!demostracion] Demostración
>> Cada par $(a,b)$ con $a^2+b^2=n$ es un $\alpha=a+bi$ con $N(\alpha)=n$, y viceversa, así que hay que contar los $\alpha$ de norma $n$. Por la factorización única, cada $\alpha \neq 0$ se escribe de una sola manera como
>> $$
>> \alpha=u\,(1+i)^{c}\,\prod_{k=1}^r \pi_k^{x_k}\,\overline{\pi_k}^{\,y_k}\,\prod_{j=1}^s q_j^{g_j}\cdot\beta,
>> $$
>> con $u$ una unidad y $\beta$ un producto de los demás primos de Gauss. Su norma es
>> $$
>> N(\alpha)=2^c\prod_k p_k^{x_k+y_k}\prod_j q_j^{2g_j}\cdot N(\beta),
>> $$
>> y por la factorización única en $\mathbb{Z}$, esto es $n$ si y solo si $\beta=1$, $c=a$, $g_j=f_j$ y $x_k+y_k=e_k$ para cada $k$. Para cada $k$ hay $e_k+1$ maneras de elegir $x_k \in \{0,\dots,e_k\}$, y entonces $y_k=e_k-x_k$. Hay $4$ maneras de elegir $u$. Como elecciones distintas dan elementos distintos, $r_2(n)=4(e_1+1)\cdots(e_r+1)$.

**Ejemplos.**
- $25=5^2$, así que $r_2(25)=4·3=12$: son $(0,\pm 5)$, $(\pm 5,0)$, $(\pm 3,\pm 4)$ y $(\pm 4,\pm 3)$. Las tres maneras de repartir el exponente son $(2+i)^2=3+4i$, $(2+i)(2-i)=5$ y $(2-i)^2=3-4i$.
- $65=5·13$, así que $r_2(65)=4·2·2=16$, con $65=1^2+8^2=4^2+7^2$. En $\mathbb{Z}[i]$, $5=(2+i)(2-i)$ y $13=(3+2i)(3-2i)$, y los productos $(2+i)(3+2i)=4+7i$ y $(2+i)(3-2i)=8-i$ dan las dos maneras esencialmente distintas.
- Las potencias de $2$ y los primos $q \equiv 3 \pmod 4$ no cambian la cuenta: $r_2(2)=r_2(9)=r_2(18)=4$, con $2=1^2+1^2$, $9=0^2+3^2$ y $18=3^2+3^2$.

Si se cuentan solo las representaciones $a^2+b^2$ con $0 \leq a \leq b$, hay que dividir, más o menos, por $8$: cada una aparece con sus signos y en los dos órdenes. Para $65$ quedan $16/8=2$. Cuando $a=0$ o $a=b$ hay menos repeticiones, y por eso $25$ da $2$ maneras y no $12/8$.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Es $2025$ suma de dos cuadrados? Si lo es, calcula $r_2(2025)$ y encuentra una representación con los dos números distintos de cero.
>>[!demostracion]- Solución
>> $2025=3^4·5^2$, y el exponente de $3$ es par, así que sí. Por la **cantidad de representaciones**, $r_2(2025)=4·(2+1)=12$. Como $25=3^2+4^2$, multiplicando por $81=9^2$ se obtiene $2025=27^2+36^2$. Las otras son $45^2+0^2$ y las que salen de estas dos con signos y en el otro orden.

>[!ejercicio] Ejercicio
> Demuestra que si $n$ es suma de dos cuadrados de números racionales, entonces es suma de dos cuadrados de números enteros.
>>[!demostracion]- Solución
>> Si $n=\left(\frac{a}{d}\right)^2+\left(\frac{b}{d}\right)^2$, entonces $nd^2=a^2+b^2$. Por **los números que son suma de dos cuadrados**, cada primo $q \equiv 3 \pmod 4$ tiene exponente par en $nd^2$. Como su exponente en $d^2$ es par, también lo es en $n$, y entonces $n$ es suma de dos cuadrados de enteros.

>[!ejercicio] Ejercicio
> Calcula $r_2(325)$ y encuentra las tres maneras de escribir $325$ como $a^2+b^2$ con $0<a<b$.
>>[!demostracion]- Solución
>> $325=5^2·13$, así que $r_2(325)=4·3·2=24$. Como ninguna representación tiene $a=0$ ni $a=b$, porque $325$ no es un cuadrado ni el doble de uno, cada representación con $0<a<b$ aparece $8$ veces, y hay $24/8=3$. Son $325=1^2+18^2=6^2+17^2=10^2+15^2$. Salen de $(2+i)^2(3+2i)=(3+4i)(3+2i)=1+18i$, $(2+i)(2-i)(3+2i)=15+10i$ y $(2-i)^2(3+2i)=(3-4i)(3+2i)=17-6i$.

>[!ejercicio] Ejercicio
> Demuestra que ningún número de la forma $4k+3$ es suma de dos cuadrados, sin usar el teorema.
>>[!demostracion]- Solución
>> Un cuadrado es $0$ o $1$ módulo $4$: si $a=2m$, $a^2=4m^2$, y si $a=2m+1$, $a^2=4(m^2+m)+1$. Luego $a^2+b^2$ es $0$, $1$ o $2$ módulo $4$, nunca $3$.
