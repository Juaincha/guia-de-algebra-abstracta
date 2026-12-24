---
description: "La ley de reciprocidad cuadrática, que relaciona si p es un cuadrado módulo q con si q es un cuadrado módulo p, con la demostración de Eisenstein que cuenta puntos de una red a los dos lados de una diagonal, el lema de Gauss y la regla para el 2."
---
Para saber si $a$ es un cuadrado módulo $p$, el criterio de Euler de [[Residuos cuadráticos]] pide calcular $a^{(p-1)/2}$, que con $p$ grande es mucho trabajo. La ley de reciprocidad cuadrática, que Gauss llamó el "teorema áureo", da un atajo sorprendente: si $p$ y $q$ son primos impares, la pregunta "¿es $q$ un cuadrado módulo $p$?" tiene casi la misma respuesta que "¿es $p$ un cuadrado módulo $q$?". Como uno de los dos primos es más chico, el problema se reduce una y otra vez, como en el algoritmo de Euclides.

En todo el artículo, $p$ y $q$ son primos impares distintos.

## El enunciado

>[!general] Ley de reciprocidad cuadrática
>>[!teorema] Teorema
>> $$
>> \left(\frac{p}{q}\right)\left(\frac{q}{p}\right)=(-1)^{\frac{p-1}{2}·\frac{q-1}{2}}.
>> $$
>> Es decir, las dos preguntas tienen la misma respuesta, salvo cuando $p$ y $q$ son ambos $\equiv 3 \pmod 4$, en cuyo caso tienen respuestas opuestas.

Por ejemplo, ¿es $7$ un cuadrado módulo $11$? Como $7$ y $11$ son ambos $\equiv 3 \pmod 4$, la respuesta es la contraria a la de "¿es $11$ un cuadrado módulo $7$?". Y $11 \equiv 4=2^2 \pmod 7$, que sí es un cuadrado. Luego $7$ no es un cuadrado módulo $11$, como se ve en la figura de [[Residuos cuadráticos]].

## El lema de Gauss

>[!general] Lema de Gauss
>>[!teorema] Teorema
>> Sea $a$ no múltiplo de $p$, y sea $\mu$ la cantidad de números entre $a,2a,\dots,\frac{p-1}{2}a$ cuyo resto módulo $p$, entre $0$ y $p-1$, es mayor que $\frac{p}{2}$. Entonces $\left(\frac{a}{p}\right)=(-1)^\mu$.
>
>>[!demostracion] Demostración
>> Sea $h=\frac{p-1}{2}$, y sea $r_j$ el resto de $ja$ módulo $p$, para $1 \leq j \leq h$. A los restos mayores que $\frac{p}{2}$ los reemplazamos por $p-r_j$, que es menor que $\frac{p}{2}$. Así obtenemos $h$ números entre $1$ y $h$. Son distintos: si dos coincidieran, sería $ia \equiv \pm ja \pmod p$, es decir, $i \equiv \pm j$, lo que con $1 \leq i,j \leq h$ solo pasa si $i=j$. Luego son exactamente $1,2,\dots,h$ en algún orden.
>>
>> Como $p-r_j \equiv -r_j$, multiplicando los $h$ números se obtiene
>> $$
>> h! \equiv (-1)^\mu \prod_{j=1}^h ja=(-1)^\mu a^h h! \pmod p.
>> $$
>> Como $h!$ no es múltiplo de $p$, se puede cancelar: $a^h \equiv (-1)^\mu$. Por el criterio de Euler, $\left(\frac{a}{p}\right)=(-1)^\mu$.

Un ejemplo antes de seguir: para $\left(\frac{5}{11}\right)$, con $h=5$, los números son $5,10,15,20,25$, con restos $5,10,4,9,3$ módulo $11$. Los mayores que $5{,}5$ son $10$ y $9$, así que $\mu=2$ y $\left(\frac{5}{11}\right)=1$. En efecto, $4^2=16 \equiv 5 \pmod{11}$. La idea de la demostración es que los $h$ restos, después de cambiar los grandes por $p-r_j$, son una reordenación de $1,\dots,h$, y cada cambio aporta un signo.

**La regla para el 2.** Con $a=2$, los números son $2,4,\dots,p-1$, que ya son sus propios restos, y $\mu$ cuenta los que son mayores que $\frac{p}{2}$. Revisando los cuatro casos de $p$ módulo $8$ se obtiene:

>[!general] El símbolo de 2
>>[!teorema] Teorema
>> $\left(\frac{2}{p}\right)=1$ si $p \equiv \pm 1 \pmod 8$, y $\left(\frac{2}{p}\right)=-1$ si $p \equiv \pm 3 \pmod 8$.
>
>>[!demostracion] Demostración
>> Los pares $2j \leq \frac{p}{2}$ son los de $j \leq \frac{p}{4}$, que son $\lfloor p/4 \rfloor$. Luego $\mu=\frac{p-1}{2}-\lfloor p/4 \rfloor$. Con $p=8k+r$: si $r=1$, $\mu=4k-2k=2k$; si $r=3$, $\mu=4k+1-2k=2k+1$; si $r=5$, $\mu=4k+2-(2k+1)=2k+1$; si $r=7$, $\mu=4k+3-(2k+1)=2k+2$. El lema de Gauss da el resultado.

## Contar puntos de una red

La idea de Eisenstein es contar $\mu$ de otra forma, como cantidad de puntos con coordenadas enteras.

>[!general] Lema de Eisenstein
>>[!teorema] Teorema
>> Sea $q$ impar y no múltiplo de $p$, y sea $\mu$ como en el lema de Gauss con $a=q$. Entonces
>> $$
>> \mu \equiv \sum_{j=1}^{(p-1)/2}\left\lfloor \frac{jq}{p} \right\rfloor \pmod 2.
>> $$
>
>>[!demostracion] Demostración
>> Sea $h=\frac{p-1}{2}$. Dividiendo, $jq=p\left\lfloor \frac{jq}{p} \right\rfloor+r_j$. Sumando sobre $j$, con $S=\sum_j \lfloor jq/p \rfloor$,
>> $$
>> q\sum_{j=1}^h j=pS+\sum_j r_j.
>> $$
>> Separamos los restos en los $s_i<\frac{p}{2}$ y los $t_i>\frac{p}{2}$, que son $\mu$. En la demostración del lema de Gauss vimos que los $s_i$ junto con los $p-t_i$ son $1,\dots,h$, así que $\sum s_i+\mu p-\sum t_i=\sum_{j=1}^h j$. Restando esta igualdad de la anterior:
>> $$
>> (q-1)\sum_{j=1}^h j=pS-\mu p+2\sum t_i.
>> $$
>> Módulo $2$, el lado izquierdo es $0$ porque $q-1$ es par, y $2\sum t_i \equiv 0$. Como $p$ es impar, queda $0 \equiv S-\mu \pmod 2$.

![[numeros-red-eisenstein.svg|Una cuadrícula de quince puntos con coordenadas x de 1 a 5 e y de 1 a 3, dentro de un rectángulo, y la diagonal y igual a siete onceavos de x; los siete puntos debajo de la diagonal son azules y los ocho de arriba son naranjos|440]]

*Con $p=11$ y $q=7$: los puntos debajo de la diagonal $y=\frac{7}{11}x$, en azul, son $\sum_{j=1}^{5}\lfloor 7j/11 \rfloor=0+1+1+2+3=7$. Los de arriba, en naranja, son $\sum_{k=1}^{3}\lfloor 11k/7 \rfloor=1+3+4=8$.*

## La demostración de la reciprocidad

Consideremos los puntos $(x,y)$ con coordenadas enteras, $1 \leq x \leq \frac{p-1}{2}$ y $1 \leq y \leq \frac{q-1}{2}$. Hay $\frac{p-1}{2}·\frac{q-1}{2}$ de ellos, y ninguno está sobre la recta $y=\frac{q}{p}x$, porque $py=qx$ con $p \nmid x$ es imposible.

- Para cada $x=j$, los puntos debajo de la recta son los $y$ con $1 \leq y<\frac{jq}{p}$, que son $\left\lfloor \frac{jq}{p} \right\rfloor$, y $\frac{jq}{p}<\frac{q}{2}$, así que todos caben en el rectángulo. En total hay $\sum_j \lfloor jq/p \rfloor$ puntos debajo, que por el lema de Eisenstein tiene la paridad del $\mu$ de $\left(\frac{q}{p}\right)$.
- Del mismo modo, cambiando los papeles de los ejes: para cada altura $y=k$, los puntos encima de la recta son los $x$ con $1 \leq x<\frac{kp}{q}$, que son $\left\lfloor \frac{kp}{q} \right\rfloor$, y $\frac{kp}{q}<\frac{p}{2}$ porque $k \leq \frac{q-1}{2}$. En total hay $\sum_k \lfloor kp/q \rfloor$ puntos encima, con la paridad del $\mu$ de $\left(\frac{p}{q}\right)$, por el lema de Eisenstein con los papeles de $p$ y $q$ cambiados.

Sumando, $\mu_q+\mu_p \equiv \frac{p-1}{2}·\frac{q-1}{2} \pmod 2$, y por el lema de Gauss,
$$
\left(\frac{q}{p}\right)\left(\frac{p}{q}\right)=(-1)^{\mu_q+\mu_p}=(-1)^{\frac{p-1}{2}·\frac{q-1}{2}}.
$$

## Un cálculo

¿Es $37$ un cuadrado módulo $103$? Ambos son primos, y $37 \equiv 1 \pmod 4$, así que
$$
\left(\frac{37}{103}\right)=\left(\frac{103}{37}\right)=\left(\frac{29}{37}\right)=\left(\frac{37}{29}\right)=\left(\frac{8}{29}\right)=\left(\frac{2}{29}\right)^3.
$$
Como $29 \equiv 5 \pmod 8$, $\left(\frac{2}{29}\right)=-1$, y el resultado es $-1$: $37$ no es un cuadrado módulo $103$. Cada paso usa la reciprocidad o reduce el número de arriba módulo el de abajo, y el último usa la multiplicatividad y la regla para el $2$.

Hay que tener un cuidado: la ley de reciprocidad habla de dos **primos**, así que antes de invertir un símbolo, el número de arriba se factoriza. Por ejemplo, para saber si $15$ es un cuadrado módulo $17$, como $17 \equiv 1 \pmod 4$,

$$
\left(\frac{15}{17}\right)=\left(\frac{3}{17}\right)\left(\frac{5}{17}\right)=\left(\frac{17}{3}\right)\left(\frac{17}{5}\right)=\left(\frac{2}{3}\right)\left(\frac{2}{5}\right)=(-1)(-1)=1,
$$

y en efecto $7^2=49 \equiv 15 \pmod{17}$. En el cálculo de $37$ y $103$, en cambio, cada número de arriba que se invirtió, $37$ y $29$, era primo.

## Ejercicios

>[!ejercicio] Ejercicio
> Decide si $5$ es un cuadrado módulo $29$, y encuentra una raíz si lo es.
>>[!demostracion]- Solución
>> Como $5 \equiv 1 \pmod 4$, $\left(\frac{5}{29}\right)=\left(\frac{29}{5}\right)=\left(\frac{4}{5}\right)=1$, porque $4=2^2$. Es un cuadrado. Probando, $11^2=121=4·29+5$, así que $11^2 \equiv 5$.

>[!ejercicio] Ejercicio
> Demuestra que $3$ es un cuadrado módulo $p$, para $p>3$ primo, si y solo si $p \equiv \pm 1 \pmod{12}$.
>>[!demostracion]- Solución
>> Por la reciprocidad, $\left(\frac{3}{p}\right)=\left(\frac{p}{3}\right)(-1)^{\frac{p-1}{2}}$. El primer factor es $1$ si $p \equiv 1 \pmod 3$ y $-1$ si $p \equiv 2 \pmod 3$. El segundo es $1$ si $p \equiv 1 \pmod 4$ y $-1$ si $p \equiv 3 \pmod 4$. El producto es $1$ cuando los dos coinciden: $p \equiv 1 \pmod{12}$ o $p \equiv 11 \pmod{12}$.

>[!ejercicio] Ejercicio
> Usa el lema de Gauss para calcular $\left(\frac{3}{7}\right)$.
>>[!demostracion]- Solución
>> Con $h=3$, los números son $3,6,9$, con restos $3,6,2$ módulo $7$. Los mayores que $3.5$ son solo el $6$, así que $\mu=1$ y $\left(\frac{3}{7}\right)=-1$. En efecto, los cuadrados módulo $7$ son $1,2,4$.
