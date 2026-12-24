---
description: Los dominios de ideales principales, por qué todo dominio euclidiano lo es, el máximo común divisor con la identidad de Bézout en general, y por qué en ellos todo irreducible es primo.
---
En [[Anillos de polinomios]] demostramos que todos los ideales de $K[x]$ son principales, y en [[Subanillos e ideales]] que lo mismo pasa en $\mathbb{Z}$. Esta propiedad es la que hace que la aritmética de esos anillos se parezca a la de los enteros: hay máximo común divisor, vale la identidad de Bézout, y los irreducibles son primos. En todo el artículo, $R$ es un dominio de integridad.

## Definición

Para un conjunto finito de elementos usamos la notación $\langle a_1,\dots,a_n \rangle=\{r_1·a_1+\cdots+r_n·a_n \mid r_i \in R\}$, que es el ideal más pequeño que contiene a todos los $a_i$. En particular, $\langle a,b \rangle=\langle a \rangle+\langle b \rangle$.

>[!definicion] Definición
> Un **dominio de ideales principales**, o **DIP**, es un dominio de integridad en el que todo ideal es principal, es decir, de la forma $\langle a \rangle$.

>[!general] Todo dominio euclidiano es un DIP
>>[!teorema] Teorema
>> Sea $R$ un dominio euclidiano. Luego $R$ es un dominio de ideales principales.
>
>>[!demostracion] Demostración
>> Sea $I \trianglelefteq R$. Si $I=\{0\}$, entonces $I=\langle 0 \rangle$. Si no, sea $b \in I$ distinto de $0$ con $\delta(b)$ lo más pequeño posible, que existe porque toda parte no vacía de $\mathbb{N}_0$ tiene un mínimo. Por la absorción, $\langle b \rangle \subseteq I$. Sea $a \in I$. Como $R$ es euclidiano, $a=q·b+r$ con $r=0$ o $\delta(r)<\delta(b)$. Como $a,b \in I$, $r=a-q·b \in I$, y como $\delta(b)$ es mínima entre los elementos no nulos de $I$, no puede ser que $\delta(r)<\delta(b)$. Luego $r=0$ y $a=q·b \in \langle b \rangle$. Por lo tanto $I=\langle b \rangle$.

Es la misma demostración que vimos para $\mathbb{Z}$ y para $K[x]$, ahora de una vez para todos los dominios euclidianos. Así, por [[Dominios euclidianos]], $\mathbb{Z}$, $K[x]$ y $\mathbb{Z}[i]$ son DIP.

## Un dominio que no es DIP

En $\mathbb{Z}[x]$, los polinomios con coeficientes enteros, el ideal $\langle 2,x \rangle$ no es principal. Este ideal está formado por los polinomios $2·g+x·h$, que son exactamente los polinomios con término constante par. En efecto, el término constante de $2·g+x·h$ es $2·g(0)$, porque $x·h$ no tiene término constante. Recíprocamente, si $f=a_0+a_1x+\cdots+a_nx^n$ con $a_0=2k$, entonces $f=2·k+x·(a_1+a_2x+\cdots+a_nx^{n-1})$.

La idea de lo que sigue es que para generar este ideal hacen falta dos elementos. En $\mathbb{Z}$, el ideal $\langle a,b \rangle$ siempre está generado por un solo número, el máximo común divisor de $a$ y $b$. Aquí, los únicos divisores comunes de $2$ y $x$ son $\pm 1$, pero $\langle 1 \rangle$ es todo $\mathbb{Z}[x]$, que es más grande que $\langle 2,x \rangle$.

Supongamos que $\langle 2,x \rangle=\langle f \rangle$. Como $2 \in \langle f \rangle$, $f \mid 2$, y por el **grado de un producto**, $f$ tiene grado $0$, es decir, es un entero que divide a $2$: $f \in \{\pm 1,\pm 2\}$. Si $f=\pm 1$, entonces $1 \in \langle 2,x \rangle$, pero $1$ tiene término constante impar. Si $f=\pm 2$, entonces $x \in \langle 2 \rangle$, es decir, $x=2·g$ con $g \in \mathbb{Z}[x]$, pero el coeficiente de $x$ en $2·g$ es par. En ambos casos llegamos a una contradicción, así que $\langle 2,x \rangle$ no es principal.

## Máximo común divisor

>[!definicion] Definición
> Sean $a,b \in R$. Un **máximo común divisor** de $a$ y $b$ es un $d \in R$ tal que:
> 1. $d \mid a$ y $d \mid b$.
> 2. Si $c \mid a$ y $c \mid b$, entonces $c \mid d$.

"Máximo" se refiere a la divisibilidad, no al tamaño: $d$ es un divisor común que es múltiplo de todos los demás. En $\mathbb{Z}$, tanto $6$ como $-6$ son máximos comunes divisores de $12$ y $18$. En general, si $d$ y $d'$ son máximos comunes divisores, cada uno divide al otro, así que, por la **caracterización de los asociados** de [[Divisibilidad en un dominio]], son asociados.

>[!general] Identidad de Bézout en un DIP
>>[!teorema] Teorema
>> Sea $R$ un DIP y sean $a,b \in R$. Si $\langle a,b \rangle=\langle d \rangle$, entonces $d$ es un máximo común divisor de $a$ y $b$, y existen $r,s \in R$ con $d=r·a+s·b$.
>
>>[!demostracion] Demostración
>> El ideal $\langle a,b \rangle$ es principal, así que existe $d$ con $\langle a,b \rangle=\langle d \rangle$. Como $d \in \langle a,b \rangle$, existen $r,s$ con $d=r·a+s·b$. Como $a,b \in \langle d \rangle$, $d \mid a$ y $d \mid b$. Si $c \mid a$ y $c \mid b$, entonces $c$ divide a $r·a+s·b=d$. Por lo tanto $d$ es un máximo común divisor.

En $\mathbb{Z}$, esta es la **identidad de Bézout** de [[Máximo común divisor]], y ahora vale en todo dominio de ideales principales. En un dominio euclidiano, el algoritmo de Euclides de [[Dominios euclidianos]] calcula $d$ y la combinación $r·a+s·b$.

## Irreducibles y primos en un DIP

>[!general] En un DIP, todo irreducible genera un ideal maximal
>>[!teorema] Teorema
>> Sea $R$ un DIP y sea $p \in R$ irreducible. Luego $\langle p \rangle$ es un ideal maximal.
>
>>[!demostracion] Demostración
>> Como $p$ no es una unidad, $1 \notin \langle p \rangle$, así que $\langle p \rangle$ es propio. Sea $J \trianglelefteq R$ con $\langle p \rangle \subseteq J$. Como $R$ es un DIP, $J=\langle d \rangle$ para algún $d$. Como $p \in \langle d \rangle$, $p=d·c$ para algún $c$. Como $p$ es irreducible, $d$ o $c$ es una unidad. Si $d$ es una unidad, entonces $J=R$, por **un ideal que contiene una unidad es todo el anillo**. Si $c$ es una unidad, entonces $d \approx p$, y por la **caracterización de los asociados**, $J=\langle d \rangle=\langle p \rangle$. Por lo tanto $\langle p \rangle$ es maximal.

>[!general] En un DIP, irreducible y primo son lo mismo
>>[!teorema] Teorema
>> Sea $R$ un DIP. Un elemento de $R$ es irreducible si y solo si es primo.
>
>>[!demostracion] Demostración
>> Por **todo primo es irreducible**, de [[Divisibilidad en un dominio]], basta ver que todo irreducible $p$ es primo. Por el teorema anterior, $\langle p \rangle$ es maximal, y por **todo ideal maximal es primo**, de [[Ideales primos y maximales]], es un ideal primo. Como vimos en [[Divisibilidad en un dominio]], eso significa que $p$ es primo.

Como consecuencia, si $p$ es irreducible en un DIP, el cociente $R/\langle p \rangle$ es un cuerpo, por **ideales maximales y cuerpos**. En $\mathbb{Z}$, esto es otra vez que $\mathbb{Z}_p$ es un cuerpo. En $\mathbb{R}[x]$, como $x^2+1$ no tiene raíces reales, es irreducible, y se obtiene de nuevo que $\mathbb{R}[x]/\langle x^2+1 \rangle$ es un cuerpo, que en [[Anillos de polinomios]] identificamos con $\mathbb{C}$. Lo mismo, en un anillo finito, da cuerpos nuevos, como veremos en [[Polinomios irreducibles]].

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que en un DIP, todo ideal primo distinto de $\{0\}$ es maximal. Concluye, usando que $\mathbb{Z}[x]/\langle x \rangle \cong \mathbb{Z}$, que $\mathbb{Z}[x]$ no es un DIP.
>>[!demostracion]- Solución
>> Sea $P \neq \{0\}$ un ideal primo de un DIP. Luego $P=\langle p \rangle$ con $p \neq 0$, y $p$ no es unidad porque $P$ es propio. Como $P$ es primo, $p$ es un elemento primo, y por **todo primo es irreducible**, $p$ es irreducible. Por el teorema de este artículo, $\langle p \rangle$ es maximal. Para $\mathbb{Z}[x]$, la evaluación en $0$ es un homomorfismo sobreyectivo $\mathbb{Z}[x] \to \mathbb{Z}$ con núcleo $\langle x \rangle$, así que $\mathbb{Z}[x]/\langle x \rangle \cong \mathbb{Z}$, que es un dominio pero no un cuerpo. Luego $\langle x \rangle$ es un ideal primo no nulo que no es maximal, y $\mathbb{Z}[x]$ no es un DIP.

>[!ejercicio] Ejercicio
> En $\mathbb{Z}$, encuentra un máximo común divisor $d$ de $84$ y $30$ y escríbelo como $r·84+s·30$.
>>[!demostracion]- Solución
>> Por el algoritmo de Euclides: $84=2·30+24$, $30=1·24+6$ y $24=4·6$. Luego $d=6$, y hacia atrás, $6=30-24=30-(84-2·30)=3·30-84$, es decir, $r=-1$ y $s=3$.

>[!ejercicio] Ejercicio
> Demuestra que en $\mathbb{Z}[\sqrt{-5}]$ el ideal $\langle 2,1+\sqrt{-5} \rangle$ no es principal.
>>[!demostracion]- Solución
>> Supongamos que $\langle 2,1+\sqrt{-5} \rangle=\langle d \rangle$. Luego $d$ divide a $2$ y a $1+\sqrt{-5}$, que son irreducibles no asociados, por [[Divisibilidad en un dominio]]. Como $d \mid 2$ y $2$ es irreducible, $d$ es una unidad o un asociado de $2$, y como $d \mid 1+\sqrt{-5}$ y $2$ no divide a $1+\sqrt{-5}$, $d$ no es asociado de $2$. Luego $d$ es una unidad, $d=\pm 1$, y $1 \in \langle 2,1+\sqrt{-5} \rangle$. Pero todo elemento $2·(a+b\sqrt{-5})+(1+\sqrt{-5})(c+e\sqrt{-5})=(2a+c-5e)+(2b+c+e)\sqrt{-5}$ tiene sus dos coeficientes de la misma paridad, porque su diferencia es $2a-2b-6e$, que es par. Como $1=1+0\sqrt{-5}$ tiene coeficientes de distinta paridad, $1 \notin \langle 2,1+\sqrt{-5} \rangle$, una contradicción.
