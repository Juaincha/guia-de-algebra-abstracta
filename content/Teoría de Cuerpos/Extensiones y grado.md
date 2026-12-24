---
description: Las extensiones de cuerpos, el grado de una extensión como dimensión de un espacio vectorial, los ejemplos C sobre R y Q(√2) sobre Q, y el cuerpo K(α) generado por un elemento.
---
En [[Subcuerpos y homomorfismos de cuerpos]] vimos cuerpos dentro de otros, como $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt{2}) \subseteq \mathbb{R} \subseteq \mathbb{C}$. La teoría de cuerpos los mira desde abajo hacia arriba: se parte de un cuerpo $K$ y se estudian los cuerpos más grandes que lo contienen. La forma de medir cuánto más grande es uno que otro es la dimensión de [[Espacios vectoriales sobre un cuerpo]].

## Extensiones

>[!definicion] Definición
> Una **extensión** de un cuerpo $K$ es un cuerpo $L$ que contiene a $K$ como subcuerpo. Se escribe $L/K$, que se lee "$L$ sobre $K$". Si además $K \subseteq F \subseteq L$ con $F$ un subcuerpo, decimos que $F$ es un **cuerpo intermedio**.

La barra no es un cociente: es solo notación. Por ejemplo, $\mathbb{C}/\mathbb{R}$, $\mathbb{R}/\mathbb{Q}$ y $\mathbb{Q}(\sqrt{2})/\mathbb{Q}$ son extensiones, y $\mathbb{Q}(\sqrt{2})$ es un cuerpo intermedio de $\mathbb{R}/\mathbb{Q}$.

## El grado

Como vimos en [[Espacios vectoriales sobre un cuerpo]], si $L/K$ es una extensión, $L$ es un espacio vectorial sobre $K$, con la multiplicación de $L$ como multiplicación por escalares.

>[!definicion] Definición
> El **grado** de la extensión $L/K$ es $[L:K]=\dim_K L$. Si es finito, decimos que $L/K$ es una **extensión finita**; si no, que es **infinita**.

**Ejemplos.**
- $[\mathbb{C}:\mathbb{R}]=2$, porque $1,i$ es una base de $\mathbb{C}$ sobre $\mathbb{R}$.
- $[\mathbb{Q}(\sqrt{2}):\mathbb{Q}]=2$, porque $1,\sqrt{2}$ es una base: generan por la definición de $\mathbb{Q}(\sqrt{2})$, y son independientes por el primer ejercicio de [[Espacios vectoriales sobre un cuerpo]].
- $[K:K]=1$, con base $1$.
- $[\mathbb{R}:\mathbb{Q}]$ es infinito. Si fuera $n$, todo número real tendría $n$ coordenadas racionales, así que $\mathbb{R}$ estaría en biyección con $\mathbb{Q}^n$. Pero $\mathbb{Q}^n$ es **numerable**, es decir, sus elementos se pueden poner en una lista infinita, mientras que $\mathbb{R}$ no se puede listar así, por el argumento diagonal de Cantor, que vemos en [[Conjuntos numerables]] y en [[Números trascendentes]]. Este ejemplo muestra que hay extensiones de grado infinito; en el resto de la sección nos concentramos en las finitas.

>[!general] Grado uno
>>[!teorema] Teorema
>> Sea $L/K$ una extensión. Luego $[L:K]=1$ si y solo si $L=K$.
>
>>[!demostracion] Demostración
>> Si $L=K$, la base es $1$. Si $[L:K]=1$, sea $w$ una base de un solo vector. Como $1 \in L$, $1=\lambda w$ con $\lambda \in K$, y $\lambda \neq 0$, así que $w=\lambda^{-1} \in K$. Luego todo $v \in L$ es $v=\mu w=\mu\lambda^{-1}$ para algún $\mu \in K$, así que $v \in K$. Por lo tanto $L=K$.

## Extensiones de cuerpos finitos

El grado da enseguida información sobre el tamaño.

>[!general] Tamaño de una extensión finita
>>[!teorema] Teorema
>> Si $K$ es finito y $[L:K]=n$, entonces $|L|=|K|^n$.
>
>>[!demostracion] Demostración
>> Es **coordenadas en una base**, de [[Espacios vectoriales sobre un cuerpo]].

Por ejemplo, ningún cuerpo que contenga a $\mathbb{Z}_2$ puede tener $6$ elementos, porque $6$ no es una potencia de $2$. En [[Cuerpos finitos]] usaremos esto para ver que todo cuerpo finito tiene $p^n$ elementos.

## El cuerpo generado por un elemento

>[!definicion] Definición
> Sea $L/K$ una extensión y sea $\alpha \in L$. El cuerpo $K(\alpha)$ es el subcuerpo más pequeño de $L$ que contiene a $K$ y a $\alpha$, es decir, la intersección de todos los subcuerpos de $L$ que contienen a $K$ y a $\alpha$. Se dice que $K(\alpha)$ se obtiene **adjuntando** $\alpha$ a $K$. Del mismo modo, $K(\alpha,\beta)$ es el más pequeño que contiene a $K$, $\alpha$ y $\beta$.

Por la **intersección de subcuerpos**, de [[Subcuerpos y homomorfismos de cuerpos]], $K(\alpha)$ es un subcuerpo. Como contiene a $K$ y a $\alpha$, y es cerrado bajo las operaciones, contiene a todas las expresiones que se pueden formar con elementos de $K$ y $\alpha$ sumando, restando, multiplicando y dividiendo.

**Ejemplos.**
- $\mathbb{Q}(\sqrt{2})$, definido así dentro de $\mathbb{R}$, coincide con el conjunto $\{a+b\sqrt{2} \mid a,b \in \mathbb{Q}\}$ de [[Subcuerpos y homomorfismos de cuerpos]]: ese conjunto es un subcuerpo que contiene a $\mathbb{Q}$ y a $\sqrt{2}$, y todo subcuerpo que los contenga contiene a todos los $a+b\sqrt{2}$.
- $\mathbb{R}(i)=\mathbb{C}$, porque todo subcuerpo de $\mathbb{C}$ que contiene a $\mathbb{R}$ y a $i$ contiene a todos los $a+bi$.
- $\mathbb{Q}(\sqrt[3]{2}) \subseteq \mathbb{R}$ contiene a $\sqrt[3]{2}$ y a $\sqrt[3]{4}=(\sqrt[3]{2})^2$. En [[Elementos algebraicos y polinomio mínimo]] veremos que es exactamente $\{a+b\sqrt[3]{2}+c\sqrt[3]{4} \mid a,b,c \in \mathbb{Q}\}$, de grado $3$ sobre $\mathbb{Q}$.

La definición de $K(\alpha)$ como "el más pequeño" no dice cómo son sus elementos, y a primera vista podrían ser expresiones muy complicadas, con fracciones dentro de fracciones. En $\mathbb{Q}(\sqrt{2})$ todas se simplifican a la forma $a+b\sqrt{2}$, multiplicando por el conjugado. Por ejemplo,

$$
\frac{1+\sqrt{2}}{3-\sqrt{2}}=\frac{(1+\sqrt{2})(3+\sqrt{2})}{(3-\sqrt{2})(3+\sqrt{2})}=\frac{5+4\sqrt{2}}{7}=\frac{5}{7}+\frac{4}{7}\sqrt{2}.
$$

Esto funciona porque $\sqrt{2}$ cumple $(\sqrt{2})^2=2$, una ecuación con coeficientes racionales que permite bajar cualquier potencia de $\sqrt{2}$. Para un número como $\pi$, que no cumple ninguna ecuación así, en $\mathbb{Q}(\pi)$ hay elementos como $\frac{\pi^2+1}{\pi-3}$ que no se reducen a un polinomio en $\pi$. La diferencia entre estos dos casos es el tema de [[Elementos algebraicos y polinomio mínimo]].

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $[\mathbb{Q}(i):\mathbb{Q}]=2$.
>>[!demostracion]- Solución
>> Como en $\mathbb{Q}(\sqrt{2})$, el conjunto $\{a+bi \mid a,b \in \mathbb{Q}\}$ es un subcuerpo de $\mathbb{C}$ que contiene a $\mathbb{Q}$ y a $i$, y todo subcuerpo que los contenga contiene a todos los $a+bi$, así que es $\mathbb{Q}(i)$. Luego $1,i$ generan. Son independientes: si $a+bi=0$ con $a,b$ racionales, entonces $a=b=0$, porque un número complejo es $0$ solo si su parte real y su parte imaginaria lo son. Luego $1,i$ es una base y el grado es $2$.

>[!ejercicio] Ejercicio
> Demuestra que si $[L:K]$ es un número primo, entonces no hay cuerpos intermedios distintos de $K$ y de $L$. (Usa la [[Ley de la torre]].)
>>[!demostracion]- Solución
>> Sea $F$ un cuerpo intermedio. Por la **ley de la torre**, $[L:K]=[L:F]·[F:K]$. Como $[L:K]$ es primo, uno de los factores es $1$, y por **grado uno**, $F=K$ o $L=F$.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Q}(1+\sqrt{2})=\mathbb{Q}(\sqrt{2})$.
>>[!demostracion]- Solución
>> Como $1+\sqrt{2} \in \mathbb{Q}(\sqrt{2})$, y $\mathbb{Q}(\sqrt{2})$ es un subcuerpo que contiene a $\mathbb{Q}$, contiene a $\mathbb{Q}(1+\sqrt{2})$, el más pequeño con esa propiedad. Recíprocamente, $\mathbb{Q}(1+\sqrt{2})$ contiene a $(1+\sqrt{2})-1=\sqrt{2}$, así que contiene a $\mathbb{Q}(\sqrt{2})$. Por ambas inclusiones, son iguales.
