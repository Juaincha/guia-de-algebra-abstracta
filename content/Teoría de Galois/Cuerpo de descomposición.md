---
description: "El cuerpo de descomposición de un polinomio, que se obtiene agregando todas sus raíces, su grado, los ejemplos de x²-2, x³-2 y x^p-1, y por qué un polinomio irreducible no tiene raíces repetidas."
---
En [[Automorfismos de cuerpos]] vimos que $\mathbb{Q}(\sqrt[3]{2})$ no tiene automorfismos además de la identidad, porque le faltan las otras dos raíces de $x^3-2$. La solución es trabajar con el cuerpo que contiene a todas las raíces del polinomio. Los cuerpos son subcuerpos de $\mathbb{C}$.

## Definición

Sea $K$ un cuerpo y sea $f \in K[x]$ de grado $n \geq 1$. Por el **teorema fundamental del álgebra**, $f=c(x-\alpha_1)\cdots(x-\alpha_n)$ con $\alpha_1,\dots,\alpha_n \in \mathbb{C}$.

>[!definicion] Definición
> El **cuerpo de descomposición** de $f$ sobre $K$ es $K(\alpha_1,\dots,\alpha_n)$, el subcuerpo más pequeño de $\mathbb{C}$ que contiene a $K$ y a todas las raíces de $f$.

Es el cuerpo más pequeño donde $f$ se descompone en factores de grado $1$, y está generado por esas raíces.

>[!general] El cuerpo de descomposición es una extensión finita
>>[!teorema] Teorema
>> Si $f$ tiene grado $n$ y $L$ es su cuerpo de descomposición sobre $K$, entonces $[L:K] \leq n!$.
>
>>[!demostracion] Demostración
>> Sea $K_i=K(\alpha_1,\dots,\alpha_i)$, de modo que $K_0=K$, $K_n=L$ y $K_i=K_{i-1}(\alpha_i)$. Sobre $K_{i-1}$, el polinomio $f$ ya tiene las raíces $\alpha_1,\dots,\alpha_{i-1}$, así que, por el **teorema del factor**, $f=(x-\alpha_1)\cdots(x-\alpha_{i-1})·g_i$ con $g_i \in K_{i-1}[x]$ de grado $n-i+1$, y $\alpha_i$ es raíz de $g_i$. Luego el grado de $\alpha_i$ sobre $K_{i-1}$ es a lo más $n-i+1$, y por la [[Ley de la torre]], $[L:K] \leq n(n-1)\cdots 1=n!$.

La cota $n!$ es la peor situación posible: en cada paso, la raíz nueva tiene el mayor grado que se le permite. Muchas veces el grado es mucho menor, porque una raíz ya agregada obliga a otras. Para $f=(x^2-2)(x^2-3)$, con las raíces en el orden $\sqrt{2},-\sqrt{2},\sqrt{3},-\sqrt{3}$, los pasos de la demostración tienen grados
$$
[K_1:K_0]=2, \qquad [K_2:K_1]=1, \qquad [K_3:K_2]=2, \qquad [K_4:K_3]=1,
$$
porque $-\sqrt{2}$ ya está en $\mathbb{Q}(\sqrt{2})$ y $-\sqrt{3}$ ya está en $\mathbb{Q}(\sqrt{2},\sqrt{3})$. El grado total es $4$, muy lejos de $4!=24$. En los ejemplos que siguen se ven los dos extremos.

## Ejemplos

**$x^2-2$ sobre $\mathbb{Q}$.** Las raíces son $\pm\sqrt{2}$, y el cuerpo de descomposición es $\mathbb{Q}(\sqrt{2},-\sqrt{2})=\mathbb{Q}(\sqrt{2})$, de grado $2$.

**$(x^2-2)(x^2-3)$ sobre $\mathbb{Q}$.** El cuerpo de descomposición es $\mathbb{Q}(\sqrt{2},\sqrt{3})$, que en [[Ley de la torre]] vimos que tiene grado $4$.

**$x^3-2$ sobre $\mathbb{Q}$.** Sea $\omega=\frac{-1+i\sqrt{3}}{2}=e^{2\pi i/3}$, que cumple $\omega^3=1$ y $\omega^2+\omega+1=0$. Las raíces de $x^3-2$ son $\sqrt[3]{2}$, $\sqrt[3]{2}\,\omega$ y $\sqrt[3]{2}\,\omega^2$, porque el cubo de cada una es $2$.

![[galois-raices-x3-menos-2.svg|El plano complejo con una circunferencia de radio raíz cúbica de 2 y tres puntos sobre ella separados por ángulos de 120 grados: la raíz real sobre el eje positivo y dos raíces complejas conjugadas|420]]

*Las tres raíces de $x^3-2$ están en una circunferencia de radio $\sqrt[3]{2}$, separadas por ángulos de $120°$. Multiplicar por $\omega$ las gira $120°$.*

El cuerpo de descomposición $L$ contiene a $\sqrt[3]{2}$ y a $\omega=\frac{\sqrt[3]{2}\,\omega}{\sqrt[3]{2}}$, y recíprocamente $\mathbb{Q}(\sqrt[3]{2},\omega)$ contiene a las tres raíces. Luego $L=\mathbb{Q}(\sqrt[3]{2},\omega)$. Para su grado, $[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3$, por [[Elementos algebraicos y polinomio mínimo]]. Como $\omega$ no es real, $\omega \notin \mathbb{Q}(\sqrt[3]{2}) \subseteq \mathbb{R}$, así que su grado sobre $\mathbb{Q}(\sqrt[3]{2})$ es $2$: es raíz de $x^2+x+1$ y no es de grado $1$. Por la **ley de la torre**,

$$
[\mathbb{Q}(\sqrt[3]{2},\omega):\mathbb{Q}]=2·3=6=3!.
$$

**$x^p-1$ sobre $\mathbb{Q}$, con $p$ primo.** Sea $\zeta=e^{2\pi i/p}$. Las raíces de $x^p-1$ son $1,\zeta,\zeta^2,\dots,\zeta^{p-1}$, las **raíces $p$-ésimas de la unidad**: cada una cumple $(\zeta^k)^p=(\zeta^p)^k=1$, y son $p$ números distintos, repartidos en la circunferencia de radio $1$ a ángulos de $\frac{360°}{p}$, así que son todas las raíces. Por lo tanto el cuerpo de descomposición es $\mathbb{Q}(\zeta)$. Como $x^p-1=(x-1)(x^{p-1}+\cdots+x+1)$ y el segundo factor es irreducible en $\mathbb{Q}[x]$, como se ve con el **criterio de Eisenstein** en un ejercicio de [[Polinomios irreducibles]] para $p=5$, y para todo $p$ en **el ciclotómico de un primo es irreducible**, de [[Extensiones ciclotómicas]], el grado es $[\mathbb{Q}(\zeta):\mathbb{Q}]=p-1$.

## Raíces simples

Que las raíces de un polinomio irreducible sean distintas es lo que hace que la cuenta de [[Homomorfismos hacia los complejos]] funcione. Para demostrarlo usamos la derivada.

>[!definicion] Definición
> La **derivada** de $f=c_0+c_1x+\cdots+c_nx^n$ es $f'=c_1+2c_2x+\cdots+nc_nx^{n-1}$.

Es la derivada de siempre, definida con los coeficientes, sin límites. Cumple $(f+g)'=f'+g'$ y la **regla del producto** $(fg)'=f'g+fg'$: por linealidad, basta verificarla para $f=x^i$ y $g=x^j$, donde ambos lados dan $(i+j)x^{i+j-1}$.

>[!general] Los irreducibles no tienen raíces repetidas
>>[!teorema] Teorema
>> Sea $m \in K[x]$ irreducible. Luego las raíces de $m$ en $\mathbb{C}$ son todas distintas.
>
>>[!demostracion] Demostración
>> Supongamos que $\alpha$ es una raíz repetida, es decir, $m=(x-\alpha)^2g$ con $g \in \mathbb{C}[x]$. Por la regla del producto, $m'=(x-\alpha)\big(2g+(x-\alpha)g'\big)$, así que $m'(\alpha)=0$. Podemos suponer $m$ mónico; como es irreducible y tiene raíz $\alpha$, es el polinomio mínimo de $\alpha$ sobre $K$, así que divide a todo polinomio de $K[x]$ con raíz $\alpha$, y en particular a $m' \in K[x]$. Pero si $\deg m=n \geq 1$, el coeficiente de $x^{n-1}$ en $m'$ es $n \neq 0$, porque estamos en $\mathbb{C}$, así que $m' \neq 0$ y $\deg m'=n-1<n$. Un polinomio de grado $n$ no divide a uno no nulo de grado menor, una contradicción.

En característica $p$ esto puede fallar, porque $n$ puede ser $0$ en el cuerpo: es una de las complicaciones que evitamos trabajando dentro de $\mathbb{C}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra el cuerpo de descomposición de $x^4-2$ sobre $\mathbb{Q}$ y su grado.
>>[!demostracion]- Solución
>> Las raíces son $\pm\sqrt[4]{2}$ y $\pm i\sqrt[4]{2}$. El cuerpo de descomposición contiene a $\sqrt[4]{2}$ y a $i=\frac{i\sqrt[4]{2}}{\sqrt[4]{2}}$, y $\mathbb{Q}(\sqrt[4]{2},i)$ contiene a las cuatro raíces, así que es $\mathbb{Q}(\sqrt[4]{2},i)$. Por el criterio de Eisenstein con $p=2$, $x^4-2$ es irreducible, así que $[\mathbb{Q}(\sqrt[4]{2}):\mathbb{Q}]=4$. Como $i$ no es real, su grado sobre $\mathbb{Q}(\sqrt[4]{2}) \subseteq \mathbb{R}$ es $2$. Por la **ley de la torre**, el grado es $8$.

>[!ejercicio] Ejercicio
> Demuestra que el cuerpo de descomposición de $x^2+x+1$ sobre $\mathbb{Q}$ es $\mathbb{Q}(\sqrt{-3})=\mathbb{Q}(i\sqrt{3})$.
>>[!demostracion]- Solución
>> Por la fórmula de la ecuación cuadrática, las raíces son $\frac{-1 \pm i\sqrt{3}}{2}$, es decir, $\omega$ y $\omega^2$. Ambas están en $\mathbb{Q}(i\sqrt{3})$, y recíprocamente $i\sqrt{3}=2\omega+1$ está en $\mathbb{Q}(\omega)$. Luego el cuerpo de descomposición es $\mathbb{Q}(i\sqrt{3})$.

>[!ejercicio] Ejercicio
> Usa la derivada para demostrar que $x^3-3x+2$ tiene una raíz repetida, y encuéntrala.
>>[!demostracion]- Solución
>> La derivada es $3x^2-3$, con raíces $\pm 1$. Evaluando, $1-3+2=0$, así que $1$ es raíz del polinomio y de su derivada. Efectivamente, $x^3-3x+2=(x-1)^2(x+2)$. Por el teorema, el polinomio no es irreducible, como se ve en la factorización.
