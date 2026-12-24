---
description: Lo mínimo de álgebra lineal que usa la teoría de cuerpos, sobre un cuerpo cualquiera, con combinaciones lineales, independencia, bases, el lema del intercambio y la demostración de que todas las bases tienen el mismo tamaño.
---
La herramienta principal de la teoría de cuerpos es mirar un cuerpo grande como un espacio vectorial sobre uno más pequeño. Por ejemplo, todo número complejo se escribe como $a·1+b·i$ con $a,b \in \mathbb{R}$, igual que un vector del plano se escribe con dos coordenadas. En todo el artículo, $K$ es un cuerpo, como en [[Definición de cuerpo]].

## Definición

>[!definicion] Definición
> Un **espacio vectorial** sobre $K$ es un grupo abeliano $(V,+)$ junto con una multiplicación por escalares $K \times V \to V$, $(\lambda,v) \mapsto \lambda v$, tal que, para todo $\lambda,\mu \in K$ y $u,v \in V$:
> 1. $\lambda(u+v)=\lambda u+\lambda v$.
> 2. $(\lambda+\mu)v=\lambda v+\mu v$.
> 3. $(\lambda\mu)v=\lambda(\mu v)$.
> 4. $1v=v$.
>
> Los elementos de $V$ se llaman **vectores** y los de $K$, **escalares**.

**Ejemplos.**
- $K^n$, las listas $(a_1,\dots,a_n)$ con $a_i \in K$, con la suma y la multiplicación por escalares componente a componente.
- Los polinomios con coeficientes en $K$, sumando coeficiente a coeficiente y multiplicando cada coeficiente por el escalar.
- **El ejemplo que importa aquí:** si $K$ es un subcuerpo de un cuerpo $L$, entonces $L$ es un espacio vectorial sobre $K$, con su propia suma y con la multiplicación de $L$ como multiplicación por escalares. Los cuatro axiomas son la distributividad, la asociatividad y el neutro de la multiplicación de $L$. Así, $\mathbb{C}$ es un espacio vectorial sobre $\mathbb{R}$, y $\mathbb{R}$ es un espacio vectorial sobre $\mathbb{Q}$.

Como en un cuerpo, de los axiomas se deduce que $0v=0$ y $(-1)v=-v$: por ejemplo, $0v=(0+0)v=0v+0v$, y restando $0v$ se obtiene $0v=0$.

Un **subespacio** de $V$ es un subconjunto $W \subseteq V$ que contiene al $0$ y es cerrado bajo sumas y bajo multiplicación por escalares: si $u,w \in W$ y $\lambda \in K$, entonces $u+w \in W$ y $\lambda w \in W$. Con las mismas operaciones, $W$ es un espacio vectorial sobre $K$, porque los axiomas se heredan de $V$. Por ejemplo, si $K \subseteq F \subseteq L$ son cuerpos, $F$ es un subespacio de $L$ mirado como espacio vectorial sobre $K$: la suma de dos elementos de $F$ y el producto de un elemento de $K$ por uno de $F$ quedan en $F$. Así, $\mathbb{Q}(\sqrt{2})$ es un subespacio de $\mathbb{R}$ sobre $\mathbb{Q}$.

## Combinaciones lineales y bases

>[!definicion] Definición
> Sean $v_1,\dots,v_n \in V$.
> 1. Una **combinación lineal** de ellos es un vector $\lambda_1v_1+\cdots+\lambda_nv_n$ con $\lambda_i \in K$.
> 2. Los $v_i$ **generan** $V$ si todo vector de $V$ es una combinación lineal de ellos.
> 3. Los $v_i$ son **linealmente independientes** si $\lambda_1v_1+\cdots+\lambda_nv_n=0$ implica $\lambda_1=\cdots=\lambda_n=0$.
> 4. Una **base** de $V$ es una lista de vectores linealmente independientes que generan $V$.

Por ejemplo, $1$ e $i$ forman una base de $\mathbb{C}$ sobre $\mathbb{R}$: todo $z$ es $a·1+b·i$, y si $a·1+b·i=0$ con $a,b$ reales, entonces $a=b=0$.

La independencia dice, en palabras, que **ningún vector de la lista sobra**: los $v_i$ son linealmente dependientes si y solo si alguno de ellos es combinación lineal de los demás. En efecto, si $\lambda_1v_1+\cdots+\lambda_nv_n=0$ con $\lambda_j \neq 0$, despejando,

$$
v_j=-\lambda_j^{-1}\sum_{i \neq j}\lambda_iv_i,
$$

y recíprocamente, si $v_j=\sum_{i \neq j}\mu_iv_i$, entonces $\sum_{i \neq j}\mu_iv_i-1·v_j=0$ es una combinación con un coeficiente $-1 \neq 0$. Aquí se usa que $\lambda_j$ tiene inverso, es decir, que $K$ es un cuerpo. Por ejemplo, en $\mathbb{R}$ sobre $\mathbb{Q}$, los números $1$, $\sqrt{2}$ y $\sqrt{8}$ son dependientes, porque $\sqrt{8}=2\sqrt{2}$, es decir, $0·1+2·\sqrt{2}-1·\sqrt{8}=0$. Sobre $\mathbb{Q}$, el vector $\sqrt{8}$ no aporta nada que $\sqrt{2}$ no tuviera.

![[cuerpos-c-como-plano.svg|El plano complejo con los vectores 1 en el eje real e i en el eje imaginario dibujados en azul, y el número 3 más 2i dibujado como la suma de 3 veces 1 y 2 veces i, en naranjo|420]]

*$\mathbb{C}$ como espacio vectorial sobre $\mathbb{R}$, con la base $1,i$. Las coordenadas de $3+2i$ en esa base son $(3,2)$.*

>[!general] Coordenadas en una base
>>[!teorema] Teorema
>> Sea $v_1,\dots,v_n$ una base de $V$. Luego todo $v \in V$ se escribe de una única manera como $v=\lambda_1v_1+\cdots+\lambda_nv_n$. En particular, si $K$ es finito, $V$ tiene exactamente $|K|^n$ elementos.
>
>>[!demostracion] Demostración
>> Como los $v_i$ generan, todo $v$ es una combinación lineal de ellos. Si $v=\sum \lambda_iv_i=\sum \mu_iv_i$, restando, $\sum (\lambda_i-\mu_i)v_i=0$, y por la independencia, $\lambda_i=\mu_i$ para todo $i$. Luego la función $K^n \to V$, $(\lambda_1,\dots,\lambda_n) \mapsto \sum \lambda_iv_i$, es biyectiva, y si $K$ es finito, $|V|=|K^n|=|K|^n$.

Los escalares $\lambda_i$ se llaman las **coordenadas** de $v$ en la base.

## Todas las bases tienen el mismo tamaño

El resultado central es que un conjunto independiente nunca tiene más vectores que uno generador.

>[!general] Lema del intercambio
>>[!teorema] Teorema
>> Si $v_1,\dots,v_m$ generan $V$ y $w_1,\dots,w_n \in V$ son linealmente independientes, entonces $n \leq m$.
>
>>[!demostracion] Demostración
>> Demostramos por inducción sobre $k$, para $0 \leq k \leq \min(n,m)$, que reordenando los $v_i$, la lista $w_1,\dots,w_k,v_{k+1},\dots,v_m$ genera $V$. Para $k=0$ es la hipótesis.
>>
>> Supongamos que vale para $k<\min(n,m)$. Como esa lista genera, $w_{k+1}=\mu_1w_1+\cdots+\mu_kw_k+\lambda_{k+1}v_{k+1}+\cdots+\lambda_mv_m$. Algún $\lambda_j$ es distinto de $0$, porque si no, $w_{k+1}-\mu_1w_1-\cdots-\mu_kw_k=0$ sería una combinación con un coeficiente $1 \neq 0$, contradiciendo la independencia de los $w$. Reordenando, $\lambda_{k+1} \neq 0$, y despejando,
>>
>> $$
>> v_{k+1}=\lambda_{k+1}^{-1}\left(w_{k+1}-\mu_1w_1-\cdots-\mu_kw_k-\lambda_{k+2}v_{k+2}-\cdots-\lambda_mv_m\right).
>> $$
>>
>> Luego $v_{k+1}$ es combinación de $w_1,\dots,w_{k+1},v_{k+2},\dots,v_m$, y como la lista anterior generaba $V$, la nueva lista $w_1,\dots,w_{k+1},v_{k+2},\dots,v_m$ también lo genera.
>>
>> Si fuera $n>m$, con $k=m$ obtendríamos que $w_1,\dots,w_m$ generan $V$. Entonces $w_{m+1}$ sería una combinación de $w_1,\dots,w_m$, lo cual contradice la independencia. Por lo tanto $n \leq m$.

La demostración cambia los $v$ por los $w$ de a uno, sin perder la propiedad de generar. Veámosla en $\mathbb{R}^2$, con los generadores $v_1=(1,0)$, $v_2=(0,1)$ y los independientes $w_1=(1,1)$, $w_2=(1,-1)$. Como $w_1=1·v_1+1·v_2$ tiene coeficiente distinto de $0$ en $v_1$, despejamos $v_1=w_1-v_2$, y la lista $w_1,v_2$ genera. Después, $w_2=1·w_1-2·v_2$ tiene coeficiente $-2 \neq 0$ en $v_2$, así que $v_2=\frac{1}{2}(w_1-w_2)$, y la lista $w_1,w_2$ genera. Si hubiera un tercer independiente $w_3$, sería combinación de $w_1,w_2$, lo que es imposible: por eso en el plano no hay tres vectores independientes.

>[!general] Invariancia de la dimensión
>>[!teorema] Teorema
>> Si $V$ tiene una base con $n$ vectores, entonces toda base de $V$ tiene $n$ vectores.
>
>>[!demostracion] Demostración
>> Sean $v_1,\dots,v_n$ y $w_1,\dots,w_m$ dos bases. Como los $v_i$ generan y los $w_j$ son independientes, por el **lema del intercambio**, $m \leq n$. Intercambiando los papeles, $n \leq m$. Por lo tanto $m=n$.

>[!definicion] Definición
> Si $V$ tiene una base finita, su **dimensión** $\dim_K V$ es la cantidad de vectores de cualquiera de sus bases, y decimos que $V$ tiene **dimensión finita**. Si no tiene una base finita, decimos que tiene **dimensión infinita**.

Por ejemplo, $\dim_K K^n=n$, con la base $(1,0,\dots,0),\dots,(0,\dots,0,1)$, y $\dim_{\mathbb{R}} \mathbb{C}=2$. Por el **lema del intercambio**, en un espacio de dimensión $n$ no hay más de $n$ vectores independientes.

>[!general] De un generador se obtiene una base
>>[!teorema] Teorema
>> Si $v_1,\dots,v_m$ generan $V$, alguna sublista de ellos es una base de $V$. En particular, $V$ tiene dimensión finita y $\dim_K V \leq m$.
>
>>[!demostracion] Demostración
>> Si los $v_i$ son independientes, son una base. Si no, hay una combinación $\sum \lambda_iv_i=0$ con algún $\lambda_j \neq 0$, y despejando, $v_j=-\lambda_j^{-1}\sum_{i \neq j}\lambda_iv_i$. Luego, al quitar $v_j$, los vectores restantes siguen generando $V$. Repitiendo, como la lista es finita, se llega a una sublista que genera y es independiente. Si $V=\{0\}$, la lista vacía es una base, con dimensión $0$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $1$ y $\sqrt{2}$ son linealmente independientes sobre $\mathbb{Q}$.
>>[!demostracion]- Solución
>> Sea $a·1+b\sqrt{2}=0$ con $a,b \in \mathbb{Q}$. Si $b \neq 0$, entonces $\sqrt{2}=-\frac{a}{b} \in \mathbb{Q}$, lo cual es falso porque $\sqrt{2}$ es irracional. Luego $b=0$, y entonces $a=0$.

>[!ejercicio] Ejercicio
> En $\mathbb{R}^2$ sobre $\mathbb{R}$, demuestra que $(1,1)$ y $(1,-1)$ forman una base y calcula las coordenadas de $(3,5)$.
>>[!demostracion]- Solución
>> Si $a(1,1)+b(1,-1)=(x,y)$, entonces $a+b=x$ y $a-b=y$, así que $a=\frac{x+y}{2}$ y $b=\frac{x-y}{2}$. Esto muestra que generan, y con $x=y=0$ da $a=b=0$, así que son independientes. Para $(3,5)$, las coordenadas son $a=4$ y $b=-1$: $4(1,1)-(1,-1)=(3,5)$.

>[!ejercicio] Ejercicio
> ¿Cuántos elementos tiene un espacio vectorial de dimensión $3$ sobre $\mathbb{Z}_2$? Enuméralos para $V=\mathbb{Z}_2^3$.
>>[!demostracion]- Solución
>> Por **coordenadas en una base**, tiene $2^3=8$ elementos. En $\mathbb{Z}_2^3$ son las ocho listas de ceros y unos: $(0,0,0)$, $(1,0,0)$, $(0,1,0)$, $(0,0,1)$, $(1,1,0)$, $(1,0,1)$, $(0,1,1)$ y $(1,1,1)$.
