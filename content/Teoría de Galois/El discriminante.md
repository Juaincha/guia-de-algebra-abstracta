---
description: "El discriminante de un polinomio, el producto de los cuadrados de las diferencias de sus raíces: por qué está en el cuerpo de los coeficientes, cómo se calcula para la cuadrática y la cúbica, y cómo dice si el grupo de Galois está dentro del grupo alternante. Con eso se decide si el grupo de una cúbica es A_3 o S_3."
---
En [[Extensiones de Galois]] vimos que el grupo de Galois de un polinomio con $n$ raíces distintas es un subgrupo de $S_n$, porque permuta las raíces. Saber cuál subgrupo es suele ser difícil. Hay una pregunta más fácil que se responde con un solo número: ¿el grupo de Galois está dentro del grupo alternante $A_n$ de [[Signo de una permutación y grupo alternante]], es decir, usa solo permutaciones pares? El número que responde es el **discriminante**, la generalización del $b^2-4c$ de la ecuación cuadrática.

En todo el artículo, $K \subseteq \mathbb{C}$ es un cuerpo, $f \in K[x]$ es mónico de grado $n \geq 2$ con raíces distintas $\alpha_1,\dots,\alpha_n$, y $L=K(\alpha_1,\dots,\alpha_n)$ es su cuerpo de descomposición, de [[Cuerpo de descomposición]], con grupo $G=\mathrm{Gal}(L/K)$.

## Definición

>[!definicion] Definición
> Sea $\delta=\prod_{i<j}(\alpha_j-\alpha_i)$. El **discriminante** de $f$ es $\Delta=\delta^2=\prod_{i<j}(\alpha_j-\alpha_i)^2$.

Como las raíces son distintas, $\delta \neq 0$ y $\Delta \neq 0$. El número $\delta$ depende del orden en que se numeren las raíces, pero solo en el signo, y $\Delta$ no depende de él. De hecho:

>[!general] El discriminante está en K
>>[!teorema] Teorema
>> $\Delta \in K$.
>
>>[!demostracion] Demostración
>> El polinomio $\prod_{i<j}(x_j-x_i)^2 \in K[x_1,\dots,x_n]$ es simétrico: una permutación de las variables cambia cada factor $x_j-x_i$ por otro de la forma $\pm(x_l-x_k)$, recorriendo todos los pares una vez, y el cuadrado borra los signos. Por la consecuencia del **teorema fundamental de los polinomios simétricos**, de [[Polinomios simétricos]], su valor en las raíces de $f$ está en $K$.

**La cuadrática.** Para $f=x^2+bx+c$, por un ejercicio de [[Polinomios simétricos]], $\Delta=(\alpha_2-\alpha_1)^2=b^2-4c$.

## Cómo actúa el grupo sobre δ

Una permutación de las raíces cambia cada factor de $\delta$ por otro, con un signo menos por cada par que queda en orden invertido. Es la misma cuenta de la **fórmula del producto** del signo, en [[Signo de una permutación y grupo alternante]].

>[!general] El grupo multiplica δ por el signo
>>[!teorema] Teorema
>> Si $\sigma \in G$ permuta las raíces según $\pi \in S_n$, es decir, $\sigma(\alpha_i)=\alpha_{\pi(i)}$, entonces $\sigma(\delta)=\mathrm{sgn}(\pi)\,\delta$.
>
>>[!demostracion] Demostración
>> $\sigma(\delta)=\prod_{i<j}(\alpha_{\pi(j)}-\alpha_{\pi(i)})$. Como $\pi$ es biyectiva, cuando $\{i,j\}$ recorre todos los pares, $\{\pi(i),\pi(j)\}$ también, así que cada factor es $\pm(\alpha_l-\alpha_k)$ con $k<l$, y cada par aparece una vez. El signo es $-$ exactamente cuando $\pi(i)>\pi(j)$, es decir, en cada inversión de $\pi$. Luego $\sigma(\delta)=(-1)^{N(\pi)}\delta=\mathrm{sgn}(\pi)\,\delta$.

Con tres raíces, $\delta=(\alpha_2-\alpha_1)(\alpha_3-\alpha_1)(\alpha_3-\alpha_2)$. Si $\sigma$ intercambia $\alpha_1$ y $\alpha_2$ y deja fija $\alpha_3$,
$$
\sigma(\delta)=(\alpha_1-\alpha_2)(\alpha_3-\alpha_2)(\alpha_3-\alpha_1)=-\delta,
$$
porque el primer factor cambió de signo y los otros dos solo cambiaron de lugar. Si en cambio $\sigma$ gira las raíces, $\alpha_1 \mapsto \alpha_2 \mapsto \alpha_3 \mapsto \alpha_1$,
$$
\sigma(\delta)=(\alpha_3-\alpha_2)(\alpha_1-\alpha_2)(\alpha_1-\alpha_3)=\delta,
$$
porque dos factores cambiaron de signo. Así, $\delta$ funciona como una "orientación" de las raíces: las permutaciones pares la conservan y las impares la invierten.

>[!general] El discriminante y el grupo alternante
>>[!teorema] Teorema
>> El grupo de Galois $G$, visto como subgrupo de $S_n$, está contenido en $A_n$ si y solo si $\delta \in K$, es decir, si y solo si $\Delta$ es el cuadrado de un elemento de $K$.
>
>>[!demostracion] Demostración
>> Por **el cuerpo fijo del grupo de Galois**, de [[Extensiones de Galois]], un elemento de $L$ está en $K$ si y solo si todo $\sigma \in G$ lo deja fijo. Por el teorema anterior, $\sigma(\delta)=\delta$ si y solo si $\mathrm{sgn}(\pi)=1$, porque $\delta \neq 0$. Luego $\delta \in K$ si y solo si todas las permutaciones de $G$ son pares. Por último, si $\Delta=c^2$ con $c \in K$, entonces $\delta=\pm c \in K$, y al revés, si $\delta \in K$, $\Delta=\delta^2$ es un cuadrado en $K$.

## La cúbica

Primero, una simplificación. Si $f=x^3+ax^2+bx+c$, el polinomio $g(x)=f\left(x-\frac{a}{3}\right)$ no tiene término en $x^2$: al desarrollar, el $x^2$ de $\left(x-\frac{a}{3}\right)^3$ es $-ax^2$, y se cancela con el $ax^2$ de $a\left(x-\frac{a}{3}\right)^2$. Las raíces de $g$ son los $\alpha_i+\frac{a}{3}$, así que no cambia ninguna de las diferencias $\alpha_j-\alpha_i$, y $g$ tiene el mismo discriminante que $f$. Tampoco cambia el cuerpo de descomposición, porque $\frac{a}{3} \in K$, ni el grupo de Galois. Por eso basta estudiar las cúbicas sin término en $x^2$, y para ellas hay una fórmula.

>[!general] Discriminante de la cúbica
>>[!teorema] Teorema
>> El discriminante de $x^3+px+q$ es $\Delta=-4p^3-27q^2$.
>
>>[!demostracion] Demostración
>> _Una fórmula con la derivada._ Como $f=(x-\alpha_1)(x-\alpha_2)(x-\alpha_3)$, por la regla del producto, $f'(\alpha_1)$ es la suma de tres términos, pero solo sobrevive el que no lleva el factor $x-\alpha_1$: $f'(\alpha_1)=(\alpha_1-\alpha_2)(\alpha_1-\alpha_3)$. Lo mismo para las otras raíces, y multiplicando, cada par $\{i,j\}$ aparece dos veces, como $\alpha_i-\alpha_j$ y como $\alpha_j-\alpha_i$. Así, $f'(\alpha_1)f'(\alpha_2)f'(\alpha_3)=(-1)^3\Delta=-\Delta$.
>>
>> _El cálculo._ Supongamos $q \neq 0$, así que ninguna raíz es $0$. De $\alpha^3=-p\alpha-q$ sale $f'(\alpha)=3\alpha^2+p=\frac{3\alpha^3+p\alpha}{\alpha}=\frac{-2p\alpha-3q}{\alpha}$. El producto de los denominadores es $\alpha_1\alpha_2\alpha_3=-q$, por las **fórmulas de Vieta**. Para el numerador, con $c=-3q$ y $d=2p$,
>>
>> $$
>> \prod_i(c-d\alpha_i)=c^3-c^2d\,e_1+c\,d^2e_2-d^3e_3=-27q^3+(-3q)(4p^2)p-8p^3(-q)=-27q^3-4p^3q,
>> $$
>>
>> usando $e_1=0$, $e_2=p$ y $e_3=-q$. Dividiendo, $-\Delta=\frac{-27q^3-4p^3q}{-q}=27q^2+4p^3$. Si $q=0$, las raíces son $0$ y $\pm\sqrt{-p}$, y directamente $\Delta=(-p)(-p)(4·(-p))=-4p^3$.

Si $f$ es irreducible, $[K(\alpha_1):K]=3$ divide al orden de $G$ por la **ley de la torre**, así que $G$ es un subgrupo de $S_3$ con $3$ o $6$ elementos: $A_3$ o $S_3$. El discriminante decide cuál.

**$x^3-2$ sobre $\mathbb{Q}$.** Con $p=0$ y $q=-2$, $\Delta=-27·4=-108$, que no es un cuadrado en $\mathbb{Q}$, porque es negativo. El grupo es $S_3$, como vimos en [[El grupo de Galois de x³-2]].

**$x^3-3x+1$ sobre $\mathbb{Q}$.** Es irreducible, porque sus posibles raíces racionales $\pm 1$ dan $-1$ y $3$. Con $p=-3$ y $q=1$, $\Delta=-4(-27)-27=81=9^2$. El grupo es $A_3 \cong \mathbb{Z}_3$: girar las tres raíces es un automorfismo, pero intercambiar solo dos no lo es. En particular, el cuerpo de descomposición es $\mathbb{Q}(\alpha_1)$, de grado $3$: con una raíz se obtienen las otras dos.

## El signo del discriminante

Para un polinomio con coeficientes reales, el signo de $\Delta$ dice cuántas raíces reales tiene. Si todas las raíces son reales, $\delta$ es real y $\Delta=\delta^2>0$. Para la cúbica, si solo una raíz $\alpha_1$ es real, las otras son conjugadas, $\alpha_3=\bar{\alpha}_2$, y

$$
\Delta=\big((\alpha_2-\alpha_1)(\bar{\alpha}_2-\alpha_1)\big)^2(\bar{\alpha}_2-\alpha_2)^2=|\alpha_2-\alpha_1|^4\,(-2i\,\mathrm{Im}\,\alpha_2)^2<0,
$$

porque $(-2i\,\mathrm{Im}\,\alpha_2)^2=-4(\mathrm{Im}\,\alpha_2)^2$. Así, una cúbica real tiene tres raíces reales si $\Delta>0$ y una sola si $\Delta<0$.

![[galois-discriminante-cubicas.svg|Dos gráficos lado a lado. A la izquierda, la curva y igual x al cubo menos 3x más 1, que cruza el eje tres veces, con la etiqueta discriminante igual 81. A la derecha, la curva y igual x al cubo menos 2, que cruza el eje una vez, con la etiqueta discriminante igual menos 108|560]]

*$x^3-3x+1$ tiene $\Delta=81>0$ y tres raíces reales; $x^3-2$ tiene $\Delta=-108<0$ y una sola.*

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula el discriminante de $x^3-7x+6$ y explica el resultado.
>>[!demostracion]- Solución
>> $\Delta=-4(-343)-27·36=1372-972=400=20^2$. Pero el polinomio no es irreducible: $x^3-7x+6=(x-1)(x-2)(x+3)$, y $\delta=\pm(2-1)(-3-1)(-3-2)=\pm 20$. Sus raíces son racionales, el grupo de Galois es trivial, y está contenido en $A_3$.

>[!ejercicio] Ejercicio
> Demuestra que el grupo de Galois de $x^3-4x+2$ sobre $\mathbb{Q}$ es $S_3$.
>>[!demostracion]- Solución
>> Es irreducible por el **criterio de Eisenstein** con $p=2$, de [[Polinomios irreducibles]]. Con $p=-4$ y $q=2$, $\Delta=-4(-64)-27·4=256-108=148$, que no es un cuadrado, porque $12^2=144<148<169=13^2$. Luego el grupo no está en $A_3$, y es $S_3$.

>[!ejercicio] Ejercicio
> Demuestra que si el grupo de Galois de una cúbica irreducible con coeficientes en un cuerpo $K \subseteq \mathbb{R}$ es $A_3$, entonces sus tres raíces son reales.
>>[!demostracion]- Solución
>> Si el grupo es $A_3$, $\Delta$ es un cuadrado en $K \subseteq \mathbb{R}$, así que $\Delta>0$, y por **el signo del discriminante**, las tres raíces son reales. Otra manera: la conjugación compleja, restringida a $L$, es un elemento de $G$, y si hubiera exactamente dos raíces no reales, sería la transposición que las intercambia, que no está en $A_3$.
