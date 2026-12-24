---
description: "Qué significa que un entero divida a otro, las reglas básicas de la divisibilidad, el principio del buen orden y el teorema de la división con resto, con su demostración."
---
Casi todo lo que la guía hace con los enteros, desde los grupos $\mathbb{Z}_n$ hasta la factorización en anillos, se apoya en dos ideas de la escuela: que un número divida a otro, y que siempre se pueda dividir con resto. En este artículo vemos esas dos ideas con cuidado, porque las demostraciones que vienen después las usan una y otra vez. Usamos $\mathbb{Z}$ para los enteros y $\mathbb{N}=\{1,2,3,\dots\}$ para los naturales.

## Divisibilidad

>[!definicion] Definición
> Sean $a,b \in \mathbb{Z}$. Decimos que $a$ **divide** a $b$, y escribimos $a \mid b$, si existe $k \in \mathbb{Z}$ con $b=ak$. También decimos que $a$ es un **divisor** de $b$, o que $b$ es un **múltiplo** de $a$. Si $a$ no divide a $b$, escribimos $a \nmid b$.

**Ejemplos.**
- $3 \mid 12$, porque $12=3·4$, y $-3 \mid 12$, porque $12=(-3)(-4)$. Los signos no importan para la divisibilidad.
- $5 \nmid 12$: los múltiplos de $5$ cercanos son $10$ y $15$.
- Todo entero divide a $0$, porque $0=a·0$. En cambio, $0$ solo divide a $0$.
- $1$ y $-1$ dividen a todos los enteros.

Ojo con no confundir $a \mid b$, que es una afirmación, verdadera o falsa, con $a/b$, que es un número.

>[!general] Reglas de la divisibilidad
>>[!teorema] Teorema
>> Sean $a,b,c \in \mathbb{Z}$.
>> 1. $a \mid a$.
>> 2. Si $a \mid b$ y $b \mid c$, entonces $a \mid c$.
>> 3. Si $a \mid b$ y $a \mid c$, entonces $a \mid bx+cy$ para todo $x,y \in \mathbb{Z}$.
>> 4. Si $a \mid b$ y $b \neq 0$, entonces $|a| \leq |b|$.
>> 5. Si $a \mid b$ y $b \mid a$, entonces $a=b$ o $a=-b$.
>
>>[!demostracion] Demostración
>> 1. $a=a·1$.
>> 2. Si $b=ak$ y $c=bl$, entonces $c=a(kl)$.
>> 3. Si $b=ak$ y $c=al$, entonces $bx+cy=a(kx+ly)$.
>> 4. Si $b=ak$ con $b \neq 0$, entonces $k \neq 0$, así que $|k| \geq 1$ y $|b|=|a|\,|k| \geq |a|$.
>> 5. Si $a=0$, entonces $b$ es múltiplo de $0$, así que $b=0=a$. Si no, ninguno es $0$, y por la parte 4, $|a| \leq |b|$ y $|b| \leq |a|$, así que $|a|=|b|$.

La parte 3 es la que más se usa: un divisor común de dos números divide a todas sus combinaciones. Por ejemplo, si $d$ divide a $n$ y a $n+1$, entonces divide a $(n+1)-n=1$, así que $d=\pm 1$. Dos enteros consecutivos no tienen divisores comunes aparte de $\pm 1$.

## El principio del buen orden

>[!definicion] Principio del buen orden
> Todo subconjunto no vacío de $\mathbb{N}$ tiene un elemento mínimo.

Parece evidente, y lo es: si un conjunto de naturales no tuviera mínimo, el $1$ no estaría en él (sería el mínimo), luego el $2$ tampoco, y así sucesivamente, con lo que el conjunto sería vacío. Esa explicación es una demostración por inducción, como las de [[Métodos de demostración]], y de hecho el principio del buen orden y el principio de inducción son equivalentes. Lo mismo vale para los subconjuntos no vacíos de $\{0,1,2,\dots\}$.

La hipótesis de que los números sean naturales es esencial. En $\mathbb{Z}$ el principio es falso: el mismo $\mathbb{Z}$, o el conjunto de los enteros negativos, no tiene mínimo, porque debajo de cada $n$ está $n-1$. Tampoco vale en los racionales positivos: el conjunto $\{1,\frac{1}{2},\frac{1}{3},\frac{1}{4},\dots\}$ no tiene mínimo, porque debajo de cada $\frac{1}{n}$ está $\frac{1}{n+1}$. Lo que tienen de especial los naturales es que entre $0$ y cualquier natural hay solo una cantidad finita de ellos, así que no se puede bajar para siempre.

Se usa así: para encontrar un número con cierta propiedad, se toma el menor número de algún conjunto, y se demuestra que tiene la propiedad, porque si no, habría uno todavía menor.

## La división con resto

>[!general] Teorema de la división con resto
>>[!teorema] Teorema
>> Sean $a \in \mathbb{Z}$ y $b \in \mathbb{N}$. Existen únicos $q,r \in \mathbb{Z}$ tales que
>> $$
>> a=bq+r \quad\text{y}\quad 0 \leq r<b.
>> $$
>> El número $q$ se llama el **cociente** y $r$ el **resto** de dividir $a$ por $b$.
>
>>[!demostracion] Demostración
>> _Existencia._ Sea $S=\{a-bk \mid k \in \mathbb{Z} \text{ y } a-bk \geq 0\}$. No es vacío: con $k=-|a|$, $a-bk=a+b|a| \geq a+|a| \geq 0$, porque $b \geq 1$. Por el **principio del buen orden**, $S$ tiene un mínimo $r=a-bq$, con $r \geq 0$. Si fuera $r \geq b$, entonces $r-b=a-b(q+1)$ estaría en $S$ y sería menor que $r$, una contradicción. Luego $0 \leq r<b$.
>>
>> _Unicidad._ Si $a=bq+r=bq'+r'$ con $0 \leq r,r'<b$, entonces $b(q-q')=r'-r$. El lado derecho está entre $-(b-1)$ y $b-1$, así que $|r'-r|<b$. Si no fuera $0$, sería un múltiplo de $b$ distinto de $0$ con valor absoluto menor que $b$, lo que contradice la parte 4 de las **reglas de la divisibilidad**. Luego $r'-r=0$, es decir, $r=r'$, y entonces $b(q-q')=0$ con $b \neq 0$, así que $q=q'$.

Veamos la demostración de la existencia en un caso concreto, con $a=-17$ y $b=5$. Los números $a-bk=-17-5k$ son $\dots,-22,-17,-12,-7,-2,3,8,13,\dots$, que van de $5$ en $5$. El conjunto $S$ se queda con los que son $\geq 0$, es decir, $S=\{3,8,13,\dots\}$, y su mínimo es $r=3$, que se obtiene con $k=q=-4$. La demostración dice que el mínimo no puede ser $5$ o más, porque restándole $5$ quedaría otro elemento de $S$, todavía no negativo y más chico. Así se llega a $-17=5·(-4)+3$.

En la recta, los múltiplos de $b$ la parten en tramos de largo $b$. El cociente $q$ dice en qué tramo cae $a$, y el resto $r$ es la distancia de $a$ al múltiplo de $b$ que tiene inmediatamente a su izquierda.

![[aritmetica-division-con-resto.svg|Una recta numérica de menos 20 a 20 con los múltiplos de 5 marcados en azul. Sobre el 17 hay un punto naranjo y una flecha de 15 a 17 rotulada r igual 2; sobre el menos 17 hay otro punto naranjo con una flecha de menos 20 a menos 17 rotulada r igual 3|560]]

*Dividir por $b=5$: $17=5·3+2$ y $-17=5·(-4)+3$. En los dos casos el resto es la distancia desde el múltiplo de $5$ que queda a la izquierda.*

El ejemplo de $-17$ muestra un error común: $-17=5·(-3)-2$ no sirve, porque el resto tiene que estar entre $0$ y $4$. Además, $b \mid a$ si y solo si el resto es $0$.

**Una consecuencia útil.** Todo entero se puede escribir como $3k$, $3k+1$ o $3k+2$, según su resto al dividirlo por $3$, y de una sola manera. Esto permite demostrar cosas por casos. Por ejemplo, $n^2$ deja resto $0$ o $1$ al dividirlo por $3$, nunca $2$: si $n=3k$, $n^2=3(3k^2)$; si $n=3k+1$, $n^2=3(3k^2+2k)+1$; y si $n=3k+2$, $n^2=3(3k^2+4k+1)+1$.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra el cociente y el resto de dividir $100$ por $7$, $-100$ por $7$ y $7$ por $100$.
>>[!demostracion]- Solución
>> $100=7·14+2$, así que $q=14$ y $r=2$. $-100=7·(-15)+5$, así que $q=-15$ y $r=5$. $7=100·0+7$, así que $q=0$ y $r=7$.

>[!ejercicio] Ejercicio
> Demuestra que si $a \mid b$, entonces $a^2 \mid b^2$, y que el recíproco de "si $a \mid b$ y $a \mid c$ entonces $a \mid b+c$" es falso.
>>[!demostracion]- Solución
>> Si $b=ak$, entonces $b^2=a^2k^2$. Para lo segundo, $2 \mid 1+3$, pero $2 \nmid 1$ y $2 \nmid 3$.

>[!ejercicio] Ejercicio
> Demuestra que el cuadrado de todo entero impar deja resto $1$ al dividirlo por $8$.
>>[!demostracion]- Solución
>> Un impar es $n=2k+1$, y $n^2=4k^2+4k+1=4k(k+1)+1$. Uno de $k$ y $k+1$ es par, así que $k(k+1)=2m$ y $n^2=8m+1$.

>[!ejercicio] Ejercicio
> Usa el principio del buen orden para demostrar que no hay ningún entero entre $0$ y $1$.
>>[!demostracion]- Solución
>> Si hubiera enteros $n$ con $0<n<1$, el conjunto de ellos sería un subconjunto no vacío de $\mathbb{N}$, y tendría un mínimo $m$. Como $0<m<1$, multiplicando por $m$ queda $0<m^2<m$, así que $m^2$ es otro entero entre $0$ y $1$ menor que $m$, una contradicción.
