---
description: "El teorema de Lagrange: todo entero positivo es suma de cuatro cuadrados, demostrado con la norma de los cuaterniones, que da la identidad de Euler, y con un descenso para los primos. Incluye el enunciado del teorema de los tres cuadrados."
---
No todo número es suma de dos cuadrados, como vimos en [[Sumas de dos cuadrados]], y tampoco de tres: $7$ no lo es, porque los cuadrados menores que $7$ son $0$, $1$ y $4$, y ninguna suma de tres de ellos da $7$. Pero con cuatro siempre alcanza: $7=2^2+1^2+1^2+1^2$. En este artículo vemos el **teorema de los cuatro cuadrados**, que demostró Lagrange en 1770: todo entero positivo es suma de cuatro cuadrados de enteros, contando el $0$ como cuadrado.

![[numeros-cuatro-cuadrados.svg|Una tabla con los números del 1 al 48 en seis filas de ocho, coloreados según la menor cantidad de cuadrados que suman el número: turquesa para uno, azul para dos, verde para tres y naranjo para cuatro; los naranjos son 7, 15, 23, 28, 31, 39 y 47|560]]

*Los números del $1$ al $48$, según la menor cantidad de cuadrados distintos de cero que suman el número, que es la que indica la leyenda. Los que necesitan cuatro, en naranjo, son de la forma $4^a(8b+7)$.*

La demostración tiene dos partes, como la de dos cuadrados: el producto de dos sumas de cuatro cuadrados es otra suma de cuatro cuadrados, y cada primo es suma de cuatro cuadrados. Para la primera, el papel de los enteros de Gauss lo hacen los cuaterniones.

## Repaso: los cuaterniones

Por [[Anillos con división y cuaterniones]], los **cuaterniones** son las expresiones $q=a+bi+cj+dk$ con $a,b,c,d \in \mathbb{R}$, que se suman coordenada a coordenada y se multiplican con las reglas
$$
i^2=j^2=k^2=-1,\qquad ij=k=-ji,\qquad jk=i=-kj,\qquad ki=j=-ik.
$$
Forman un anillo con división $\mathbb{H}$ que no es conmutativo. El **conjugado** de $q$ es $\overline{q}=a-bi-cj-dk$, y su **norma** es
$$
N(q)=q\overline{q}=a^2+b^2+c^2+d^2.
$$
El conjugado respeta productos, pero invirtiendo el orden: $\overline{pq}=\overline{q}\,\overline{p}$. Con eso, la norma es multiplicativa aunque $\mathbb{H}$ no sea conmutativo:

$$
N(pq)=pq\,\overline{pq}=p\,(q\overline{q})\,\overline{p}=p\,N(q)\,\overline{p}=N(q)\,p\overline{p}=N(p)N(q),
$$

donde usamos que $N(q)$ es un número real, y los reales conmutan con todos los cuaterniones. Además, $N(\overline{q})=N(q)$, porque cambiar los signos de $b,c,d$ no cambia $a^2+b^2+c^2+d^2$.

Lo que nos importa es que un entero $n$ es suma de cuatro cuadrados exactamente cuando es la norma de un cuaternión con coordenadas enteras, igual que, para dos cuadrados, $n$ es suma de dos cuadrados cuando es la norma de un entero de Gauss. Y si $p$ y $q$ tienen coordenadas enteras, también $pq$ las tiene, porque las reglas de multiplicación solo suman y restan productos de coordenadas.

## La identidad de Euler

>[!general] Identidad de Euler
>>[!teorema] Teorema
>> Si $m$ y $n$ son sumas de cuatro cuadrados, también lo es $mn$. Explícitamente,
>> $$
>> (x_1^2+x_2^2+x_3^2+x_4^2)(y_1^2+y_2^2+y_3^2+y_4^2)=z_1^2+z_2^2+z_3^2+z_4^2,
>> $$
>> con
>> $$
>> \begin{aligned}
>> z_1&=x_1y_1+x_2y_2+x_3y_3+x_4y_4, & z_2&=x_2y_1-x_1y_2+x_4y_3-x_3y_4,\\
>> z_3&=x_3y_1-x_1y_3+x_2y_4-x_4y_2, & z_4&=x_4y_1-x_1y_4+x_3y_2-x_2y_3.
>> \end{aligned}
>> $$
>
>>[!demostracion] Demostración
>> Sean $\alpha=x_1+x_2i+x_3j+x_4k$ y $\beta=y_1+y_2i+y_3j+y_4k$. Por la multiplicatividad de la norma,
>> $$
>> N(\alpha\overline{\beta})=N(\alpha)N(\overline{\beta})=N(\alpha)N(\beta),
>> $$
>> que es el lado izquierdo. Al multiplicar $\alpha\overline{\beta}$ con las reglas de los cuaterniones, sus coordenadas son $z_1,z_2,z_3,z_4$, así que $N(\alpha\overline{\beta})=z_1^2+z_2^2+z_3^2+z_4^2$.

Euler encontró esta identidad en 1748, antes de que existieran los cuaterniones, comprobándola a mano. Con los cuaterniones no hay que expandir nada: es la multiplicatividad de la norma escrita en coordenadas. Por ejemplo, $3=1+1+1+0$ y $7=4+1+1+1$, y con $x=(1,1,1,0)$ e $y=(2,1,1,1)$ la identidad da $z=(4,0,2,-1)$, es decir, $21=4^2+0^2+2^2+1^2$.

## Los primos

Por la **identidad de Euler**, como todo entero mayor que $1$ es producto de primos, basta ver que cada primo es suma de cuatro cuadrados. Para $p=2$, $2=1^2+1^2+0^2+0^2$. Sea entonces $p$ un primo impar.

>[!general] Un múltiplo de p que es suma de cuatro cuadrados
>>[!teorema] Teorema
>> Si $p$ es un primo impar, existen enteros $x,y$ con $x^2+y^2+1 \equiv 0 \pmod p$. En particular, hay un $m$ con $1 \leq m<p$ tal que $mp$ es suma de cuatro cuadrados.
>
>>[!demostracion] Demostración
>> Consideremos los $\frac{p+1}{2}$ números $x^2$ con $0 \leq x \leq \frac{p-1}{2}$. Son distintos módulo $p$: si $x^2 \equiv x'^2$, entonces $p \mid (x-x')(x+x')$, y como $|x-x'|<p$ y $0 \leq x+x'<p$, uno de los dos factores es $0$, así que $x=x'$. Por la misma razón, los $\frac{p+1}{2}$ números $-1-y^2$ con $0 \leq y \leq \frac{p-1}{2}$ son distintos módulo $p$.
>>
>> Entre las dos listas hay $p+1$ números, y solo hay $p$ restos módulo $p$, así que un número de la primera lista y uno de la segunda tienen el mismo resto: $x^2 \equiv -1-y^2 \pmod p$. Es decir, $x^2+y^2+1=mp$ para algún $m \geq 1$, y $mp=x^2+y^2+1^2+0^2$ es suma de cuatro cuadrados. Además,
>> $$
>> mp=x^2+y^2+1 \leq 2\left(\frac{p-1}{2}\right)^2+1<p^2,
>> $$
>> así que $m<p$.

Por ejemplo, con $p=7$, $2^2+3^2+1=14=2·7$, y con $p=17$, $5^2+5^2+1=51=3·17$. La idea ahora es achicar $m$ hasta llegar a $1$.

>[!general] Todo primo es suma de cuatro cuadrados
>>[!teorema] Teorema
>> Todo primo $p$ es suma de cuatro cuadrados.
>
>>[!demostracion] Demostración
>> Ya vimos $p=2$. Sea $p$ impar, y sea $m$ el menor entero positivo tal que $mp$ es suma de cuatro cuadrados. Por el teorema anterior, $m<p$. Supongamos que $m>1$ y busquemos una contradicción.
>>
>> _Si $m$ es par._ Sea $mp=x_1^2+x_2^2+x_3^2+x_4^2$. Como la suma es par, la cantidad de $x_i$ impares es par, y podemos ordenarlos para que $x_1$ y $x_2$ tengan la misma paridad, y también $x_3$ y $x_4$. Entonces
>> $$
>> \frac{mp}{2}=\left(\frac{x_1+x_2}{2}\right)^2+\left(\frac{x_1-x_2}{2}\right)^2+\left(\frac{x_3+x_4}{2}\right)^2+\left(\frac{x_3-x_4}{2}\right)^2,
>> $$
>> con las cuatro fracciones enteras, lo que se comprueba expandiendo. Eso contradice que $m$ sea el menor.
>>
>> _Si $m$ es impar._ Para cada $i$, sea $y_i$ el entero con $y_i \equiv x_i \pmod m$ y $|y_i| \leq \frac{m-1}{2}$, que existe porque los enteros de $-\frac{m-1}{2}$ a $\frac{m-1}{2}$ son $m$ restos distintos. Entonces
>> $$
>> y_1^2+y_2^2+y_3^2+y_4^2 \equiv x_1^2+x_2^2+x_3^2+x_4^2=mp \equiv 0 \pmod m,
>> $$
>> así que $y_1^2+\cdots+y_4^2=mr$ con
>> $$
>> mr \leq 4\left(\frac{m-1}{2}\right)^2<m^2,
>> $$
>> es decir, $r<m$. Además $r \geq 1$: si $r=0$, todos los $y_i$ son $0$, así que $m$ divide a cada $x_i$, $m^2$ divide a $mp$ y $m$ divide a $p$, imposible porque $1<m<p$.
>>
>> Ahora sean $\alpha=x_1+x_2i+x_3j+x_4k$ y $\beta=y_1+y_2i+y_3j+y_4k$. Por la **identidad de Euler**,
>> $$
>> N(\alpha\overline{\beta})=N(\alpha)N(\beta)=mp·mr=m^2pr.
>> $$
>> Las coordenadas de $\alpha\overline{\beta}$ son múltiplos de $m$. En efecto, son las $z_i$ de la **identidad de Euler**, que son sumas y restas de productos $x_iy_j$, y si en ellas cambiamos cada $y_j$ por $x_j$, que tiene el mismo resto módulo $m$, se obtiene
>> $$
>> z_1 \equiv x_1^2+x_2^2+x_3^2+x_4^2=mp \equiv 0, \qquad z_2 \equiv x_2x_1-x_1x_2+x_4x_3-x_3x_4=0,
>> $$
>> y del mismo modo $z_3 \equiv 0$ y $z_4 \equiv 0 \pmod m$. Es decir, las coordenadas de $\alpha\overline{\beta}$ son congruentes con las de $\alpha\overline{\alpha}=N(\alpha)=mp$, que son $mp,0,0,0$. Luego $\alpha\overline{\beta}=m\gamma$ con $\gamma$ de coordenadas enteras, y
>> $$
>> m^2pr=N(m\gamma)=m^2N(\gamma),
>> $$
>> así que $rp=N(\gamma)$ es suma de cuatro cuadrados con $1 \leq r<m$. Eso contradice que $m$ sea el menor. Luego $m=1$.

En el ejemplo $p=17$, empezamos con $3·17=5^2+5^2+1^2+0^2$, con $m=3$ impar. Los restos son $y=(-1,-1,1,0)$, con $1+1+1+0=3=3·1$, así que $r=1$. Las coordenadas de $\alpha\overline{\beta}$, por la **identidad de Euler**, son $(-9,0,-6,-6)$, todas múltiplos de $3$, y al dividir queda $17=3^2+0^2+2^2+2^2$. Con $p=7$, en cambio, $m=2$ es par, y $14=3^2+1^2+2^2+0^2$ da $7=2^2+1^2+1^2+1^2$.

>[!general] Teorema de los cuatro cuadrados
>>[!teorema] Teorema
>> Todo entero $n \geq 0$ es suma de cuatro cuadrados de enteros.
>
>>[!demostracion] Demostración
>> $0=0^2+0^2+0^2+0^2$ y $1=1^2+0^2+0^2+0^2$. Si $n>1$, es producto de primos, cada primo es suma de cuatro cuadrados por el teorema anterior, y por la **identidad de Euler** el producto también lo es.

## Tres cuadrados

Para tres cuadrados no hay una identidad como la de Euler: $3=1+1+1$ y $5=4+1+0$ son sumas de tres cuadrados, pero $15$ no lo es. La respuesta completa es un teorema de Legendre y Gauss, que no demostramos aquí: **un entero $n \geq 0$ es suma de tres cuadrados si y solo si no es de la forma $4^a(8b+7)$**. Una dirección es fácil, y es el último ejercicio. La otra es mucho más difícil, y usa la teoría de las formas cuadráticas.

## Ejercicios

>[!ejercicio] Ejercicio
> Escribe $p=11$ como suma de cuatro cuadrados siguiendo la demostración: primero encuentra $x,y$ con $x^2+y^2+1 \equiv 0 \pmod{11}$.
>>[!demostracion]- Solución
>> Con $x=1$ e $y=3$, $1+9+1=11$, así que ya $m=1$ y $11=3^2+1^2+1^2+0^2$. Otras elecciones dan múltiplos mayores, como $x=y=4$, con $16+16+1=33=3·11$, y entonces habría que descender.

>[!ejercicio] Ejercicio
> Usa la **identidad de Euler** para escribir $7·17=119$ como suma de cuatro cuadrados, a partir de $7=2^2+1^2+1^2+1^2$ y $17=3^2+0^2+2^2+2^2$.
>>[!demostracion]- Solución
>> Con $x=(2,1,1,1)$ e $y=(3,0,2,2)$:
>> $$
>> \begin{aligned}
>> z_1&=6+0+2+2=10, & z_2&=3-0+2-2=3,\\
>> z_3&=3-4+2-0=1, & z_4&=3-4+0-2=-3.
>> \end{aligned}
>> $$
>> Efectivamente, $10^2+3^2+1^2+3^2=100+9+1+9=119$.

>[!ejercicio] Ejercicio
> Demuestra que si $m$ es par y $m=x_1^2+x_2^2+x_3^2+x_4^2$, entonces se pueden ordenar los $x_i$ para que $x_1 \equiv x_2$ y $x_3 \equiv x_4 \pmod 2$, y comprueba la igualdad de la demostración para $\frac{m}{2}$.
>>[!demostracion]- Solución
>> Como $x^2 \equiv x \pmod 2$, la cantidad de $x_i$ impares tiene la paridad de $m$, así que es $0$, $2$ o $4$. Con $0$ o $4$, cualquier orden sirve. Con $2$, se ponen los dos impares como $x_1,x_2$. Luego $x_1 \pm x_2$ y $x_3 \pm x_4$ son pares, y
>> $$
>> \left(\frac{x_1+x_2}{2}\right)^2+\left(\frac{x_1-x_2}{2}\right)^2=\frac{2x_1^2+2x_2^2}{4}=\frac{x_1^2+x_2^2}{2},
>> $$
>> y lo mismo con $x_3,x_4$. Sumando, se obtiene $\frac{m}{2}$.

>[!ejercicio] Ejercicio
> Demuestra que ningún número de la forma $4^a(8b+7)$ es suma de tres cuadrados.
>>[!demostracion]- Solución
>> Un cuadrado es $0$, $1$ o $4$ módulo $8$: si $x$ es impar, $x^2=4t(t+1)+1$ con $x=2t+1$, y $t(t+1)$ es par; si $x=2t$, $x^2=4t^2$, que es $0$ o $4$ módulo $8$. Las sumas de tres de ellos módulo $8$ son $0,1,2,3,4,5,6$, nunca $7$. Así, $8b+7$ no es suma de tres cuadrados.
>>
>> Para $a \geq 1$, supongamos que $4n=x^2+y^2+z^2$. Módulo $4$ los cuadrados son $0$ o $1$, y la suma es $0$, así que los tres son pares, y $n=\left(\frac{x}{2}\right)^2+\left(\frac{y}{2}\right)^2+\left(\frac{z}{2}\right)^2$. Luego si $4^a(8b+7)$ fuera suma de tres cuadrados, también lo sería $4^{a-1}(8b+7)$, y bajando llegaríamos a $8b+7$.
