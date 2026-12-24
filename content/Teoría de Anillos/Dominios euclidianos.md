---
description: Los dominios euclidianos, donde se puede dividir con un resto más pequeño, con Z, los polinomios sobre un cuerpo y los enteros de Gauss como ejemplos, y el algoritmo de Euclides para calcular un máximo común divisor.
---
En $\mathbb{Z}$ se puede dividir con resto: el **algoritmo de la división** de [[Grupo aditivo de enteros mod n]] da $a=qn+r$ con $0 \leq r<n$. En [[Anillos de polinomios]] vimos que en $K[x]$ pasa lo mismo, con un resto de grado menor. En ambos casos, esa división fue la herramienta para demostrar que todos los ideales son principales. Un dominio euclidiano es un dominio donde se puede dividir así, con alguna forma de medir que el resto es "más pequeño".

## Definición

>[!definicion] Definición
> Un **dominio euclidiano** es un dominio de integridad $R$ junto con una función $\delta: R \setminus \{0\} \to \mathbb{N}_0$ tal que, para todo $a,b \in R$ con $b \neq 0$, existen $q,r \in R$ con
>
> $$
> a=q·b+r, \qquad r=0 \ \text{ o } \ \delta(r)<\delta(b).
> $$
>
> La función $\delta$ se llama **norma euclidiana**, $q$ es un **cociente** y $r$ un **resto**.

A diferencia de $\mathbb{Z}$, no se pide que $q$ y $r$ sean únicos. Lo que importa es que exista una división cuyo resto sea más pequeño que el divisor.

## Los ejemplos principales

**Los enteros.** $\mathbb{Z}$ es un dominio euclidiano con $\delta(a)=|a|$. Sean $a,b$ con $b \neq 0$. Por el algoritmo de la división con $n=|b|$, $a=q'|b|+r$ con $0 \leq r<|b|$. Si $b>0$, tomamos $q=q'$, y si $b<0$, tomamos $q=-q'$. En ambos casos $a=q·b+r$, con $r=0$ o $|r|<|b|$.

**Los polinomios sobre un cuerpo.** $K[x]$ es un dominio euclidiano con $\delta(f)=\deg f$. Es un dominio por el **grado de un producto**, y la división es la **división con resto**, ambos de [[Anillos de polinomios]].

**Los enteros de Gauss.** Sea $\mathbb{Z}[i]=\{a+bi \mid a,b \in \mathbb{Z}\}$, el subanillo de $\mathbb{C}$ que vimos en [[Subanillos e ideales]]. Por ser subanillo de un cuerpo, es un dominio. Su norma es $N(a+bi)=a^2+b^2=|a+bi|^2$, que es multiplicativa porque $|zw|^2=|z|^2|w|^2$.

>[!general] Z[i] es euclidiano
>>[!teorema] Teorema
>> $\mathbb{Z}[i]$ es un dominio euclidiano con la norma $N(a+bi)=a^2+b^2$.
>
>>[!demostracion] Demostración
>> Sean $a,b \in \mathbb{Z}[i]$ con $b \neq 0$. En $\mathbb{C}$, el cociente $\frac{a}{b}$ es un número $x+yi$ con $x,y \in \mathbb{Q}$. Sean $m,n \in \mathbb{Z}$ los enteros más cercanos a $x$ y a $y$, de modo que $|x-m| \leq \frac{1}{2}$ y $|y-n| \leq \frac{1}{2}$, y sea $q=m+ni \in \mathbb{Z}[i]$. Sea $r=a-q·b$, que está en $\mathbb{Z}[i]$ porque $a$, $q$ y $b$ lo están. Luego $a=q·b+r$, y como la norma es multiplicativa en $\mathbb{C}$:
>>
>> $$
>> N(r)=\left|\frac{a}{b}-q\right|^2|b|^2=\left((x-m)^2+(y-n)^2\right)N(b) \leq \left(\frac{1}{4}+\frac{1}{4}\right)N(b)<N(b).
>> $$
>>
>> Por lo tanto $r=0$ o $N(r)<N(b)$.

La idea es geométrica: los enteros de Gauss forman una red de cuadrados de lado $1$ en el plano complejo, y todo punto del plano está a distancia a lo más $\frac{\sqrt{2}}{2}$ de algún punto de la red. Ese punto más cercano a $\frac{a}{b}$ es el cociente.

![[anillos-division-gauss.svg|La red de los enteros de Gauss entre 0 y 4 más 4i; el punto a sobre b, igual a 12 quintos más 11 quintos i, cae dentro del cuadrado turquesa de esquina 2 más 2i, y una flecha lo une con q igual a 2 más 2i, rodeado por un círculo punteado de radio raíz de 2 sobre 2|460]]

*La división de $a=7+2i$ por $b=2-i$. En $\mathbb{C}$, $\frac{a}{b}=\frac{12}{5}+\frac{11}{5}i$, y el punto más cercano de la red es $q=2+2i$. El resto es $r=a-q·b=1$, de norma $1<N(b)=5$.*

## El algoritmo de Euclides

En un dominio euclidiano, la división repetida permite encontrar un generador del ideal $\langle a \rangle+\langle b \rangle=\{r·a+s·b \mid r,s \in R\}$, que es el ideal de [[Subanillos e ideales]] formado por las combinaciones de $a$ y $b$.

>[!general] El ideal no cambia al dividir
>>[!teorema] Teorema
>> Sean $a,b,q,r \in R$ con $a=q·b+r$. Luego $\langle a \rangle+\langle b \rangle=\langle b \rangle+\langle r \rangle$.
>
>>[!demostracion] Demostración
>> Como $r=a-q·b$, todo $s·b+t·r$ se escribe como $t·a+(s-tq)·b$, así que $\langle b \rangle+\langle r \rangle \subseteq \langle a \rangle+\langle b \rangle$. Como $a=q·b+r$, todo $s·a+t·b$ se escribe como $(sq+t)·b+s·r$, así que $\langle a \rangle+\langle b \rangle \subseteq \langle b \rangle+\langle r \rangle$. Por ambas inclusiones, son iguales.

El **algoritmo de Euclides** divide $a$ por $b$, luego $b$ por el resto, luego el resto anterior por el nuevo, y así sucesivamente. La norma de los restos baja en cada paso, y una sucesión de naturales no puede bajar para siempre, así que algún resto es $0$. Si $d$ es el último resto distinto de $0$, al dividir por $d$ el resto es $0$, y por el teorema, en cada paso el ideal es el mismo:

$$
\langle a \rangle+\langle b \rangle=\cdots=\langle d \rangle+\langle 0 \rangle=\langle d \rangle.
$$

Así, $d$ es una combinación de $a$ y $b$, y divide a ambos. En [[Dominios de ideales principales]] veremos que esto dice que $d$ es un máximo común divisor de $a$ y $b$.

**Ejemplo.** En $\mathbb{Z}$, con $a=252$ y $b=198$:

$$
\begin{aligned}
252&=1·198+54,\\
198&=3·54+36,\\
54&=1·36+18,\\
36&=2·18.
\end{aligned}
$$

El último resto distinto de $0$ es $18$, así que $\langle 252 \rangle+\langle 198 \rangle=\langle 18 \rangle$. Recorriendo las divisiones hacia atrás se obtiene la combinación: $18=54-36=54-(198-3·54)=4·54-198=4·(252-198)-198=4·252-5·198$.

**Ejemplo en $\mathbb{Z}[i]$.** El algoritmo funciona igual con los enteros de Gauss, usando en cada paso la división de la demostración de **$\mathbb{Z}[i]$ es euclidiano**: se calcula $\frac{a}{b}$ en $\mathbb{C}$ y se redondea cada coordenada al entero más cercano. Sean $a=4+7i$ y $b=8-i$.

1. $\frac{4+7i}{8-i}=\frac{(4+7i)(8+i)}{65}=\frac{25+60i}{65} \approx 0{,}38+0{,}92i$, que se redondea a $q=i$. El resto es $4+7i-i(8-i)=4+7i-(1+8i)=3-i$, de norma $10<65$.
2. $\frac{8-i}{3-i}=\frac{(8-i)(3+i)}{10}=\frac{25+5i}{10}=2{,}5+0{,}5i$. Aquí hay empate al redondear, y cualquier elección sirve; con $q=2$, el resto es $8-i-2(3-i)=2+i$, de norma $5<10$.
3. $\frac{3-i}{2+i}=\frac{(3-i)(2-i)}{5}=\frac{5-5i}{5}=1-i$, exacto, así que el resto es $0$.

El último resto distinto de $0$ es $2+i$, así que $\langle 4+7i \rangle+\langle 8-i \rangle=\langle 2+i \rangle$. Hacia atrás: $2+i=(8-i)-2(3-i)=(8-i)-2\big((4+7i)-i(8-i)\big)=(1+2i)(8-i)-2(4+7i)$. Se puede comprobar: $(1+2i)(8-i)=10+15i$, y $10+15i-(8+14i)=2+i$.

## Ejercicios

>[!ejercicio] Ejercicio
> Comprueba la división de la figura: calcula $\frac{7+2i}{2-i}$ en $\mathbb{C}$, y verifica que $7+2i=(2+2i)(2-i)+1$.
>>[!demostracion]- Solución
>> Multiplicando por el conjugado, $\frac{7+2i}{2-i}=\frac{(7+2i)(2+i)}{(2-i)(2+i)}=\frac{14+7i+4i+2i^2}{5}=\frac{12+11i}{5}$. Los enteros más cercanos a $\frac{12}{5}=2{,}4$ y a $\frac{11}{5}=2{,}2$ son $2$ y $2$, así que $q=2+2i$. Luego $(2+2i)(2-i)=4-2i+4i-2i^2=6+2i$, y $7+2i-(6+2i)=1$.

>[!ejercicio] Ejercicio
> Usa el algoritmo de Euclides en $\mathbb{Q}[x]$ con $a=x^3-1$ y $b=x^2-1$.
>>[!demostracion]- Solución
>> Dividiendo, $x^3-1=x·(x^2-1)+(x-1)$, y luego $x^2-1=(x+1)·(x-1)+0$. El último resto distinto de $0$ es $x-1$, así que $\langle x^3-1 \rangle+\langle x^2-1 \rangle=\langle x-1 \rangle$. Efectivamente, $x-1=(x^3-1)-x·(x^2-1)$, y $x-1$ divide a ambos polinomios.

>[!ejercicio] Ejercicio
> Sea $R$ un dominio euclidiano y sea $b \neq 0$ un elemento cuya norma $\delta(b)$ es la menor entre las normas de los elementos no nulos. Demuestra que $b$ es una unidad.
>>[!demostracion]- Solución
>> Dividamos $1$ por $b$: $1=q·b+r$ con $r=0$ o $\delta(r)<\delta(b)$. Como $\delta(b)$ es la menor norma posible, no puede ser $\delta(r)<\delta(b)$, así que $r=0$ y $1=q·b$. Luego $b$ es una unidad.
