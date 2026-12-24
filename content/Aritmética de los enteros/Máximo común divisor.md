---
description: "El máximo común divisor de dos enteros, cómo calcularlo con el algoritmo de Euclides, la identidad de Bézout y cómo encontrar sus coeficientes, el lema de Euclides para números coprimos y el mínimo común múltiplo."
---
El máximo común divisor de $12$ y $18$ es $6$, y se puede encontrar listando divisores. Con números grandes eso no sirve, pero hay un método de hace más de dos mil años, el algoritmo de Euclides, que lo calcula con unas pocas divisiones. En este artículo vemos ese algoritmo y su consecuencia más importante, la identidad de Bézout, que dice que el máximo común divisor se puede escribir como combinación de los dos números. Usamos la [[Divisibilidad y división con resto]].

## La definición

>[!definicion] Definición
> Sean $a,b \in \mathbb{Z}$, no ambos $0$. Un **divisor común** de $a$ y $b$ es un $d$ con $d \mid a$ y $d \mid b$. El **máximo común divisor** de $a$ y $b$, $\mathrm{mcd}(a,b)$, es el mayor de sus divisores comunes. Si $\mathrm{mcd}(a,b)=1$, decimos que $a$ y $b$ son **coprimos**.

Está bien definido: $1$ es un divisor común, y si, digamos, $a \neq 0$, todo divisor común cumple $d \leq |a|$, por las **reglas de la divisibilidad**. Así, el máximo común divisor es al menos $1$. Además, $\mathrm{mcd}(a,b)=\mathrm{mcd}(|a|,|b|)$ y $\mathrm{mcd}(a,0)=|a|$.

Por ejemplo, los divisores positivos de $12$ son $1,2,3,4,6,12$ y los de $18$ son $1,2,3,6,9,18$. Los comunes son $1,2,3,6$, así que $\mathrm{mcd}(12,18)=6$. En cambio $\mathrm{mcd}(8,15)=1$: son coprimos, aunque ninguno de los dos es primo.

## El algoritmo de Euclides

>[!general] Restar múltiplos no cambia el mcd
>>[!teorema] Teorema
>> Si $a=bq+r$, entonces $a$ y $b$ tienen los mismos divisores comunes que $b$ y $r$. En particular, $\mathrm{mcd}(a,b)=\mathrm{mcd}(b,r)$.
>
>>[!demostracion] Demostración
>> Si $d$ divide a $a$ y a $b$, divide a $a-bq=r$, por las **reglas de la divisibilidad**. Si $d$ divide a $b$ y a $r$, divide a $bq+r=a$.

El **algoritmo de Euclides** aplica esto una y otra vez. Para $a \geq b>0$, se divide $a$ por $b$ con resto $r_1$, luego $b$ por $r_1$ con resto $r_2$, luego $r_1$ por $r_2$, y así hasta que un resto es $0$. Los restos van bajando, $b>r_1>r_2>\cdots \geq 0$, así que en algún momento llega el $0$. El último resto distinto de $0$ es el máximo común divisor, porque en cada paso el mcd no cambia, y al final $\mathrm{mcd}(r_k,0)=r_k$.

**Ejemplo.** Calculemos $\mathrm{mcd}(252,198)$:
$$
\begin{aligned}
252&=1·198+54,\\
198&=3·54+36,\\
54&=1·36+18,\\
36&=2·18+0.
\end{aligned}
$$
Luego $\mathrm{mcd}(252,198)=\mathrm{mcd}(198,54)=\mathrm{mcd}(54,36)=\mathrm{mcd}(36,18)=18$.

El algoritmo tiene un dibujo. Para un rectángulo de lados $a$ y $b$, se cortan cuadrados de lado $b$ mientras quepan; en el rectángulo que sobra se cortan cuadrados lo más grandes posible, y así sucesivamente. Los cuadrados más pequeños, los del último paso, tienen lado $\mathrm{mcd}(a,b)$, y con ellos se podría embaldosar todo el rectángulo.

![[aritmetica-euclides-rectangulo.svg|Un rectángulo de 42 por 30 dividido en cuadrados: uno grande azul de lado 30, dos verdes de lado 12 y dos naranjos de lado 6|480]]

*El algoritmo de Euclides para $42$ y $30$: $42=1·30+12$, $30=2·12+6$ y $12=2·6$. Un cuadrado de lado $30$, dos de lado $12$ y dos de lado $6=\mathrm{mcd}(42,30)$.*

## La identidad de Bézout

>[!general] Identidad de Bézout
>>[!teorema] Teorema
>> Sean $a,b \in \mathbb{Z}$, no ambos $0$, y sea $d=\mathrm{mcd}(a,b)$. Existen $x,y \in \mathbb{Z}$ con
>> $$
>> ax+by=d.
>> $$
>> Además, $d$ es el menor número positivo de la forma $ax+by$, y todo divisor común de $a$ y $b$ divide a $d$.
>
>>[!demostracion] Demostración
>> Sea $S=\{ax+by \mid x,y \in \mathbb{Z} \text{ y } ax+by>0\}$. No es vacío, porque contiene a $a^2+b^2$. Por el **principio del buen orden**, tiene un mínimo $e=ax_0+by_0$.
>>
>> Veamos que $e \mid a$. Por la **división con resto**, $a=eq+r$ con $0 \leq r<e$. Entonces $r=a-eq=a(1-qx_0)+b(-qy_0)$ es de la forma $ax+by$, y es menor que $e$, así que no puede estar en $S$: tiene que ser $r=0$. Del mismo modo, $e \mid b$. Así, $e$ es un divisor común, y $e \leq d$.
>>
>> Por otro lado, $d$ divide a $a$ y a $b$, así que divide a $ax_0+by_0=e$, y entonces $d \leq e$. Luego $d=e$. Por último, el mismo argumento muestra que todo divisor común divide a $e=d$.

La última parte da otra forma de pensar el máximo común divisor: no solo es el mayor de los divisores comunes, sino que todos los demás lo dividen. Esa es la forma que se generaliza a otros anillos, en [[Dominios euclidianos]].

La identidad de Bézout responde una pregunta natural: ¿qué números se pueden obtener sumando y restando copias de $a$ y de $b$?

>[!general] Las combinaciones son los múltiplos del mcd
>>[!teorema] Teorema
>> Sean $a,b \in \mathbb{Z}$, no ambos $0$, y sea $d=\mathrm{mcd}(a,b)$. Un entero $c$ se escribe como $c=ax+by$ con $x,y \in \mathbb{Z}$ si y solo si $d \mid c$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: $d$ divide a $a$ y a $b$, así que divide a $ax+by$, por las **reglas de la divisibilidad**.
>> - _Sentido $\Leftarrow$_: si $c=dk$, por la **identidad de Bézout** hay $x,y$ con $ax+by=d$, y multiplicando por $k$, $a(xk)+b(yk)=dk=c$.

Por ejemplo, si solo existieran monedas de $6$ y de $10$ pesos, pagando y recibiendo vuelto se podrían pagar exactamente las cantidades pares, porque $\mathrm{mcd}(6,10)=2$: un pago con $x$ monedas de $6$ y $y$ de $10$, contando con signo negativo las que se reciben de vuelto, es $6x+10y=2(3x+5y)$, que es par, y cualquier cantidad par se alcanza, como $2=6·2+10·(-1)$: se pagan dos monedas de $6$ y se recibe una de $10$. En cambio, con monedas de $3$ y de $5$ pesos se puede pagar cualquier cantidad entera, porque son coprimos y $1=3·2+5·(-1)$. En particular, $a$ y $b$ son coprimos si y solo si $ax+by=1$ tiene solución, que es la forma en que se usa la coprimalidad en casi todas las demostraciones.

**Cómo encontrar $x$ e $y$.** Se recorre el algoritmo de Euclides hacia atrás. En el ejemplo de $252$ y $198$, despejando cada resto:
$$
\begin{aligned}
18&=54-36\\
&=54-(198-3·54)=4·54-198\\
&=4·(252-198)-198=4·252-5·198.
\end{aligned}
$$
Efectivamente, $4·252-5·198=1008-990=18$. Los coeficientes no son únicos: $(4+11t)·252-(5+14t)·198=18$ para todo $t$, porque $11·252=14·198$.

## El lema de Euclides

>[!general] Lema de Euclides
>>[!teorema] Teorema
>> Si $a \mid bc$ y $\mathrm{mcd}(a,b)=1$, entonces $a \mid c$.
>
>>[!demostracion] Demostración
>> Por la **identidad de Bézout**, $ax+by=1$ para algunos $x,y$. Multiplicando por $c$, $c=acx+bcy$. Como $a$ divide a $acx$ y a $bc$, divide a $c$.

La hipótesis de ser coprimos es necesaria: $6 \mid 4·3$, pero $6 \nmid 4$ y $6 \nmid 3$. El lema es la clave de la factorización única en primos, en [[Números primos y factorización]].

## El mínimo común múltiplo

>[!definicion] Definición
> Sean $a,b \in \mathbb{Z}$ distintos de $0$. El **mínimo común múltiplo** $\mathrm{mcm}(a,b)$ es el menor número positivo que es múltiplo de $a$ y de $b$.

Existe por el **principio del buen orden**, porque $|ab|$ es un múltiplo común positivo. Por ejemplo, $\mathrm{mcm}(12,18)=36$, y se cumple $\mathrm{mcd}(12,18)·\mathrm{mcm}(12,18)=6·36=216=12·18$. Esto vale siempre para $a,b>0$, como se ve en los ejercicios.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $\mathrm{mcd}(1071,462)$ con el algoritmo de Euclides y escríbelo como $1071x+462y$.
>>[!demostracion]- Solución
>> $1071=2·462+147$, $462=3·147+21$ y $147=7·21$, así que el mcd es $21$. Hacia atrás: $21=462-3·147=462-3·(1071-2·462)=7·462-3·1071$. Efectivamente, $3234-3213=21$.

>[!ejercicio] Ejercicio
> Demuestra que $\mathrm{mcd}(n,n+2)$ es $1$ o $2$, y que es $2$ exactamente cuando $n$ es par.
>>[!demostracion]- Solución
>> Un divisor común divide a $(n+2)-n=2$, así que el mcd es $1$ o $2$. Es $2$ si y solo si $2$ divide a $n$ y a $n+2$, es decir, si $n$ es par.

>[!ejercicio] Ejercicio
> Demuestra que si $\mathrm{mcd}(a,b)=d$, entonces $\mathrm{mcd}(a/d,b/d)=1$.
>>[!demostracion]- Solución
>> Por la **identidad de Bézout**, $ax+by=d$. Dividiendo por $d$, $\frac{a}{d}x+\frac{b}{d}y=1$, así que todo divisor común de $a/d$ y $b/d$ divide a $1$.

>[!ejercicio] Ejercicio
> Sean $a,b>0$ y $d=\mathrm{mcd}(a,b)$. Demuestra que $\mathrm{mcm}(a,b)=\frac{ab}{d}$.
>>[!demostracion]- Solución
>> Sea $m=\frac{ab}{d}=a·\frac{b}{d}=b·\frac{a}{d}$, que es un múltiplo común de $a$ y $b$. Sea $n$ otro múltiplo común positivo, $n=ak=bl$. Dividiendo por $d$, $\frac{a}{d}k=\frac{b}{d}l$, así que $\frac{b}{d}$ divide a $\frac{a}{d}k$. Por el ejercicio anterior y el **lema de Euclides**, $\frac{b}{d} \mid k$, digamos $k=\frac{b}{d}t$. Entonces $n=\frac{ab}{d}t=mt \geq m$.
