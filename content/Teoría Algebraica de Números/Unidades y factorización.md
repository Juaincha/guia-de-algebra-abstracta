---
description: "Las unidades de los anillos de enteros cuadráticos, que son finitas en los cuerpos imaginarios e infinitas en los reales, y el ejemplo de Z[√-5], donde 6 se factoriza en irreducibles de dos maneras distintas."
---
En $\mathbb{Z}$, todo entero se factoriza en primos de una sola manera, salvo el orden y los signos. En los anillos de enteros de los cuerpos cuadráticos, la norma permite estudiar la factorización con números enteros, y muestra que a veces la unicidad se pierde. En todo el artículo, $\mathcal{O}$ es el anillo de enteros de un [[Cuerpos cuadráticos|cuerpo cuadrático]] y $N(\alpha)=\alpha\bar{\alpha}$ es su norma.

## Repaso

En un dominio, un elemento distinto de $0$ y no unidad es **irreducible** si no se puede escribir como producto de dos no unidades, y es **primo** si cada vez que divide a un producto divide a uno de los factores, como en [[Divisibilidad en un dominio]]. Por **todo primo es irreducible**, en un dominio los primos son irreducibles. Por un ejercicio de [[Cuerpos cuadráticos]], $\alpha \in \mathcal{O}$ es una unidad si y solo si $N(\alpha)=\pm 1$.

La norma convierte preguntas de divisibilidad en $\mathcal{O}$ en preguntas sobre enteros. Si $\beta$ divide a $\alpha$ en $\mathcal{O}$, es decir, $\alpha=\beta\gamma$ con $\gamma \in \mathcal{O}$, entonces $N(\alpha)=N(\beta)N(\gamma)$, y como las tres normas son enteras, **$N(\beta)$ divide a $N(\alpha)$ en $\mathbb{Z}$**. Así, para buscar los divisores de $\alpha$ basta mirar los elementos cuya norma divide a $N(\alpha)$, que son pocos. Lo usaremos varias veces.

## Unidades

>[!general] Unidades de los cuerpos cuadráticos imaginarios
>>[!teorema] Teorema
>> Sea $d<0$ libre de cuadrados y sea $\mathcal{O}$ el anillo de enteros de $\mathbb{Q}(\sqrt{d})$. Luego:
>> 1. Si $d=-1$, las unidades son $\pm 1,\pm i$.
>> 2. Si $d=-3$, las unidades son las seis raíces sextas de la unidad, $\pm 1,\pm\omega,\pm\omega^2$, con $\omega=\frac{-1+\sqrt{-3}}{2}$.
>> 3. En cualquier otro caso, las unidades son solo $\pm 1$.
>
>>[!demostracion] Demostración
>> Si $d<0$, la norma $N(\alpha)=|\alpha|^2$ es positiva, así que las unidades son los $\alpha$ con $N(\alpha)=1$. Escribiendo $\alpha=\frac{a+b\sqrt{d}}{2}$ con $a,b \in \mathbb{Z}$, que cubre ambos casos del **anillo de enteros de un cuerpo cuadrático**, la condición es $a^2+|d|b^2=4$.
>> - Si $b=0$, entonces $a=\pm 2$ y $\alpha=\pm 1$.
>> - Si $b \neq 0$, entonces $|d|b^2 \leq 4$, así que $|d| \leq 4$. Como $d$ es libre de cuadrados, $d \in \{-1,-2,-3\}$.
>> - Si $d=-1$: $a^2+b^2=4$ con $b \neq 0$ da $a=0$, $b=\pm 2$, es decir, $\alpha=\pm i$.
>> - Si $d=-2$: $a^2+2b^2=4$ con $b \neq 0$ obliga a $2b^2 \leq 4$, $b=\pm 1$ y $a^2=2$, que no tiene solución.
>> - Si $d=-3$: $a^2+3b^2=4$ con $b \neq 0$ da $b=\pm 1$, $a=\pm 1$, que son los cuatro números $\frac{\pm 1 \pm \sqrt{-3}}{2}$, es decir, $\pm\omega$ y $\pm\omega^2$.

La demostración tiene una lectura geométrica. Si $d<0$, la norma $N(\alpha)=|\alpha|^2$ es el cuadrado de la distancia al origen en el plano complejo, así que las unidades son los puntos del anillo sobre el círculo de radio $1$. Como los puntos del anillo forman una red, como en la figura de [[Cuerpos cuadráticos]], el círculo solo puede pasar por una cantidad finita de ellos: cuatro en $\mathbb{Z}[i]$, seis en $\mathbb{Z}[\omega]$ y dos en los demás. Si $d>0$, en cambio, $N(a+b\sqrt{d})=a^2-db^2=\pm 1$ describe hipérbolas, que no son acotadas, y pueden pasar por infinitos puntos del anillo.

![[numeros-unidades-en-el-circulo.svg|Tres redes de puntos azules en el plano complejo, cada una con el círculo de radio 1 dibujado en naranjo con línea punteada; en la red cuadrada de Z de i, el círculo pasa por cuatro puntos, 1, i, menos 1 y menos i; en la red triangular de Z de omega, pasa por seis puntos; en la red de Z de raíz de menos 5, cuyas filas están separadas por raíz de 5, pasa solo por 1 y menos 1; los puntos sobre el círculo están en naranjo|700]]

*Las unidades de los anillos imaginarios son los puntos de la red sobre el círculo de radio $1$, en naranjo: cuatro en $\mathbb{Z}[i]$, seis en $\mathbb{Z}[\omega]$ y dos en $\mathbb{Z}[\sqrt{-5}]$, cuyas filas de puntos están a distancia $\sqrt{5}>1$ del eje real.*

En los cuerpos cuadráticos reales pasa lo contrario: siempre hay infinitas unidades. Por ejemplo, las de $\mathbb{Z}[\sqrt{2}]$ son exactamente los $\pm(1+\sqrt{2})^n$ con $n \in \mathbb{Z}$. Que existan unidades distintas de $\pm 1$ equivale a que la **ecuación de Pell** $a^2-db^2=\pm 1$ tenga soluciones con $b \neq 0$, y en [[La ecuación de Pell]] demostramos que siempre las tiene, aunque la más pequeña puede ser enorme: para $d=61$, es $a=29718$, $b=3805$, con norma $-1$.

## Factorización en irreducibles

>[!general] Existencia de la factorización
>>[!teorema] Teorema
>> En el anillo de enteros $\mathcal{O}$ de un cuerpo cuadrático, todo elemento distinto de $0$ y no unidad es un producto de irreducibles.
>
>>[!demostracion] Demostración
>> Por inducción fuerte sobre $|N(\alpha)| \geq 2$. Si $\alpha$ es irreducible, ya está. Si no, $\alpha=\beta\gamma$ con $\beta,\gamma$ no unidades, así que $|N(\beta)|,|N(\gamma)| \geq 2$, y como $|N(\beta)|·|N(\gamma)|=|N(\alpha)|$, ambos son menores que $|N(\alpha)|$. Por la hipótesis de inducción, $\beta$ y $\gamma$ son productos de irreducibles, y $\alpha$ también.

Lo que puede fallar es la unicidad. En $\mathbb{Z}[\sqrt{-5}]$, que es el anillo de enteros de $\mathbb{Q}(\sqrt{-5})$,

$$
6=2·3=(1+\sqrt{-5})(1-\sqrt{-5}).
$$

Como se ve en [[Divisibilidad en un dominio]], los cuatro factores son irreducibles. Por ejemplo, si $1+\sqrt{-5}=\beta\gamma$ con $\beta,\gamma$ no unidades, sus normas serían divisores de $N(1+\sqrt{-5})=6$ distintos de $1$, con producto $6$, es decir, $2$ y $3$. Pero no hay elementos de norma $2$ ni $3$, porque $a^2+5b^2$ nunca vale $2$ ni $3$: si $b \neq 0$, ya $5b^2 \geq 5$, y si $b=0$, $a^2$ no es $2$ ni $3$. Lo mismo pasa con $2$, de norma $4=2·2$, y con $3$, de norma $9=3·3$. Y no son asociados: las únicas unidades son $\pm 1$, por el teorema anterior, y $2$ no es $\pm(1 \pm \sqrt{-5})$. Así, $\mathbb{Z}[\sqrt{-5}]$ no es un dominio de factorización única. En particular, $2$ es irreducible pero no es primo: divide a $(1+\sqrt{-5})(1-\sqrt{-5})=6$ y no divide a ninguno de los dos factores, porque $\frac{1 \pm \sqrt{-5}}{2} \notin \mathbb{Z}[\sqrt{-5}]$.

Este fenómeno fue el que llevó a Kummer y a Dedekind a inventar los ideales: en [[Factorización de ideales]] veremos que, aunque los elementos no se factorizan de manera única, los ideales sí.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $3$ es irreducible en $\mathbb{Z}[i]$ y que $5$ no lo es.
>>[!demostracion]- Solución
>> $N(3)=9$. Si $3=\beta\gamma$ con no unidades, $N(\beta)=3$, pero $a^2+b^2=3$ no tiene soluciones enteras. En cambio, $5=(2+i)(2-i)$, y $N(2 \pm i)=5$, así que ningún factor es unidad.

>[!ejercicio] Ejercicio
> Encuentra otra factorización de $21$ en $\mathbb{Z}[\sqrt{-5}]$ además de $3·7$.
>>[!demostracion]- Solución
>> No hay elementos de norma $3$ ni $7$, porque $a^2+5b^2 \in \{3,7\}$ no tiene soluciones, así que buscamos elementos de norma $21$, que serán irreducibles. Son $\pm 1 \pm 2\sqrt{-5}$ y $\pm 4 \pm \sqrt{-5}$. Por ejemplo, $(1+2\sqrt{-5})(1-2\sqrt{-5})=1+20=21$ y $(4+\sqrt{-5})(4-\sqrt{-5})=16+5=21$. Así, $21=3·7=(1+2\sqrt{-5})(1-2\sqrt{-5})=(4+\sqrt{-5})(4-\sqrt{-5})$: tres factorizaciones distintas en irreducibles.

>[!ejercicio] Ejercicio
> Verifica que $u=1+\sqrt{2}$ tiene norma $-1$ y calcula $u^2$ y $N(u^2)$.
>>[!demostracion]- Solución
>> $N(u)=1-2=-1$. $u^2=1+2\sqrt{2}+2=3+2\sqrt{2}$, con $N(u^2)=9-8=1=N(u)^2$. Da la solución $3^2-2·2^2=1$ de la ecuación de Pell.
