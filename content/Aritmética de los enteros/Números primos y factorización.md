---
description: "Los números primos, la criba de Eratóstenes, la demostración de Euclides de que hay infinitos primos, y el teorema fundamental de la aritmética: todo entero mayor que 1 se escribe de una única manera como producto de primos."
---
Los números primos son los ladrillos de la multiplicación: todo entero mayor que $1$ se arma multiplicando primos, y de una sola manera. Ese es el **teorema fundamental de la aritmética**, y aunque se aprende en el colegio, su demostración no es evidente: la parte de la unicidad necesita el lema de Euclides de [[Máximo común divisor]]. En este artículo vemos los primos, cuántos hay y esa factorización.

## Primos

>[!definicion] Definición
> Un entero $p>1$ es **primo** si sus únicos divisores positivos son $1$ y $p$. Un entero $n>1$ que no es primo se llama **compuesto**: se escribe $n=ab$ con $1<a,b<n$.

El $1$ no es primo ni compuesto. Si lo fuera, la factorización en primos dejaría de ser única, porque $6=2·3=1·2·3$.

>[!general] Todo entero mayor que 1 tiene un divisor primo
>>[!teorema] Teorema
>> Si $n>1$, el menor divisor de $n$ mayor que $1$ es primo. Si además $n$ es compuesto, ese divisor es a lo más $\sqrt{n}$.
>
>>[!demostracion] Demostración
>> El conjunto de los divisores de $n$ mayores que $1$ contiene a $n$, así que tiene un mínimo $p$, por el **principio del buen orden** de [[Divisibilidad y división con resto]]. Si $p$ tuviera un divisor $a$ con $1<a<p$, entonces $a$ dividiría a $n$, por las **reglas de la divisibilidad**, y sería menor que $p$. Luego $p$ es primo.
>>
>> Si $n$ es compuesto, $n=pm$ con $m$ un divisor de $n$ mayor que $1$, así que $m \geq p$ y $n=pm \geq p^2$.

La segunda parte da una manera de reconocer primos: para ver que $n$ es primo, basta probar que ningún primo $p \leq \sqrt{n}$ lo divide. Por ejemplo, $97$ es primo, porque $\sqrt{97}<10$ y no es múltiplo de $2$, $3$, $5$ ni $7$.

## La criba de Eratóstenes

Para encontrar todos los primos hasta $100$, se escriben los números del $2$ al $100$, se tacha cada múltiplo de $2$ mayor que $2$, después cada múltiplo de $3$ mayor que $3$, y así con cada número que no haya sido tachado. Por el teorema anterior, basta con tachar los múltiplos de los primos hasta $\sqrt{100}=10$, es decir, de $2$, $3$, $5$ y $7$. Los que quedan sin tachar son los primos.

![[aritmetica-criba.svg|Una cuadrícula de diez por diez con los números del 1 al 100. Los primos están en casillas turquesa con el número en negrita; los compuestos están en casillas de colores claros según su menor factor primo: 2, 3, 5 o 7; el 1 está en gris|480]]

*La criba de Eratóstenes hasta $100$. Cada compuesto tiene el color de su menor factor primo, el primo que lo tacha primero: $2$ en azul, $3$ en verde, $5$ en naranjo y $7$ en morado. Los $25$ primos están en turquesa.*

## Hay infinitos primos

>[!general] Teorema de Euclides
>>[!teorema] Teorema
>> Hay infinitos números primos.
>
>>[!demostracion] Demostración
>> Supongamos que solo hay una cantidad finita, $p_1,\dots,p_k$, y sea $N=p_1p_2\cdots p_k+1$. Por el teorema anterior, $N$ tiene un divisor primo $p$, que tiene que ser uno de los $p_i$. Pero entonces $p$ divide a $N$ y a $p_1\cdots p_k$, así que divide a la diferencia, que es $1$, una contradicción.

Ojo: el número $N$ no tiene por qué ser primo. Con los primos $2,3,5,7,11,13$, $N=30031=59·509$. Lo que asegura la demostración es que sus factores primos no están en la lista.

## El teorema fundamental de la aritmética

>[!general] Lema de Euclides para primos
>>[!teorema] Teorema
>> Si $p$ es primo y $p \mid ab$, entonces $p \mid a$ o $p \mid b$. Más en general, si $p \mid a_1a_2\cdots a_k$, entonces $p$ divide a algún $a_i$.
>
>>[!demostracion] Demostración
>> Si $p \nmid a$, entonces $\mathrm{mcd}(p,a)=1$, porque los únicos divisores positivos de $p$ son $1$ y $p$. Por el **lema de Euclides** de [[Máximo común divisor]], $p \mid b$. La versión con $k$ factores sale por inducción: si $p \mid a_1(a_2\cdots a_k)$, entonces $p \mid a_1$ o $p \mid a_2\cdots a_k$.

>[!general] Teorema fundamental de la aritmética
>>[!teorema] Teorema
>> Todo entero $n>1$ se escribe como un producto de primos $n=p_1p_2\cdots p_k$, y esa escritura es única salvo el orden de los factores.
>
>>[!demostracion] Demostración
>> _Existencia._ Por inducción fuerte en $n$. Si $n$ es primo, ya está escrito, con un solo factor. Si no, $n=ab$ con $1<a,b<n$, y por la hipótesis de inducción $a$ y $b$ son productos de primos, así que $n$ también.
>>
>> _Unicidad._ Supongamos que $n=p_1\cdots p_k=q_1\cdots q_l$ con todos los $p_i$ y $q_j$ primos, y hagamos inducción en $k$, la cantidad de factores del lado izquierdo.
>>
>> En el caso base $k=1$, $n=p_1$ es primo. Si fuera $l \geq 2$, entonces $q_1$ sería un divisor de $p_1$ con $1<q_1<p_1$, porque $p_1=q_1·(q_2\cdots q_l)$ y el segundo factor es mayor que $1$. Eso no puede ser, porque $p_1$ es primo. Luego $l=1$ y $q_1=p_1$.
>>
>> Para el paso inductivo, sea $k \geq 2$. Como $p_1$ divide a $q_1\cdots q_l$, por el **lema de Euclides para primos** divide a algún $q_j$. Como $q_j$ es primo, sus únicos divisores positivos son $1$ y $q_j$, y como $p_1>1$, $p_1=q_j$. Cancelando ese factor en los dos lados, lo que se puede hacer porque $p_1 \neq 0$, queda
>> $$
>> p_2\cdots p_k=q_1\cdots q_{j-1}q_{j+1}\cdots q_l.
>> $$
>> El lado izquierdo es un producto de $k-1 \geq 1$ primos, así que es mayor que $1$, y entonces el lado derecho tampoco puede ser un producto vacío: $l \geq 2$. Por la hipótesis de inducción, aplicada a este producto de $k-1$ primos, los factores de los dos lados son los mismos salvo el orden. Agregando $p_1=q_j$ a cada lado, lo mismo vale para las dos factorizaciones de $n$.

La unicidad no es un hecho evidente, aunque estemos acostumbrados a ella. Para ver que depende del **lema de Euclides**, imaginemos un mundo donde solo existen los números pares $2,4,6,8,\dots$. En ese mundo, llamemos "primo par" a un par que no es producto de dos pares: $2$, $6$, $10$, $14$, $18$, $30$ son primos pares, porque al escribirlos como producto de dos números, uno de los factores es impar, y en cambio $4=2·2$ y $12=2·6$ no lo son. En este mundo también todo número se factoriza en primos pares, pero no de una sola manera:
$$
60=6·10=2·30,
$$
y $2$, $6$, $10$ y $30$ son todos primos pares distintos. Lo que falla es el lema de Euclides: el primo par $6$ divide a $2·30$ dentro de ese mundo, porque $60=6·10$, pero no divide ni a $2$ ni a $30$, porque $2/6$ no es entero y $30/6=5$ no es par. En los enteros, el lema de Euclides se demostró con la identidad de Bézout, y es lo que impide que pase algo así.

Agrupando los primos iguales, todo $n>1$ se escribe de manera única como
$$
n=p_1^{e_1}p_2^{e_2}\cdots p_r^{e_r},
$$
con $p_1<p_2<\cdots<p_r$ primos y $e_i \geq 1$. Por ejemplo, $360=2^3·3^2·5$ y $1001=7·11·13$.

**Lo que da la factorización.**
- Los divisores positivos de $n$ son los $p_1^{f_1}\cdots p_r^{f_r}$ con $0 \leq f_i \leq e_i$. Así, $n$ tiene $(e_1+1)\cdots(e_r+1)$ divisores positivos. Por ejemplo, $360$ tiene $4·3·2=24$.
- El máximo común divisor se obtiene con los exponentes menores, y el mínimo común múltiplo con los mayores: $\mathrm{mcd}(360,84)=\mathrm{mcd}(2^3·3^2·5,\;2^2·3·7)=2^2·3=12$.

En [[Factorización única]] vemos qué anillos tienen una factorización así, y en [[Teoría Algebraica de Números/index|Teoría Algebraica de Números]] un anillo, $\mathbb{Z}[\sqrt{-5}]$, donde la unicidad falla.

## Ejercicios

>[!ejercicio] Ejercicio
> Decide si $221$ y $223$ son primos.
>>[!demostracion]- Solución
>> Como $\sqrt{223}<15$, basta probar los primos hasta $13$. $221=13·17$ es compuesto. $223$ no es múltiplo de $2$, $3$, $5$, $7$, $11$ ni $13$, así que es primo.

>[!ejercicio] Ejercicio
> Demuestra que $\sqrt{2}$ es irracional usando el teorema fundamental de la aritmética.
>>[!demostracion]- Solución
>> Si $\sqrt{2}=\frac{a}{b}$, entonces $a^2=2b^2$. En la factorización de $a^2$, el exponente del primo $2$ es par, el doble del de $a$. En la de $2b^2$, es impar, uno más que el doble del de $b$. Por la unicidad de la factorización, eso es imposible.

>[!ejercicio] Ejercicio
> ¿Cuántos divisores positivos tiene $10^6$? ¿Y cuáles son los $n$ con exactamente $3$ divisores positivos?
>>[!demostracion]- Solución
>> $10^6=2^6·5^6$ tiene $7·7=49$ divisores. Si $n=p_1^{e_1}\cdots p_r^{e_r}$ tiene $(e_1+1)\cdots(e_r+1)=3$ divisores, como $3$ es primo, $r=1$ y $e_1=2$: son los cuadrados de primos, como $4$, $9$ y $25$.

>[!ejercicio] Ejercicio
> Demuestra que hay infinitos primos de la forma $4k+3$. _Pista: imita la demostración de Euclides con $N=4p_1\cdots p_k-1$._
>>[!demostracion]- Solución
>> Supongamos que $p_1,\dots,p_k$ son todos los primos de la forma $4m+3$, y sea $N=4p_1\cdots p_k-1=4(p_1\cdots p_k-1)+3$, que es de la forma $4m+3$ y en particular es impar. Sus factores primos son impares, así que cada uno es de la forma $4m+1$ o $4m+3$. Si todos fueran de la forma $4m+1$, $N$ también lo sería, porque un producto de números de la forma $4m+1$ es de esa forma: $(4a+1)(4b+1)=4(4ab+a+b)+1$. Pero $N$ deja resto $3$ al dividirlo por $4$, no $1$. Así, algún factor primo $p$ de $N$ es de la forma $4m+3$, y es uno de los $p_i$. Pero entonces $p$ divide a $4p_1\cdots p_k-N=1$, una contradicción.
