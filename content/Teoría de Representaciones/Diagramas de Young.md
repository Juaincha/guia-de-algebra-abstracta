---
description: "Cómo los diagramas de Young organizan las representaciones irreducibles de S_n: una por cada partición de n, con la fórmula de los ganchos para su grado, comprobada en S_4 y S_5, y el producto por el signo como la transposición del diagrama."
---
En [[Clases de conjugación del grupo simétrico]] vimos que las clases de $S_n$ corresponden a las particiones de $n$, y en [[La tabla de caracteres de S4]] construimos a mano las cinco irreducibles de $S_4$. Para $S_n$ en general, las irreducibles también se pueden indexar por las particiones, de una manera natural y no solo contándolas. Este artículo presenta esa correspondencia y una fórmula sorprendente para el grado de cada irreducible. No demostramos estos resultados, porque la construcción de las representaciones, los **módulos de Specht**, requiere bastante más maquinaria, pero sí los comprobamos con los ejemplos que ya conocemos.

## Una irreducible por partición

Recordemos que el **diagrama de Young** de una partición $\lambda$ de $n$ tiene una fila de casillas por cada sumando, de la más larga arriba a la más corta abajo, alineadas a la izquierda.

Que las cantidades coincidan ya lo sabemos: por [[Clases de conjugación del grupo simétrico]], las clases de $S_n$ son los tipos de ciclos, que son las particiones de $n$, y por **irreducibles y clases de conjugación**, de [[Tablas de caracteres]], hay tantas irreducibles como clases. Pero eso solo dice que hay una biyección, sin decir cuál. Por ejemplo, la clase de los $4$-ciclos de $S_4$, de partición $(4)$, no tiene nada que ver con la irreducible $V_{(4)}$, que es la trivial. Lo que dice el teorema siguiente es que hay una manera de construir, a partir de cada diagrama, una irreducible concreta. La correspondencia es:

>[!general] Irreducibles del grupo simétrico
>>[!teorema] Teorema
>> Para cada partición $\lambda$ de $n$ hay una representación irreducible $V_\lambda$ de $S_n$, distintas para particiones distintas, y toda irreducible de $S_n$ es equivalente a una de ellas. Además:
>> 1. $V_{(n)}$, el diagrama de una sola fila, es la trivial, y $V_{(1,\dots,1)}$, el de una sola columna, es el signo.
>> 2. $V_{(n-1,1)}$ es la representación estándar: la de permutación en $\mathbb{C}^n$ sin la copia de la trivial.
>> 3. Si $\lambda'$ es el diagrama **transpuesto** de $\lambda$, el que se obtiene cambiando filas por columnas, entonces $V_{\lambda'}$ es $V_\lambda$ multiplicada por el signo.

Para $S_4$, esto calza con la tabla: $(4)$ es la trivial, $(1,1,1,1)$ es el signo, $(3,1)$ es la estándar, su transpuesto $(2,1,1)$ es la estándar por el signo, y $(2,2)$, que es su propio transpuesto, es la de grado $2$, que efectivamente no cambia al multiplicarla por el signo.

## La fórmula de los ganchos

>[!definicion] Definición
> El **gancho** de una casilla de un diagrama de Young está formado por la casilla, todas las que están a su derecha en la misma fila y todas las que están debajo en la misma columna. El **largo del gancho** es la cantidad de casillas que tiene.

![[representaciones-ganchos.svg|El diagrama de Young de la partición 4+2+1, con el largo del gancho escrito en cada casilla: 6, 4, 2, 1 en la primera fila, 3, 1 en la segunda y 1 en la tercera; la casilla de la esquina está en naranja y su gancho, la primera fila y la primera columna, en turquesa|300]]

*El diagrama de $4+2+1$, con el largo del gancho de cada casilla. El gancho de la esquina, en naranja, incluye la primera fila y la primera columna, en turquesa, y tiene $6$ casillas.*

>[!general] Fórmula de los ganchos
>>[!teorema] Teorema
>> El grado de $V_\lambda$ es
>> $$
>> \dim V_\lambda=\frac{n!}{\prod h(c)},
>> $$
>> donde el producto recorre todas las casillas $c$ del diagrama y $h(c)$ es el largo de su gancho.

En el diagrama de la figura, el producto de los ganchos es $6·4·2·1·3·1·1=144$, así que la irreducible $V_{(4,2,1)}$ de $S_7$ tiene grado $\frac{5040}{144}=35$.

**Comprobación en $S_4$.** Los ganchos de $(3,1)$ son $4,2,1$ en la primera fila y $1$ en la segunda, con producto $8$, y $\frac{24}{8}=3$. Los de $(2,2)$ son $3,2$ y $2,1$, con producto $12$, y $\frac{24}{12}=2$. Para $(4)$ los ganchos son $4,3,2,1$ y el grado es $\frac{24}{24}=1$. Los grados $1,3,2,3,1$ son los de la tabla.

![[representaciones-ganchos-s4.svg|Los cinco diagramas de Young de las particiones de 4, cada casilla con el largo de su gancho, y debajo de cada uno el cociente de 24 por el producto de los ganchos: 1, 3, 2, 3 y 1. La fila de cuatro y la columna de cuatro están en turquesa, los diagramas 3+1 y 2+1+1 en azul, y el cuadrado 2+2 en naranja|720]]

*Los cinco diagramas de $S_4$ con el largo del gancho en cada casilla y el grado que da la fórmula. Los diagramas del mismo color son transpuestos uno del otro y tienen el mismo grado: en turquesa, la trivial y el signo; en azul, la estándar y la estándar por el signo. El cuadrado $2+2$, en naranja, es su propio transpuesto.*

**Una predicción para $S_5$.** Las siete particiones de $5$ dan los grados
$$
(5) \to 1, \quad (4,1) \to 4, \quad (3,2) \to 5, \quad (3,1,1) \to 6, \quad (2,2,1) \to 5, \quad (2,1,1,1) \to 4, \quad (1,1,1,1,1) \to 1.
$$
Por ejemplo, los ganchos de $(3,1,1)$ son $5,2,1$ en la primera fila y $2$ y $1$ debajo, con producto $20$, y $\frac{120}{20}=6$. Como comprobación, $1+16+25+36+25+16+1=120=|S_5|$, como exige la **descomposición de la representación regular** de [[La representación regular]]. Además, las particiones transpuestas tienen el mismo grado, como debe ser, porque multiplicar por el signo no cambia el grado.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula el grado de $V_{(2,2,1)}$ y de $V_{(3,2)}$ con la fórmula de los ganchos, y explica por qué coinciden.
>>[!demostracion]- Solución
>> Para $(3,2)$, los ganchos son $4,3,1$ en la primera fila y $2,1$ en la segunda: producto $24$, grado $\frac{120}{24}=5$. Para $(2,2,1)$, son $4,2$, luego $3,1$, luego $1$: producto $24$, grado $5$. Coinciden porque $(2,2,1)$ es el transpuesto de $(3,2)$, así que sus representaciones difieren en el producto por el signo, que no cambia el grado.

>[!ejercicio] Ejercicio
> Demuestra con la fórmula de los ganchos que $V_{(n-1,1)}$ tiene grado $n-1$.
>>[!demostracion]- Solución
>> En la primera fila, la casilla de la esquina tiene gancho $n$: las $n-2$ casillas a su derecha, la de abajo y ella misma. Las demás casillas de la primera fila tienen ganchos $n-2,n-3,\dots,1$, y la casilla de la segunda fila tiene gancho $1$. El producto es $n·(n-2)!$, y $\frac{n!}{n·(n-2)!}=n-1$, que es el grado de la estándar.

>[!ejercicio] Ejercicio
> Usa la fórmula de los ganchos para calcular los grados de las irreducibles de $S_3$, y compáralos con la tabla de caracteres de $S_3$ de [[Tablas de caracteres]].
>>[!demostracion]- Solución
>> Las particiones de $3$ son $(3)$, $(2,1)$ y $(1,1,1)$. Para $(3)$ y $(1,1,1)$ los ganchos son $3,2,1$, con producto $6$, y el grado es $1$. Para $(2,1)$ son $3,1$ en la primera fila y $1$ en la segunda, con producto $3$, y el grado es $\frac{6}{3}=2$. Son la trivial, el signo y el triángulo, que es la estándar $V_{(2,1)}$ de $S_3$.
