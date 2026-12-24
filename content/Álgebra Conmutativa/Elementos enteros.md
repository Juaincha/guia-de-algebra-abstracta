---
description: "Los elementos enteros sobre un anillo, que son raíces de polinomios mónicos con coeficientes en él, generalizan a los enteros algebraicos: el criterio con módulos finitamente generados, por qué forman un anillo, y el ejemplo de la cúspide, donde t es entero sobre K[t^2, t^3]."
---
En [[Enteros algebraicos]] vimos que, dentro de $\mathbb{C}$, los números que son raíces de polinomios **mónicos** con coeficientes en $\mathbb{Z}$ se comportan como enteros, y forman un anillo. La misma idea tiene sentido para cualquier par de anillos $A \subseteq B$: un elemento de $B$ es entero sobre $A$ si satisface una ecuación mónica con coeficientes en $A$. En este artículo vemos que casi todo lo que vale para los enteros algebraicos vale en general, con las mismas demostraciones, y vemos un ejemplo geométrico.

En todo el artículo, $A \subseteq B$ son anillos y $B$ es un dominio de integridad, como en [[Dominios de integridad y cuerpos]].

## La definición

>[!definicion] Definición
> Un elemento $b \in B$ es **entero** sobre $A$ si existe un polinomio mónico $x^n+a_{n-1}x^{n-1}+\cdots+a_0$ con $a_i \in A$ que tiene a $b$ como raíz. Si todo elemento de $B$ es entero sobre $A$, decimos que $B$ es **entero** sobre $A$.

**Ejemplos.**
- Con $A=\mathbb{Z}$ y $B=\mathbb{C}$, los elementos enteros son los enteros algebraicos.
- Con $A=K$ un cuerpo, entero es lo mismo que algebraico: un polinomio no nulo se puede dividir por su coeficiente principal, que es invertible.
- Con $A=K[t^2]$ y $B=K[t]$, el elemento $t$ es entero, como raíz de $x^2-t^2$, que es mónico con coeficientes en $A$. Como $B=A+At$, todo $B$ es entero sobre $A$, por el teorema de más abajo.
- Con $A=K[t]$ y $B=K(t)$, las fracciones de polinomios, el elemento $\frac{1}{t}$ **no** es entero. Si fuera raíz de $x^n+a_{n-1}x^{n-1}+\cdots+a_0$, multiplicando por $t^n$ quedaría $1=-t\,(a_{n-1}+a_{n-2}t+\cdots+a_0t^{n-1})$, así que $t$ dividiría a $1$ en $K[t]$, lo cual es imposible por grados.

## El criterio de los módulos

Como en el caso de $\mathbb{Z}$, conviene un criterio que no pida encontrar el polinomio. Un **$A$-submódulo** de $B$ es un subgrupo de $(B,+)$ cerrado bajo la multiplicación por elementos de $A$, como en [[Definición de módulo]].

>[!general] Criterio de los módulos
>>[!teorema] Teorema
>> Un elemento $b \in B$ es entero sobre $A$ si y solo si existe un $A$-submódulo $M \neq \{0\}$ de $B$, finitamente generado, con $bM \subseteq M$.
>
>>[!demostracion] Demostración
>> _Si $b$ es entero._ Si $b$ es raíz de un mónico de grado $n$, sirve $M=A+Ab+\cdots+Ab^{n-1}$: multiplicar por $b$ manda cada $b^j$ con $j<n-1$ en $b^{j+1}$, y $b^{n-1}$ en $b^n$, que por la ecuación es una combinación de $1,b,\dots,b^{n-1}$ con coeficientes en $A$.
>>
>> _Si existe $M=Am_1+\cdots+Am_k$._ Escribamos $bm_i=\sum_j a_{ij}m_j$ con $a_{ij} \in A$, y sea $C=bI-(a_{ij})$, una matriz de $k \times k$ con entradas en $B$. La columna $v=(m_1,\dots,m_k)$ cumple $Cv=0$. La **adjunta** $\mathrm{adj}(C)$, la matriz de los cofactores traspuesta, cumple $\mathrm{adj}(C)\,C=\det(C)\,I$, con la misma demostración que sobre $\mathbb{R}$, porque solo usa sumas y productos. Multiplicando $Cv=0$ por la adjunta, $\det(C)\,m_i=0$ para todo $i$. Algún $m_i$ no es $0$, y como $B$ es un dominio, $\det(C)=0$. Desarrollando, $\det(xI-(a_{ij}))$ es un polinomio mónico de grado $k$ con coeficientes en $A$, y $b$ es raíz de él.

La segunda parte no solo dice que el polinomio existe: lo fabrica. Veamos que $b=\sqrt{2}+\sqrt{3}$ es entero sobre $\mathbb{Z}$, con $B=\mathbb{C}$. Sea $M=\mathbb{Z}+\mathbb{Z}\sqrt{2}+\mathbb{Z}\sqrt{3}+\mathbb{Z}\sqrt{6}$. Multiplicar por $b$ no se sale de $M$:
$$
b·1=\sqrt{2}+\sqrt{3}, \qquad b·\sqrt{2}=2+\sqrt{6}, \qquad b·\sqrt{3}=3+\sqrt{6}, \qquad b·\sqrt{6}=3\sqrt{2}+2\sqrt{3}.
$$
Con $m_1=1$, $m_2=\sqrt{2}$, $m_3=\sqrt{3}$ y $m_4=\sqrt{6}$, la fila $i$ de la matriz $(a_{ij})$ tiene los coeficientes de $bm_i$:
$$
(a_{ij})=\begin{pmatrix} 0 & 1 & 1 & 0 \\ 2 & 0 & 0 & 1 \\ 3 & 0 & 0 & 1 \\ 0 & 3 & 2 & 0 \end{pmatrix}, \qquad \det\big(xI-(a_{ij})\big)=x^4-10x^2+1.
$$
En efecto, $b^2=5+2\sqrt{6}$ y $b^4=(5+2\sqrt{6})^2=49+20\sqrt{6}$, así que $b^4-10b^2+1=49+20\sqrt{6}-50-20\sqrt{6}+1=0$. Encontrar este polinomio a mano requiere algo de ingenio; el criterio lo entrega con un determinante.

>[!general] Un anillo generado por enteros es entero
>>[!teorema] Teorema
>> Si $B=A+Ab_1+\cdots+Ab_k$ es finitamente generado como $A$-módulo, entonces $B$ es entero sobre $A$.
>
>>[!demostracion] Demostración
>> Para todo $b \in B$, el módulo $M=B$ es finitamente generado, contiene a $1 \neq 0$, y cumple $bB \subseteq B$. Por el **criterio de los módulos**, $b$ es entero.

## Los enteros forman un anillo

>[!general] La clausura entera es un anillo
>>[!teorema] Teorema
>> Los elementos de $B$ enteros sobre $A$ forman un subanillo de $B$ que contiene a $A$. Se llama la **clausura entera** de $A$ en $B$.
>
>>[!demostracion] Demostración
>> Todo $a \in A$ es entero, como raíz de $x-a$. Sean $b,c$ enteros, raíces de mónicos de grados $n$ y $m$. Sea $M$ el $A$-submódulo generado por los $nm$ productos $b^ic^j$ con $0 \leq i<n$ y $0 \leq j<m$, que contiene a $1$. Como en la primera parte del criterio, $b·b^ic^j$ y $c·b^ic^j$ están en $M$, así que $M$ es cerrado bajo la multiplicación por $b$, por $c$, y por lo tanto por $b \pm c$ y por $bc$. Por el **criterio de los módulos**, $b \pm c$ y $bc$ son enteros.

## La cúspide

Sea $A=K[t^2,t^3]$, los polinomios en $t$ que se escriben con $t^2$ y $t^3$, es decir, los $c_0+c_2t^2+c_3t^3+\cdots$ sin término en $t$. El elemento $t$ no está en $A$, pero:
- $t$ es entero sobre $A$, como raíz de $x^2-t^2$.
- $t=\frac{t^3}{t^2}$ es un cociente de elementos de $A$, así que está en su cuerpo de fracciones, de [[Cuerpo de fracciones]].

Es decir, hay un elemento del cuerpo de fracciones de $A$ que es entero sobre $A$ pero no está en $A$. Esto tiene una lectura geométrica. Con $x=t^2$ e $y=t^3$, se cumple $y^2=x^3$, y los elementos de $A$ son los polinomios en $x$ e $y$, que se pueden ver como funciones sobre la curva $y^2=x^3$, un conjunto algebraico como los de [[Conjuntos algebraicos]]. Esa curva tiene una punta, una **cúspide**, en el origen. El anillo $K[t]$ es el de la recta, y la función $t \mapsto (t^2,t^3)$ recorre la curva desde la recta, "desdoblando" la punta. Agregar a $A$ el elemento entero $t$ es pasar de la curva con punta a la recta sin punta.

![[conmutativa-cuspide.svg|A la izquierda, una recta horizontal con el parámetro t marcado; a la derecha, la curva y cuadrado igual x al cubo, que tiene una punta en el origen; una flecha lleva cada t al punto t cuadrado, t al cubo, y algunos puntos de la recta y sus imágenes están marcados con los mismos colores|560]]

*La función $t \mapsto (t^2,t^3)$ recorre la curva $y^2=x^3$ desde una recta. La recta no tiene punta, y la curva sí, en el origen.*

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\sqrt{t}$ no está en $K(t)$, pero que, si existiera en un dominio $B \supseteq K[t]$ un elemento $s$ con $s^2=t$, sería entero sobre $K[t]$.
>>[!demostracion]- Solución
>> $s$ es raíz de $x^2-t$, que es mónico con coeficientes en $K[t]$. Para la primera parte, si $\left(\frac{f}{g}\right)^2=t$ con $f,g \in K[t]$, entonces $f^2=t\,g^2$, pero el grado de la izquierda es par y el de la derecha es impar.

>[!ejercicio] Ejercicio
> Demuestra que si $B$ es entero sobre $A$ y $B$ es un cuerpo, entonces $A$ es un cuerpo.
>>[!demostracion]- Solución
>> Sea $a \in A$ distinto de $0$. Su inverso $b=a^{-1}$ está en $B$ y es entero sobre $A$: $b^n+a_{n-1}b^{n-1}+\cdots+a_0=0$. Multiplicando por $a^{n-1}$, $b=-(a_{n-1}+a_{n-2}a+\cdots+a_0a^{n-1})$, que está en $A$. Luego todo elemento no nulo de $A$ tiene inverso en $A$.

>[!ejercicio] Ejercicio
> Demuestra que $\frac{1+\sqrt{5}}{2}$ es entero sobre $\mathbb{Z}$ pero $\frac{1+\sqrt{3}}{2}$ no.
>>[!demostracion]- Solución
>> El primero es raíz de $x^2-x-1$. Para el segundo, por **enteros y norma** de [[Cuerpos cuadráticos]], un elemento de $\mathbb{Q}(\sqrt{3})$ es entero sobre $\mathbb{Z}$ si y solo si su traza y su norma son enteras, y la norma de $\frac{1+\sqrt{3}}{2}$ es $\frac{1-3}{4}=-\frac{1}{2}$.
