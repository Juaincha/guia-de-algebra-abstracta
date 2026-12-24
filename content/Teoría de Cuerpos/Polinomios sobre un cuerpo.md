---
description: "Resumen autocontenido de lo que la teoría de cuerpos usa de los polinomios: grado, división con resto, raíces, polinomios irreducibles con el criterio para grados 2 y 3, y la combinación que da 1 cuando un irreducible no divide a otro polinomio."
---
Los polinomios con coeficientes en un cuerpo se comportan como los enteros: se pueden dividir con resto, y eso dice mucho sobre sus raíces y sus factores. Hay más detalles en [[Anillos de polinomios]] y en [[Polinomios irreducibles]]. En todo el artículo, $K$ es un cuerpo, como en [[Definición de cuerpo]].

## Polinomios y grado

>[!definicion] Definición
> Un **polinomio** con coeficientes en $K$ es una expresión $f=a_0+a_1x+\cdots+a_nx^n$ con $a_i \in K$. El conjunto de los polinomios se denota $K[x]$. Si $a_n \neq 0$, $f$ tiene **grado** $\deg f=n$ y **coeficiente principal** $a_n$. Si $a_n=1$, $f$ es **mónico**. El polinomio $0$ no tiene grado.

Los polinomios se suman coeficiente a coeficiente y se multiplican distribuyendo, con $x^i·x^j=x^{i+j}$. Para $c \in K$, $f(c)$ es el elemento de $K$ que resulta de reemplazar $x$ por $c$, y se cumple $(f+g)(c)=f(c)+g(c)$ y $(f·g)(c)=f(c)·g(c)$.

>[!general] Grado de un producto
>>[!teorema] Teorema
>> Si $f,g \neq 0$, entonces $\deg(f·g)=\deg f+\deg g$. En particular, $f·g \neq 0$.
>
>>[!demostracion] Demostración
>> Si $a_n$ y $b_m$ son los coeficientes principales, el término de mayor grado de $f·g$ es $a_nb_mx^{n+m}$, y $a_nb_m \neq 0$ por **no hay divisores de cero**.

## División con resto

>[!general] División con resto
>>[!teorema] Teorema
>> Sean $f,g \in K[x]$ con $g \neq 0$. Luego existen $q,r \in K[x]$ con $f=q·g+r$, donde $r=0$ o $\deg r<\deg g$.
>
>>[!demostracion] Demostración
>> Si $f=0$ o $\deg f<\deg g$, basta $q=0$ y $r=f$. Si no, por inducción fuerte sobre $\deg f=n \geq m=\deg g$: con $a_n$ y $b_m$ los coeficientes principales, el polinomio $f_1=f-a_nb_m^{-1}x^{n-m}g$ es $0$ o tiene grado menor que $n$, porque se cancela el término $a_nx^n$. Por la hipótesis de inducción, $f_1=q_1g+r$ con $r=0$ o $\deg r<m$, y entonces $f=(a_nb_m^{-1}x^{n-m}+q_1)g+r$.

Aquí se usa que $b_m$ tiene inverso, que es justo lo que da un cuerpo. Es el algoritmo de la división larga de polinomios. Por ejemplo, para dividir $f=x^2+1$ por $g=2x+1$ en $\mathbb{Q}[x]$, el primer paso resta $\frac{1}{2}x·g=x^2+\frac{1}{2}x$ y deja $-\frac{1}{2}x+1$; el segundo resta $-\frac{1}{4}·g=-\frac{1}{2}x-\frac{1}{4}$ y deja $\frac{5}{4}$, de grado $0<1$. Luego

$$
x^2+1=\left(\tfrac{1}{2}x-\tfrac{1}{4}\right)(2x+1)+\tfrac{5}{4}.
$$

En $\mathbb{Z}[x]$ esta división no se puede hacer: para cancelar el $x^2$ hace falta multiplicar $2x+1$ por $\frac{1}{2}x$, y $\frac{1}{2}$ no es entero. Por eso la teoría de esta sección trabaja con coeficientes en un cuerpo.

>[!general] Unicidad del cociente y el resto
>>[!teorema] Teorema
>> En la **división con resto**, el cociente $q$ y el resto $r$ son únicos.
>
>>[!demostracion] Demostración
>> Sean $f=q·g+r=q'·g+r'$, con $r$ y $r'$ iguales a $0$ o de grado menor que $\deg g$. Restando, $(q-q')·g=r'-r$. Si fuera $q \neq q'$, por el **grado de un producto**, el lado izquierdo sería distinto de $0$ y de grado $\deg(q-q')+\deg g \geq \deg g$, mientras que el lado derecho es $0$ o tiene grado menor que $\deg g$. Luego $q=q'$, y entonces $r'-r=0$.

Gracias a la unicidad podemos hablar de **el** resto de dividir $f$ por $g$, cosa que usaremos en [[Cuerpos finitos]] para construir cuerpos nuevos.

## Raíces

>[!general] Teorema del factor
>>[!teorema] Teorema
>> Sean $f \in K[x]$ y $c \in K$. Luego $f(c)=0$ si y solo si $f=(x-c)·q$ para algún $q \in K[x]$.
>
>>[!demostracion] Demostración
>> Por la **división con resto**, $f=(x-c)q+r$ con $r$ constante. Evaluando en $c$, $r=f(c)$. Luego $f(c)=0$ si y solo si $f=(x-c)q$.

>[!general] Cantidad de raíces
>>[!teorema] Teorema
>> Un polinomio de grado $n$ tiene a lo más $n$ raíces en $K$.
>
>>[!demostracion] Demostración
>> Por inducción sobre $n$. Un polinomio de grado $0$ es una constante no nula y no tiene raíces. Si $f$ tiene grado $n \geq 1$ y una raíz $c$, por el **teorema del factor**, $f=(x-c)q$ con $\deg q=n-1$. Si $f(d)=0$, entonces $(d-c)q(d)=0$, así que $d=c$ o $d$ es raíz de $q$, que por inducción tiene a lo más $n-1$ raíces.

La hipótesis de que $K$ sea un cuerpo es necesaria. En $\mathbb{Z}_8$, que no es un cuerpo, el polinomio $x^2-1$, de grado $2$, tiene cuatro raíces: $[1]$, $[3]$, $[5]$ y $[7]$, porque $1$, $9$, $25$ y $49$ dejan resto $1$ al dividirlos por $8$. La demostración falla en el paso $(d-c)\,q(d)=0$: por ejemplo, $(3-1)·(3+1)=8 \equiv 0$ con ningún factor igual a $[0]$, así que en $\mathbb{Z}_8$ no se puede concluir que uno de los factores sea $0$.

## Polinomios irreducibles

>[!definicion] Definición
> Un polinomio $f \in K[x]$ de grado al menos $1$ es **irreducible** si no se puede escribir como $f=g·h$ con $\deg g \geq 1$ y $\deg h \geq 1$.

Que un polinomio sea irreducible depende del cuerpo: $x^2-2$ es irreducible en $\mathbb{Q}[x]$ pero en $\mathbb{R}[x]$ se factoriza como $(x-\sqrt{2})(x+\sqrt{2})$.

>[!general] Criterio de las raíces
>>[!teorema] Teorema
>> Un polinomio de grado $2$ o $3$ es irreducible si y solo si no tiene raíces en $K$.
>
>>[!demostracion] Demostración
>> Si tiene una raíz $c$, por el **teorema del factor** tiene el factor $x-c$, de grado $1$, y el otro factor tiene grado al menos $1$. Si se factoriza como $g·h$ con grados al menos $1$, como los grados suman $2$ o $3$, uno de los factores tiene grado $1$, es decir, es $ax+b$ con $a \neq 0$, y $-a^{-1}b$ es raíz.

Desde grado $4$ el criterio falla, como muestra $x^4+4=(x^2+2x+2)(x^2-2x+2)$, que no tiene raíces reales. En [[Polinomios irreducibles]] hay criterios más fuertes, como el de Eisenstein.

## La combinación que da uno

En $\mathbb{Z}$, si un primo $p$ no divide a $a$, existen enteros con $u·a+v·p=1$: es la **identidad de Bézout**. Con los polinomios irreducibles pasa lo mismo.

>[!general] La combinación que da uno
>>[!teorema] Teorema
>> Sea $m \in K[x]$ irreducible y sea $g \in K[x]$ un polinomio que $m$ no divide. Luego existen $u,v \in K[x]$ con $u·g+v·m=1$.
>
>>[!demostracion] Demostración
>> Sea $S=\{u·g+v·m \mid u,v \in K[x]\}$. Contiene a $m \neq 0$, así que podemos tomar $d \in S$ distinto de $0$ de grado lo más pequeño posible. Por la **división con resto**, $m=q·d+r$ con $r=0$ o $\deg r<\deg d$. Como $d \in S$, $r=m-q·d$ también es de la forma $u·g+v·m$, así que está en $S$, y por la minimalidad de $\deg d$, $r=0$. Luego $d$ divide a $m$. Del mismo modo, dividiendo $g=q'·d+r'$, el resto $r'=g-q'·d$ está en $S$ y tiene grado menor que $\deg d$ si no es $0$, así que $r'=0$ y $d$ divide a $g$. Como $m$ es irreducible y $m=q·d$, $d$ tiene grado $0$ o $q$ tiene grado $0$. Si $q$ fuera una constante, $d=q^{-1}m$, y como $d \mid g$, también $m \mid g$, lo cual contradice la hipótesis. Luego $d$ es una constante $c \neq 0$, y multiplicando la combinación que da $d$ por $c^{-1}$, se obtiene $u·g+v·m=1$.

Por ejemplo, en $\mathbb{Q}[x]$, con $m=x^2-2$ y $g=x+1$, que $m$ no divide: dividiendo, $x^2-2=(x-1)(x+1)-1$, así que $(x-1)·g-1·m=1$.

## Ejercicios

>[!ejercicio] Ejercicio
> Divide $x^3+2x+1$ por $x^2+1$ en $\mathbb{Q}[x]$.
>>[!demostracion]- Solución
>> Restando $x·(x^2+1)=x^3+x$, queda $x+1$, que tiene grado menor que $2$. Luego $x^3+2x+1=x·(x^2+1)+(x+1)$.

>[!ejercicio] Ejercicio
> Decide si $x^3+x+1$ es irreducible en $\mathbb{Z}_2[x]$ y en $\mathbb{Z}_3[x]$.
>>[!demostracion]- Solución
>> En $\mathbb{Z}_2$: $0+0+1=1$ y $1+1+1=1$, así que no tiene raíces, y por el **criterio de las raíces** es irreducible. En $\mathbb{Z}_3$: con $x=1$, $1+1+1=3 \equiv 0$, así que $[1]$ es raíz y no es irreducible: $x^3+x+1=(x-[1])(x^2+x+[2])$.

>[!ejercicio] Ejercicio
> En $\mathbb{Q}[x]$, encuentra $u,v$ con $u·(x^2+x)+v·(x^2+1)=1$, sabiendo que $x^2+1$ es irreducible en $\mathbb{Q}[x]$.
>>[!demostracion]- Solución
>> Dividiendo, $x^2+x=1·(x^2+1)+(x-1)$, y luego $x^2+1=(x+1)(x-1)+2$. Despejando hacia atrás, $2=(x^2+1)-(x+1)(x-1)=(x^2+1)-(x+1)\big((x^2+x)-(x^2+1)\big)=(x+2)(x^2+1)-(x+1)(x^2+x)$. Dividiendo por $2$, $u=-\frac{x+1}{2}$ y $v=\frac{x+2}{2}$.
