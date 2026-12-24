---
description: "La ecuación de Pell x^2 - d y^2 = 1: por qué siempre tiene soluciones con y distinto de 0, cómo todas salen de una solución fundamental, y qué dice esto de las unidades de Z[√d]."
---
En [[Unidades y factorización]] vimos que $\mathbb{Z}[\sqrt{2}]$ tiene infinitas unidades, las potencias de $1+\sqrt{2}$, y anunciamos sin demostración que todo cuerpo cuadrático real tiene unidades distintas de $\pm 1$. Encontrar una unidad $x+y\sqrt{d}$ con norma $1$ es resolver en enteros la **ecuación de Pell**

$$
x^2-dy^2=1.
$$

Siempre tiene la solución $x=\pm 1$, $y=0$, que no interesa. En este artículo vemos que, si $d$ no es un cuadrado, también tiene soluciones con $y \neq 0$, y que todas se obtienen de una sola. En todo el artículo, $d \geq 2$ es un entero que no es un cuadrado perfecto, así que $\sqrt{d}$ es irracional, y $N(x+y\sqrt{d})=x^2-dy^2$ es la norma de [[Cuerpos cuadráticos]], que es **multiplicativa**.

## El ejemplo de d = 2

Probando valores pequeños de $y$, la primera solución de $x^2-2y^2=1$ con $y \geq 1$ es $x=3$, $y=2$: $9-8=1$. En el lenguaje de los anillos, $\varepsilon=3+2\sqrt{2}$ tiene norma $1$. Como la norma es multiplicativa, todas las potencias de $\varepsilon$ también tienen norma $1$, y cada una da una solución nueva:

| $n$ | $\varepsilon^n$ | comprobación |
| --- | --- | --- |
| $1$ | $3+2\sqrt{2}$ | $9-2·4=1$ |
| $2$ | $17+12\sqrt{2}$ | $289-2·144=1$ |
| $3$ | $99+70\sqrt{2}$ | $9801-2·4900=1$ |
| $4$ | $577+408\sqrt{2}$ | $332929-2·166464=1$ |

Las soluciones crecen muy rápido, porque $\varepsilon \approx 5{,}83$. En la figura, cada solución es un punto con coordenadas enteras sobre la hipérbola $x^2-2y^2=1$, y multiplicar por $\varepsilon$ salta de un punto al siguiente.

![[numeros-pell-2.svg|La rama derecha de la hipérbola x cuadrado menos 2 y cuadrado igual a 1, con los puntos de coordenadas enteras (1,0), (3,2) y (17,12) marcados, y flechas que van de cada uno al siguiente con la etiqueta multiplicar por 3 más 2 raíz de 2|560]]

*Las soluciones de $x^2-2y^2=1$ con $x,y \geq 0$ son los puntos enteros de la hipérbola. Multiplicar por $3+2\sqrt{2}$ pasa de uno al siguiente.*

Para multiplicar se usa $(a+b\sqrt{2})(3+2\sqrt{2})=(3a+4b)+(2a+3b)\sqrt{2}$. Por ejemplo, desde $(3,2)$ se llega a $(9+8,\,6+6)=(17,12)$.

## Siempre hay soluciones

Para $d=2$ la solución se encuentra probando, pero para $d=61$ la más pequeña es $x=1766319049$, $y=226153980$, y probando no se llega. Hace falta un argumento que garantice que existe. La idea es que si $x+y\sqrt{d}$ tiene norma $1$, entonces $x-y\sqrt{d}=\frac{1}{x+y\sqrt{d}}$ es muy pequeño, es decir, $\frac{x}{y}$ aproxima muy bien a $\sqrt{d}$. Así que empezamos buscando buenas aproximaciones.

>[!general] Aproximación de Dirichlet
>>[!teorema] Teorema
>> Para todo entero $N \geq 1$ hay enteros $x$ e $y$ con $1 \leq y \leq N$ y $|x-y\sqrt{d}|<\frac{1}{N}$.
>
>>[!demostracion] Demostración
>> Para cada $k=0,1,\dots,N$, sea $r_k=k\sqrt{d}-\lfloor k\sqrt{d} \rfloor$ la parte fraccionaria de $k\sqrt{d}$, que está en $[0,1)$. Partamos $[0,1)$ en los $N$ intervalos $\left[\frac{j}{N},\frac{j+1}{N}\right)$. Hay $N+1$ números $r_k$ y $N$ intervalos, así que dos de ellos, $r_k$ y $r_l$ con $k>l$, caen en el mismo intervalo, y $|r_k-r_l|<\frac{1}{N}$. Con $y=k-l$, que cumple $1 \leq y \leq N$, y $x=\lfloor k\sqrt{d} \rfloor-\lfloor l\sqrt{d} \rfloor$,
>>
>> $$
>> |x-y\sqrt{d}|=|r_k-r_l|<\frac{1}{N}.
>> $$

Veamos el argumento con $d=2$ y $N=5$. Las partes fraccionarias de $k\sqrt{2}$, para $k=0,\dots,5$, son aproximadamente

$$
r_0=0,\quad r_1=0{,}414,\quad r_2=0{,}828,\quad r_3=0{,}243,\quad r_4=0{,}657,\quad r_5=0{,}071.
$$

Son seis números repartidos en cinco intervalos de largo $\frac{1}{5}$, y $r_0$ y $r_5$ caen en el mismo, $\left[0,\frac{1}{5}\right)$. Con $y=5-0=5$ y $x=\lfloor 5\sqrt{2} \rfloor-\lfloor 0 \rfloor=7$, se obtiene $|7-5\sqrt{2}| \approx 0{,}071<\frac{1}{5}$. De paso, $N(7+5\sqrt{2})=49-50=-1$, una norma muy pequeña.

![[numeros-dirichlet-raiz-2.svg|El intervalo de 0 a 1 partido en cinco tramos de largo un quinto, con seis puntos marcados r0 a r5; r0 y r5 caen en el primer tramo, sombreado, y los otros cuatro caen cada uno en un tramo distinto|620]]

*Las partes fraccionarias $r_k$ de $k\sqrt{2}$ para $k=0,\dots,5$. Como hay seis puntos y cinco tramos, dos caen en el mismo; aquí son $r_0$ y $r_5$, en naranjo, y su diferencia da la aproximación $7-5\sqrt{2}$.*

Con estas aproximaciones, la norma de $x+y\sqrt{d}$ queda acotada: como $|x-y\sqrt{d}|<\frac{1}{N} \leq \frac{1}{y}$ y $x+y\sqrt{d}<2y\sqrt{d}+1$,

$$
|x^2-dy^2|=|x-y\sqrt{d}|·|x+y\sqrt{d}|<\frac{1}{y}\left(2y\sqrt{d}+1\right) \leq 2\sqrt{d}+1.
$$

Además, hay infinitos pares así. Dado uno, como $\sqrt{d}$ es irracional, $|x-y\sqrt{d}|>0$, y eligiendo $N$ con $\frac{1}{N}<|x-y\sqrt{d}|$, la aproximación de Dirichlet da un par nuevo, más cercano. Todos tienen $x \geq 1$, porque $x>y\sqrt{d}-1>0$.

Tenemos entonces infinitos elementos de norma pequeña, pero queremos uno de norma exactamente $1$. La estrategia es dividir: si $\alpha_1$ y $\alpha_2$ tienen la misma norma, el cociente $\frac{\alpha_1}{\alpha_2}$ tiene norma $1$, por la multiplicatividad. El problema es que el cociente puede no tener coeficientes enteros, y para eso se eligen $\alpha_1$ y $\alpha_2$ "parecidos" módulo la norma, de modo que la división sea exacta.

>[!general] La ecuación de Pell tiene solución
>>[!teorema] Teorema
>> Hay enteros $x,y$ con $y \neq 0$ y $x^2-dy^2=1$.
>
>>[!demostracion] Demostración
>> _Una norma que se repite._ Hay infinitos $\alpha=x+y\sqrt{d}$ con $x,y \geq 1$ y $|N(\alpha)|<2\sqrt{d}+1$. Solo hay finitos enteros en ese rango, así que alguno, digamos $k$, es la norma de infinitos de ellos. Además $k \neq 0$, porque $x^2=dy^2$ con $y \geq 1$ haría de $\sqrt{d}=\frac{x}{y}$ un racional.
>>
>> _Dos que coinciden módulo $k$._ Hay solo $k^2$ pares de restos $(x \bmod |k|,\ y \bmod |k|)$, así que entre los infinitos $\alpha$ de norma $k$ hay dos distintos, $\alpha_1=x_1+y_1\sqrt{d}$ y $\alpha_2=x_2+y_2\sqrt{d}$, con $x_1 \equiv x_2$ e $y_1 \equiv y_2 \pmod k$.
>>
>> _El cociente._ Sea $\beta=\frac{\alpha_1}{\alpha_2}=\frac{\alpha_1\bar{\alpha}_2}{k}$, usando $\alpha_2\bar{\alpha}_2=k$. El numerador es
>>
>> $$
>> \alpha_1\bar{\alpha}_2=(x_1x_2-dy_1y_2)+(x_2y_1-x_1y_2)\sqrt{d}.
>> $$
>>
>> Reemplazando $x_2$ por $x_1$ e $y_2$ por $y_1$, que no cambia los restos módulo $k$, la parte entera queda $x_1^2-dy_1^2=k \equiv 0$ y la otra queda $x_1y_1-x_1y_1=0$. Así, ambas partes son divisibles por $k$, y $\beta=u+v\sqrt{d}$ con $u,v \in \mathbb{Z}$. Por la multiplicatividad, $N(\beta)=\frac{N(\alpha_1)}{N(\alpha_2)}=1$.
>>
>> _No es trivial._ Si fuera $v=0$, entonces $u^2=1$ y $\beta=\pm 1$, así que $\alpha_1=\pm\alpha_2$. Como ambos son positivos, $\alpha_1=\alpha_2$, lo cual contradice que sean distintos. Luego $v \neq 0$.

## Todas las soluciones

Si $x^2-dy^2=1$ con $y \neq 0$, cambiando signos se obtiene una solución con $x,y \geq 1$. Entre ellas, la de $y$ más pequeño se llama **solución fundamental**, y $\varepsilon=x+y\sqrt{d}$ es la **unidad fundamental** de norma $1$. Para $d=2$, $\varepsilon=3+2\sqrt{2}$. El teorema siguiente dice que todas las soluciones son, salvo signos, potencias de $\varepsilon$, como en la tabla de $d=2$.

>[!general] Las soluciones son potencias de la fundamental
>>[!teorema] Teorema
>> Los elementos de norma $1$ de $\mathbb{Z}[\sqrt{d}]$ son exactamente los $\pm\varepsilon^n$ con $n \in \mathbb{Z}$.
>
>>[!demostracion] Demostración
>> Los $\pm\varepsilon^n$ tienen norma $(\pm 1)^2N(\varepsilon)^n=1$, y $\varepsilon^{-1}=\bar{\varepsilon} \in \mathbb{Z}[\sqrt{d}]$, porque $\varepsilon\bar{\varepsilon}=1$.
>>
>> _Los de norma $1$ mayores que $1$._ Sea $\gamma=a+b\sqrt{d}$ con $N(\gamma)=1$ y $\gamma>1$. Entonces $\bar{\gamma}=\frac{1}{\gamma}$ está entre $0$ y $1$, así que $a=\frac{\gamma+\bar{\gamma}}{2}>0$ y $b\sqrt{d}=\frac{\gamma-\bar{\gamma}}{2}>0$. Luego $a,b \geq 1$. Como $a=\sqrt{1+db^2}$, el número $\gamma=\sqrt{1+db^2}+b\sqrt{d}$ crece con $b$, así que el más pequeño de ellos es el de $b$ mínimo, que es $\varepsilon$. Es decir, no hay ningún elemento de norma $1$ estrictamente entre $1$ y $\varepsilon$.
>>
>> _Cualquiera es una potencia._ Sea $\eta$ de norma $1$. Cambiando el signo, podemos suponer $\eta>0$. Como $\varepsilon>1$, hay un entero $n$ con $\varepsilon^n \leq \eta<\varepsilon^{n+1}$. Entonces $\gamma=\eta\varepsilon^{-n}$ tiene norma $1$ y cumple $1 \leq \gamma<\varepsilon$. Por el paso anterior, $\gamma$ no puede ser mayor que $1$, así que $\gamma=1$ y $\eta=\varepsilon^n$.

Algunas soluciones fundamentales:

| $d$ | $2$ | $3$ | $5$ | $6$ | $7$ | $13$ | $61$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | $3$ | $2$ | $9$ | $5$ | $8$ | $649$ | $1766319049$ |
| $y$ | $2$ | $1$ | $4$ | $2$ | $3$ | $180$ | $226153980$ |

El tamaño no sigue a $d$: $d=60$ tiene $31^2-60·4^2=1$, y su vecino $d=61$ necesita diez cifras. La forma eficiente de encontrar la solución fundamental usa la fracción continua de $\sqrt{d}$, que aquí no veremos.

## Las unidades de Z[√d]

Las unidades de $\mathbb{Z}[\sqrt{d}]$ son los elementos de norma $\pm 1$, con la misma demostración que el ejercicio sobre unidades de [[Cuerpos cuadráticos]]: si $\alpha\beta=1$, entonces $N(\alpha)N(\beta)=1$, y si $N(\alpha)=\pm 1$, el inverso de $\alpha$ es $\pm\bar{\alpha}$. A veces hay unidades de norma $-1$: en $\mathbb{Z}[\sqrt{2}]$, $1+\sqrt{2}$ tiene norma $-1$, y su cuadrado es $\varepsilon=3+2\sqrt{2}$. Con el mismo argumento del teorema anterior, se demuestra que las unidades son siempre los $\pm u^n$ para una unidad $u>1$, la más pequeña, que es $\varepsilon$ o una raíz cuadrada de $\varepsilon$. En otras palabras, el grupo de unidades es isomorfo a $\mathbb{Z}_2 \times \mathbb{Z}$, a diferencia de los cuerpos cuadráticos imaginarios, donde es finito.

## Ejercicios

>[!ejercicio] Ejercicio
> Para $d=3$, a partir de $\varepsilon=2+\sqrt{3}$, encuentra las tres soluciones siguientes de $x^2-3y^2=1$.
>>[!demostracion]- Solución
>> $(a+b\sqrt{3})(2+\sqrt{3})=(2a+3b)+(a+2b)\sqrt{3}$. Desde $(2,1)$: $(7,4)$, después $(26,15)$ y después $(97,56)$. Comprobación: $49-48=1$, $676-675=1$ y $9409-9408=1$.

>[!ejercicio] Ejercicio
> Demuestra que $x^2-3y^2=-1$ no tiene soluciones enteras, así que todas las unidades de $\mathbb{Z}[\sqrt{3}]$ tienen norma $1$.
>>[!demostracion]- Solución
>> Módulo $3$, la ecuación dice $x^2 \equiv -1 \equiv 2$. Pero los cuadrados módulo $3$ son $0$ y $1$, así que no hay solución.

>[!ejercicio] Ejercicio
> Demuestra que si $x^2-dy^2=1$ con $x,y \geq 1$, entonces $\frac{x}{y}$ está a menos de $\frac{1}{2y^2\sqrt{d}}$ de $\sqrt{d}$.
>>[!demostracion]- Solución
>> De $(x-y\sqrt{d})(x+y\sqrt{d})=1$ sale $x-y\sqrt{d}=\frac{1}{x+y\sqrt{d}}$, que es positivo y menor que $\frac{1}{2y\sqrt{d}}$, porque $x>y\sqrt{d}$. Dividiendo por $y$, $0<\frac{x}{y}-\sqrt{d}<\frac{1}{2y^2\sqrt{d}}$. Por ejemplo, $\frac{577}{408}=1{,}4142156\ldots$ y $\sqrt{2}=1{,}4142135\ldots$
