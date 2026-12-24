---
description: "Cómo se factoriza x^(p^n) - x sobre Z_p: es el producto de todos los polinomios mónicos irreducibles de grado divisor de n. De ahí sale cuántos irreducibles hay de cada grado, y que siempre hay al menos uno."
---
Para construir $\mathbb{F}_{p^n}$ como en [[Cuerpos finitos]] hace falta un polinomio irreducible de grado $n$ en $\mathbb{Z}_p[x]$. Para grados chicos se encuentra probando, pero ¿siempre existe uno? ¿Cuántos hay? En este artículo vemos que la respuesta está escondida en la factorización de un solo polinomio, $x^{p^n}-x$, el mismo de [[Existencia y unicidad de los cuerpos finitos]].

## Un ejemplo

En $\mathbb{Z}_2[x]$, el polinomio $x^8-x$ se factoriza como

$$
x^8-x=x\,(x+1)\,(x^3+x+1)\,(x^3+x^2+1).
$$

Los dos primeros factores tienen grado $1$, y los otros dos son irreducibles de grado $3$, por el **criterio de las raíces** de [[Polinomios sobre un cuerpo]], porque no tienen raíces en $\mathbb{Z}_2$. Y no son dos irreducibles de grado $3$ cualquiera: son **todos** los irreducibles mónicos de grado $3$ en $\mathbb{Z}_2[x]$. Los polinomios de grado $3$ sin raíz $0$ tienen término constante $1$, y sin raíz $1$ tienen un número impar de coeficientes iguales a $1$; los únicos que cumplen ambas cosas son esos dos. La factorización se comprueba multiplicando, con coeficientes en $\mathbb{Z}_2$, donde $1+1=0$. Primero,

$$
(x^3+x+1)(x^3+x^2+1)=x^6+x^5+x^3+x^4+x^3+x+x^3+x^2+1=x^6+x^5+x^4+x^3+x^2+x+1,
$$

porque $x^3$ aparece tres veces y $3 \equiv 1$. Después, $(x+1)(x^6+x^5+\cdots+x+1)=x^7+1$, porque al distribuir cada potencia intermedia aparece dos veces y se cancela, y finalmente $x\,(x^7+1)=x^8+x$, que en $\mathbb{Z}_2[x]$ es $x^8-x$.

Algo parecido pasa con $x^{16}-x$:

$$
x^{16}-x=x\,(x+1)\,(x^2+x+1)\,(x^4+x+1)\,(x^4+x^3+1)\,(x^4+x^3+x^2+x+1).
$$

Aparecen los dos de grado $1$, el único irreducible de grado $2$, y tres irreducibles de grado $4$. No aparece ninguno de grado $3$. La regla es que aparece cada irreducible cuyo grado divide al exponente: $1$, $2$ y $4$ dividen a $4$, pero $3$ no.

## El teorema

Recordemos de [[Dominios euclidianos]] que $\mathbb{Z}_p[x]$ es un dominio euclidiano, así que, por **todo DIP es un DFU** de [[Factorización única]], todo polinomio mónico se escribe de una única manera como producto de polinomios mónicos irreducibles, salvo el orden.

>[!general] La factorización de x^(p^n) − x
>>[!teorema] Teorema
>> En $\mathbb{Z}_p[x]$, el polinomio $x^{p^n}-x$ es el producto de todos los polinomios mónicos irreducibles cuyo grado divide a $n$, cada uno una sola vez.
>
>>[!demostracion] Demostración
>> Sea $f=x^{p^n}-x$, y sea $L=\mathbb{F}_{p^n}$, que existe por la **existencia de los cuerpos finitos**. Todo elemento de $L$ es raíz de $f$.
>>
>> _Si $\deg m$ divide a $n$, entonces $m$ divide a $f$._ Sea $m$ mónico irreducible de grado $d$, con $d \mid n$. Por **cuerpo de un polinomio irreducible**, de [[Cuerpos finitos]], hay un cuerpo $E$ con $p^d$ elementos y un $\alpha \in E$ con $m(\alpha)=0$. Como $E$ tiene $p^d$ elementos, $\alpha^{p^d}=\alpha$. Elevando a $p^d$ otra vez, $\alpha^{p^{2d}}=(\alpha^{p^d})^{p^d}=\alpha^{p^d}=\alpha$, y siguiendo así, $\alpha^{p^{kd}}=\alpha$ para todo $k \geq 1$. Con $k=n/d$, $\alpha^{p^n}=\alpha$, es decir, $f(\alpha)=0$. Como $m$ es mónico, irreducible y tiene a $\alpha$ como raíz, es el polinomio mínimo de $\alpha$, y por el **polinomio mínimo**, de [[Elementos algebraicos y polinomio mínimo]], $m$ divide a $f$.
>>
>> _Si $m$ divide a $f$, entonces $\deg m$ divide a $n$._ Sea $m$ mónico irreducible de grado $d$ con $f=m·h$. Como en la **unicidad de los cuerpos finitos**, $m$ tiene una raíz $\beta \in L$: si no, $h$ se anularía en los $p^n$ elementos de $L$, con grado menor que $p^n$. El cuerpo $\mathbb{Z}_p(\beta) \subseteq L$ tiene $p^d$ elementos, por la **base de K(α)**, y por el tercer ejercicio de [[Cuerpos finitos]], $d \mid n$.
>>
>> _Ningún factor se repite._ Si $m^2$ dividiera a $f$, con $\beta \in L$ una raíz de $m$ como antes, por el **teorema del factor** $(x-\beta)^2$ dividiría a $f$ en $L[x]$, lo cual contradice que **x^q − x no tiene raíces repetidas**, de [[Existencia y unicidad de los cuerpos finitos]].
>>
>> Así, en la factorización de $f$ en mónicos irreducibles, aparecen exactamente los de grado divisor de $n$, y cada uno una vez.

## Cuántos irreducibles hay

Sea $N_d$ la cantidad de polinomios mónicos irreducibles de grado $d$ en $\mathbb{Z}_p[x]$. Comparando el grado de los dos lados del teorema, $p^n$ es la suma de los grados de los factores:

>[!general] Conteo de irreducibles
>>[!teorema] Teorema
>> Para todo $n \geq 1$,
>>
>> $$
>> p^n=\sum_{d \mid n} d·N_d.
>> $$
>
>>[!demostracion] Demostración
>> Por **la factorización de x^(p^n) − x**, el polinomio $x^{p^n}-x$, de grado $p^n$, es el producto de los $N_d$ mónicos irreducibles de grado $d$, para cada divisor $d$ de $n$, cada uno una vez. Por el **grado de un producto** de [[Polinomios sobre un cuerpo]], los grados de los factores suman $p^n$, y los factores de grado $d$ aportan $d·N_d$.

Con $n=1$, $N_1=p$: son los $x-c$ con $c \in \mathbb{Z}_p$. Después se despeja cada $N_n$ conociendo los anteriores. Para $p=2$:

| $n$ | $2^n$ | cuenta | $N_n$ |
| --- | --- | --- | --- |
| $1$ | $2$ | $1·N_1=2$ | $2$ |
| $2$ | $4$ | $1·2+2·N_2=4$ | $1$ |
| $3$ | $8$ | $1·2+3·N_3=8$ | $2$ |
| $4$ | $16$ | $1·2+2·1+4·N_4=16$ | $3$ |
| $5$ | $32$ | $1·2+5·N_5=32$ | $6$ |
| $6$ | $64$ | $1·2+2·1+3·2+6·N_6=64$ | $9$ |

Los valores para $n=3$ y $n=4$ coinciden con los ejemplos de arriba. La fórmula también muestra que $N_n$ nunca es $0$, así que siempre hay un irreducible para construir $\mathbb{F}_{p^n}$ como en [[Cuerpos finitos]].

>[!general] Hay irreducibles de todo grado
>>[!teorema] Teorema
>> Para todo primo $p$ y todo $n \geq 1$, hay un polinomio irreducible de grado $n$ en $\mathbb{Z}_p[x]$.
>
>>[!demostracion] Demostración
>> Para $n=1$, $x$ sirve. Sea $n \geq 2$. Por el **conteo de irreducibles** aplicado a cada $d$, $d·N_d \leq p^d$. Los divisores $d$ de $n$ distintos de $n$ cumplen $d \leq n/2$, así que
>>
>> $$
>> \sum_{d \mid n,\ d<n} d·N_d \leq \sum_{d=1}^{\lfloor n/2 \rfloor} p^d<p^{\lfloor n/2 \rfloor+1} \leq p^n,
>> $$
>>
>> donde la desigualdad del medio es la suma de una progresión geométrica: $p+p^2+\cdots+p^k=\frac{p^{k+1}-p}{p-1}<p^{k+1}$. Por el **conteo de irreducibles**, $n·N_n=p^n-\sum_{d \mid n,\ d<n} d·N_d>0$.

## Las raíces de cada irreducible

Dentro de $\mathbb{F}_{p^n}$, el teorema reparte los $p^n$ elementos según el irreducible del que son raíz, es decir, según su polinomio mínimo sobre $\mathbb{Z}_p$. Para $\mathbb{F}_{16}$, sea $\gamma$ una raíz de $x^4+x+1$. Las potencias de $\gamma$ recorren los $15$ elementos distintos de $0$. Para verlo basta saber que el orden de $\gamma$ en el grupo multiplicativo, que tiene $15$ elementos, es $15$. Por **el orden de un elemento divide al orden del grupo**, de [[Clases laterales y teorema de Lagrange]], ese orden es $1$, $3$, $5$ o $15$. Como $1,\gamma,\gamma^2,\gamma^3$ forman una base de $\mathbb{F}_{16}$ sobre $\mathbb{Z}_2$, $\gamma \neq 1$ y $\gamma^3 \neq 1$; y usando $\gamma^4=\gamma+1$, $\gamma^5=\gamma^2+\gamma \neq 1$. Luego el orden es $15$. La figura agrupa estos elementos por su polinomio mínimo.

![[cuerpos-f16-polinomios.svg|Seis cajas con los dieciséis elementos del cuerpo de dieciséis elementos: el 0 en la caja de x, el 1 en la de x más 1, gamma a la 5 y gamma a la 10 en la de x cuadrado más x más 1, y tres cajas de cuatro elementos para los tres irreducibles de grado cuatro; dentro de cada caja, flechas que elevan al cuadrado forman un ciclo|560]]

*Los elementos de $\mathbb{F}_{16}$, agrupados por su polinomio mínimo sobre $\mathbb{Z}_2$. Elevar al cuadrado recorre las raíces de cada polinomio.*

Las flechas muestran algo más. Si $m$ tiene coeficientes en $\mathbb{Z}_p$ y $m(a)=0$, entonces $m(a^p)=m(a)^p=0$, por el **homomorfismo de Frobenius** de [[Característica y cuerpo primo]] y porque cada coeficiente $c \in \mathbb{Z}_p$ cumple $c^p=c$. Así, elevar a $p$ manda cada raíz de $m$ en otra raíz de $m$. En [[El automorfismo de Frobenius]] vemos que este movimiento es el grupo de Galois de $\mathbb{F}_{p^n}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra los tres polinomios mónicos irreducibles de grado $2$ en $\mathbb{Z}_3[x]$, y comprueba que $N_2=3$ con la fórmula.
>>[!demostracion]- Solución
>> Un mónico de grado $2$ es irreducible si no tiene raíces en $\mathbb{Z}_3$. Probando los nueve polinomios $x^2+bx+c$ en $0$, $1$ y $2$, quedan $x^2+1$, $x^2+x+2$ y $x^2+2x+2$. Con la fórmula, $9=1·N_1+2·N_2=3+2N_2$, así que $N_2=3$.

>[!ejercicio] Ejercicio
> Calcula $N_4$ para $p=3$.
>>[!demostracion]- Solución
>> Los divisores de $4$ son $1$, $2$ y $4$. Con $N_1=3$ y $N_2=3$, del ejercicio anterior, $81=1·3+2·3+4·N_4$, así que $N_4=\frac{81-9}{4}=18$.

>[!ejercicio] Ejercicio
> Demuestra que un polinomio de grado $4$ en $\mathbb{Z}_2[x]$ es irreducible si y solo si no tiene raíces en $\mathbb{Z}_2$ y no es $x^4+x^2+1$.
>>[!demostracion]- Solución
>> Si un polinomio $f$ de grado $4$ se factoriza, tiene un factor de grado $1$, y entonces una raíz, o es producto de dos irreducibles de grado $2$. El único irreducible de grado $2$ es $x^2+x+1$, así que el segundo caso es $f=(x^2+x+1)^2=x^4+2x^3+3x^2+2x+1=x^4+x^2+1$ en $\mathbb{Z}_2$. Recíprocamente, si $f$ tiene una raíz o es $x^4+x^2+1$, no es irreducible.
