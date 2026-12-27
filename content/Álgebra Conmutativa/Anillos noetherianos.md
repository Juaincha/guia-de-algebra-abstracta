---
description: "Los anillos noetherianos, en los que todo ideal está generado por una cantidad finita de elementos, su caracterización por las cadenas ascendentes de ideales, y por qué en ellos todo ideal propio está dentro de un ideal maximal."
---
En $\mathbb{Z}$ y en $K[x]$ todo ideal está generado por un solo elemento. En anillos más grandes, como los polinomios en dos variables, eso deja de ser cierto, pero muchas veces queda algo casi igual de útil: todo ideal está generado por una cantidad finita de elementos. Los anillos con esa propiedad se llaman noetherianos, por Emmy Noether, y son el ambiente natural del álgebra conmutativa. En toda la sección, los anillos son conmutativos y tienen uno.

## Repaso

Recordemos de [[Subanillos e ideales]] que un **ideal** de un anillo $R$ es un subgrupo $I$ de $(R,+)$ que **absorbe** los productos: si $r \in R$ y $a \in I$, entonces $ra \in I$. Es **propio** si $I \neq R$. Por [[Ideales primos y maximales]], un ideal propio $M$ es **maximal** si no hay ideales estrictamente entre $M$ y $R$, y eso pasa si y solo si $R/M$ es un cuerpo.

>[!definicion] Definición
> Sean $a_1,\dots,a_n \in R$. El **ideal generado** por ellos es
>
> $$
> \langle a_1,\dots,a_n \rangle=\{r_1a_1+\cdots+r_na_n \mid r_i \in R\}.
> $$
>
> Un ideal es **finitamente generado** si es de esta forma.

Es un ideal: la suma de dos combinaciones es una combinación, y $r\sum r_ia_i=\sum(rr_i)a_i$. Es el ideal más pequeño que contiene a los $a_i$, porque todo ideal que los contiene contiene sus combinaciones. Por ejemplo, en $\mathbb{Z}$, $\langle 4,6 \rangle=\langle 2 \rangle$, porque $2=-4+6$.

Un ejemplo de un ideal que no es principal: en $K[x,y]$, el ideal $\langle x,y \rangle$ de los polinomios sin término constante. Si fuera $\langle h \rangle$, $h$ dividiría a $x$ y a $y$. Un divisor de $x$ es una constante o un múltiplo constante de $x$, y $x$ no divide a $y$, así que $h$ sería una constante distinta de $0$, y entonces $\langle h \rangle$ contendría a $1$. Pero $1$ tiene término constante, así que no está en $\langle x,y \rangle$. Este ideal necesita dos generadores, pero le bastan dos.

## La definición

>[!definicion] Definición
> Un anillo $R$ es **noetheriano** si todo ideal de $R$ es finitamente generado.

**Ejemplos.**
- Todo cuerpo es noetheriano: sus únicos ideales son $\{0\}=\langle 0 \rangle$ y $K=\langle 1 \rangle$.
- Todo dominio de ideales principales es noetheriano, porque cada ideal está generado por un elemento. Así, $\mathbb{Z}$, $K[x]$ y $\mathbb{Z}[i]$ lo son, por [[Dominios de ideales principales]].
- El anillo de los polinomios en infinitas variables $x_1,x_2,x_3,\dots$ no es noetheriano: el ideal $\langle x_1,x_2,x_3,\dots \rangle$ de los polinomios sin término constante no está generado por una cantidad finita de ellos, porque una cantidad finita de polinomios usa solo una cantidad finita de variables, digamos $x_1,\dots,x_N$, y entonces $x_{N+1}$ no es una combinación de ellos: al poner $x_1=\cdots=x_N=0$ y $x_{N+1}=1$, la combinación vale $0$ y $x_{N+1}$ vale $1$.

## Cadenas de ideales

>[!general] Condición de cadena ascendente
>>[!teorema] Teorema
>> $R$ es noetheriano si y solo si toda cadena de ideales $I_1 \subseteq I_2 \subseteq I_3 \subseteq \cdots$ se **estabiliza**, es decir, existe $N$ con $I_n=I_N$ para todo $n \geq N$.
>
>>[!demostracion] Demostración
>> _Si $R$ es noetheriano._ Sea $I=\bigcup_n I_n$. Es un ideal: si $a,b \in I$, entonces $a \in I_n$ y $b \in I_m$, y ambos están en el mayor de los dos, que es un ideal, así que $a-b$ y $ra$ están en él. Como $R$ es noetheriano, $I=\langle a_1,\dots,a_k \rangle$. Cada $a_i$ está en algún $I_{n_i}$, y sea $N$ el mayor de los $n_i$. Luego todos los $a_i$ están en $I_N$, así que $I \subseteq I_N$, y para $n \geq N$, $I_N \subseteq I_n \subseteq I \subseteq I_N$.
>>
>> _Si toda cadena se estabiliza._ Sea $I$ un ideal, y supongamos que no es finitamente generado. Sea $a_1 \in I$. Como $\langle a_1 \rangle \neq I$, hay un $a_2 \in I$ fuera de $\langle a_1 \rangle$; como $\langle a_1,a_2 \rangle \neq I$, hay un $a_3$ fuera, y así sucesivamente. La cadena $\langle a_1 \rangle \subsetneq \langle a_1,a_2 \rangle \subsetneq \cdots$ no se estabiliza, una contradicción. Luego $I$ es finitamente generado.

En los polinomios en infinitas variables, la cadena
$$
\langle x_1 \rangle \subsetneq \langle x_1,x_2 \rangle \subsetneq \langle x_1,x_2,x_3 \rangle \subsetneq \cdots
$$
no se estabiliza: cada paso es estricto porque $x_{n+1} \notin \langle x_1,\dots,x_n \rangle$, por el mismo argumento de evaluar del ejemplo de arriba. Es la otra cara de que el ideal $\langle x_1,x_2,\dots \rangle$ no sea finitamente generado.

La condición es solo sobre cadenas que **suben**. Las que bajan pueden no estabilizarse, incluso en $\mathbb{Z}$, que es noetheriano:
$$
\mathbb{Z} \supsetneq \langle 2 \rangle \supsetneq \langle 4 \rangle \supsetneq \langle 8 \rangle \supsetneq \cdots
$$
Subir en $\mathbb{Z}$ es pasar a un divisor, y un número tiene finitos divisores. Bajar es pasar a un múltiplo, y eso se puede hacer para siempre.

![[conmutativa-cadenas-de-ideales.svg|A la izquierda, un diagrama con los ideales de Z que contienen al generado por 12: abajo el 12, luego el 4 y el 6, luego el 2 y el 3, y arriba Z; la cadena 12, 6, 2, Z está rellena de turquesa y unida por flechas azules hacia arriba. A la derecha, una columna Z, 2, 4, 8 unida por flechas naranjas hacia abajo, que sigue con puntos suspensivos|520]]

*A la izquierda, los ideales de $\mathbb{Z}$ que contienen a $\langle 12 \rangle$, con los más grandes arriba; en turquesa y azul, la cadena ascendente $\langle 12 \rangle \subsetneq \langle 6 \rangle \subsetneq \langle 2 \rangle \subsetneq \mathbb{Z}$, que llega a $\mathbb{Z}$ en tres pasos porque $12$ tiene finitos divisores. A la derecha, en naranja, la cadena descendente $\mathbb{Z} \supsetneq \langle 2 \rangle \supsetneq \langle 4 \rangle \supsetneq \cdots$, que no termina nunca.*

Esta forma de la definición se usa así: para demostrar algo en un anillo noetheriano, se toma un ideal "lo más grande posible" con alguna propiedad, y la condición de cadena garantiza que existe.

>[!general] Elementos maximales
>>[!teorema] Teorema
>> Sea $R$ noetheriano y sea $\mathcal{F}$ un conjunto no vacío de ideales de $R$. Luego $\mathcal{F}$ tiene un elemento **maximal**: un $I \in \mathcal{F}$ tal que ningún ideal de $\mathcal{F}$ contiene estrictamente a $I$.
>
>>[!demostracion] Demostración
>> Si no, sea $I_1 \in \mathcal{F}$. Como no es maximal en $\mathcal{F}$, hay un $I_2 \in \mathcal{F}$ con $I_1 \subsetneq I_2$, y así sucesivamente, lo que da una cadena que no se estabiliza. Por la **condición de cadena ascendente**, eso es imposible.

>[!general] Existencia de ideales maximales
>>[!teorema] Teorema
>> En un anillo noetheriano, todo ideal propio está contenido en un ideal maximal.
>
>>[!demostracion] Demostración
>> Sea $I$ propio, y sea $\mathcal{F}$ el conjunto de los ideales propios que contienen a $I$, que no es vacío porque contiene a $I$. Por los **elementos maximales**, tiene un elemento maximal $M$. Si $J$ es un ideal con $M \subsetneq J$, entonces $J$ contiene a $I$ y no está en $\mathcal{F}$, así que $J=R$. Luego $M$ es un ideal maximal de $R$ que contiene a $I$.

El resultado vale en todo anillo con uno, pero sin la hipótesis noetheriana la demostración necesita el lema de Zorn, como se ve en [[Lema de Zorn]].

## Cocientes

>[!general] Los cocientes de un noetheriano son noetherianos
>>[!teorema] Teorema
>> Si $R$ es noetheriano e $I$ es un ideal, entonces $R/I$ es noetheriano.
>
>>[!demostracion] Demostración
>> Sea $\pi: R \to R/I$, $\pi(r)=r+I$, y sea $J$ un ideal de $R/I$. Su preimagen $\pi^{-1}(J)=\{r \in R \mid r+I \in J\}$ es un ideal de $R$: si $r+I$ y $s+I$ están en $J$, también $(r-s)+I$ y $tr+I$. Como $R$ es noetheriano, $\pi^{-1}(J)=\langle a_1,\dots,a_n \rangle$. Todo elemento de $J$ es $r+I$ con $r=\sum r_ia_i$, así que es $\sum(r_i+I)(a_i+I)$. Luego $J=\langle a_1+I,\dots,a_n+I \rangle$.

La misma definición tiene sentido para módulos: un módulo es noetheriano si todos sus submódulos son finitamente generados. En [[Módulos noetherianos]] vemos que, sobre un anillo noetheriano, todo módulo finitamente generado lo es.

## Ejercicios

>[!ejercicio] Ejercicio
> En $\mathbb{Z}$, encuentra $N$ tal que la cadena $\langle 12 \rangle \subseteq \langle 12,18 \rangle \subseteq \langle 12,18,8 \rangle \subseteq \langle 12,18,8,5 \rangle \subseteq \cdots$ se estabilice, cualquiera sea la continuación.
>>[!demostracion]- Solución
>> $\langle 12 \rangle$, luego $\langle 12,18 \rangle=\langle 6 \rangle$, luego $\langle 6,8 \rangle=\langle 2 \rangle$, luego $\langle 2,5 \rangle=\langle 1 \rangle=\mathbb{Z}$. A partir del cuarto ideal la cadena es constante, porque ya es todo $\mathbb{Z}$.

>[!ejercicio] Ejercicio
> Demuestra que en $\mathbb{Z}$ toda cadena estrictamente creciente de ideales que empieza en $\langle n \rangle$, con $n>0$, tiene a lo más tantos pasos como factores primos de $n$, contados con repetición.
>>[!demostracion]- Solución
>> Si $\langle a \rangle \subsetneq \langle b \rangle$ con $a,b>0$, entonces $b \mid a$ y $b \neq a$, así que $b$ tiene estrictamente menos factores primos que $a$, contados con repetición. Cada paso de la cadena baja esa cantidad en al menos uno, y empieza en la cantidad de factores de $n$.

>[!ejercicio] Ejercicio
> Demuestra que si $R$ es noetheriano y $\varphi: R \to S$ es un homomorfismo sobreyectivo de anillos, entonces $S$ es noetheriano.
>>[!demostracion]- Solución
>> Por el **primer teorema de isomorfía para anillos**, de [[Homomorfismos de anillos]], $S \cong R/\ker\varphi$, y por **los cocientes de un noetheriano son noetherianos**, $R/\ker\varphi$ es noetheriano. Ser noetheriano se conserva por isomorfismos, porque un isomorfismo manda ideales en ideales y generadores en generadores.
