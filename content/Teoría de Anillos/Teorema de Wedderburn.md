---
description: "El teorema de Wedderburn: todo anillo con división finito es conmutativo, y por lo tanto un cuerpo finito. La demostración de Witt combina la ecuación de clases del grupo de unidades con los polinomios ciclotómicos."
---
Los cuaterniones muestran que hay anillos con división que no son cuerpos. Pero $\mathbb{H}$ es infinito, y es natural preguntar si existe uno finito. El teorema de Wedderburn, de 1905, dice que no: en un anillo con división finito, la multiplicación es automáticamente conmutativa. Es un resultado sorprendente, porque la finitud es una condición sobre el tamaño, y no parece tener nada que ver con el orden en que se multiplica.

La demostración que vemos, de Witt, cuenta los elementos del grupo $D^\times$ con la ecuación de clases de [[Ecuación de clases y centro de un grupo]], y muestra que la cuenta solo cuadra si $D$ es conmutativo. La herramienta que hace funcionar la cuenta son los polinomios ciclotómicos.

## Los polinomios ciclotómicos

Recordemos que las raíces $m$-ésimas de la unidad son los $m$ números complejos $\zeta_k=e^{2\pi ik/m}$, con $0 \leq k<m$, que cumplen $\zeta^m=1$. Cada una tiene un orden en el grupo multiplicativo $\mathbb{C} \setminus \{0\}$, que divide a $m$, y se llama **primitiva** si su orden es exactamente $m$.

>[!definicion] Definición
> El **polinomio ciclotómico** $\Phi_m(x)$ es el producto de los $x-\zeta$, con $\zeta$ recorriendo las raíces $m$-ésimas primitivas de la unidad.

Por ejemplo, $\Phi_1(x)=x-1$, $\Phi_2(x)=x+1$, $\Phi_4(x)=(x-i)(x+i)=x^2+1$ y $\Phi_3(x)=x^2+x+1$, cuyas raíces son las dos raíces cúbicas de la unidad distintas de $1$.

>[!general] Propiedades de los polinomios ciclotómicos
>>[!teorema] Teorema
>> 1. $x^m-1=\prod_{d \mid m}\Phi_d(x)$, con $d$ recorriendo los divisores positivos de $m$.
>> 2. Cada $\Phi_m(x)$ es mónico y tiene coeficientes enteros.
>
>>[!demostracion] Demostración
>> 1. Las raíces de $x^m-1$ son las $m$ raíces $m$-ésimas de la unidad, todas distintas, así que $x^m-1$ es el producto de los $x-\zeta$ con $\zeta^m=1$. Cada una de ellas tiene un orden $d$ que divide a $m$, y entonces es una raíz $d$-ésima primitiva. Recíprocamente, una raíz $d$-ésima primitiva con $d \mid m$ cumple $\zeta^m=1$. Agrupando los factores según el orden $d$, se obtiene el producto de los $\Phi_d$.
>> 2. Es mónico por ser un producto de factores mónicos. Para los coeficientes, por inducción sobre $m$. $\Phi_1(x)=x-1$. Si vale para todos los números menores que $m$, sea $P(x)=\prod_{d \mid m,\,d<m}\Phi_d(x)$, que es mónico con coeficientes enteros. Al dividir $x^m-1$ por $P$, como $P$ es mónico, el algoritmo de la división nunca divide coeficientes, así que el cociente y el resto tienen coeficientes enteros. Por la parte 1, $x^m-1=\Phi_m(x)P(x)$ con resto $0$, y por la unicidad de la división con resto en $\mathbb{C}[x]$, de [[Polinomios sobre un cuerpo]], el cociente es $\Phi_m$.

Lo que vamos a usar es una consecuencia de la parte 1. Si $d \mid n$ y $d<n$, entonces
$$
\frac{x^n-1}{x^d-1}=\frac{\prod_{e \mid n}\Phi_e(x)}{\prod_{e \mid d}\Phi_e(x)}=\prod_{e \mid n,\ e \nmid d}\Phi_e(x),
$$
porque todo divisor de $d$ también divide a $n$. Como $n \nmid d$, el factor $\Phi_n(x)$ está en el producto de la derecha, y los demás factores tienen coeficientes enteros. Evaluando en un entero $q$:

>[!general] Una divisibilidad entre enteros
>>[!teorema] Teorema
>> Sean $q \geq 2$ un entero y $d<n$ con $d \mid n$. Entonces el entero $\Phi_n(q)$ divide a $q^n-1$ y a $\dfrac{q^n-1}{q^d-1}$.
>
>>[!demostracion] Demostración
>> Por la cuenta anterior, $\dfrac{q^n-1}{q^d-1}=\Phi_n(q)·c$, donde $c$ es el producto de los demás $\Phi_e(q)$, que es un entero. Y $q^n-1=\Phi_n(q)·\prod_{e \mid n,\,e<n}\Phi_e(q)$, por la parte 1.

## Dos lemas sobre anillos con división finitos

En lo que sigue, $D$ es un anillo con división finito, y $Z=Z(D)$ es su centro. Por el segundo ejercicio de [[Ideales por un lado]], $Z$ es un cuerpo, así que es un cuerpo finito, con $q \geq 2$ elementos.

>[!general] El tamaño de los subanillos con división
>>[!teorema] Teorema
>> Sea $E$ un subanillo de $D$ que contiene a $Z$. Entonces $|E|=q^m$ para algún $m \geq 1$. En particular, $|D|=q^n$ para algún $n \geq 1$.
>
>>[!demostracion] Demostración
>> Con la suma de $E$ y la multiplicación por elementos de $Z$, que se hace dentro de $D$, el conjunto $E$ es un espacio vectorial sobre el cuerpo $Z$: los axiomas de espacio vectorial son casos particulares de la asociatividad y la distributividad de $D$. Como $E$ es finito, tiene una base finita $v_1,\dots,v_m$, como en [[Espacios vectoriales sobre un cuerpo]], y cada elemento se escribe de forma única como $\lambda_1v_1+\cdots+\lambda_mv_m$ con $\lambda_i \in Z$. Hay $q$ opciones para cada $\lambda_i$, así que $|E|=q^m$. Como $E \supseteq Z$ y $|Z|=q$, $m \geq 1$.

>[!general] Una divisibilidad entre potencias
>>[!teorema] Teorema
>> Sean $q \geq 2$ y $d,n \geq 1$. Si $q^d-1$ divide a $q^n-1$, entonces $d$ divide a $n$.
>
>>[!demostracion] Demostración
>> Dividimos $n=sd+t$ con $0 \leq t<d$. Como $x-1$ divide a $x^s-1$, con $x=q^d$ se obtiene que $q^d-1$ divide a $q^{sd}-1$. Además
>> $$
>> q^n-1=q^t(q^{sd}-1)+(q^t-1).
>> $$
>> Como $q^d-1$ divide a $q^n-1$ y a $q^{sd}-1$, también divide a $q^t-1$. Pero $0 \leq q^t-1<q^d-1$, así que $q^t-1=0$, es decir, $t=0$.

## El teorema

>[!general] Teorema de Wedderburn
>>[!teorema] Teorema
>> Todo anillo con división finito es conmutativo, y por lo tanto es un cuerpo.
>
>>[!demostracion] Demostración
>> Sean $D$, $Z$ y $q$ como antes, con $|D|=q^n$. Queremos ver que $n=1$, porque entonces $D=Z$, que es conmutativo. Supongamos que $n>1$.
>>
>> **La ecuación de clases.** Aplicamos la ecuación de clases al grupo $G=D^\times$, que tiene $q^n-1$ elementos. Su centro es $Z^\times=Z \setminus \{0\}$, con $q-1$ elementos: un elemento que conmuta con todos los de $D^\times$ también conmuta con $0$. Para un $x \in G$ que no está en el centro, sea $C(x)=\{y \in D \mid xy=yx\}$. Es un subanillo de $D$ que contiene a $Z$ y, por la misma cuenta que para el centro, el inverso de un elemento de $C(x)$ distinto de $0$ también está en $C(x)$. Por el primer lema, $|C(x)|=q^d$, y el centralizador de $x$ en $G$ es $C(x) \setminus \{0\}$, con $q^d-1$ elementos. Como es un subgrupo de $G$, por el [[Clases laterales y teorema de Lagrange|teorema de Lagrange]] $q^d-1$ divide a $q^n-1$, y por el segundo lema $d \mid n$. Además $d<n$, porque $x$ no conmuta con todo, así que $C(x) \neq D$. La clase de $x$ tiene $\dfrac{q^n-1}{q^d-1}$ elementos, y la ecuación de clases queda
>> $$
>> q^n-1=(q-1)+\sum_{i=1}^k \frac{q^n-1}{q^{d_i}-1}, \qquad d_i \mid n,\ d_i<n.
>> $$
>>
>> **La divisibilidad.** Por la divisibilidad entre enteros de la sección anterior, $\Phi_n(q)$ divide a $q^n-1$ y a cada término de la suma, así que divide a la diferencia, que es $q-1$.
>>
>> **La contradicción.** Como $n>1$, cada raíz primitiva $\zeta$ es distinta de $1$ y está en el círculo de radio $1$, así que su parte real es menor que $1$. La distancia de $q$ a $\zeta$ es al menos la diferencia de las partes reales:
>> $$
>> |q-\zeta| \geq q-\mathrm{Re}(\zeta)>q-1 \geq 1.
>> $$
>> Multiplicando sobre todas las raíces primitivas, $|\Phi_n(q)|>q-1$. Pero un entero distinto de $0$ que divide a $q-1 \geq 1$ tiene valor absoluto a lo más $q-1$. Esta contradicción muestra que $n=1$.

La idea geométrica del final es que $\Phi_n(q)$ es el producto de las distancias de $q$ a varios puntos del círculo unitario, todos distintos de $1$, y cada una de esas distancias ya es mayor que la distancia $q-1$ de $q$ al punto $1$.

![[anillos-wedderburn-distancias.svg|El círculo de radio uno con las seis raíces sextas de la unidad; las dos primitivas, zeta y su conjugado, en azul, unidas a q igual a 2 en el eje real por segmentos azules; el punto 1 en naranjo, unido a q por un segmento naranjo más corto de largo q menos 1|500]]

*El caso $n=6$ y $q=2$. Las raíces sextas primitivas de la unidad son $\zeta=e^{\pi i/3}$ y $\overline{\zeta}$, en azul, y $\Phi_6(2)=|2-\zeta|·|2-\overline{\zeta}|=|2-\zeta|^2$. Cada segmento azul es más largo que el segmento naranjo, que mide $q-1=1$, así que $\Phi_6(2)>1$. En números, $|2-\zeta|^2=\left(2-\frac{1}{2}\right)^2+\left(\frac{\sqrt{3}}{2}\right)^2=3$, que coincide con $\Phi_6(2)=2^2-2+1$ del primer ejercicio, y $3$ no divide a $q-1=1$.*

Combinado con [[Cuerpos finitos]], el teorema dice que los anillos con división finitos son exactamente los cuerpos $\mathbb{F}_{p^n}$. Por eso no existen "cuaterniones finitos": si se intenta copiar la construcción de $\mathbb{H}$ con coeficientes en $\mathbb{Z}_p$, el resultado siempre tiene divisores de cero.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $\Phi_6(x)$ usando que $x^6-1=\Phi_1\Phi_2\Phi_3\Phi_6$, y comprueba que $\Phi_6(2)$ divide a $\dfrac{2^6-1}{2^2-1}$ y a $\dfrac{2^6-1}{2^3-1}$.
>>[!demostracion]- Solución
>> $\Phi_1\Phi_2\Phi_3=(x-1)(x+1)(x^2+x+1)=(x^2-1)(x^2+x+1)=x^4+x^3-x-1$. Dividiendo, $x^6-1=(x^4+x^3-x-1)(x^2-x+1)$, así que $\Phi_6(x)=x^2-x+1$. Luego $\Phi_6(2)=3$, que divide a $63/3=21$ y a $63/7=9$.

>[!ejercicio] Ejercicio
> Demuestra que todo anillo finito sin divisores de cero, con $1 \neq 0$, es un cuerpo.
>>[!demostracion]- Solución
>> Sea $a \neq 0$. La función $r \mapsto ra$ es inyectiva, porque si $ra=sa$ entonces $(r-s)a=0$ y, como no hay divisores de cero, $r=s$. Como el anillo es finito, es biyectiva, así que existe $b$ con $ba=1$. Luego todo elemento distinto de $0$ tiene inverso por la izquierda, y el argumento del teorema **anillos con división e ideales por la izquierda**, de [[Ideales por un lado]], muestra que es también inverso por la derecha. Así el anillo es un anillo con división finito, y por el teorema de Wedderburn es un cuerpo.

>[!ejercicio] Ejercicio
> Los cuaterniones $\mathbb{H}$ forman un anillo con división que no es conmutativo, y su centro es $\mathbb{R}$. ¿En qué paso falla la demostración del teorema de Wedderburn para $\mathbb{H}$?
>>[!demostracion]- Solución
>> Falla desde el comienzo: la ecuación de clases cuenta los elementos de un grupo finito, y $\mathbb{H}^\times$ es infinito. Tampoco tiene sentido $|D|=q^n$, porque $\mathbb{H}$ es un espacio vectorial de dimensión $4$ sobre su centro $\mathbb{R}$, que es infinito. Toda la demostración es una cuenta de elementos, y por eso necesita la finitud.
