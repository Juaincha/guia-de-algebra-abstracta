---
description: Cómo reconocer polinomios irreducibles, con el criterio de las raíces para grados 2 y 3, el lema de Gauss, el criterio de Eisenstein, y un cuerpo de cuatro elementos construido como cociente de Z_2[x].
---
En [[Factorización única]] vimos que en $K[x]$ todo polinomio se factoriza en irreducibles de una sola manera. Pero falta saber cuáles son los irreducibles. La respuesta depende mucho del cuerpo: $x^2+1$ es irreducible en $\mathbb{R}[x]$ pero no en $\mathbb{C}[x]$, y $x^2-2$ es irreducible en $\mathbb{Q}[x]$ pero no en $\mathbb{R}[x]$. En este artículo vemos algunas herramientas para decidirlo, y las usamos para construir un cuerpo nuevo. En todo el artículo, $K$ es un cuerpo.

## Grados pequeños

Como las unidades de $K[x]$ son las constantes distintas de $0$, un polinomio $f$ de grado al menos $1$ es irreducible si no se puede escribir como producto de dos polinomios de grado al menos $1$. En particular, todo polinomio de grado $1$ es irreducible, por el **grado de un producto** de [[Anillos de polinomios]].

>[!general] Criterio de las raíces
>>[!teorema] Teorema
>> Sea $f \in K[x]$ de grado $2$ o $3$. Luego $f$ es irreducible si y solo si no tiene raíces en $K$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Si $f$ tiene una raíz $c$, por el **teorema del factor**, $f=(x-c)·q$, y por el **grado de un producto**, $\deg q=\deg f-1 \geq 1$. Luego $f$ es producto de dos polinomios de grado al menos $1$, y no es irreducible.
>> - _Sentido $\Leftarrow$_: Si $f$ no es irreducible, $f=g·h$ con $\deg g,\deg h \geq 1$ y $\deg g+\deg h=\deg f \leq 3$. Luego uno de los dos tiene grado $1$, digamos $g=a·x+b$ con $a \neq 0$, y $c=-a^{-1}b$ es raíz de $g$, y por lo tanto de $f$.

Por ejemplo, $x^2-2$ es irreducible en $\mathbb{Q}[x]$ porque $\sqrt{2}$ es irracional, y $x^3-2$ es irreducible en $\mathbb{Q}[x]$ porque $\sqrt[3]{2}$ es irracional. Para usar el criterio en $\mathbb{Q}[x]$ hace falta saber cuándo un polinomio tiene raíces racionales, y para eso hay una prueba que solo requiere revisar una lista finita de candidatos.

>[!general] Raíces racionales
>>[!teorema] Teorema
>> Sea $f=a_nx^n+\cdots+a_1x+a_0 \in \mathbb{Z}[x]$ con $a_n \neq 0$, y sea $\frac{r}{s}$ una raíz racional de $f$ escrita como fracción irreducible, es decir, con $r,s \in \mathbb{Z}$, $s \geq 1$ y $\mathrm{mcd}(r,s)=1$. Luego $r \mid a_0$ y $s \mid a_n$.
>
>>[!demostracion] Demostración
>> Multiplicando $f\left(\frac{r}{s}\right)=0$ por $s^n$,
>> $$
>> a_nr^n+a_{n-1}r^{n-1}s+\cdots+a_1rs^{n-1}+a_0s^n=0.
>> $$
>> Todos los términos salvo el último son múltiplos de $r$, así que $r \mid a_0s^n$. Como $\mathrm{mcd}(r,s)=1$, también $\mathrm{mcd}(r,s^n)=1$, porque un primo que divide a $r$ y a $s^n$ divide a $s$. Por el **lema de Euclides** de [[Grupos cíclicos]], $r \mid a_0$. Del mismo modo, todos los términos salvo el primero son múltiplos de $s$, así que $s \mid a_nr^n$, y como $\mathrm{mcd}(s,r^n)=1$, $s \mid a_n$.

Así, las únicas raíces racionales posibles son las fracciones $\frac{r}{s}$ con $r$ un divisor de $a_0$ y $s$ un divisor positivo de $a_n$, que son finitas. Por ejemplo:
- Para $x^2-2$, los candidatos son $\pm 1$ y $\pm 2$, y ninguno cumple $c^2=2$. Así se demuestra que $\sqrt{2}$ es irracional: si fuera racional, sería una raíz racional de $x^2-2$.
- Para $x^3-3x+1$, los candidatos son $\pm 1$, y $f(1)=-1$, $f(-1)=3$. Como no tiene raíces racionales y tiene grado $3$, es irreducible en $\mathbb{Q}[x]$.
- Para $2x^3-x^2+4x-2$, los candidatos son $\pm 1$, $\pm 2$ y $\pm \frac{1}{2}$. Probando, $f\left(\frac{1}{2}\right)=\frac{2}{8}-\frac{1}{4}+2-2=0$, así que no es irreducible: $2x^3-x^2+4x-2=(2x-1)(x^2+2)$.

El criterio de las raíces falla desde grado $4$: el polinomio $x^4+4$ no tiene raíces reales, y sin embargo

$$
x^4+4=(x^2+2x+2)(x^2-2x+2).
$$

Lo que sí se puede decir en grado $4$ es que, si $f$ no tiene raíces, la única forma de factorizarlo es como producto de dos polinomios de grado $2$, porque un factor de grado $1$ daría una raíz. Sobre un cuerpo finito eso deja una lista finita de casos. Por ejemplo, en $\mathbb{Z}_2[x]$, los polinomios de grado $2$ son $x^2$, $x^2+1$, $x^2+x$ y $x^2+x+1$, y los tres primeros tienen raíces, porque $0$ es raíz de $x^2$ y de $x^2+x$, y $1$ es raíz de $x^2+1=(x+1)^2$. Así, el único irreducible de grado $2$ es $x^2+x+1$, y un polinomio de grado $4$ sin raíces en $\mathbb{Z}_2$ es reducible solo si es $(x^2+x+1)^2=x^4+x^2+1$. Por ejemplo, $x^4+x+1$ no tiene raíces, porque vale $1$ en $0$ y en $1$, y no es $x^4+x^2+1$, así que es irreducible en $\mathbb{Z}_2[x]$.

## El lema de Gauss

Para polinomios con coeficientes enteros hay una herramienta más fuerte. Primero, una observación: si un polinomio de $\mathbb{Z}[x]$ se factoriza en $\mathbb{Q}[x]$, los factores pueden tener coeficientes fraccionarios. El lema de Gauss dice que siempre se pueden elegir con coeficientes enteros.

>[!definicion] Definición
> Un polinomio de $\mathbb{Z}[x]$ es **primitivo** si el máximo común divisor de sus coeficientes es $1$.

Todo polinomio $g \in \mathbb{Q}[x]$ distinto de $0$ se escribe como $g=\frac{a}{b}·g_0$ con $g_0 \in \mathbb{Z}[x]$ primitivo: basta multiplicar por un denominador común y sacar el máximo común divisor de los coeficientes.

>[!general] El producto de primitivos es primitivo
>>[!teorema] Teorema
>> Si $g,h \in \mathbb{Z}[x]$ son primitivos, entonces $g·h$ es primitivo.
>
>>[!demostracion] Demostración
>> Supongamos que no, y sea $p$ un primo que divide a todos los coeficientes de $g·h$. Sea $\pi: \mathbb{Z}[x] \to \mathbb{Z}_p[x]$ la función que reduce cada coeficiente módulo $p$, que es un homomorfismo de anillos, porque la reducción módulo $p$ lo es y los coeficientes de una suma o de un producto se calculan con sumas y productos. Luego $\pi(g)·\pi(h)=\pi(g·h)=0$. Como $\mathbb{Z}_p$ es un cuerpo, $\mathbb{Z}_p[x]$ es un dominio, así que $\pi(g)=0$ o $\pi(h)=0$, es decir, $p$ divide a todos los coeficientes de $g$ o a todos los de $h$. Esto contradice que ambos sean primitivos.

>[!general] Lema de Gauss
>>[!teorema] Teorema
>> Sea $f \in \mathbb{Z}[x]$ con $f=g·h$ para algunos $g,h \in \mathbb{Q}[x]$. Luego existen $g_1,h_1 \in \mathbb{Z}[x]$ con $f=g_1·h_1$, $\deg g_1=\deg g$ y $\deg h_1=\deg h$.
>
>>[!demostracion] Demostración
>> Escribamos $g=\frac{a}{b}·g_0$ y $h=\frac{c}{d}·h_0$ con $g_0,h_0 \in \mathbb{Z}[x]$ primitivos, y sea $\frac{ac}{bd}=\frac{m}{n}$ con $\mathrm{mcd}(m,n)=1$ y $n \geq 1$. Luego $n·f=m·g_0·h_0$. Supongamos que $n>1$, y sea $p$ un primo que divide a $n$. Entonces $p$ divide a todos los coeficientes de $m·g_0·h_0$, y como $p \nmid m$, por el **lema de Euclides** de [[Grupos cíclicos]], $p$ divide a todos los coeficientes de $g_0·h_0$. Esto contradice que $g_0·h_0$ sea primitivo. Luego $n=1$, y $f=(m·g_0)·h_0$, con $g_1=m·g_0$ y $h_1=h_0$ en $\mathbb{Z}[x]$ y de los mismos grados que $g$ y $h$.

## El criterio de Eisenstein

>[!general] Criterio de Eisenstein
>>[!teorema] Teorema
>> Sea $f=a_nx^n+\cdots+a_1x+a_0 \in \mathbb{Z}[x]$ con $n \geq 1$, y sea $p$ un número primo tal que:
>> 1. $p \nmid a_n$.
>> 2. $p \mid a_i$ para todo $i<n$.
>> 3. $p^2 \nmid a_0$.
>>
>> Luego $f$ es irreducible en $\mathbb{Q}[x]$.
>
>>[!demostracion] Demostración
>> Supongamos que $f$ no es irreducible en $\mathbb{Q}[x]$. Por el **lema de Gauss**, $f=g·h$ con $g,h \in \mathbb{Z}[x]$ de grados $r,s \geq 1$. Sea $\pi: \mathbb{Z}[x] \to \mathbb{Z}_p[x]$ la reducción módulo $p$. Por las condiciones 1 y 2, $\pi(f)=[a_n]x^n$, con $[a_n] \neq [0]$. Como el coeficiente principal $a_n$ es el producto de los de $g$ y $h$, $p$ no divide a ninguno de ellos, así que $\pi(g)$ y $\pi(h)$ tienen grados $r$ y $s$. Luego $\pi(g)·\pi(h)=[a_n]x^n$ en $\mathbb{Z}_p[x]$, que es un DFU. Como $x$ es irreducible, por la unicidad de la factorización, $\pi(g)$ y $\pi(h)$ son, salvo constantes, potencias de $x$: $\pi(g)=[b]x^r$ y $\pi(h)=[c]x^s$. Como $r,s \geq 1$, sus términos constantes son $[0]$, es decir, $p$ divide a los términos constantes $g(0)$ y $h(0)$. Luego $p^2$ divide a $g(0)·h(0)=a_0$, lo cual contradice la condición 3. Por lo tanto $f$ es irreducible.

**Ejemplos.**
- $x^5-6x+3$ es irreducible en $\mathbb{Q}[x]$, con $p=3$: $3 \nmid 1$, $3 \mid -6$, $3 \mid 3$ y $9 \nmid 3$.
- Para todo $n \geq 1$, $x^n-2$ es irreducible en $\mathbb{Q}[x]$, con $p=2$. Así, en $\mathbb{Q}[x]$ hay polinomios irreducibles de todos los grados, a diferencia de $\mathbb{R}[x]$, donde, por el teorema fundamental del álgebra, los irreducibles tienen grado $1$ o $2$, como se ve en [[Polinomios con coeficientes reales]].

El criterio da una condición suficiente, no necesaria. Por ejemplo, $x^2+1$ es irreducible en $\mathbb{Q}[x]$, porque no tiene raíces racionales, pero ningún primo divide a su término constante $1$, así que Eisenstein no se aplica directamente. Por eso a veces conviene cambiar de variable, como en el último ejercicio de este artículo: $(x+1)^2+1=x^2+2x+2$ sí cumple el criterio con $p=2$.

## Un cuerpo con cuatro elementos

En [[Dominios de ideales principales]] vimos que si $f$ es irreducible en $K[x]$, entonces $\langle f \rangle$ es maximal, y por **ideales maximales y cuerpos**, $K[x]/\langle f \rangle$ es un cuerpo. Con $K=\mathbb{R}$ y $f=x^2+1$ obtuvimos $\mathbb{C}$. Con un cuerpo finito obtenemos cuerpos finitos nuevos.

Sea $f=x^2+x+1 \in \mathbb{Z}_2[x]$. Como $f(0)=1$ y $f(1)=1+1+1=1$ en $\mathbb{Z}_2$, no tiene raíces, y por el **criterio de las raíces**, es irreducible. Luego

$$
\mathbb{F}_4=\mathbb{Z}_2[x]/\langle x^2+x+1 \rangle
$$

es un cuerpo. Por la **división con resto**, cada clase tiene un único representante de grado menor que $2$, es decir, de la forma $c_0+c_1x$ con $c_0,c_1 \in \mathbb{Z}_2$. Escribiendo $\alpha$ para la clase de $x$, los elementos son $0$, $1$, $\alpha$ y $\alpha+1$. Como $\alpha^2+\alpha+1=0$ y en $\mathbb{Z}_2$ se tiene $-1=1$, la regla para multiplicar es

$$
\alpha^2=\alpha+1.
$$

Por ejemplo, $\alpha·(\alpha+1)=\alpha^2+\alpha=(\alpha+1)+\alpha=1$, así que $\alpha$ y $\alpha+1$ son inversos.

![[anillos-cuerpo-de-cuatro.svg|Dos tablas de cuatro por cuatro con los elementos 0, 1, alfa y alfa más 1: a la izquierda la suma, con ceros en la diagonal, y a la derecha la multiplicación, con una fila y una columna de ceros y cada otro elemento apareciendo una vez por fila|620]]

*Las tablas de suma y multiplicación de $\mathbb{F}_4$. En la tabla de multiplicación, sin la fila y la columna del $0$, cada elemento aparece una vez por fila: todo elemento distinto de $0$ tiene inverso.*

$\mathbb{F}_4$ no es $\mathbb{Z}_4$: en $\mathbb{Z}_4$ se tiene $[2]·[2]=[0]$, así que no es ni siquiera un dominio. Como grupo aditivo, $\mathbb{F}_4$ es el grupo de Klein, porque cada elemento sumado consigo mismo da $0$, y sus unidades forman un grupo cíclico de orden $3$ generado por $\alpha$, porque $\alpha^2=\alpha+1$ y $\alpha^3=\alpha·(\alpha+1)=1$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $x^3+x+1$ es irreducible en $\mathbb{Z}_2[x]$, y deduce que existe un cuerpo con $8$ elementos.
>>[!demostracion]- Solución
>> En $\mathbb{Z}_2$, $0^3+0+1=1$ y $1^3+1+1=1$, así que no tiene raíces, y por el **criterio de las raíces**, es irreducible. Luego $\mathbb{Z}_2[x]/\langle x^3+x+1 \rangle$ es un cuerpo, y cada clase tiene un único representante $c_0+c_1x+c_2x^2$ con $c_i \in \mathbb{Z}_2$, que son $2^3=8$.

>[!ejercicio] Ejercicio
> Demuestra que $x^2+[1]$ no es irreducible en $\mathbb{Z}_5[x]$ y factorízalo.
>>[!demostracion]- Solución
>> Como $[2]^2+[1]=[5]=[0]$, $[2]$ es raíz, y también $[3]$, porque $[9]+[1]=[10]=[0]$. Por el **teorema del factor**, $x^2+[1]=(x-[2])(x-[3])$. Efectivamente, $(x-[2])(x-[3])=x^2-[5]x+[6]=x^2+[1]$.

>[!ejercicio] Ejercicio
> Sea $p=5$ y $\Phi=x^4+x^3+x^2+x+1$. Demuestra que $\Phi$ es irreducible en $\mathbb{Q}[x]$, aplicando el criterio de Eisenstein a $\Phi(x+1)$.
>>[!demostracion]- Solución
>> Como $\Phi=\frac{x^5-1}{x-1}$, se tiene $\Phi(x+1)=\frac{(x+1)^5-1}{x}=x^4+5x^3+10x^2+10x+5$. Con $p=5$: $5 \nmid 1$, $5$ divide a $5$, $10$, $10$ y $5$, y $25 \nmid 5$. Por el **criterio de Eisenstein**, $\Phi(x+1)$ es irreducible. Si $\Phi=g·h$ con grados al menos $1$, entonces $\Phi(x+1)=g(x+1)·h(x+1)$, con los mismos grados, porque reemplazar $x$ por $x+1$ es un homomorfismo de anillos de $\mathbb{Q}[x]$ en sí mismo que no cambia el grado. Luego $\Phi$ es irreducible.
