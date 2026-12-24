---
description: El anillo de polinomios R[x], el grado de un producto, la división con resto sobre un cuerpo, el teorema del factor, por qué un polinomio de grado n tiene a lo más n raíces en un dominio, y cómo se obtiene C como cociente de R[x].
---
Los polinomios son el segundo ejemplo más importante de anillo, después de los enteros, y se parecen mucho a ellos: se pueden dividir con resto, y sus ideales son todos principales. En este artículo construimos el anillo de polinomios sobre un anillo cualquiera y estudiamos qué se mantiene de lo que sabemos de los polinomios reales. En todo el artículo, $R$ es un anillo conmutativo con $1 \neq 0$ y $K$ es un cuerpo.

## Definición

>[!definicion] Definición
> Un **polinomio** con coeficientes en $R$ es una expresión $f=a_0+a_1x+a_2x^2+\cdots+a_nx^n$ con $a_i \in R$. Dos polinomios son iguales si tienen los mismos coeficientes. El conjunto de los polinomios se denota $R[x]$. Si $a_n \neq 0$, decimos que $f$ tiene **grado** $n$, escrito $\deg f=n$, y que $a_n$ es su **coeficiente principal**. El polinomio $0$ no tiene grado.

La suma se hace coeficiente a coeficiente, y el producto se obtiene distribuyendo y usando $x^i·x^j=x^{i+j}$: el coeficiente de $x^k$ en $f·g$ es $\sum_{i+j=k} a_i b_j$. Por ejemplo, en $\mathbb{Z}[x]$, con $f=1+2x$ y $g=3-x+x^2$, el coeficiente de $x^2$ en $f·g$ es $a_0b_2+a_1b_1+a_2b_0=1·1+2·(-1)+0·3=-1$, y el producto completo es $3+5x-x^2+2x^3$.

Con estas operaciones, $R[x]$ es un anillo conmutativo, con $0$ y $1$ los polinomios constantes. Verificar los axiomas es una cuenta con coeficientes. La suma es la de un grupo abeliano porque se hace coeficiente a coeficiente. La conmutatividad del producto sale de que la fórmula $\sum_{i+j=k}a_ib_j$ es simétrica en los dos polinomios. La asociatividad es la más interesante: si $h=\sum c_lx^l$, el coeficiente de $x^k$ en $(f·g)·h$ es
$$
\sum_{m+l=k}\Big(\sum_{i+j=m}a_ib_j\Big)c_l=\sum_{i+j+l=k}a_ib_jc_l,
$$
la suma de los productos $a_ib_jc_l$ sobre todas las ternas de exponentes que suman $k$, y el de $f·(g·h)$ da la misma suma agrupada de otra forma. La distributividad sale de que $\sum_{i+j=k}a_i(b_j+b'_j)=\sum_{i+j=k}a_ib_j+\sum_{i+j=k}a_ib'_j$. Los elementos de $R$ se ven dentro de $R[x]$ como los polinomios constantes.

Notemos que un polinomio es una expresión formal, no una función. Por ejemplo, en $\mathbb{Z}_2[x]$, los polinomios $x$ y $x^2$ son distintos, aunque valen lo mismo en $[0]$ y en $[1]$.

## El grado de un producto

>[!general] Grado de un producto
>>[!teorema] Teorema
>> Si $R$ es un dominio de integridad y $f,g \in R[x]$ son distintos de $0$, entonces $\deg(f·g)=\deg f+\deg g$. En particular, $R[x]$ es un dominio de integridad.
>
>>[!demostracion] Demostración
>> Sean $\deg f=n$ y $\deg g=m$, con coeficientes principales $a_n$ y $b_m$. En $f·g$, ningún término tiene grado mayor que $n+m$, y el coeficiente de $x^{n+m}$ es $a_n·b_m$, porque $i+j=n+m$ con $i \leq n$ y $j \leq m$ obliga a $i=n$ y $j=m$. Como $R$ es un dominio y $a_n,b_m \neq 0$, $a_n·b_m \neq 0$. Luego $\deg(f·g)=n+m$. En particular, $f·g \neq 0$, así que $R[x]$ no tiene divisores de cero.

En un anillo con divisores de cero esto falla: en $\mathbb{Z}_4[x]$, $([2]x+[1])^2=[4]x^2+[4]x+[1]=[1]$, así que un polinomio de grado $1$ al cuadrado da uno de grado $0$. En particular, $[2]x+[1]$ es una unidad de $\mathbb{Z}_4[x]$, cosa que en $\mathbb{R}[x]$ no pasa con ningún polinomio de grado positivo.

## División con resto

Igual que con los enteros, sobre un cuerpo se puede dividir un polinomio por otro con un resto más pequeño, donde "más pequeño" se mide con el grado.

>[!general] División con resto
>>[!teorema] Teorema
>> Sean $f,g \in K[x]$ con $g \neq 0$. Luego existen $q,r \in K[x]$ tales que $f=q·g+r$, con $r=0$ o $\deg r<\deg g$.
>
>>[!demostracion] Demostración
>> Sea $m=\deg g$, con coeficiente principal $b_m$, que tiene inverso porque $K$ es un cuerpo. Si $f=0$ o $\deg f<m$, basta tomar $q=0$ y $r=f$. Si no, lo demostramos por inducción fuerte sobre $n=\deg f \geq m$. Sea $a_n$ el coeficiente principal de $f$, y sea $f_1=f-a_n b_m^{-1}x^{n-m}·g$. El término de grado $n$ de $a_n b_m^{-1}x^{n-m}·g$ es $a_n b_m^{-1}b_m x^n=a_n x^n$, así que se cancela con el de $f$, y $f_1=0$ o $\deg f_1<n$. Por la hipótesis de inducción, o por el caso anterior, $f_1=q_1·g+r$ con $r=0$ o $\deg r<m$. Luego $f=(a_n b_m^{-1}x^{n-m}+q_1)·g+r$, que tiene la forma buscada.

La demostración es el algoritmo de la división larga de polinomios: en cada paso se elimina el término de mayor grado. Por ejemplo, en $\mathbb{Q}[x]$, para dividir $f=x^3+1$ por $g=2x^2+1$, el primer término del cociente es $\frac{1}{2}x$, porque $\frac{1}{2}x·2x^2=x^3$. Restando, $f-\frac{1}{2}x·g=1-\frac{1}{2}x$, que ya tiene grado menor que $2$. Luego
$$
x^3+1=\tfrac{1}{2}x·(2x^2+1)+\left(1-\tfrac{1}{2}x\right).
$$
Aparece la fracción $\frac{1}{2}$, el inverso del coeficiente principal de $g$. Por eso el teorema pide un cuerpo: en $\mathbb{Z}[x]$ no se puede dividir $x$ por $2x$ con un resto de grado menor. En efecto, el resto tendría que ser una constante $r$, y $x-r=2x·q$ es imposible, porque el coeficiente de $x$ es $1$ a la izquierda y par a la derecha. Lo que sí funciona en cualquier anillo es dividir por un polinomio cuyo coeficiente principal sea una unidad, como un polinomio **mónico**, con coeficiente principal $1$: la demostración solo usó el inverso de $b_m$.

El cociente y el resto son únicos. Si $f=q·g+r=q'·g+r'$, con $r$ y $r'$ iguales a $0$ o de grado menor que $\deg g$, entonces $(q-q')·g=r'-r$. Si fuera $q \neq q'$, por el **grado de un producto**, el lado izquierdo tendría grado al menos $\deg g$, mientras que el lado derecho es $0$ o tiene grado menor que $\deg g$. Luego $q=q'$, y entonces $r=r'$.

## Raíces

>[!definicion] Definición
> Un elemento $c \in R$ es una **raíz** de $f \in R[x]$ si $f(c)=0$, donde $f(c)$ es el resultado de reemplazar $x$ por $c$.

Como vimos en [[Homomorfismos de anillos]], evaluar en $c$ es un homomorfismo, así que $(f·g)(c)=f(c)·g(c)$ y $(f+g)(c)=f(c)+g(c)$.

>[!general] Teorema del factor
>>[!teorema] Teorema
>> Sean $f \in K[x]$ y $c \in K$. Luego $c$ es raíz de $f$ si y solo si $f=(x-c)·q$ para algún $q \in K[x]$.
>
>>[!demostracion] Demostración
>> Por la **división con resto**, $f=(x-c)·q+r$ con $r=0$ o $\deg r<1$, es decir, $r$ es una constante. Evaluando en $c$, $f(c)=(c-c)·q(c)+r=r$. Luego $f=(x-c)·q+f(c)$. Si $f(c)=0$, entonces $f=(x-c)·q$. Recíprocamente, si $f=(x-c)·q$, entonces $f(c)=0·q(c)=0$.

>[!general] Cantidad de raíces
>>[!teorema] Teorema
>> Un polinomio $f \in K[x]$ de grado $n \geq 0$ tiene a lo más $n$ raíces en $K$.
>
>>[!demostracion] Demostración
>> Por inducción sobre $n$. Si $n=0$, $f$ es una constante distinta de $0$ y no tiene raíces. Sea $n \geq 1$ y supongamos que vale para grado $n-1$. Si $f$ no tiene raíces, no hay nada que demostrar. Si tiene una raíz $c$, por el **teorema del factor**, $f=(x-c)·q$, y por el **grado de un producto**, $\deg q=n-1$. Sea $d$ una raíz de $f$. Luego $0=f(d)=(d-c)·q(d)$, y como $K$ no tiene divisores de cero, $d=c$ o $d$ es raíz de $q$. Por la hipótesis de inducción, $q$ tiene a lo más $n-1$ raíces. Por lo tanto $f$ tiene a lo más $n$ raíces.

La hipótesis de que no hay divisores de cero es esencial. En $\mathbb{Z}_8$, el polinomio $x^2-[1]$, de grado $2$, tiene cuatro raíces: $[1]$, $[3]$, $[5]$ y $[7]$, porque $1$, $9$, $25$ y $49$ dejan resto $1$ al dividir por $8$.

## Los ideales de K[x]

>[!general] Los ideales de K[x] son principales
>>[!teorema] Teorema
>> Todo ideal de $K[x]$ es de la forma $\langle g \rangle$ para algún $g \in K[x]$.
>
>>[!demostracion] Demostración
>> Sea $I \trianglelefteq K[x]$. Si $I=\{0\}$, entonces $I=\langle 0 \rangle$. Si no, sea $g \in I$ distinto de $0$ de grado lo más pequeño posible. Por la absorción, $\langle g \rangle \subseteq I$. Sea $f \in I$. Por la **división con resto**, $f=q·g+r$ con $r=0$ o $\deg r<\deg g$. Como $f \in I$ y $q·g \in I$, $r=f-q·g \in I$. Como $g$ tiene el menor grado entre los elementos no nulos de $I$, no puede ser que $\deg r<\deg g$, así que $r=0$ y $f=q·g \in \langle g \rangle$. Por lo tanto $I=\langle g \rangle$.

Es la misma demostración que para los subgrupos de $\mathbb{Z}$ en [[Grupos cíclicos]], cambiando el valor absoluto por el grado. En [[Dominios euclidianos]] veremos que esa demostración funciona en cualquier anillo donde se pueda dividir con resto.

## Los complejos como cociente

En $\mathbb{R}$, el polinomio $x^2+1$ no tiene raíces. Los números complejos se pueden construir agregando a la fuerza una raíz, con un anillo cociente.

>[!general] C como cociente de R[x]
>>[!teorema] Teorema
>> $\mathbb{R}[x]/\langle x^2+1 \rangle \cong \mathbb{C}$.
>
>>[!demostracion] Demostración
>> Sea $\mathrm{ev}_i: \mathbb{R}[x] \to \mathbb{C}$ la evaluación en $i$, que es un homomorfismo de anillos por el mismo argumento que la evaluación en un número real. Es sobreyectiva, porque $a+bi=\mathrm{ev}_i(a+bx)$. Su núcleo contiene a $x^2+1$, porque $i^2+1=0$, y por la absorción, contiene a $\langle x^2+1 \rangle$. Recíprocamente, sea $f$ con $f(i)=0$. Por la **división con resto**, $f=q·(x^2+1)+r$ con $r=a+bx$ para algunos $a,b \in \mathbb{R}$. Evaluando en $i$, $0=q(i)·0+a+bi$, así que $a=b=0$ y $f=q·(x^2+1)$. Luego $\ker \mathrm{ev}_i=\langle x^2+1 \rangle$, y por el **primer teorema de isomorfía para anillos**, $\mathbb{R}[x]/\langle x^2+1 \rangle \cong \mathbb{C}$.

Para ver por qué el resultado no es mágico, miremos el cociente por dentro. Por la división con resto, cada clase tiene un único representante de la forma $a+bx$, y la clase de $x^2$ es la de $-1$, porque $x^2-(-1)=x^2+1$ está en el ideal. Al multiplicar dos clases,

$$
(a+bx)(c+dx)=ac+(ad+bc)x+bd\,x^2,
$$

y reemplazando $x^2$ por $-1$ queda $(ac-bd)+(ad+bc)x$. Es exactamente la fórmula $(a+bi)(c+di)=(ac-bd)+(ad+bc)i$ de los complejos, con $x$ en el papel de $i$. El cociente es una manera de definir $\mathbb{C}$ sin suponer de antemano que existe un número con $i^2=-1$.

Como $\mathbb{C}$ es un cuerpo, por **ideales maximales y cuerpos** de [[Ideales primos y maximales]], $\langle x^2+1 \rangle$ es un ideal maximal de $\mathbb{R}[x]$.

## Ejercicios

>[!ejercicio] Ejercicio
> Divide $f=x^3+2x^2-x+3$ por $g=x-1$ en $\mathbb{R}[x]$, y comprueba que el resto es $f(1)$.
>>[!demostracion]- Solución
>> Restando $x^2·g=x^3-x^2$, queda $3x^2-x+3$. Restando $3x·g=3x^2-3x$, queda $2x+3$. Restando $2·g=2x-2$, queda $5$. Luego $f=(x^2+3x+2)·(x-1)+5$. Efectivamente, $f(1)=1+2-1+3=5$, como dice la demostración del **teorema del factor**.

>[!ejercicio] Ejercicio
> Encuentra las raíces de $x^2+[1]$ en $\mathbb{Z}_2$, $\mathbb{Z}_3$ y $\mathbb{Z}_5$.
>>[!demostracion]- Solución
>> En $\mathbb{Z}_2$: $0^2+1=1$ y $1^2+1=2 \equiv 0$, así que la única raíz es $[1]$. En $\mathbb{Z}_3$: $0+1=1$, $1+1=2$ y $4+1=5 \equiv 2$, así que no tiene raíces. En $\mathbb{Z}_5$: los cuadrados son $0,1,4,4,1$, así que $x^2+1$ vale $1,2,0,0,2$, y las raíces son $[2]$ y $[3]$. En los tres casos hay a lo más $2$ raíces, como dice la **cantidad de raíces**.

>[!ejercicio] Ejercicio
> Demuestra que las unidades de $K[x]$ son exactamente los polinomios constantes distintos de $0$.
>>[!demostracion]- Solución
>> Una constante $c \neq 0$ es una unidad, con inverso la constante $c^{-1}$. Recíprocamente, si $f·g=1$, por el **grado de un producto**, $\deg f+\deg g=\deg 1=0$, así que $\deg f=0$, y $f$ es una constante distinta de $0$.
