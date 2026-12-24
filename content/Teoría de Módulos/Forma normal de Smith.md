---
description: "Las matrices con entradas en un anillo, las operaciones elementales de filas y columnas, y la forma normal de Smith: toda matriz sobre un dominio euclidiano se lleva a una diagonal d_1, d_2, ... con cada d_i dividiendo al siguiente."
---
Sobre un cuerpo, toda matriz se puede llevar con operaciones de filas y columnas a una matriz diagonal con unos y ceros, y la cantidad de unos es el rango. Sobre un anillo como $\mathbb{Z}$ no se puede dividir, y lo mejor que se logra es una diagonal de números que se dividen sucesivamente. Esa es la forma normal de Smith, y es el cálculo detrás del [[Teorema de estructura de módulos]]. En todo el artículo, $R$ es un **dominio euclidiano** con norma $\delta$, como en [[Dominios euclidianos]]: un dominio de integridad donde, para $a$ y $b \neq 0$, existen $q,r$ con $a=qb+r$ y $r=0$ o $\delta(r)<\delta(b)$. Los ejemplos son $\mathbb{Z}$, con $\delta(a)=|a|$, y $K[x]$, con $\delta(f)=\deg f$.

¿Por qué interesa diagonalizar? Porque una matriz diagonal se lee de inmediato. Si las columnas de $\begin{pmatrix} 2 & 0 \\ 0 & 4 \end{pmatrix}$ son las relaciones de un módulo, el módulo es $\mathbb{Z}^2/\langle (2,0),(0,4) \rangle \cong \mathbb{Z}_2 \oplus \mathbb{Z}_4$, por la misma razón que en la figura de [[Submódulos y cocientes de módulos]], donde $\langle (2,0),(0,3) \rangle$ da $\mathbb{Z}_2 \oplus \mathbb{Z}_3$. Con una matriz cualquiera, como $\begin{pmatrix} 6 & 4 \\ 4 & 6 \end{pmatrix}$, no se ve qué módulo resulta; con su forma de Smith, sí. Esa conexión se desarrolla en [[Teorema de estructura de módulos]].

## Matrices sobre un anillo

Una matriz $n \times m$ con entradas en $R$ se suma y se multiplica igual que sobre $\mathbb{R}$, con la fórmula $(AB)_{ij}=\sum_k A_{ik}B_{kj}$, y el producto es asociativo por la misma cuenta. Una matriz $A$ de $n \times m$ define un homomorfismo de módulos $R^m \to R^n$, $v \mapsto Av$, escribiendo los elementos de $R^m$ como columnas. Una matriz cuadrada $P$ es **invertible** si existe $P^{-1}$ con $PP^{-1}=P^{-1}P=I$; en ese caso, $v \mapsto Pv$ es un isomorfismo de $R^n$ en sí mismo.

>[!definicion] Definición
> Las **operaciones elementales** de filas de una matriz son:
> 1. Intercambiar dos filas.
> 2. Sumar a una fila un múltiplo $c \in R$ de otra.
> 3. Multiplicar una fila por una unidad $u \in R^{\times}$.
>
> Las operaciones elementales de columnas se definen igual.

Cada operación de filas es multiplicar a la izquierda por una matriz invertible: la que resulta de aplicar esa operación a la identidad. Por ejemplo, sumar $c$ veces la fila $j$ a la fila $i$ es multiplicar por $I+cE_{ij}$, donde $E_{ij}$ tiene un $1$ en la posición $(i,j)$ y ceros en el resto, y su inversa es $I-cE_{ij}$. Intercambiar filas se deshace intercambiándolas de nuevo, y multiplicar por $u$ se deshace multiplicando por $u^{-1}$. Del mismo modo, las operaciones de columnas son multiplicar a la derecha por matrices invertibles. Así, si $D$ se obtiene de $A$ con operaciones elementales, entonces $D=PAQ$ con $P$ y $Q$ invertibles.

## El teorema

>[!general] Forma normal de Smith
>>[!teorema] Teorema
>> Toda matriz $A$ de $n \times m$ con entradas en $R$ se puede llevar con operaciones elementales de filas y columnas a una matriz
>>
>> $$
>> D=\begin{pmatrix} d_1 & & & & \\ & \ddots & & & \\ & & d_k & & \\ & & & 0 & \\ & & & & \ddots \end{pmatrix},
>> $$
>>
>> con ceros fuera de la diagonal, $d_1,\dots,d_k$ distintos de $0$ y $d_1 \mid d_2 \mid \cdots \mid d_k$. Es decir, $D=PAQ$ con $P,Q$ invertibles.
>
>>[!demostracion] Demostración
>> Por inducción sobre el tamaño de la matriz. Si $A=0$, no hay nada que hacer. Si no, haremos que la entrada $(1,1)$ divida a todas las demás y que el resto de la primera fila y de la primera columna sea $0$. Para eso repetimos el siguiente paso.
>>
>> _Paso._ Intercambiando filas y columnas, ponemos en la posición $(1,1)$ una entrada distinta de $0$ con la menor norma posible; llamémosla $a$.
>> - Si alguna entrada $b$ de la primera columna no es múltiplo de $a$, dividimos: $b=qa+r$ con $r \neq 0$ y $\delta(r)<\delta(a)$. Restando $q$ veces la fila $1$ a la fila de $b$, en su lugar queda $r$. Volvemos a empezar el paso, ahora con una entrada de norma menor que $\delta(a)$.
>> - Lo mismo si una entrada de la primera fila no es múltiplo de $a$, con columnas.
>> - Si todas las entradas de la primera fila y la primera columna son múltiplos de $a$, restando múltiplos de la fila $1$ y de la columna $1$ las dejamos en $0$. Si ahora alguna entrada $b$ de las demás no es múltiplo de $a$, sumamos su fila a la fila $1$, y $b$ queda en la primera fila sin ser múltiplo de $a$: volvemos al primer caso.
>>
>> Cada vez que volvemos a empezar, la norma de la entrada $(1,1)$ baja estrictamente, y una sucesión de naturales no puede bajar para siempre. Luego en algún momento la entrada $(1,1)$ es un $d_1$ que divide a todas las demás, y el resto de la primera fila y columna es $0$:
>>
>> $$
>> \begin{pmatrix} d_1 & 0 \\ 0 & A' \end{pmatrix}.
>> $$
>>
>> Las entradas de $A'$ son múltiplos de $d_1$. Por la hipótesis de inducción, $A'$ se lleva a una forma $\mathrm{diag}(d_2,\dots,d_k,0,\dots)$ con operaciones que no tocan la primera fila ni la primera columna. Esas operaciones solo suman múltiplos de filas y columnas de $A'$, cuyas entradas son múltiplos de $d_1$, así que $d_2$ sigue siendo múltiplo de $d_1$. Por lo tanto $d_1 \mid d_2 \mid \cdots \mid d_k$.

Se puede demostrar que los $d_i$ quedan determinados por $A$ salvo multiplicar por unidades: se llaman los **factores invariantes** de $A$. En $\mathbb{Z}$, eligiéndolos positivos, son únicos. Para el primero, la razón es simple.

>[!general] El primer factor invariante
>>[!teorema] Teorema
>> Si $A \neq 0$, el ideal generado por las entradas de $A$ es $\langle d_1 \rangle$. Es decir, $d_1$ es el máximo común divisor de las entradas de $A$, salvo una unidad.
>
>>[!demostracion] Demostración
>> Sea $I(A)$ el ideal generado por las entradas de $A$. Una operación elemental reemplaza cada entrada por una combinación con coeficientes en $R$ de entradas de $A$, así que la nueva matriz $A'$ cumple $I(A') \subseteq I(A)$. Como cada operación elemental se deshace con otra operación elemental, también $I(A) \subseteq I(A')$. Luego $I(A)=I(D)$, y como $d_1$ divide a todas las entradas de $D$, $I(D)=\langle d_1 \rangle$.

Con un poco más de trabajo, el mismo argumento con los determinantes de las submatrices de $i \times i$ muestra que $d_1d_2\cdots d_i$ es el máximo común divisor de esos determinantes, y de ahí sale la unicidad de todos los $d_i$. En una matriz de $2 \times 2$ con determinante distinto de $0$, esto da una forma rápida de calcularlos: $d_1$ es el máximo común divisor de las entradas y $d_1d_2$ es $\det A$ salvo una unidad.

## Un ejemplo

Sea $A=\begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}$ sobre $\mathbb{Z}$. La entrada de menor valor absoluto es $2$, que ya está en $(1,1)$ y divide a $4$ y a $6$. Restando $3$ veces la fila $1$ a la fila $2$, y luego $2$ veces la columna $1$ a la columna $2$:

$$
\begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix} \to \begin{pmatrix} 2 & 4 \\ 0 & -4 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & -4 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & 4 \end{pmatrix},
$$

donde el último paso multiplica la fila $2$ por la unidad $-1$. Los factores invariantes son $2$ y $4$.

En ese ejemplo no hizo falta dividir. Veamos uno donde sí. Sea $B=\begin{pmatrix} 6 & 4 \\ 4 & 6 \end{pmatrix}$. La entrada de menor valor absoluto es $4$; intercambiando las columnas la ponemos en $(1,1)$. En la primera fila queda $6$, que no es múltiplo de $4$: como $6=1·4+2$, restamos la columna $1$ a la columna $2$, y aparece el resto $2$. Ese $2$ es más chico que $4$, así que el paso vuelve a empezar con él:

$$
\begin{pmatrix} 6 & 4 \\ 4 & 6 \end{pmatrix} \to \begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix} \to \begin{pmatrix} 4 & 2 \\ 6 & -2 \end{pmatrix} \to \begin{pmatrix} 2 & 4 \\ -2 & 6 \end{pmatrix} \to \begin{pmatrix} 2 & 4 \\ 0 & 10 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & 10 \end{pmatrix}.
$$

Los pasos son: intercambiar columnas, restar la columna $1$ a la $2$, intercambiar columnas, sumar la fila $1$ a la $2$, y restar $2$ veces la columna $1$ a la $2$. Los factores invariantes son $2$ y $10$. Es el algoritmo de Euclides, aplicado a las entradas de la matriz. Una comprobación: las operaciones elementales que usamos cambian el determinante a lo más de signo, y en efecto $\det B=36-16=20=2·10$. Y por **el primer factor invariante**, $d_1$ tenía que ser $\mathrm{mcd}(6,4,4,6)=2$.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula la forma normal de Smith de $\begin{pmatrix} 2 & 1 \\ -1 & 2 \end{pmatrix}$ sobre $\mathbb{Z}$.
>>[!demostracion]- Solución
>> Intercambiando las columnas, la entrada $1$ queda en $(1,1)$: $\begin{pmatrix} 1 & 2 \\ 2 & -1 \end{pmatrix}$. Restando $2$ veces la fila $1$ a la fila $2$: $\begin{pmatrix} 1 & 2 \\ 0 & -5 \end{pmatrix}$. Restando $2$ veces la columna $1$ a la columna $2$ y cambiando el signo de la fila $2$: $\begin{pmatrix} 1 & 0 \\ 0 & 5 \end{pmatrix}$. Los factores invariantes son $1$ y $5$.

>[!ejercicio] Ejercicio
> Calcula la forma normal de Smith de $\begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$ sobre $\mathbb{Z}$.
>>[!demostracion]- Solución
>> La matriz es diagonal, pero $2 \nmid 3$. Sumando la fila $2$ a la fila $1$: $\begin{pmatrix} 2 & 3 \\ 0 & 3 \end{pmatrix}$. Restando la columna $1$ a la columna $2$: $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$. Intercambiando columnas, $\begin{pmatrix} 1 & 2 \\ 3 & 0 \end{pmatrix}$, y limpiando la primera fila y columna, $\begin{pmatrix} 1 & 0 \\ 0 & -6 \end{pmatrix}$, que con un cambio de signo da $\mathrm{diag}(1,6)$. Es el teorema chino del resto: $\mathbb{Z}_2 \oplus \mathbb{Z}_3 \cong \mathbb{Z}_6$.

>[!ejercicio] Ejercicio
> Demuestra que si $P$ es invertible sobre $\mathbb{Z}$, entonces $\det P=\pm 1$.
>>[!demostracion]- Solución
>> El determinante es multiplicativo, con la misma demostración que sobre $\mathbb{R}$, así que $\det P·\det P^{-1}=\det I=1$. Como ambos determinantes son enteros, $\det P$ es una unidad de $\mathbb{Z}$, es decir, $\pm 1$.
