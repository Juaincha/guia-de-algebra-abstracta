---
description: "Las clases de conjugación de S_n: conjugar una permutación renombra los números de sus ciclos, así que dos permutaciones son conjugadas si y solo si tienen el mismo tipo de ciclos, que corresponde a una partición de n, con una fórmula para el tamaño de cada clase."
---
En [[Ecuación de clases y centro de un grupo]] vimos que todo grupo se parte en clases de conjugación. Para el grupo simétrico $S_n$, de [[Grupo simétrico]], esas clases tienen una descripción muy limpia: corresponden a las maneras de escribir $n$ como suma de enteros positivos. Este conteo es también el primer paso para estudiar las representaciones de $S_n$, en [[La tabla de caracteres de S4]].

## Conjugar es renombrar

>[!general] Conjugación de un ciclo
>>[!teorema] Teorema
>> Sean $\sigma \in S_n$ y $(a_1\,a_2\,\dots\,a_k)$ un ciclo. Entonces
>> $$
>> \sigma(a_1\,a_2\,\dots\,a_k)\sigma^{-1}=(\sigma(a_1)\,\sigma(a_2)\,\dots\,\sigma(a_k)).
>> $$
>
>>[!demostracion] Demostración
>> Sea $\tau=\sigma(a_1\,\dots\,a_k)\sigma^{-1}$. Aplicado a $\sigma(a_i)$, primero $\sigma^{-1}$ lo devuelve a $a_i$, el ciclo lo manda a $a_{i+1}$ (o a $a_1$ si $i=k$), y $\sigma$ lo manda a $\sigma(a_{i+1})$. Si $b$ no es ninguno de los $\sigma(a_i)$, entonces $\sigma^{-1}(b)$ no es ninguno de los $a_i$, el ciclo lo deja fijo, y $\tau(b)=b$. Así, $\tau$ es el ciclo $(\sigma(a_1)\,\dots\,\sigma(a_k))$.

Por ejemplo, con $\sigma=(1\,2\,3)$, se tiene $\sigma(1\,4)(2\,3)\sigma^{-1}=\sigma(1\,4)\sigma^{-1}·\sigma(2\,3)\sigma^{-1}=(2\,4)(3\,1)$: basta reemplazar cada número por su imagen. Conjugar no cambia la forma de los ciclos, solo los nombres de los números.

## Tipos de ciclos y particiones

Por el teorema de descomposición de [[Grupo simétrico]], toda permutación es un producto de ciclos disjuntos, de manera única salvo el orden. Contando también los puntos fijos como ciclos de largo $1$, los largos de esos ciclos suman $n$.

>[!definicion] Definición
> Una **partición** de $n$ es una manera de escribir $n$ como suma de enteros positivos, sin importar el orden, como $4=2+1+1$. El **tipo de ciclos** de una permutación de $S_n$ es la partición formada por los largos de sus ciclos disjuntos, incluidos los de largo $1$.

Por ejemplo, en $S_4$, la permutación $(1\,3)$ tiene tipo $2+1+1$, porque además del ciclo $(1\,3)$ deja fijos al $2$ y al $4$. Y $(1\,2)(3\,4)$ tiene tipo $2+2$.

>[!general] Las clases de conjugación de S_n
>>[!teorema] Teorema
>> Dos permutaciones de $S_n$ son conjugadas si y solo si tienen el mismo tipo de ciclos. Por lo tanto, la cantidad de clases de conjugación de $S_n$ es la cantidad de particiones de $n$.
>
>>[!demostracion] Demostración
>> **Conjugadas implica mismo tipo.** Si $\alpha=c_1c_2 \cdots c_r$ con ciclos disjuntos, entonces $\sigma\alpha\sigma^{-1}=(\sigma c_1\sigma^{-1}) \cdots (\sigma c_r\sigma^{-1})$, y por el teorema anterior cada $\sigma c_i\sigma^{-1}$ es un ciclo del mismo largo que $c_i$. Siguen siendo disjuntos, porque $\sigma$ es biyectiva.
>>
>> **Mismo tipo implica conjugadas.** Escribamos $\alpha$ y $\beta$ como productos de ciclos disjuntos, incluidos los de largo $1$, ordenados por largo, uno debajo del otro:
>> $$
>> \alpha=(a_1\,\dots\,a_k)(a_{k+1}\,\dots) \cdots, \qquad \beta=(b_1\,\dots\,b_k)(b_{k+1}\,\dots) \cdots.
>> $$
>> Como tienen el mismo tipo, en cada lista aparece cada número de $1$ a $n$ exactamente una vez, en la misma posición que su correspondiente de la otra lista. La función $\sigma(a_i)=b_i$ es entonces una permutación, y por el teorema anterior $\sigma\alpha\sigma^{-1}=\beta$.

Veamos la segunda parte con un ejemplo en $S_5$. Sean $\alpha=(1\,2\,3)(4\,5)$ y $\beta=(2\,5\,4)(1\,3)$, que tienen tipo $3+2$. Escribiendo los números de los ciclos de $\alpha$ arriba y los de $\beta$ abajo, en el mismo orden,

$$
\begin{array}{ccccc} 1 & 2 & 3 & 4 & 5 \\ 2 & 5 & 4 & 1 & 3 \end{array}
$$

la permutación que manda cada número de arriba en el de abajo es $\sigma=(1\,2\,5\,3\,4)$. Por la **conjugación de un ciclo**, $\sigma\alpha\sigma^{-1}=(\sigma(1)\,\sigma(2)\,\sigma(3))(\sigma(4)\,\sigma(5))=(2\,5\,4)(1\,3)=\beta$. La $\sigma$ no es única: escribiendo $\beta$ como $(5\,4\,2)(3\,1)$, con los ciclos empezados en otro número, la misma receta da otra permutación que también sirve.

![[representaciones-young-4.svg|Cinco diagramas de casillas: una fila de cuatro, una fila de tres con una casilla debajo, dos filas de dos, una fila de dos con dos casillas debajo, y una columna de cuatro, rotulados 4, 3+1, 2+2, 2+1+1 y 1+1+1+1|560]]

*Las cinco particiones de $4$, dibujadas como **diagramas de Young**: una fila de casillas por cada sumando, de la más larga a la más corta.*

Así, $S_4$ tiene $5$ clases, y $S_5$ tiene $7$, porque $5$ tiene siete particiones: $5$, $4+1$, $3+2$, $3+1+1$, $2+2+1$, $2+1+1+1$ y $1+1+1+1+1$.

## El tamaño de cada clase

>[!general] Tamaño de una clase
>>[!teorema] Teorema
>> Si una partición de $n$ tiene $m_k$ sumandos iguales a $k$, para cada $k$, la clase de las permutaciones de ese tipo tiene
>> $$
>> \frac{n!}{\prod_k k^{m_k}\,m_k!}
>> $$
>> elementos.
>
>>[!demostracion] Demostración
>> Escribimos el tipo como un molde de paréntesis vacíos, como $(\ \ )(\ \ )$ para $2+2$, y lo llenamos con los números de $1$ a $n$ en algún orden. Hay $n!$ formas de llenarlo, y cada una da una permutación del tipo. Pero cada permutación aparece varias veces: un ciclo de largo $k$ se puede empezar por cualquiera de sus $k$ números, como $(1\,2\,3)=(2\,3\,1)=(3\,1\,2)$, lo que da $k^{m_k}$ repeticiones, y los $m_k$ ciclos del mismo largo se pueden escribir en cualquier orden, lo que da $m_k!$. Dividiendo por esas repeticiones se obtiene la fórmula.

Para $S_4$:

| Tipo | Ejemplo | Tamaño |
| --- | --- | :---: |
| $1+1+1+1$ | $e$ | $\frac{24}{1·4!}=1$ |
| $2+1+1$ | $(1\,2)$ | $\frac{24}{2·2!}=6$ |
| $2+2$ | $(1\,2)(3\,4)$ | $\frac{24}{2^2·2!}=3$ |
| $3+1$ | $(1\,2\,3)$ | $\frac{24}{3}=8$ |
| $4$ | $(1\,2\,3\,4)$ | $\frac{24}{4}=6$ |

Los tamaños suman $1+6+3+8+6=24$, como deben.

El denominador de la fórmula tiene un significado propio. Por el **tamaño de una clase de conjugación** de [[Ecuación de clases y centro de un grupo]], $|\mathrm{cl}(\alpha)|=\frac{n!}{|C_{S_n}(\alpha)|}$, así que $\prod_k k^{m_k}m_k!$ es el orden del centralizador de una permutación de ese tipo: la cantidad de permutaciones que conmutan con ella. Por ejemplo, para $\alpha=(1\,2\,3)(4\,5)$ en $S_5$ da $3·2=6$, y en efecto $\alpha$ conmuta con las seis permutaciones $\gamma\delta$ con $\gamma \in \langle(1\,2\,3)\rangle$ y $\delta \in \langle(4\,5)\rangle$: girar el ciclo de largo $3$ e intercambiar o no los dos números del otro ciclo. Son las mismas repeticiones que se dividen en la demostración.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $\sigma(1\,2\,3\,4)\sigma^{-1}$ con $\sigma=(1\,3)(2\,5)$, en $S_5$.
>>[!demostracion]- Solución
>> Se reemplaza cada número por su imagen: $1 \mapsto 3$, $2 \mapsto 5$, $3 \mapsto 1$ y $4 \mapsto 4$. Queda $(3\,5\,1\,4)$.

>[!ejercicio] Ejercicio
> Calcula los tamaños de las siete clases de $S_5$ y comprueba que suman $120$.
>>[!demostracion]- Solución
>> Con la fórmula: $5$ da $\frac{120}{5}=24$; $4+1$ da $\frac{120}{4}=30$; $3+2$ da $\frac{120}{3·2}=20$; $3+1+1$ da $\frac{120}{3·2!}=20$; $2+2+1$ da $\frac{120}{2^2·2!}=15$; $2+1+1+1$ da $\frac{120}{2·3!}=10$; y $1+1+1+1+1$ da $1$. La suma es $24+30+20+20+15+10+1=120$.

>[!ejercicio] Ejercicio
> Demuestra que en $S_n$ todo elemento es conjugado a su inverso.
>>[!demostracion]- Solución
>> El inverso de un ciclo $(a_1\,\dots\,a_k)$ es $(a_k\,\dots\,a_1)$, que tiene el mismo largo. Luego $\alpha$ y $\alpha^{-1}$ tienen el mismo tipo de ciclos, y por el teorema son conjugados. Una consecuencia es que todos los caracteres de $S_n$ son números reales, porque $\chi(g^{-1})=\overline{\chi(g)}$.
