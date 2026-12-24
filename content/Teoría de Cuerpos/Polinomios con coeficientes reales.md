---
description: "Qué dice el teorema fundamental del álgebra sobre los polinomios con coeficientes reales: sus raíces no reales vienen en pares conjugados, los irreducibles de R[x] tienen grado 1 o 2, todo polinomio real se factoriza en factores de grado 1 y 2, y los de grado impar tienen una raíz real."
---
En [[Teorema fundamental del álgebra]] vimos que todo polinomio complejo se factoriza en factores de grado $1$. Un polinomio con coeficientes reales también es complejo, así que se factoriza así en $\mathbb{C}[x]$, pero sus raíces pueden no ser reales, como las de $x^2+1$. En este artículo vemos qué queda de esa factorización si uno se quiere quedar en $\mathbb{R}[x]$: las raíces no reales vienen de a pares, y cada par da un factor real de grado $2$.

## Repaso

- El **conjugado** de $z=a+bi$ es $\bar{z}=a-bi$. Cumple $\overline{z+w}=\bar{z}+\bar{w}$, $\overline{zw}=\bar{z}\,\bar{w}$, y $\bar{z}=z$ si y solo si $z$ es real.
- $z+\bar{z}=2a$ y $z\bar{z}=a^2+b^2=|z|^2$ son reales.
- Por el **teorema fundamental del álgebra**, todo $f \in \mathbb{C}[x]$ de grado $n \geq 1$ es $c\,(x-\alpha_1)\cdots(x-\alpha_n)$ con $c,\alpha_i \in \mathbb{C}$.

## Las raíces vienen en pares

>[!general] Raíces conjugadas
>>[!teorema] Teorema
>> Sea $f \in \mathbb{R}[x]$. Si $\alpha \in \mathbb{C}$ es raíz de $f$, también lo es $\bar{\alpha}$.
>
>>[!demostracion] Demostración
>> Sea $f=a_nx^n+\cdots+a_0$ con $a_i \in \mathbb{R}$. Como la conjugación respeta sumas y productos, y $\bar{a}_i=a_i$,
>> $$
>> f(\bar{\alpha})=a_n\bar{\alpha}^n+\cdots+a_0=\overline{a_n\alpha^n+\cdots+a_0}=\overline{f(\alpha)}=\bar{0}=0.
>> $$

En el lenguaje de [[Subcuerpos y homomorfismos de cuerpos]], la conjugación es un homomorfismo de $\mathbb{C}$ en sí mismo que deja fijos a los reales, y por eso lleva raíces de polinomios reales en raíces del mismo polinomio. Es la misma idea que da origen a la [[Teoría de Galois/index|Teoría de Galois]].

![[cuerpos-raices-conjugadas.svg|El plano complejo con las cinco raíces de x a la quinta menos x menos 1: una sobre el eje real, cerca de 1,17, y dos pares de puntos simétricos respecto del eje real, unidos por líneas punteadas verticales|440]]

*Las raíces de $x^5-x-1$. Una es real, y las otras cuatro forman dos pares de conjugados, simétricos respecto del eje real.*

Las raíces de un polinomio real se reflejan en el eje real: las que están arriba tienen su espejo abajo. En particular, la cantidad de raíces no reales es par.

## Los irreducibles de R[x]

Un par de raíces conjugadas da un factor real. Si $\alpha=a+bi$ con $b \neq 0$,
$$
(x-\alpha)(x-\bar{\alpha})=x^2-(\alpha+\bar{\alpha})\,x+\alpha\bar{\alpha}=x^2-2a\,x+(a^2+b^2),
$$
que tiene coeficientes reales y discriminante $4a^2-4(a^2+b^2)=-4b^2<0$.

>[!general] Irreducibles reales
>>[!teorema] Teorema
>> Los polinomios irreducibles de $\mathbb{R}[x]$ son los de grado $1$ y los de grado $2$ con discriminante negativo, es decir, los $ax^2+bx+c$ con $b^2-4ac<0$.
>
>>[!demostracion] Demostración
>> Los de grado $1$ son irreducibles siempre. Uno de grado $2$ sin raíces reales es irreducible, porque una factorización en $\mathbb{R}[x]$ tendría un factor de grado $1$, que da una raíz real, y por la fórmula de la ecuación de segundo grado, no tiene raíces reales justo cuando el discriminante es negativo.
>>
>> Falta ver que un $f \in \mathbb{R}[x]$ de grado $n \geq 3$ no es irreducible. Por el teorema fundamental del álgebra, tiene una raíz $\alpha \in \mathbb{C}$. Si $\alpha$ es real, $x-\alpha$ divide a $f$ en $\mathbb{R}[x]$, por el **teorema del factor**. Si no, $\bar{\alpha} \neq \alpha$ también es raíz, por **raíces conjugadas**, y $p=(x-\alpha)(x-\bar{\alpha})$ es real de grado $2$. Dividiendo $f$ por $p$ en $\mathbb{R}[x]$, por la **división con resto** de [[Polinomios sobre un cuerpo]], $f=p\,g+r$ con $\deg r \leq 1$. Evaluando en $\alpha$ y $\bar{\alpha}$, $r(\alpha)=r(\bar{\alpha})=0$, y un polinomio de grado a lo más $1$ con dos raíces distintas es $0$. Así, $p$ divide a $f$ con un cociente de grado $n-2 \geq 1$, y $f$ no es irreducible.

>[!general] Factorización real
>>[!teorema] Teorema
>> Todo polinomio no constante de $\mathbb{R}[x]$ es un producto de un número real por polinomios mónicos de grado $1$ y de grado $2$ con discriminante negativo.
>
>>[!demostracion] Demostración
>> Por inducción en el grado: si $f$ no es irreducible, por **irreducibles reales** se parte en factores de grado menor, y se sigue con cada uno.

**Ejemplos.**
- $x^3-1=(x-1)(x^2+x+1)$. El segundo factor tiene discriminante $-3$, y sus raíces son las raíces cúbicas de la unidad no reales.
- $x^3-2$ tiene la raíz real $a=\sqrt[3]{2}$, y dividiendo por $x-a$, o usando $x^3-a^3=(x-a)(x^2+ax+a^2)$,
$$
x^3-2=\big(x-\sqrt[3]{2}\big)\big(x^2+\sqrt[3]{2}\,x+\sqrt[3]{4}\big).
$$
El segundo factor tiene discriminante $a^2-4a^2=-3a^2<0$, así que es irreducible en $\mathbb{R}[x]$; sus raíces son los dos números complejos $\sqrt[3]{2}\,e^{\pm 2\pi i/3}$, conjugados entre sí. En $\mathbb{Q}[x]$, en cambio, $x^3-2$ no se factoriza, como vimos en [[Elementos algebraicos y polinomio mínimo]]: la factorización depende del cuerpo.
- $x^4+1$ no tiene raíces reales, pero no es irreducible en $\mathbb{R}[x]$: sus raíces son $\frac{\pm 1 \pm i}{\sqrt{2}}$, y agrupando los pares conjugados,
$$
x^4+1=\big(x^2+\sqrt{2}\,x+1\big)\big(x^2-\sqrt{2}\,x+1\big).
$$
En $\mathbb{Q}[x]$, en cambio, $x^4+1$ es irreducible: los factores reales tienen el coeficiente $\sqrt{2}$, que no es racional.

## El grado impar

>[!general] Grado impar
>>[!teorema] Teorema
>> Todo polinomio de $\mathbb{R}[x]$ de grado impar tiene al menos una raíz real.
>
>>[!demostracion] Demostración
>> Por **factorización real**, el grado de $f$ es la suma de los grados de sus factores, que son $1$ o $2$. Si todos fueran de grado $2$, el grado sería par. Luego hay un factor $x-a$ de grado $1$, y $a$ es una raíz real.

Este teorema también se puede ver con el teorema del valor intermedio del cálculo: si $f$ tiene grado impar y coeficiente principal positivo, $f(x)$ es muy negativo para $x$ muy negativo y muy positivo para $x$ muy positivo, así que en algún punto vale $0$. Las dos demostraciones son distintas: una usa el teorema fundamental del álgebra, y la otra, la continuidad.

## Ejercicios

>[!ejercicio] Ejercicio
> Factoriza $x^4-1$ y $x^6-1$ en $\mathbb{R}[x]$.
>>[!demostracion]- Solución
>> $x^4-1=(x-1)(x+1)(x^2+1)$. Para $x^6-1$, las raíces son las sextas de la unidad: $\pm 1$, $\frac{1 \pm \sqrt{3}\,i}{2}$ y $\frac{-1 \pm \sqrt{3}\,i}{2}$. Agrupando los pares,
>> $$
>> x^6-1=(x-1)(x+1)(x^2-x+1)(x^2+x+1).
>> $$

>[!ejercicio] Ejercicio
> Demuestra que si $f \in \mathbb{R}[x]$ y $\alpha$ es una raíz no real de multiplicidad $m$, entonces $\bar{\alpha}$ también tiene multiplicidad $m$.
>>[!demostracion]- Solución
>> Sea $p=(x-\alpha)(x-\bar{\alpha}) \in \mathbb{R}[x]$. Por **irreducibles reales**, si $\alpha$ es raíz, $p$ divide a $f$, así que $f=p\,g$ con $g \in \mathbb{R}[x]$ y las multiplicidades de $\alpha$ y $\bar{\alpha}$ en $g$ son una menos que en $f$. Repitiendo mientras $\alpha$ sea raíz, se obtiene $f=p^m h$ con $h(\alpha) \neq 0$, y por **raíces conjugadas** aplicada a $h$, $h(\bar{\alpha}) \neq 0$. Luego las dos raíces tienen multiplicidad $m$.

>[!ejercicio] Ejercicio
> Un polinomio real de grado $5$ tiene las raíces $2$, $i$ y $1+i$. ¿Cuáles son las otras dos? Escribe el polinomio mónico.
>>[!demostracion]- Solución
>> Por **raíces conjugadas**, también $-i$ y $1-i$ son raíces, y con eso son cinco. El polinomio mónico es
>> $$
>> (x-2)(x^2+1)(x^2-2x+2).
>> $$
