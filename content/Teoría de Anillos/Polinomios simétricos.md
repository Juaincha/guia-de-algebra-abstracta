---
description: "Los polinomios simétricos, que no cambian al permutar las variables, las fórmulas de Vieta que relacionan las raíces de un polinomio con sus coeficientes, y el teorema fundamental: todo polinomio simétrico se escribe con los polinomios simétricos elementales."
---
Si las raíces de $x^2-5x+3$ son $\alpha$ y $\beta$, ¿cuánto vale $\alpha^2+\beta^2$? No hace falta calcular las raíces, que tienen raíces cuadradas: como $(x-\alpha)(x-\beta)=x^2-(\alpha+\beta)x+\alpha\beta$, sabemos que $\alpha+\beta=5$ y $\alpha\beta=3$, y entonces $\alpha^2+\beta^2=(\alpha+\beta)^2-2\alpha\beta=25-6=19$. El truco funcionó porque $\alpha^2+\beta^2$ no cambia si se intercambian $\alpha$ y $\beta$. En este artículo vemos que eso siempre basta: toda expresión polinomial en las raíces que no cambia al permutarlas se calcula con los coeficientes.

En todo el artículo, $R$ es un anillo conmutativo y trabajamos en $R[x_1,\dots,x_n]$, los polinomios en $n$ variables de [[Teorema de la base de Hilbert]], que son sumas de monomios $c\,x_1^{a_1}\cdots x_n^{a_n}$.

## Definición

>[!definicion] Definición
> Un polinomio $f \in R[x_1,\dots,x_n]$ es **simétrico** si $f(x_{\sigma(1)},\dots,x_{\sigma(n)})=f(x_1,\dots,x_n)$ para toda permutación $\sigma \in S_n$.

Por ejemplo, con tres variables, $x^2+y^2+z^2$ y $xyz$ son simétricos, pero $x^2y+y^2z+z^2x$ no lo es: intercambiando $x$ e $y$ se obtiene $y^2x+x^2z+z^2y$, que es otro polinomio. Los más importantes son los **polinomios simétricos elementales**:

$$
e_1=\sum_i x_i, \qquad e_2=\sum_{i<j} x_ix_j, \qquad e_3=\sum_{i<j<k} x_ix_jx_k, \qquad \dots, \qquad e_n=x_1x_2\cdots x_n.
$$

Es decir, $e_k$ es la suma de todos los productos de $k$ variables distintas. Con tres variables, $e_1=x+y+z$, $e_2=xy+yz+zx$ y $e_3=xyz$.

## Las fórmulas de Vieta

Los elementales aparecen al multiplicar factores lineales. Desarrollando $(t-x_1)(t-x_2)\cdots(t-x_n)$, cada término se obtiene eligiendo $t$ o $-x_i$ en cada factor. Los términos con $t^{n-k}$ eligen $-x_i$ en exactamente $k$ factores, y suman $(-1)^k e_k$:

>[!general] Fórmulas de Vieta
>>[!teorema] Teorema
>> En $R[x_1,\dots,x_n][t]$,
>>
>> $$
>> (t-x_1)(t-x_2)\cdots(t-x_n)=t^n-e_1t^{n-1}+e_2t^{n-2}-\cdots+(-1)^ne_n.
>> $$

Por ejemplo, con $x_1=1$, $x_2=2$ y $x_3=3$, se tiene $e_1=6$, $e_2=1·2+1·3+2·3=11$ y $e_3=6$, y efectivamente $(t-1)(t-2)(t-3)=t^3-6t^2+11t-6$.

Evaluando en las raíces de un polinomio, esto dice: si $f=t^n+c_{n-1}t^{n-1}+\cdots+c_0$ se factoriza como $(t-\alpha_1)\cdots(t-\alpha_n)$, entonces $e_k(\alpha_1,\dots,\alpha_n)=(-1)^kc_{n-k}$. Por ejemplo, para $t^3+pt+q$, la suma de las raíces es $0$, la suma de los productos de a dos es $p$, y el producto es $-q$.

## El teorema fundamental

>[!general] Teorema fundamental de los polinomios simétricos
>>[!teorema] Teorema
>> Todo polinomio simétrico $f \in R[x_1,\dots,x_n]$ se escribe como un polinomio en $e_1,\dots,e_n$ con coeficientes en $R$.

La demostración es un algoritmo, y conviene verlo primero en un ejemplo. Ordenamos los monomios como en un diccionario, el **orden lexicográfico**: $x_1^{a_1}\cdots x_n^{a_n}$ va antes que $x_1^{b_1}\cdots x_n^{b_n}$ si en el primer índice donde los exponentes difieren, $a_i>b_i$. Por ejemplo, $x^3$ va antes que $x^2y$, que va antes que $xyz$. El **monomio principal** de un polinomio es el primero en ese orden.

**Ejemplo.** Sea $f=x^3+y^3+z^3$. Su monomio principal es $x^3$, con exponentes $(3,0,0)$. El producto $e_1^3$ también empieza con $x^3$. Para restarlo hay que desarrollarlo: al elegir un sumando de cada uno de los tres factores $x+y+z$, se obtiene $x^3$ de una sola manera, $x^2y$ de tres maneras, según en qué factor se elija la $y$, y $xyz$ de $3!=6$ maneras. Escribiendo $\sum x^2y$ para la suma de los seis monomios $x^2y+x^2z+y^2x+y^2z+z^2x+z^2y$, que se obtienen unos de otros permutando las variables,

$$
e_1^3=\sum x^3+3\sum x^2y+6xyz, \qquad f-e_1^3=-3\sum x^2y-6xyz.
$$

El nuevo monomio principal es $-3x^2y$, con exponentes $(2,1,0)$. El producto $e_1e_2$ empieza con $x·xy=x^2y$. Desarrollándolo del mismo modo, cada $x^2y$ aparece una vez, como $x·xy$, y $xyz$ aparece tres veces, como $x·yz$, $y·zx$ y $z·xy$, así que $e_1e_2=\sum x^2y+3xyz$. Sumando $3e_1e_2$,

$$
f-e_1^3+3e_1e_2=-3\sum x^2y-6xyz+3\sum x^2y+9xyz=3xyz=3e_3.
$$

En total,

$$
x^3+y^3+z^3=e_1^3-3e_1e_2+3e_3.
$$

En cada paso, el monomio principal baja en el orden lexicográfico, y se elige un producto de elementales que empieza con él.

>[!demostracion] Demostración
> _Basta el caso homogéneo._ Un polinomio es **homogéneo** de grado $d$ si todos sus monomios tienen grado total $d$. Permutar variables no cambia el grado total de un monomio, así que la parte de grado $d$ de un simétrico es simétrica. Basta entonces probar el teorema para cada parte homogénea.
>
> _El monomio principal._ Sea $f$ simétrico y homogéneo de grado $d$, con monomio principal $c\,x_1^{a_1}\cdots x_n^{a_n}$. Entonces $a_1 \geq a_2 \geq \cdots \geq a_n$: si fuera $a_i<a_{i+1}$, intercambiando $x_i$ y $x_{i+1}$ se obtendría otro monomio de $f$, con el mismo coeficiente $c$ por simetría, que va antes en el orden, lo cual contradice que el primero sea el principal.
>
> _El producto que empieza igual._ El monomio principal de $e_k$ es $x_1x_2\cdots x_k$. El orden lexicográfico respeta productos, porque comparar dos monomios es comparar sus exponentes, y sumar los mismos exponentes a ambos no cambia el primer índice donde difieren. Por eso el monomio principal de un producto es el producto de los principales, y
>
> $$
> g=e_1^{a_1-a_2}\,e_2^{a_2-a_3}\cdots e_{n-1}^{a_{n-1}-a_n}\,e_n^{a_n}
> $$
>
> tiene monomio principal $x_1^{a_1-a_2}(x_1x_2)^{a_2-a_3}\cdots(x_1\cdots x_n)^{a_n}=x_1^{a_1}x_2^{a_2}\cdots x_n^{a_n}$, con coeficiente $1$. Los exponentes $a_i-a_{i+1}$ son mayores o iguales que $0$ por el paso anterior.
>
> _Bajar._ El polinomio $f-c\,g$ es simétrico, homogéneo de grado $d$, y su monomio principal va estrictamente después del de $f$. Hay solo finitos monomios de grado $d$, así que repitiendo el proceso se llega a $0$ después de finitos pasos. Sumando todo, $f$ es un polinomio en los $e_k$ con coeficientes en $R$.

![[anillos-monomios-grado-3.svg|Un triángulo con los diez monomios de grado 3 en x, y, z; los de la forma x al cubo en las tres esquinas en un color, los seis de la forma x cuadrado y en los lados en otro, y xyz en el centro en un tercero|440]]

*Los diez monomios de grado $3$ en $x,y,z$. Las permutaciones de las variables mueven cada monomio dentro de su color, así que un polinomio simétrico tiene el mismo coeficiente en todos los monomios de un mismo color.*

## Una consecuencia

Juntando el teorema con las fórmulas de Vieta: si $f \in K[t]$ es mónico y se factoriza como $(t-\alpha_1)\cdots(t-\alpha_n)$ en un cuerpo $L \supseteq K$, entonces para todo polinomio simétrico $h$ con coeficientes en $K$,

$$
h(\alpha_1,\dots,\alpha_n) \in K,
$$

porque $h$ es un polinomio en los $e_k(\alpha_1,\dots,\alpha_n)=\pm c_{n-k}$, que están en $K$. Por ejemplo, si $\alpha,\beta,\gamma$ son las raíces de $t^3-3t+1$, entonces $e_1=0$, $e_2=-3$, $e_3=-1$, y

$$
\alpha^3+\beta^3+\gamma^3=e_1^3-3e_1e_2+3e_3=-3.
$$

Esto es lo que usa [[El discriminante]] para saber que cierta expresión en las raíces está en el cuerpo de los coeficientes.

## Ejercicios

>[!ejercicio] Ejercicio
> Escribe $x^2+y^2+z^2$ y $x^2y^2+y^2z^2+z^2x^2$ con los elementales de tres variables.
>>[!demostracion]- Solución
>> $e_1^2=x^2+y^2+z^2+2(xy+yz+zx)$, así que $x^2+y^2+z^2=e_1^2-2e_2$. Para el segundo, $e_2^2=x^2y^2+y^2z^2+z^2x^2+2(xy·yz+yz·zx+zx·xy)=x^2y^2+y^2z^2+z^2x^2+2xyz(x+y+z)$, así que el polinomio es $e_2^2-2e_1e_3$.

>[!ejercicio] Ejercicio
> Si $\alpha,\beta$ son las raíces de $t^2+bt+c$, calcula $(\alpha-\beta)^2$ con los coeficientes.
>>[!demostracion]- Solución
>> $(\alpha-\beta)^2=(\alpha+\beta)^2-4\alpha\beta=e_1^2-4e_2$, con $e_1=-b$ y $e_2=c$. Así, $(\alpha-\beta)^2=b^2-4c$, el número que aparece bajo la raíz en la fórmula de la ecuación cuadrática.

>[!ejercicio] Ejercicio
> Demuestra que $\frac{1}{\alpha}+\frac{1}{\beta}+\frac{1}{\gamma}=\frac{e_2}{e_3}$ para las raíces de un polinomio cúbico con $e_3 \neq 0$, y calcúlalo para $t^3-3t+1$.
>>[!demostracion]- Solución
>> Con denominador común, $\frac{1}{\alpha}+\frac{1}{\beta}+\frac{1}{\gamma}=\frac{\beta\gamma+\alpha\gamma+\alpha\beta}{\alpha\beta\gamma}=\frac{e_2}{e_3}$. Para $t^3-3t+1$, $\frac{-3}{-1}=3$.
