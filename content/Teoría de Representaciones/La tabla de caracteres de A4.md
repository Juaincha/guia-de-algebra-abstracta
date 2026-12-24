---
description: "Las cuatro representaciones irreducibles del grupo alternante A_4, el grupo de rotaciones del tetraedro: tres de grado 1 que vienen del cociente por el grupo de Klein, con raíces cúbicas de la unidad, y una de grado 3 que sale de permutar los vértices."
---
En [[La tabla de caracteres de S4]] armamos la tabla de $S_4$ con representaciones conocidas. Su subgrupo $A_4$, de las permutaciones pares, es el grupo de rotaciones del tetraedro, y tiene una tabla más pequeña pero con una sorpresa: aparecen valores que no son enteros, las raíces cúbicas de la unidad. En este artículo construimos sus cuatro irreducibles.

En todo el artículo, $\omega=e^{2\pi i/3}$, que cumple $\omega^3=1$, $\bar{\omega}=\omega^2$ y $1+\omega+\omega^2=0$, y $V=\{e,(12)(34),(13)(24),(14)(23)\}$ es el grupo de Klein dentro de $A_4$.

## Repaso

- La cantidad de irreducibles es la cantidad de clases de conjugación, y la suma de los cuadrados de sus grados es el orden del grupo, por [[Tablas de caracteres]] y [[La representación regular]].
- Una representación con carácter $\chi$ es irreducible si y solo si $\langle \chi,\chi \rangle=1$, con $\langle \varphi,\psi \rangle=\frac{1}{|G|}\sum_g \varphi(g)\overline{\psi(g)}$, por [[Relaciones de ortogonalidad]].
- $V$ es normal en $A_4$, y es el único $2$-subgrupo de Sylow, por [[Teoremas de Sylow]].

## Las clases de conjugación

$A_4$ tiene $12$ elementos: la identidad, los tres de $V$ distintos de $e$, y los ocho ciclos de largo $3$. En $S_4$, los ocho $3$-ciclos forman una sola clase, pero en $A_4$ se parten en dos.

>[!general] Clases de A4
>>[!teorema] Teorema
>> Las clases de conjugación de $A_4$ son
>> $$
>> \{e\},\quad \{(12)(34),(13)(24),(14)(23)\},\quad \{(123),(134),(142),(243)\},\quad \{(132),(143),(124),(234)\},
>> $$
>> de tamaños $1$, $3$, $4$ y $4$.
>
>>[!demostracion] Demostración
>> En $S_4$, el centralizador de $(123)$ tiene $\frac{24}{8}=3$ elementos, así que es $\langle(123)\rangle$, que no tiene permutaciones impares. En $A_4$, el centralizador es el mismo, así que la clase de $(123)$ tiene $\frac{12}{3}=4$ elementos, la mitad de los $3$-ciclos. Conjugando por los elementos de $V$ se obtienen los cuatro de la lista, y la otra mitad, la de $(132)=(123)^{-1}$, es la clase de los inversos. Los tres elementos de $V$ distintos de $e$ son conjugados en $A_4$: conjugar por $(123)$ los permuta en ciclo. Este razonamiento es el de **centralizadores en A_n** de [[Grupos simples]].

Como hay cuatro clases, hay cuatro irreducibles, y sus grados cumplen $d_1^2+d_2^2+d_3^2+d_4^2=12$.

## Las de grado 1

Una representación de grado $1$ es un homomorfismo $\lambda:A_4 \to \mathbb{C}^\times$. Como $\mathbb{C}^\times$ es abeliano, $\lambda$ vale $1$ en los conmutadores, y los elementos de $V$ son conmutadores: por ejemplo, $(123)(124)(123)^{-1}(124)^{-1}=(12)(34)$. Así, $\lambda$ vale $1$ en todo $V$ y pasa al cociente $A_4/V$: si $\sigma'=\sigma v$ con $v \in V$, entonces $\lambda(\sigma')=\lambda(\sigma)\lambda(v)=\lambda(\sigma)$, así que $\lambda$ solo depende de la clase lateral $\sigma V$. El cociente tiene orden $\frac{12}{4}=3$, que es primo, así que es cíclico, isomorfo a $\mathbb{Z}_3$, y está generado por la clase de $(123)$, que no es la del neutro porque $(123) \notin V$. Las tres clases laterales son $V$, $(123)V$ y $(123)^2V=(132)V$.

Los homomorfismos $\mathbb{Z}_3 \to \mathbb{C}^\times$ mandan el generador en una raíz cúbica de la unidad, $1$, $\omega$ o $\omega^2$. Eso da tres representaciones de grado $1$:
$$
\lambda_j(\sigma)=\omega^{jk} \quad\text{si}\quad \sigma \in (123)^kV, \qquad j=0,1,2.
$$
La clase de $(123)$ está en $(123)V$ y la de $(132)$ está en $(123)^2V$, así que $\lambda_1$ vale $\omega$ en la primera y $\omega^2$ en la segunda.

## La de grado 3

Con tres de grado $1$, el grado que falta cumple $d^2=12-3=9$, así que es $3$. Se obtiene igual que en $S_4$: $A_4$ permuta los vértices $1,2,3,4$ del tetraedro, y la representación de permutación tiene carácter igual a la cantidad de vértices fijos. Ese carácter vale $4$, $0$, $1$ y $1$ en las cuatro clases, y contiene una vez a la trivial. Restándola queda
$$
\chi_4=(3,\,-1,\,0,\,0),
$$
y $\langle \chi_4,\chi_4 \rangle=\frac{1}{12}\big(9+3·1+4·0+4·0\big)=1$, así que es irreducible.

Geométricamente, $\chi_4$ es el carácter de $A_4$ actuando como rotaciones del espacio: una rotación de media vuelta tiene traza $1+2\cos\pi=-1$, y una de un tercio de vuelta, $1+2\cos\frac{2\pi}{3}=0$.

![[representaciones-tetraedro.svg|Dos tetraedros con sus vértices numerados de 1 a 4. En el de la izquierda, un eje naranja pasa por el vértice 4 y el centro de la cara opuesta, rotulado 120 grados, 1 2 3. En el de la derecha, un eje azul une los puntos medios de las aristas 1 2 y 3 4, rotulado 180 grados, 1 2 por 3 4|560]]

*Los ciclos de largo $3$ son giros de un tercio de vuelta en torno a un eje que pasa por un vértice, y los elementos de $V$ son medias vueltas en torno a un eje que une los puntos medios de dos aristas opuestas.*

## La tabla

| tamaño | $1$ | $3$ | $4$ | $4$ |
|---|---|---|---|---|
| | $e$ | $(12)(34)$ | $(123)$ | $(132)$ |
| $\lambda_0$ | $1$ | $1$ | $1$ | $1$ |
| $\lambda_1$ | $1$ | $1$ | $\omega$ | $\omega^2$ |
| $\lambda_2$ | $1$ | $1$ | $\omega^2$ | $\omega$ |
| $\chi_4$ | $3$ | $-1$ | $0$ | $0$ |

A diferencia de las tablas de $S_3$, $D_4$ o $S_4$, esta tiene valores no reales. La razón es que $(123)$ no es conjugado de su inverso en $A_4$: si lo fuera, $\chi((123))=\chi((123)^{-1})=\overline{\chi((123))}$ para todo carácter, y todos los valores en esa clase serían reales.

## Ejercicios

>[!ejercicio] Ejercicio
> Comprueba que $\lambda_1$ y $\lambda_2$ son ortogonales, y que $\lambda_1$ y $\chi_4$ también.
>>[!demostracion]- Solución
>> $\langle \lambda_1,\lambda_2 \rangle=\frac{1}{12}\big(1+3+4\,\omega\overline{\omega^2}+4\,\omega^2\overline{\omega}\big)=\frac{1}{12}\big(4+4\omega^2+4\omega\big)=\frac{4}{12}(1+\omega+\omega^2)=0$, usando $\omega\overline{\omega^2}=\omega·\omega=\omega^2$ y $\omega^2\bar{\omega}=\omega^4=\omega$. Y $\langle \lambda_1,\chi_4 \rangle=\frac{1}{12}\big(3-3+0+0\big)=0$.

>[!ejercicio] Ejercicio
> Descompón la restricción a $A_4$ de cada irreducible de $S_4$, usando la tabla de [[La tabla de caracteres de S4]].
>>[!demostracion]- Solución
>> Al restringir, la clase de las transposiciones y la de los $4$-ciclos desaparecen, y la de los $3$-ciclos se parte en dos con el mismo valor. La trivial y el signo se restringen a $\lambda_0$. La de grado $3$ de permutación, y su producto por el signo, se restringen a $(3,-1,0,0)=\chi_4$. La de grado $2$, que vale $2$, $2$ y $-1$ en $e$, $(12)(34)$ y $(123)$, se restringe a $(2,2,-1,-1)$, que es $\lambda_1+\lambda_2$, porque $\omega+\omega^2=-1$.

>[!ejercicio] Ejercicio
> Calcula $\chi_4 \otimes \chi_4$, es decir, el carácter $\chi_4^2$, y descomponlo.
>>[!demostracion]- Solución
>> $\chi_4^2=(9,1,0,0)$. Los productos son $\langle \chi_4^2,\lambda_j \rangle=\frac{1}{12}(9+3)=1$ para cada $j$, y $\langle \chi_4^2,\chi_4 \rangle=\frac{1}{12}(27-3)=2$. Así, $\chi_4^2=\lambda_0+\lambda_1+\lambda_2+2\chi_4$, y los grados confirman: $9=1+1+1+6$. El producto tensorial está en [[Producto tensorial de representaciones]].
