---
description: "Las series de potencias formales, polinomios que no terminan, con la suma y el producto de los polinomios: cuáles tienen inverso, por qué 1/(1-x) y la serie de Fibonacci son series de verdad, y por qué con coeficientes en un cuerpo los ideales son solo las potencias de x."
---
Un polinomio es una suma finita $a_0+a_1x+\cdots+a_nx^n$. Si se deja que la suma siga para siempre, se obtiene una serie de potencias. En cálculo, una serie como $1+x+x^2+\cdots$ solo tiene sentido cuando converge, pero en álgebra se puede trabajar con ella sin preguntar por la convergencia, como una lista infinita de coeficientes. En este artículo vemos ese anillo, cuáles de sus elementos tienen inverso, y cómo son sus ideales cuando los coeficientes están en un cuerpo.

En todo el artículo, $R$ es un anillo conmutativo y $K$ es un cuerpo.

## Repaso

- En [[Anillos de polinomios]], un polinomio es una expresión formal $a_0+a_1x+\cdots+a_nx^n$, y el coeficiente de $x^k$ en un producto es $\sum_{i+j=k}a_ib_j$.
- Un elemento $u$ de un anillo es una **unidad** si tiene inverso multiplicativo.
- Un anillo es **local** si tiene un único ideal maximal, como en [[Anillos locales y lema de Nakayama]].

## La definición

>[!definicion] Definición
> Una **serie de potencias formal** con coeficientes en $R$ es una expresión
> $$
> f=\sum_{n=0}^{\infty}a_nx^n=a_0+a_1x+a_2x^2+\cdots
> $$
> con $a_n \in R$. Dos series son iguales si tienen los mismos coeficientes. El conjunto de estas series se escribe $R[\![x]\!]$. La suma se hace coeficiente a coeficiente, y el producto con la misma regla que los polinomios:
> $$
> \Big(\sum a_nx^n\Big)\Big(\sum b_nx^n\Big)=\sum_{n=0}^{\infty}c_nx^n, \qquad c_n=\sum_{i+j=n}a_ib_j.
> $$

Cada $c_n$ es una suma finita, de $n+1$ términos, así que el producto tiene sentido sin hablar de convergencia. Con estas operaciones $R[\![x]\!]$ es un anillo conmutativo, y la verificación de los axiomas es la misma que para $R[x]$ en [[Anillos de polinomios]]: cada axioma es una igualdad entre coeficientes, y el coeficiente de $x^k$ solo depende de los coeficientes de grado a lo más $k$, así que las cuentas son finitas aunque las series no lo sean. Los polinomios son las series con una cantidad finita de coeficientes distintos de $0$, así que $R[x] \subseteq R[\![x]\!]$.

## Las unidades

En $K[x]$, las únicas unidades son las constantes distintas de $0$, porque el grado de un producto es la suma de los grados. En las series pasa algo muy distinto.

>[!general] Unidades de las series formales
>>[!teorema] Teorema
>> Una serie $f=\sum a_nx^n \in R[\![x]\!]$ es una unidad si y solo si $a_0$ es una unidad de $R$.
>
>>[!demostracion] Demostración
>> Si $fg=1$ con $g=\sum b_nx^n$, el término constante del producto es $a_0b_0=1$, así que $a_0$ es una unidad.
>>
>> Al revés, si $a_0$ es una unidad, buscamos $g=\sum b_nx^n$ con $fg=1$, es decir, con $a_0b_0=1$ y $\sum_{i=0}^{n}a_ib_{n-i}=0$ para $n \geq 1$. Se despeja un coeficiente a la vez:
>> $$
>> b_0=a_0^{-1}, \qquad b_n=-a_0^{-1}\big(a_1b_{n-1}+a_2b_{n-2}+\cdots+a_nb_0\big).
>> $$
>> Cada $b_n$ depende solo de los anteriores, así que la fórmula define todos los $b_n$, y por construcción $fg=1$.

**Ejemplos.**
- $1-x$ es una unidad de $R[\![x]\!]$, con inversa $1+x+x^2+x^3+\cdots$. En efecto, el producto es $1+(x-x)+(x^2-x^2)+\cdots=1$: todos los términos se cancelan menos el primero. Es la serie geométrica, que aquí es una igualdad exacta, sin pedir $|x|<1$.
- $1-x-x^2$ es una unidad. Sus coeficientes son $a_0=1$, $a_1=-1$, $a_2=-1$ y $a_n=0$ para $n \geq 3$. Si su inversa es $\sum F_nx^n$, la fórmula da $F_0=a_0^{-1}=1$, $F_1=-(a_1F_0)=1$, y para $n \geq 2$, como solo $a_1$ y $a_2$ aportan,
$$
F_n=-\big(a_1F_{n-1}+a_2F_{n-2}\big)=F_{n-1}+F_{n-2}.
$$
Es la recurrencia de Fibonacci, así que
$$
\frac{1}{1-x-x^2}=1+x+2x^2+3x^3+5x^4+8x^5+\cdots,
$$
con los números de Fibonacci como coeficientes. Escribir una sucesión como los coeficientes de una serie, que se llama su **función generadora**, convierte una recurrencia en una igualdad entre series.
- En $\mathbb{Z}[\![x]\!]$, $2+x$ no es una unidad, porque $2$ no es una unidad de $\mathbb{Z}$. En $\mathbb{Q}[\![x]\!]$ sí lo es.

## Las series con coeficientes en un cuerpo

Cuando los coeficientes están en un cuerpo, toda serie con término constante distinto de $0$ es una unidad. Eso hace que $K[\![x]\!]$ tenga muy pocos ideales.

>[!definicion] Definición
> El **orden** de una serie $f \neq 0$ es el menor $m$ con $a_m \neq 0$. Se escribe $\mathrm{ord}(f)=m$.

>[!general] Forma de una serie
>>[!teorema] Teorema
>> Toda serie $f \neq 0$ de $K[\![x]\!]$ se escribe de manera única como $f=x^mu$, con $m=\mathrm{ord}(f)$ y $u$ una unidad.
>
>>[!demostracion] Demostración
>> Si $f=a_mx^m+a_{m+1}x^{m+1}+\cdots$ con $a_m \neq 0$, entonces $f=x^m(a_m+a_{m+1}x+\cdots)$, y la serie del paréntesis tiene término constante $a_m \neq 0$, que es una unidad de $K$. Por **unidades de las series formales**, es una unidad. La unicidad sale de que $x^mu$ tiene orden $m$ cuando $u$ es una unidad, y de que $x^m$ se puede cancelar.

>[!general] Ideales de las series sobre un cuerpo
>>[!teorema] Teorema
>> Los ideales de $K[\![x]\!]$ son $\{0\}$ y los $\langle x^m \rangle$ con $m \geq 0$, que forman la cadena
>> $$
>> K[\![x]\!]=\langle 1 \rangle \supsetneq \langle x \rangle \supsetneq \langle x^2 \rangle \supsetneq \cdots \supsetneq \{0\}.
>> $$
>> En particular, $K[\![x]\!]$ es un dominio de ideales principales y es local, con único ideal maximal $\langle x \rangle$.
>
>>[!demostracion] Demostración
>> Sea $I \neq \{0\}$ un ideal, y sea $m$ el menor orden de sus elementos distintos de $0$. Si $f \in I$ tiene orden $m$, por **forma de una serie** $f=x^mu$, y $x^m=fu^{-1} \in I$, así que $\langle x^m \rangle \subseteq I$. Al revés, todo $g \in I$ distinto de $0$ tiene orden al menos $m$, así que $g=x^{\mathrm{ord}(g)}v=x^m\big(x^{\mathrm{ord}(g)-m}v\big) \in \langle x^m \rangle$. Luego $I=\langle x^m \rangle$.
>>
>> Todos son principales, y $K[\![x]\!]$ es un dominio, porque el producto de dos series de órdenes $m$ y $m'$ tiene orden $m+m'$, ya que el coeficiente de $x^{m+m'}$ es $a_mb_{m'} \neq 0$. El único ideal maximal es $\langle x \rangle$, porque está justo debajo de todo el anillo en la cadena.

![[anillos-series-formales.svg|Una franja horizontal dividida en bandas, de izquierda a derecha: las series de orden 0, que son las unidades, las de orden 1, las de orden 2, y así; debajo, llaves que muestran que el ideal generado por x es todo menos la primera banda, el generado por x al cuadrado es todo menos las dos primeras, y así|560]]

*Las series de $K[\![x]\!]$ ordenadas por su orden, $\mathrm{ord}$. Las de orden $0$ son las unidades, y el ideal $\langle x^m \rangle$ son las de orden al menos $m$, junto con el $0$.*

Así, $K[\![x]\!]$ es un anillo muy simple: lo único que importa de una serie, hasta multiplicar por una unidad, es su orden. Por eso aparece como el modelo de un anillo local, y en [[Localización]] se ve que $K[x]$ localizado en el ideal $\langle x \rangle$ se parece mucho a él: ahí también todo polinomio con término constante distinto de $0$ se vuelve invertible.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula la inversa de $1+x$ en $\mathbb{Z}[\![x]\!]$ y los primeros cuatro coeficientes de la inversa de $1-2x+x^2$.
>>[!demostracion]- Solución
>> $(1+x)^{-1}=1-x+x^2-x^3+\cdots$, porque $(1+x)\sum(-1)^nx^n$ se cancela término a término. Como $1-2x+x^2=(1-x)^2$, su inversa es $(1+x+x^2+\cdots)^2$, cuyo coeficiente de $x^n$ es la cantidad de pares $(i,j)$ con $i+j=n$, que es $n+1$: $1+2x+3x^2+4x^3+\cdots$.

>[!ejercicio] Ejercicio
> Demuestra que $x$ no es una unidad de $R[\![x]\!]$, aunque en $R[\![x]\!]$ haya muchas más unidades que en $R[x]$.
>>[!demostracion]- Solución
>> El término constante de $x$ es $0$, que no es una unidad de $R$ si $1 \neq 0$. Por **unidades de las series formales**, $x$ no es una unidad. Así, $\langle x \rangle \neq R[\![x]\!]$.

>[!ejercicio] Ejercicio
> Usa la función generadora de los números de Fibonacci para demostrar que $F_0+F_1+\cdots+F_n=F_{n+2}-1$, con $F_0=F_1=1$.
>>[!demostracion]- Solución
>> Sea $F=\sum F_nx^n=\frac{1}{1-x-x^2}$. Las sumas parciales $S_n=F_0+\cdots+F_n$ son los coeficientes de $S=\frac{F}{1-x}=F·(1+x+x^2+\cdots)$, porque el coeficiente de $x^n$ en ese producto es $\sum_{i+j=n}F_i·1=F_0+\cdots+F_n$.
>>
>> Por otro lado, como $F_0=F_1=1$, la serie $F-1-x=F_2x^2+F_3x^3+\cdots$ es $x^2·G$, con $G=\sum_{n \geq 0}F_{n+2}x^n$. Sea $T=G-\frac{1}{1-x}$, cuyo coeficiente de $x^n$ es $F_{n+2}-1$. Queremos ver que $S=T$. Multiplicamos ambos por la serie $x^2(1-x)(1-x-x^2)$. Por un lado, $S·x^2(1-x)(1-x-x^2)=x^2·F(1-x-x^2)=x^2$. Por otro,
>> $$
>> T·x^2(1-x)(1-x-x^2)=(F-1-x)(1-x)(1-x-x^2)-x^2(1-x-x^2)=(1-x)-(1+x)(1-x)(1-x-x^2)-x^2(1-x-x^2),
>> $$
>> usando $F(1-x-x^2)=1$. Como $(1+x)(1-x)=1-x^2$, los dos últimos términos suman $-(1-x^2+x^2)(1-x-x^2)=-(1-x-x^2)$, y el total es $(1-x)-(1-x-x^2)=x^2$. Luego $S·h=T·h$ con $h=x^2(1-x)(1-x-x^2) \neq 0$, y como $\mathbb{Z}[\![x]\!]$ es un dominio, por el mismo argumento del orden que para $K[\![x]\!]$, se puede cancelar $h$. Por lo tanto $S=T$, es decir, $S_n=F_{n+2}-1$. Por ejemplo, $1+1+2+3+5=12=13-1=F_6-1$.
