---
description: "La demostración de que todo polinomio complejo no constante tiene una raíz compleja, con el argumento de d'Alembert y Argand: el módulo de un polinomio alcanza un mínimo, y si ese mínimo no fuera cero, se podría bajar un poco más."
---
En [[Polinomios sobre un cuerpo]] vimos que un polinomio de grado $n$ tiene a lo más $n$ raíces en un cuerpo, y en [[Extensiones y grado]], que $x^2+1$ no tiene raíces en $\mathbb{R}$ y para eso hubo que agrandar el cuerpo a $\mathbb{C}$. Uno podría temer que para $x^5-x-1$, o para un polinomio con coeficientes complejos, haya que agrandar $\mathbb{C}$ otra vez. El teorema fundamental del álgebra dice que no: en $\mathbb{C}$ ya están todas las raíces. En este artículo vemos una demostración, que es la que usan la [[Teoría de Galois/index|Teoría de Galois]] y muchas otras secciones de la guía.

A diferencia del resto de la sección, la demostración no es solo algebraica: usa dos hechos del cálculo sobre los números complejos, que repasamos primero (los complejos se presentan desde cero en [[Números complejos]]).

## Repaso de los complejos

- El **módulo** de $z=a+bi$ es $|z|=\sqrt{a^2+b^2}$, la distancia de $z$ a $0$ en el plano. Cumple $|zw|=|z||w|$ y la **desigualdad triangular** $|z+w| \leq |z|+|w|$, de donde también $|z+w| \geq |z|-|w|$.
- **Forma polar.** Todo $z \neq 0$ se escribe $z=r\,e^{i\theta}$ con $r=|z|>0$ y $e^{i\theta}=\cos\theta+i\sin\theta$. Se cumple $e^{i\theta}e^{i\varphi}=e^{i(\theta+\varphi)}$, así que $\big(e^{i\varphi}\big)^k=e^{ik\varphi}$ para todo entero $k$.
- **Mínimos.** Una función continua de una región cerrada y acotada del plano en $\mathbb{R}$ alcanza un valor mínimo. Es el teorema de Weierstrass del cálculo en varias variables, que usamos sin demostrarlo. Un polinomio $f$ define una función continua $z \mapsto f(z)$, y su módulo $z \mapsto |f(z)|$ también es continuo.

## El enunciado

>[!general] Teorema fundamental del álgebra
>>[!teorema] Teorema
>> Todo polinomio $f \in \mathbb{C}[x]$ de grado $n \geq 1$ tiene una raíz en $\mathbb{C}$. En consecuencia, se escribe como
>> $$
>> f=c\,(x-\alpha_1)(x-\alpha_2)\cdots(x-\alpha_n)
>> $$
>> con $c,\alpha_1,\dots,\alpha_n \in \mathbb{C}$.

La segunda frase sale de la primera con el **teorema del factor** de [[Polinomios sobre un cuerpo]]: si $\alpha_1$ es raíz, $f=(x-\alpha_1)\,g$ con $\deg g=n-1$, y si $n-1 \geq 1$, se repite con $g$.

La idea de la demostración es buscar el punto donde $|f(z)|$ es más pequeño. Primero vemos que ese punto existe, y después que ahí $f$ vale $0$, porque si no, se podría encontrar un punto cercano con $|f|$ todavía más pequeño.

## Paso 1: lejos de cero, el polinomio es grande

>[!general] Un polinomio crece
>>[!teorema] Teorema
>> Sea $f=a_nx^n+\cdots+a_1x+a_0$ con $a_n \neq 0$ y $n \geq 1$. Para todo $M>0$ hay un $R>0$ tal que $|f(z)|>M$ cuando $|z|>R$.
>
>>[!demostracion] Demostración
>> Sea $A=|a_0|+|a_1|+\cdots+|a_{n-1}|$. Si $|z| \geq 1$, cada $|a_k z^k| \leq |a_k|\,|z|^{n-1}$ para $k<n$, y por la desigualdad triangular,
>> $$
>> |f(z)| \geq |a_n|\,|z|^n-A\,|z|^{n-1}=|z|^{n-1}\big(|a_n|\,|z|-A\big).
>> $$
>> Si además $|z| \geq \frac{2A}{|a_n|}$, el paréntesis es al menos $\frac{|a_n|\,|z|}{2}$, así que $|f(z)| \geq \frac{|a_n|}{2}|z|^n \geq \frac{|a_n|}{2}|z|$. Basta tomar $R$ mayor que $1$, que $\frac{2A}{|a_n|}$ y que $\frac{2M}{|a_n|}$.

## Paso 2: el mínimo existe

>[!general] El módulo de un polinomio tiene mínimo
>>[!teorema] Teorema
>> Si $f \in \mathbb{C}[x]$ tiene grado $n \geq 1$, hay un $z_0 \in \mathbb{C}$ tal que $|f(z_0)| \leq |f(z)|$ para todo $z \in \mathbb{C}$.
>
>>[!demostracion] Demostración
>> Por **un polinomio crece** con $M=|f(0)|$, hay un $R$ tal que $|f(z)|>|f(0)|$ cuando $|z|>R$. El disco $D=\{z : |z| \leq R\}$ es cerrado y acotado, así que $|f|$ alcanza en $D$ un mínimo en algún $z_0$. Ese mínimo es a lo más $|f(0)|$, porque $0 \in D$. Fuera de $D$, $|f(z)|>|f(0)| \geq |f(z_0)|$. Luego $z_0$ es un mínimo en todo $\mathbb{C}$.

El paso 1 es necesario porque $\mathbb{C}$ no es acotado: una función continua en todo el plano no tiene por qué tener mínimo, como $|e^{z}|$, que se acerca a $0$ sin tocarlo.

## Paso 3: si no es cero, se puede bajar

Este es el centro de la demostración, y se debe a d'Alembert y Argand. La figura muestra la idea con $f(x)=x^3-2x+2$ y $z_0=0$: los valores de $f$ en un círculo pequeño alrededor de $0$ forman una curva que rodea a $f(0)=2$, y algunos de esos valores están más cerca de $0$ que $f(0)$.

![[cuerpos-dalembert.svg|El plano complejo con el origen marcado y el punto f de 0 igual a 2 en el eje real; alrededor de 2 hay una curva casi circular naranja, que son los valores de f en un círculo pequeño alrededor de 0; una flecha va desde 2 hacia el punto de la curva más cercano al origen|520]]

*Los valores de $f(x)=x^3-2x+2$ en el círculo $|z|=0.3$ rodean a $f(0)=2$. El punto marcado es $f(0.3)$, que está más cerca de $0$.*

>[!general] Lema de d'Alembert
>>[!teorema] Teorema
>> Sea $f \in \mathbb{C}[x]$ no constante y $z_0 \in \mathbb{C}$ con $f(z_0) \neq 0$. Entonces hay un $z \in \mathbb{C}$ con $|f(z)|<|f(z_0)|$.
>
>>[!demostracion] Demostración
>> Sea $q(w)=\frac{f(z_0+w)}{f(z_0)}$. Desarrollando las potencias de $z_0+w$, $q$ es un polinomio en $w$ del mismo grado que $f$, con $q(0)=1$. Como no es constante, tiene algún término con $w$, y lo podemos escribir
>> $$
>> q(w)=1+b\,w^k+w^{k+1}h(w),
>> $$
>> donde $b\,w^k$ es el primer término no constante, con $b \neq 0$ y $k \geq 1$, y $h$ es un polinomio, que puede ser $0$. Basta encontrar un $w$ con $|q(w)|<1$.
>>
>> Escribamos $b=|b|\,e^{i\theta}$ y tomemos $w=t\,e^{i\varphi}$ con $t>0$ y $\varphi=\frac{\pi-\theta}{k}$. Entonces
>> $$
>> b\,w^k=|b|\,e^{i\theta}\,t^k e^{i(\pi-\theta)}=|b|\,t^k e^{i\pi}=-|b|\,t^k,
>> $$
>> que es un número real negativo: la dirección de $w$ se eligió para que el término $b\,w^k$ apunte hacia $0$. Sea $C$ el máximo de $|h|$ en el disco $|w| \leq 1$, que existe porque $|h|$ es continua. Si $0<t \leq 1$ y $|b|\,t^k<1$,
>> $$
>> |q(w)| \leq \big|1-|b|\,t^k\big|+t^{k+1}C=1-|b|\,t^k+t^{k+1}C=1-t^k\big(|b|-t\,C\big).
>> $$
>> Si además $t\,C<|b|$, el paréntesis es positivo y $|q(w)|<1$. Esas tres condiciones sobre $t$ se cumplen para todo $t>0$ suficientemente pequeño. Así, $z=z_0+w$ cumple $|f(z)|=|f(z_0)|\,|q(w)|<|f(z_0)|$.

La idea es que, muy cerca de $w=0$, el polinomio $q(w)$ se parece a $1+b\,w^k$: los términos de grado mayor que $k$ son mucho más pequeños. Por ejemplo, con $t=0{,}01$, se tiene $t^k=10^{-2k}$ y $t^{k+1}=10^{-2k-2}$, cien veces menos. Y $1+b\,w^k$ se puede hacer menor que $1$ en módulo eligiendo bien la dirección de $w$, porque al girar $w$ en un ángulo $\varphi$, el número $w^k$ gira en $k\varphi$, y así $b\,w^k$ apunta hacia donde uno quiera.

Veamos la demostración con el polinomio de la figura, $f(x)=x^3-2x+2$ y $z_0=0$. Ahí $q(w)=\frac{f(w)}{2}=1-w+\frac{1}{2}w^3$, así que $b=-1$, $k=1$ y $h(w)=\frac{1}{2}w$. Como $b=e^{i\pi}$, se tiene $\theta=\pi$ y $\varphi=\frac{\pi-\pi}{1}=0$: hay que moverse en la dirección real positiva. Con $t=0{,}3$, $f(0{,}3)=0{,}027-0{,}6+2=1{,}427$, que es menor que $f(0)=2$, como muestra la figura.

## La demostración

>[!general] Demostración del teorema fundamental
>>[!teorema] Teorema
>> Todo polinomio complejo no constante tiene una raíz compleja.
>
>>[!demostracion] Demostración
>> Por **el módulo de un polinomio tiene mínimo**, hay un $z_0$ donde $|f|$ es mínimo. Si $f(z_0) \neq 0$, por el **lema de d'Alembert** habría un $z$ con $|f(z)|<|f(z_0)|$, lo que contradice que $|f(z_0)|$ sea el mínimo. Luego $f(z_0)=0$.

La demostración dice que hay una raíz, pero no dice dónde está ni da una fórmula para encontrarla. Eso no es un defecto de la demostración: por [[Resolubilidad por radicales]], para grado $5$ o más no hay fórmula con raíces que sirva para todos los polinomios.

## Consecuencias

En el lenguaje de la sección, el teorema dice que $\mathbb{C}$ es **algebraicamente cerrado**: todo polinomio no constante de $\mathbb{C}[x]$ tiene una raíz en $\mathbb{C}$. De ahí:
- Los polinomios irreducibles de $\mathbb{C}[x]$ son los de grado $1$, porque un polinomio de grado $n \geq 2$ tiene una raíz $\alpha$ y por lo tanto el factor $x-\alpha$.
- $\mathbb{C}$ no tiene extensiones algebraicas propias: si $\alpha$ es algebraico sobre $\mathbb{C}$, su polinomio mínimo es irreducible, así que tiene grado $1$, y $\alpha \in \mathbb{C}$.
- Sobre $\mathbb{R}$, los irreducibles tienen grado $1$ o $2$, como vemos en [[Polinomios con coeficientes reales]].

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Dónde falla la demostración para $\mathbb{R}$? Es decir, para $f(x)=x^2+1$ como función de $\mathbb{R}$ en $\mathbb{R}$, ¿por qué no se puede bajar desde el mínimo?
>>[!demostracion]- Solución
>> El mínimo de $x^2+1$ en $\mathbb{R}$ está en $x_0=0$, con valor $1$. Ahí $q(w)=1+w^2$, con $b=1$ y $k=2$. Para que $b\,w^2$ sea negativo, $w$ tiene que ser un múltiplo de $e^{i\pi/2}=i$, que no es real. En $\mathbb{R}$ solo se puede mover $w$ en dos direcciones, y en ninguna de ellas $w^2$ es negativo. El paso 3 necesita poder elegir cualquier dirección, y eso solo lo da $\mathbb{C}$.

>[!ejercicio] Ejercicio
> Para $f(x)=x^2+2x+5$, encuentra un $z$ con $|f(z)|<|f(0)|=5$ siguiendo la demostración del **lema de d'Alembert**.
>>[!demostracion]- Solución
>> $q(w)=\frac{f(w)}{5}=1+\frac{2}{5}w+\frac{1}{5}w^2$, así que $b=\frac{2}{5}$, $k=1$ y $\theta=0$. La dirección es $\varphi=\pi$, es decir, $w=-t$. Con $t=1$: $f(-1)=1-2+5=4$, y $|4|<5$. Siguiendo la misma idea desde $-1$, se llega cerca de las raíces $-1 \pm 2i$.

>[!ejercicio] Ejercicio
> Demuestra que toda matriz cuadrada $A$ de tamaño $n \geq 1$ con coeficientes complejos tiene un valor propio, es decir, un $\lambda \in \mathbb{C}$ y un vector $v \neq 0$ con $A\,v=\lambda\,v$. ¿Por qué falla para matrices reales y valores propios reales?
>>[!demostracion]- Solución
>> El polinomio característico $p(x)=\det(x\,I-A)$ tiene grado $n \geq 1$, así que tiene una raíz $\lambda \in \mathbb{C}$. Entonces $\det(\lambda I-A)=0$, la matriz $\lambda I-A$ no es invertible, y hay un $v \neq 0$ con $(\lambda I-A)\,v=0$. Para matrices reales falla porque el polinomio característico puede no tener raíces reales: la rotación de un cuarto de vuelta del plano, $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, tiene polinomio característico $x^2+1$, y ninguna dirección del plano queda fija.
