---
description: "Por qué para cada primo p y cada n existe un cuerpo con p^n elementos, y por qué dos cuerpos con la misma cantidad de elementos son isomorfos: el polinomio x^q - x, un cuerpo donde un polinomio tiene todas sus raíces, y la unicidad del cuerpo F_q."
---
En [[Cuerpos finitos]] vimos que un cuerpo finito tiene $p^n$ elementos, y construimos ejemplos con $4$, $8$ y $9$ elementos usando un polinomio irreducible. Quedaron dos preguntas abiertas. ¿Hay un cuerpo con $p^n$ elementos para **todo** primo $p$ y todo $n$, por ejemplo con $2^{10}=1024$ elementos? Y si construimos dos cuerpos con $9$ elementos usando polinomios distintos, ¿son el mismo cuerpo? En este artículo vemos que las dos respuestas son sí.

La herramienta para ambas es un solo polinomio. Escribamos $q=p^n$. Por el primer ejercicio de [[Cuerpos finitos]], todo elemento de un cuerpo con $q$ elementos es raíz de

$$
x^q-x.
$$

Este polinomio tiene grado $q$, así que, por la **cantidad de raíces** de [[Polinomios sobre un cuerpo]], tiene a lo más $q$ raíces. Un cuerpo con $q$ elementos es entonces exactamente el conjunto de raíces de $x^q-x$. La estrategia es al revés: buscar un cuerpo donde $x^q-x$ tenga todas sus raíces, y mostrar que esas raíces forman un cuerpo con $q$ elementos.

## Un cuerpo donde un polinomio tiene todas sus raíces

En $\mathbb{Z}_2$, el polinomio $x^4-x$ solo tiene las raíces $0$ y $1$. Necesitamos un cuerpo más grande donde aparezcan las demás. La construcción de **cuerpo de un polinomio irreducible**, de [[Cuerpos finitos]], agrega una raíz de un polinomio irreducible $m$: el cuerpo $L$ que construye contiene a $K$, como los polinomios constantes, y tiene un elemento $\alpha$ con $m(\alpha)=0$. Repitiendo, se agregan todas las raíces.

>[!general] Un cuerpo donde un polinomio se factoriza
>>[!teorema] Teorema
>> Sea $f \in K[x]$ de grado $d \geq 1$. Existe un cuerpo $L$ que contiene a $K$, con $[L:K]$ finito, donde $f$ se escribe como
>>
>> $$
>> f=c\,(x-a_1)(x-a_2)\cdots(x-a_d), \qquad c \in K,\ a_i \in L.
>> $$
>
>>[!demostracion] Demostración
>> Por inducción sobre $d$. Si $d=1$, $f=c\,x+b=c\,(x-(-b/c))$, y sirve $L=K$.
>>
>> Sea $d \geq 2$. Primero, $f$ tiene un factor irreducible: si $f$ no es irreducible, es un producto de dos polinomios de grado menor y al menos $1$; si alguno de ellos no es irreducible, se vuelve a factorizar, y como los grados bajan, el proceso termina en un factor irreducible $m$.
>>
>> Por **cuerpo de un polinomio irreducible**, hay un cuerpo $L_1 \supseteq K$, con $[L_1:K]=\deg m$, que contiene una raíz $a_1$ de $m$, y por lo tanto de $f$. Por el **teorema del factor**, aplicado en $L_1[x]$, $f=(x-a_1)\,g$ con $g \in L_1[x]$ de grado $d-1$. Por hipótesis de inducción, hay un cuerpo $L \supseteq L_1$ con $[L:L_1]$ finito donde $g=c\,(x-a_2)\cdots(x-a_d)$. En $L$, $f=c\,(x-a_1)\cdots(x-a_d)$, y por la **ley de la torre** de [[Ley de la torre]], $[L:K]=[L:L_1]·[L_1:K]$ es finito.

Por ejemplo, para $x^4-x$ sobre $\mathbb{Z}_2$: se factoriza como $x\,(x+1)\,(x^2+x+1)$, y el último factor es irreducible, por el **criterio de las raíces**. El cuerpo $\mathbb{F}_4=\{0,1,\alpha,\alpha+1\}$, con $\alpha^2=\alpha+1$, contiene una raíz $\alpha$ de $x^2+x+1$, y la otra es $\alpha+1$, porque $(\alpha+1)^2+(\alpha+1)+1=\alpha^2+\alpha+1=0$. Así, en $\mathbb{F}_4$,

$$
x^4-x=x\,(x-1)\,(x-\alpha)\,(x-(\alpha+1)),
$$

y las cuatro raíces son justamente los cuatro elementos de $\mathbb{F}_4$.

## Las raíces de x^q − x forman un cuerpo

Lo que hace especial a $x^q-x$ es el **homomorfismo de Frobenius** de [[Característica y cuerpo primo]]: en característica $p$, $(a+b)^p=a^p+b^p$. Aplicándolo $n$ veces, $(a+b)^{p^n}=a^{p^n}+b^{p^n}$, es decir, elevar a $q$ también respeta sumas. Por ejemplo, con $n=2$,

$$
(a+b)^{p^2}=\big((a+b)^p\big)^p=\big(a^p+b^p\big)^p=(a^p)^p+(b^p)^p=a^{p^2}+b^{p^2},
$$

y cada exponente $p$ más es una aplicación más del mismo teorema. Por eso el conjunto de raíces es cerrado bajo la suma, y no solo bajo el producto.

>[!general] Las raíces de x^q − x forman un subcuerpo
>>[!teorema] Teorema
>> Sea $L$ un cuerpo de característica $p$ y sea $q=p^n$. El conjunto $F=\{a \in L \mid a^q=a\}$ es un subcuerpo de $L$.
>
>>[!demostracion] Demostración
>> Usamos el **criterio del subcuerpo** de [[Subcuerpos y homomorfismos de cuerpos]].
>> - $1^q=1$, así que $1 \in F$.
>> - _Resta_: Sean $a,b \in F$. Si $p$ es impar, $q$ es impar y $(-b)^q=-b^q$. Si $p=2$, $-b=b$ y $-b^q=b^q$. En ambos casos $(-b)^q=-b^q$, y por el **homomorfismo de Frobenius** aplicado $n$ veces, $(a-b)^q=a^q+(-b)^q=a^q-b^q=a-b$.
>> - _División_: Sean $a,b \in F$ con $b \neq 0$. Luego $(a\,b^{-1})^q=a^q\,(b^q)^{-1}=a\,b^{-1}$, porque la multiplicación es conmutativa.

## Las raíces de x^q − x son distintas

Falta ver que $x^q-x$ tiene $q$ raíces **distintas**: un polinomio de grado $q$ que se factoriza en $q$ factores lineales podría repetir alguno, como $(x-1)^2$. Con $x^q-x$ eso no pasa, y la razón es de nuevo el homomorfismo de Frobenius.

>[!general] x^q − x no tiene raíces repetidas
>>[!teorema] Teorema
>> Sea $L$ un cuerpo de característica $p$, sea $q=p^n$, y sea $a \in L$. El polinomio $(x-a)^2$ no divide a $x^q-x$ en $L[x]$.
>
>>[!demostracion] Demostración
>> Supongamos que $x^q-x=(x-a)^2\,g$ con $g \in L[x]$. Evaluando en $a$, $a^q-a=0$, así que $a^q=a$. Ahora cambiemos la variable: sea $h(y)=g(y+a)$, que es un polinomio en $y$. Reemplazando $x$ por $y+a$, y usando que el **homomorfismo de Frobenius** también vale en el anillo $L[y]$, con la misma demostración, porque esa demostración solo usa el binomio, que vale en todo anillo conmutativo, y que $p·g=0$ para todo $g$, que vale en $L[y]$ porque los coeficientes están en $L$,
>>
>> $$
>> y^2\,h(y)=(y+a)^q-(y+a)=y^q+a^q-y-a=y^q-y.
>> $$
>>
>> El lado izquierdo es un múltiplo de $y^2$, así que su coeficiente de $y$ es $0$. El lado derecho tiene coeficiente $-1$ en $y$, porque $q \geq 2$. Como $-1 \neq 0$, es una contradicción.

## Existencia

>[!general] Existencia de los cuerpos finitos
>>[!teorema] Teorema
>> Para cada primo $p$ y cada $n \geq 1$ existe un cuerpo con $p^n$ elementos.
>
>>[!demostracion] Demostración
>> Sea $q=p^n$. Por **un cuerpo donde un polinomio se factoriza**, aplicado a $x^q-x \in \mathbb{Z}_p[x]$, hay un cuerpo $L \supseteq \mathbb{Z}_p$ donde
>>
>> $$
>> x^q-x=(x-a_1)(x-a_2)\cdots(x-a_q),
>> $$
>>
>> con $c=1$ porque el polinomio es mónico. $L$ tiene característica $p$, porque contiene a $\mathbb{Z}_p$. Sea $F=\{a \in L \mid a^q=a\}$, que es un subcuerpo de $L$ por **las raíces de x^q − x forman un subcuerpo**.
>>
>> Un elemento $a \in L$ está en $F$ si y solo si $(a-a_1)\cdots(a-a_q)=0$, es decir, por **no hay divisores de cero** de [[Definición de cuerpo]], si y solo si $a$ es uno de los $a_i$. Así, $F=\{a_1,\dots,a_q\}$. Los $a_i$ son distintos: si $a_i=a_j$ con $i \neq j$, entonces $(x-a_i)^2$ dividiría a $x^q-x$, lo cual contradice que **x^q − x no tiene raíces repetidas**. Luego $F$ es un cuerpo con exactamente $q$ elementos.

Así, existe un cuerpo con $1024$ elementos, aunque nadie lo haya escrito elemento por elemento: es el conjunto de raíces de $x^{1024}-x$ en un cuerpo suficientemente grande.

## Unicidad

Los cuerpos con $9$ elementos que salen de $x^2+1$ y de $x^2+x+2$, ambos irreducibles en $\mathbb{Z}_3[x]$, se ven distintos: en el primero hay un $i$ con $i^2=-1$, y en el segundo un $\beta$ con $\beta^2=-\beta-2=2\beta+1$. Pero en el primero también hay una raíz de $x^2+x+2$: probando, $\beta=1+i$ cumple $(1+i)^2+(1+i)+2=2i+1+i+2=3+3i=0$. Así, $a+b\beta \mapsto a+b(1+i)$ traduce un cuerpo en el otro. El teorema dice que esto pasa siempre.

![[cuerpos-f9-polinomios-minimos.svg|Una cuadrícula de tres por tres con los nueve elementos a más b i del cuerpo de nueve elementos; la fila de abajo, 0, 1 y 2, en turquesa; la columna de i y 2i en azul; la de 1 más i y 1 más 2i en naranjo; la de 2 más i y 2 más 2i en verde; al lado, cada color con su polinomio: x por x menos 1 por x menos 2, x cuadrado más 1, x cuadrado más x más 2 y x cuadrado más 2x más 2, y abajo x a la 9 menos x como el producto de todos ellos|600]]

*Los nueve elementos de $\mathbb{F}_9=\{a+bi\}$, coloreados según su polinomio mínimo sobre $\mathbb{Z}_3$: los de $\mathbb{Z}_3$ en turquesa, las raíces de $x^2+1$ en azul, las de $x^2+x+2$ en naranjo y las de $x^2+2x+2$ en verde. Cada irreducible de grado $2$ tiene sus dos raíces dentro del cuerpo, así que construir $\mathbb{F}_9$ con cualquiera de ellos da el mismo cuerpo.*

>[!general] Unicidad de los cuerpos finitos
>>[!teorema] Teorema
>> Dos cuerpos con la misma cantidad de elementos son isomorfos.
>
>>[!demostracion] Demostración
>> Sean $K$ y $K'$ cuerpos con $q=p^n$ elementos. Ambos contienen a $\mathbb{Z}_p$, por **el cuerpo primo en característica p** de [[Característica y cuerpo primo]].
>>
>> _Un generador._ Por **el grupo multiplicativo de un cuerpo finito es cíclico**, de [[Cuerpos finitos]], hay un $g \in K$ cuyas potencias recorren $K \setminus \{0\}$. Luego $K=\mathbb{Z}_p(g)$. Sea $m$ el polinomio mínimo de $g$ sobre $\mathbb{Z}_p$, de [[Elementos algebraicos y polinomio mínimo]]. Por la **base de K(α)**, $K$ tiene $p^{\deg m}$ elementos, así que $\deg m=n$. Como $g^q=g$, por el **polinomio mínimo**, $m$ divide a $x^q-x$: $x^q-x=m·h$ con $\deg h=q-n$.
>>
>> _Una raíz de m en K'._ Todo $b \in K'$ cumple $b^q=b$, así que $m(b)\,h(b)=0$. Si $m$ no tuviera raíces en $K'$, entonces $h(b)=0$ para los $q$ elementos $b \in K'$. Pero $h \neq 0$ tiene grado $q-n<q$, lo cual contradice la **cantidad de raíces**. Luego hay un $\beta \in K'$ con $m(\beta)=0$.
>>
>> _El isomorfismo._ Todo elemento de $K$ es $f(g)$ para algún $f \in \mathbb{Z}_p[x]$. Definimos $\varphi(f(g))=f(\beta)$. Está bien definido: si $f_1(g)=f_2(g)$, entonces $g$ es raíz de $f_1-f_2$, así que $m$ divide a $f_1-f_2$, y como $m(\beta)=0$, $f_1(\beta)=f_2(\beta)$. Respeta sumas y productos, porque evaluar en $g$ y en $\beta$ los respeta: $\varphi(f_1(g)f_2(g))=\varphi((f_1f_2)(g))=f_1(\beta)f_2(\beta)$, y lo mismo con la suma. Además $\varphi(1)=1$. Por **los homomorfismos de cuerpos son inyectivos**, de [[Subcuerpos y homomorfismos de cuerpos]], $\varphi$ es inyectivo, y como $K$ y $K'$ tienen $q$ elementos, es biyectivo.

Por eso se habla de **el** cuerpo con $q$ elementos, que se escribe $\mathbb{F}_q$. Para $q=p$ primo, $\mathbb{F}_p=\mathbb{Z}_p$. Para $q=p^n$ con $n \geq 2$, $\mathbb{F}_q$ **no** es $\mathbb{Z}_q$, que ni siquiera es un cuerpo, porque $p·p^{n-1}=0$ en $\mathbb{Z}_q$.

## Ejercicios

>[!ejercicio] Ejercicio
> En $\mathbb{F}_9=\{a+bi \mid a,b \in \mathbb{Z}_3\}$, con $i^2=-1$, encuentra las dos raíces de $x^2+x+2$.
>>[!demostracion]- Solución
>> Ya vimos que $1+i$ es raíz. Como la suma de las dos raíces de $x^2+x+2$ es el opuesto del coeficiente de $x$, que es $-1$, la otra raíz es $-1-(1+i)=-2-i=1+2i$. Comprobación: $(1+2i)^2=1+4i+4i^2=1+4i-4=-3+4i$, que en $\mathbb{Z}_3$ es $i$. Luego $(1+2i)^2+(1+2i)+2=i+1+2i+2=3+3i=0$.

>[!ejercicio] Ejercicio
> Demuestra que en un cuerpo de característica $p$, el polinomio $x^p-x$ tiene a los $p$ elementos de $\mathbb{Z}_p$ como sus únicas raíces.
>>[!demostracion]- Solución
>> Por el **pequeño teorema de Fermat**, del ejercicio de [[Característica y cuerpo primo]], todo elemento de $\mathbb{Z}_p$ cumple $a^p=a$, así que los $p$ elementos de $\mathbb{Z}_p$ son raíces. Por la **cantidad de raíces**, $x^p-x$ tiene a lo más $p$ raíces, así que no hay otras.

>[!ejercicio] Ejercicio
> Sea $K$ un cuerpo con $q$ elementos. Demuestra que $x^q-x=\prod_{a \in K}(x-a)$ en $K[x]$.
>>[!demostracion]- Solución
>> Sean $a_1,\dots,a_q$ los elementos de $K$. Por el **teorema del factor**, $x^q-x=(x-a_1)\,g_1$. Como $a_2 \neq a_1$ es raíz, $(a_2-a_1)\,g_1(a_2)=0$ da $g_1(a_2)=0$, y entonces $g_1=(x-a_2)\,g_2$. Siguiendo así, $x^q-x=(x-a_1)\cdots(x-a_q)\,g_q$. Comparando grados, $g_q$ es una constante, y comparando el coeficiente de $x^q$, que es $1$ en ambos lados, $g_q=1$.
