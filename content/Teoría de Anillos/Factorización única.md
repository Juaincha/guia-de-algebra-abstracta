---
description: Los dominios de factorización única, por qué la factorización es única cuando los irreducibles son primos, por qué todo dominio de ideales principales tiene factorización única, y el teorema fundamental de la aritmética como consecuencia.
---
El **teorema fundamental de la aritmética** dice que todo entero mayor que $1$ es un producto de primos, de una sola manera salvo el orden, como vimos en [[Números primos y factorización]]. En [[Divisibilidad en un dominio]] vimos que en $\mathbb{Z}[\sqrt{-5}]$ esto falla, porque $6=2·3=(1+\sqrt{-5})(1-\sqrt{-5})$. En este artículo vemos qué hace falta para que funcione, y demostramos que funciona en todo dominio de ideales principales, con el teorema fundamental de la aritmética como caso particular. En todo el artículo, $R$ es un dominio de integridad.

## Definición

En un anillo cualquiera, la factorización solo puede ser única salvo dos cosas: el orden de los factores, y las unidades. Por ejemplo, en $\mathbb{Z}$, $6=2·3=3·2=(-2)·(-3)$, y las tres son "la misma" factorización.

>[!definicion] Definición
> Un **dominio de factorización única**, o **DFU**, es un dominio de integridad $R$ tal que todo $a \in R$ distinto de $0$ y no unidad cumple:
> 1. **Existencia.** $a=p_1 \cdots p_n$ para algunos irreducibles $p_1,\dots,p_n$.
> 2. **Unicidad.** Si además $a=q_1 \cdots q_m$ con los $q_j$ irreducibles, entonces $n=m$ y, reordenando los $q_j$, se tiene $p_i \approx q_i$ para todo $i$.

## La unicidad

La unicidad depende exactamente de que los irreducibles sean primos.

>[!general] Unicidad de la factorización
>>[!teorema] Teorema
>> Supongamos que en $R$ todo irreducible es primo. Si $p_1 \cdots p_n=q_1 \cdots q_m$ con todos los $p_i$ y $q_j$ irreducibles, entonces $n=m$ y, reordenando los $q_j$, $p_i \approx q_i$ para todo $i$.
>
>>[!demostracion] Demostración
>> Por inducción sobre $n$. Sea $n=1$. Si fuera $m \geq 2$, tendríamos $p_1=q_1·(q_2 \cdots q_m)$ con $p_1$ irreducible, así que $q_1$ o $q_2 \cdots q_m$ sería una unidad. Pero ninguno lo es, porque un producto de no unidades en un dominio no es una unidad: si $q_1·c=u$ con $u$ unidad, entonces $q_1·(cu^{-1})=1$ y $q_1$ sería una unidad. Luego $m=1$ y $p_1=q_1$.
>>
>> Sea $n \geq 2$ y supongamos que el teorema vale para productos de $n-1$ irreducibles. Como $p_n$ es irreducible, es primo, y divide a $q_1 \cdots q_m$. Como $q_1 \cdots q_m=q_1·(q_2 \cdots q_m)$, por ser $p_n$ primo, divide a $q_1$ o a $q_2 \cdots q_m$. En el segundo caso, se repite el argumento con $q_2·(q_3 \cdots q_m)$, y así sucesivamente: después de a lo más $m-1$ pasos, $p_n$ divide a algún $q_j$. Reordenando, supongamos que $p_n \mid q_m$, es decir, $q_m=p_n·u$. Como $q_m$ es irreducible y $p_n$ no es unidad, $u$ es una unidad, así que $p_n \approx q_m$. Luego
>>
>> $$
>> p_1 \cdots p_{n-1}·p_n=q_1 \cdots q_{m-1}·u·p_n,
>> $$
>>
>> y por la **cancelación en un dominio**, de [[Dominios de integridad y cuerpos]], $p_1 \cdots p_{n-1}=(u·q_1)·q_2 \cdots q_{m-1}$. El elemento $u·q_1$ es irreducible por ser asociado de un irreducible. Si $m=1$, el lado derecho sería $u$, una unidad, lo cual es imposible porque el lado izquierdo no lo es. Luego $m-1 \geq 1$, y por la hipótesis de inducción, $n-1=m-1$ y, reordenando, $p_1 \approx u·q_1 \approx q_1$ y $p_i \approx q_i$ para $2 \leq i \leq n-1$. Por lo tanto $n=m$ y $p_i \approx q_i$ para todo $i$.

El recíproco también vale: en un DFU, todo irreducible es primo, como se pide demostrar en un ejercicio. Así, en $\mathbb{Z}[\sqrt{-5}]$ la factorización no es única justo porque $2$ es irreducible pero no primo.

## La existencia en un DIP

Para la existencia hay que evitar que un elemento se pueda partir para siempre: $a=a_1·b_1$, $a_1=a_2·b_2$, y así sin terminar. En $\mathbb{Z}$ es claro por qué no pasa: si partimos $60=2·30$, luego $30=2·15$ y $15=3·5$, cada factor que seguimos partiendo es más chico en valor absoluto, así que el proceso termina. En el lenguaje de ideales, cada paso agranda el ideal: $\langle 60 \rangle \subsetneq \langle 30 \rangle \subsetneq \langle 15 \rangle \subsetneq \langle 5 \rangle$, porque dividir por un factor que no es unidad da un generador del que el anterior es múltiplo. En un anillo cualquiera no hay un "tamaño" que baje, pero en un DIP las cadenas de ideales cumplen la siguiente propiedad, que hace el mismo trabajo.

![[anillos-cadena-60.svg|Un árbol que parte el 60 en 2 por 30, el 30 en 2 por 15 y el 15 en 3 por 5, con los números que se siguen partiendo en azul y los primos en naranja, y a la derecha los ideales generados por 60, 30, 15 y 5, cada uno contenido estrictamente en el siguiente|560]]

*Partir el $60$ hasta llegar a primos. Cada número azul se parte en un factor primo, en naranja, y otro factor que se sigue partiendo. A la derecha, los ideales generados por los factores que se siguen partiendo forman una cadena que crece en cada paso, y que se detiene cuando el factor es irreducible.*

>[!general] Cadenas de ideales en un DIP
>>[!teorema] Teorema
>> Sea $R$ un DIP y sea $I_1 \subseteq I_2 \subseteq I_3 \subseteq \cdots$ una cadena de ideales de $R$. Luego existe $N$ tal que $I_n=I_N$ para todo $n \geq N$.
>
>>[!demostracion] Demostración
>> Sea $I=\bigcup_{n} I_n$. Es un ideal: si $a,b \in I$, entonces $a \in I_k$ y $b \in I_l$ para algunos $k,l$, y si $k \leq l$, ambos están en $I_l$, así que $a-b \in I_l \subseteq I$, y para todo $r \in R$, $r·a \in I_k \subseteq I$. Como $R$ es un DIP, $I=\langle d \rangle$, y como $d \in I$, $d \in I_N$ para algún $N$. Luego, para todo $n \geq N$, $I=\langle d \rangle \subseteq I_N \subseteq I_n \subseteq I$, así que $I_n=I_N$.

>[!general] Existencia de la factorización en un DIP
>>[!teorema] Teorema
>> Sea $R$ un DIP. Todo $a \in R$ distinto de $0$ y no unidad es un producto de irreducibles.
>
>>[!demostracion] Demostración
>> Supongamos que existe un $a_0$ distinto de $0$ y no unidad que no es producto de irreducibles. En particular, $a_0$ no es irreducible, así que $a_0=b·c$ con $b$ y $c$ no unidades, y ambos distintos de $0$. Si $b$ y $c$ fueran productos de irreducibles, $a_0$ también lo sería, así que alguno de los dos, digamos $a_1$, no lo es. Como $a_1 \mid a_0$, $\langle a_0 \rangle \subseteq \langle a_1 \rangle$, y la inclusión es estricta: si fueran iguales, por la **caracterización de los asociados**, $a_0 \approx a_1$, y el otro factor sería una unidad. Repitiendo el argumento con $a_1$ se obtiene $a_2$, y así sucesivamente, una cadena
>>
>> $$
>> \langle a_0 \rangle \subsetneq \langle a_1 \rangle \subsetneq \langle a_2 \rangle \subsetneq \cdots
>> $$
>>
>> que nunca se detiene. Esto contradice el teorema de **cadenas de ideales en un DIP**. Por lo tanto todo $a$ distinto de $0$ y no unidad es un producto de irreducibles.

## Todo DIP es un DFU

>[!general] Todo DIP es un DFU
>>[!teorema] Teorema
>> Todo dominio de ideales principales es un dominio de factorización única.
>
>>[!demostracion] Demostración
>> Sea $R$ un DIP. La existencia es el teorema anterior. Por **en un DIP, irreducible y primo son lo mismo**, de [[Dominios de ideales principales]], todo irreducible de $R$ es primo, así que la unicidad es la **unicidad de la factorización**. Por lo tanto $R$ es un DFU.

Juntando con lo anterior, para dominios de integridad:

$$
\text{euclidiano} \implies \text{DIP} \implies \text{DFU}.
$$

Ninguna de las dos flechas se puede invertir. Hay DIP que no son euclidianos, como $\mathbb{Z}\left[\frac{1+\sqrt{-19}}{2}\right]$, aunque demostrarlo es largo. Y hay DFU que no son DIP: $\mathbb{Z}[x]$ no es un DIP, como vimos en [[Dominios de ideales principales]], pero se puede demostrar que es un DFU, usando el lema de Gauss de [[Polinomios irreducibles]].

## Consecuencias

**El teorema fundamental de la aritmética.** $\mathbb{Z}$ es euclidiano, así que es un DFU. Como los irreducibles de $\mathbb{Z}$ son los $\pm p$ con $p$ primo, y los asociados de un entero son él mismo y su opuesto, esto dice que todo entero $n>1$ es un producto de números primos, único salvo el orden. Por ejemplo, $60=2·2·3·5$, y toda otra factorización de $60$ en irreducibles, como $(-2)·2·(-3)·5$, se obtiene cambiando signos y reordenando.

**Polinomios.** $K[x]$ es euclidiano, así que todo polinomio de grado al menos $1$ es un producto de polinomios irreducibles, único salvo el orden y constantes no nulas. Si se pide que los factores sean mónicos, la factorización es única salvo el orden y una constante delante. Por ejemplo, en $\mathbb{R}[x]$, $2x^3-2x=2·x·(x-1)·(x+1)$.

**Enteros de Gauss.** $\mathbb{Z}[i]$ es euclidiano, así que es un DFU. Sus irreducibles se estudian en [[Enteros de Gauss]].

**$\mathbb{Z}[\sqrt{-5}]$.** Como no es un DFU, tampoco es un DIP ni un dominio euclidiano, con ninguna norma.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que en un DFU todo irreducible es primo.
>>[!demostracion]- Solución
>> Sea $p$ irreducible y supongamos que $p \mid a·b$, es decir, $a·b=p·c$. Si $a=0$ o $b=0$, $p$ divide a ese factor. Si $a$ es una unidad, $b=a^{-1}·p·c$ y $p \mid b$; lo mismo si $b$ es unidad. En otro caso, $a$ y $b$ son productos de irreducibles, y $c \neq 0$ porque $a·b \neq 0$, así que $c$ es una unidad o un producto de irreducibles. Juntando, $a·b$ tiene dos factorizaciones: la de $a$ seguida de la de $b$, y $p$ seguido de la de $c$ (si $c$ es unidad, se la pega a $p$). Por la unicidad, $p$ es asociado de algún irreducible de la factorización de $a$ o de la de $b$, y entonces $p$ divide a $a$ o a $b$.

>[!ejercicio] Ejercicio
> Factoriza $x^4-1$ en irreducibles en $\mathbb{R}[x]$ y en $\mathbb{C}[x]$.
>>[!demostracion]- Solución
>> $x^4-1=(x^2-1)(x^2+1)=(x-1)(x+1)(x^2+1)$. En $\mathbb{R}[x]$, $x^2+1$ no tiene raíces, y por el criterio de grado $2$ de [[Polinomios irreducibles]], es irreducible, así que esa es la factorización. En $\mathbb{C}[x]$, $x^2+1=(x-i)(x+i)$, así que $x^4-1=(x-1)(x+1)(x-i)(x+i)$.

>[!ejercicio] Ejercicio
> Demuestra que en un DFU, dos elementos no nulos cualesquiera tienen un máximo común divisor.
>>[!demostracion]- Solución
>> Si $a$ o $b$ es una unidad, esa unidad es un máximo común divisor. Si no, escribamos $a=u·p_1^{e_1} \cdots p_k^{e_k}$ y $b=v·p_1^{f_1} \cdots p_k^{f_k}$, donde $u,v$ son unidades, los $p_i$ son irreducibles no asociados entre sí, y $e_i,f_i \geq 0$, usando los mismos $p_i$ para ambos. Sea $d=p_1^{\min(e_1,f_1)} \cdots p_k^{\min(e_k,f_k)}$. Luego $d \mid a$ y $d \mid b$. Si $c \mid a$ y $c \mid b$, por la unicidad, cada irreducible de $c$ es asociado de algún $p_i$, y aparece a lo más $\min(e_i,f_i)$ veces, así que $c \mid d$. Por lo tanto $d$ es un máximo común divisor.
