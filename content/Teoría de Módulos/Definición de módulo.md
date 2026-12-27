---
description: "La definición de módulo sobre un anillo, que generaliza a los espacios vectoriales cambiando el cuerpo de escalares por un anillo, y los ejemplos principales: los espacios vectoriales, los grupos abelianos como Z-módulos, R^n, los ideales y los cocientes R/I."
---
Un espacio vectorial es un grupo abeliano donde se puede multiplicar por escalares de un cuerpo. Un módulo es lo mismo, pero con los escalares en un anillo. La generalización parece pequeña, pero junta en un solo concepto a los espacios vectoriales, a los grupos abelianos y a los ideales, y permite demostrar de una vez resultados sobre todos ellos. La aplicación central es un teorema de estructura que da, al mismo tiempo, la clasificación de los grupos abelianos finitamente generados y las formas canónicas de las matrices.

## Anillos

Recordemos, de [[Definición de anillo]], que un **anillo conmutativo** es un conjunto $R$ con una suma y una multiplicación tales que $(R,+)$ es un grupo abeliano, la multiplicación es asociativa, conmutativa y tiene un neutro $1$, y vale la distributividad $a(b+c)=ab+ac$. Los ejemplos que más usaremos son $\mathbb{Z}$, los cuerpos como $\mathbb{Q}$, $\mathbb{R}$ y $\mathbb{Z}_p$, y los polinomios $K[x]$ con coeficientes en un cuerpo $K$. En toda la sección, $R$ es un anillo conmutativo.

## Definición

>[!definicion] Definición
> Un **módulo** sobre $R$, o **$R$-módulo**, es un grupo abeliano $(M,+)$ junto con una multiplicación por escalares $R \times M \to M$, $(r,m) \mapsto rm$, tal que, para todo $r,s \in R$ y $m,n \in M$:
> 1. $r(m+n)=rm+rn$.
> 2. $(r+s)m=rm+sm$.
> 3. $(rs)m=r(sm)$.
> 4. $1m=m$.

Son exactamente los axiomas de [[Espacios vectoriales sobre un cuerpo]], con $R$ en lugar de un cuerpo. Igual que allí, $0m=0$, $r0=0$ y $(-1)m=-m$: por ejemplo, $0m=(0+0)m=0m+0m$, y restando $0m$ se obtiene $0m=0$.

## Ejemplos

**Espacios vectoriales.** Si $R=K$ es un cuerpo, un $K$-módulo es exactamente un espacio vectorial sobre $K$.

**Grupos abelianos.** Todo grupo abeliano $(A,+)$ es un $\mathbb{Z}$-módulo, de una única manera: para $n \in \mathbb{N}$, $na=a+\cdots+a$ con $n$ sumandos, $0a=0$ y $(-n)a=-(na)$, como en la notación aditiva de [[Grupo aditivo de enteros mod n]]. Los axiomas son las leyes de los exponentes escritas en notación aditiva. Y no hay otra manera, porque el axioma 4 obliga a $1a=a$, y los axiomas 2 y 3 determinan $na$ para todo entero $n$. Así, **los $\mathbb{Z}$-módulos son lo mismo que los grupos abelianos**, y todo lo que demostremos sobre módulos vale para ellos.

**$R^n$.** Las listas $(r_1,\dots,r_n)$ con $r_i \in R$, con la suma y la multiplicación por escalares componente a componente, forman un $R$-módulo. En particular, $R$ mismo es un $R$-módulo, multiplicando por la izquierda.

**Ideales.** Un **ideal** de $R$ es un subconjunto $I \subseteq R$ que es un subgrupo de $(R,+)$ y cumple $ra \in I$ para todo $r \in R$ y $a \in I$, como en [[Subanillos e ideales]]. Esa condición dice justamente que $I$ es cerrado bajo la multiplicación por escalares, así que todo ideal es un $R$-módulo. Por ejemplo, $n\mathbb{Z}$ es un $\mathbb{Z}$-módulo.

**Cocientes de $R$.** Si $I$ es un ideal, el grupo cociente $R/I$, formado por las clases $a+I$, es un $R$-módulo con $r(a+I)=ra+I$. Está bien definido: si $a+I=a'+I$, entonces $a-a' \in I$, y $ra-ra'=r(a-a') \in I$. Por ejemplo, $\mathbb{Z}_n=\mathbb{Z}/n\mathbb{Z}$ es un $\mathbb{Z}$-módulo, que es simplemente el grupo $\mathbb{Z}_n$.

**Un espacio vectorial con un operador.** Sea $V$ un espacio vectorial sobre $K$ y sea $T: V \to V$ una función lineal. Definiendo $f·v=f(T)(v)$ para $f \in K[x]$, es decir, $(c_0+c_1x+\cdots+c_kx^k)·v=c_0v+c_1T(v)+\cdots+c_kT^k(v)$, el espacio $V$ se vuelve un $K[x]$-módulo. La variable $x$ actúa como $T$. Por ejemplo, con $V=\mathbb{R}^2$ y $T(a,b)=(2a,3b)$, se tiene $x·(1,1)=T(1,1)=(2,3)$ y

$$
(x^2-1)·(1,1)=T^2(1,1)-(1,1)=(4,9)-(1,1)=(3,8).
$$

Es raro a primera vista que un polinomio multiplique a un vector, pero no es más que una forma compacta de escribir combinaciones de $v$, $T(v)$, $T^2(v)$, etc. Este ejemplo es el que conecta los módulos con las matrices, en [[Matrices y formas canónicas]].

![[modulos-operador-en-el-plano.svg|Un plano con cuadrícula y cuatro flechas desde el origen: en azul v igual a 1 1, en verde x por v igual a 2 3, en naranjo x al cuadrado por v igual a 4 9, y en morado x al cuadrado menos 1 por v igual a 3 8; una flecha gris punteada que representa menos v va de la punta naranja a la punta morada|380]]

*Con $T(a,b)=(2a,3b)$, multiplicar por $x$ es aplicar $T$: de $v=(1,1)$, en azul, se pasa a $x\cdot v=(2,3)$, en verde, y a $x^2\cdot v=(4,9)$, en naranjo. Restando $v$, la flecha gris punteada, se llega a $(x^2-1)\cdot v=(3,8)$, en morado.*

Este ejemplo muestra también que un módulo no es solo un grupo: es un grupo **junto con** una manera de multiplicar por escalares, y un mismo grupo puede ser módulo de varias maneras. El espacio $\mathbb{R}^2$ con $T=\mathrm{id}$ y con $T(a,b)=(2a,3b)$ son dos $\mathbb{R}[x]$-módulos distintos sobre el mismo grupo. En el primero, $x·v=v$ para todo $v$, y el polinomio $x-1$ anula a todo el módulo. En el segundo, $(x-1)·(1,1)=(2,3)-(1,1)=(1,2) \neq 0$, y lo que anula a todo el módulo es $(x-2)(x-3)$: $(x-2)(x-3)·(a,b)=(T-2)(T-3)(a,b)=(T-2)(-a,0)=(0,0)$. Así, toda la información sobre $T$ queda guardada en cómo actúa $x$, y estudiar el operador es lo mismo que estudiar su $K[x]$-módulo.

## Lo que cambia respecto de los espacios vectoriales

En un espacio vectorial, si $\lambda v=0$ con $\lambda \neq 0$, entonces $v=0$, porque se puede multiplicar por $\lambda^{-1}$. En un módulo eso falla: en el $\mathbb{Z}$-módulo $\mathbb{Z}_6$, se tiene $3·[2]=[6]=[0]$, con $3 \neq 0$ y $[2] \neq [0]$.

>[!definicion] Definición
> Un elemento $m \in M$ es de **torsión** si $rm=0$ para algún $r \in R$ distinto de $0$. El módulo es **libre de torsión** si su único elemento de torsión es $0$, y es **de torsión** si todos sus elementos lo son.

Por ejemplo, $\mathbb{Z}^n$ es libre de torsión, y todo grupo abeliano finito es de torsión como $\mathbb{Z}$-módulo, porque, por **el orden de un elemento divide al orden del grupo** de [[Clases laterales y teorema de Lagrange]], $|A|·a=0$ para todo $a$. La torsión es lo que distingue a los módulos de los espacios vectoriales, y el teorema de estructura dirá que, sobre los anillos buenos, un módulo es una parte libre más una parte de torsión.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que en un $R$-módulo, $r(-m)=-(rm)$ y $(-r)m=-(rm)$.
>>[!demostracion]- Solución
>> Por el axioma 1, $rm+r(-m)=r(m+(-m))=r0=0$, así que $r(-m)$ es el inverso aditivo de $rm$. Por el axioma 2, $rm+(-r)m=(r+(-r))m=0m=0$, así que $(-r)m=-(rm)$.

>[!ejercicio] Ejercicio
> Demuestra que si $R$ es un dominio de integridad, los elementos de torsión de un $R$-módulo $M$ forman un subgrupo.
>>[!demostracion]- Solución
>> El $0$ es de torsión, porque $1·0=0$. Si $rm=0$ y $sn=0$ con $r,s \neq 0$, entonces $rs \neq 0$, porque $R$ no tiene divisores de cero, y $rs(m-n)=s(rm)-r(sn)=0$. Luego $m-n$ es de torsión, y por el **criterio en un paso** de [[Subgrupos]], los elementos de torsión forman un subgrupo.

>[!ejercicio] Ejercicio
> Sea $V=\mathbb{R}^2$ con $T(a,b)=(-b,a)$, la rotación en $90^\circ$. Calcula $(x^2+1)·v$ en el $\mathbb{R}[x]$-módulo que define $T$.
>>[!demostracion]- Solución
>> $(x^2+1)·v=T(T(v))+v$. Como $T(T(a,b))=T(-b,a)=(-a,-b)$, se tiene $(x^2+1)·(a,b)=(0,0)$. Así, todo vector es de torsión: el polinomio $x^2+1$ anula a todo el módulo, porque girar dos veces en $90^\circ$ es multiplicar por $-1$.
