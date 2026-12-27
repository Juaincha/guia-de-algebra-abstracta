---
description: "La clasificación de los grupos abelianos finitamente generados como Z^r más cíclicos, obtenida del teorema de estructura con R = Z, cómo calcularla con la forma normal de Smith, y cómo pasar de los factores invariantes a los divisores elementales."
---
Como los $\mathbb{Z}$-módulos son lo mismo que los grupos abelianos, por [[Definición de módulo]], el [[Teorema de estructura de módulos]] con $R=\mathbb{Z}$ clasifica a todos los grupos abelianos finitamente generados. Para los finitos, esto recupera el **teorema fundamental de los grupos abelianos finitos** de [[Grupos abelianos finitos]], ahora con una demostración distinta y con un método para calcular.

## La clasificación

>[!general] Grupos abelianos finitamente generados
>>[!teorema] Teorema
>> Todo grupo abeliano finitamente generado $A$ es isomorfo a
>>
>> $$
>> \mathbb{Z}^r \oplus \mathbb{Z}_{d_1} \oplus \cdots \oplus \mathbb{Z}_{d_k},
>> $$
>>
>> con $r \geq 0$ y enteros $d_i \geq 2$ tales que $d_1 \mid d_2 \mid \cdots \mid d_k$. Además, $A$ es finito si y solo si $r=0$, y en ese caso $|A|=d_1d_2\cdots d_k$.
>
>>[!demostracion] Demostración
>> Es el **teorema de estructura** con $R=\mathbb{Z}$, que es un dominio euclidiano, tomando cada $d_i$ positivo, porque $\mathbb{Z}/\langle d \rangle=\mathbb{Z}/\langle -d \rangle=\mathbb{Z}_{|d|}$. Como $\mathbb{Z}^r$ es infinito si $r \geq 1$ y cada $\mathbb{Z}_{d_i}$ tiene $d_i$ elementos, $A$ es finito si y solo si $r=0$, y entonces $|A|=d_1\cdots d_k$.

Por ejemplo, los grupos abelianos de orden $12$ corresponden a las listas $d_1 \mid d_2 \mid \cdots$ con producto $12$ y $d_i \geq 2$: son $(12)$ y $(2,6)$, así que hay exactamente dos, $\mathbb{Z}_{12}$ y $\mathbb{Z}_2 \oplus \mathbb{Z}_6$.

Que listas distintas den grupos que no son isomorfos se puede comprobar contando. En $\mathbb{Z}_d$, la cantidad de $x$ con $px=0$, para un primo $p$, es $\mathrm{mcd}(p,d)$: uno solo si $p \nmid d$, y $p$ si $p \mid d$, que son los múltiplos de $\frac{d}{p}$. En una suma directa, $p(x_1,\dots,x_k)=0$ pide $px_i=0$ en cada coordenada, así que las cantidades se multiplican. Para los tres grupos abelianos de orden $8$:

| grupo | $\mathbb{Z}_8$ | $\mathbb{Z}_2 \oplus \mathbb{Z}_4$ | $\mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_2$ |
| --- | --- | --- | --- |
| elementos con $2x=0$ | $2$ | $2·2=4$ | $2·2·2=8$ |

Un isomorfismo respeta la condición $2x=0$, así que los tres son distintos. Contando, para cada primo $p$ y cada $j \geq 1$, los $x$ con $p^jx=0$, se distingue cualquier par de listas distintas, y esa es la idea de la demostración de que los factores invariantes son únicos.

## Factores invariantes y divisores elementales

En [[Grupos abelianos finitos]] los grupos aparecen escritos con cíclicos de orden potencia de primo, como $\mathbb{Z}_4 \times \mathbb{Z}_3$. Esa es la forma de **divisores elementales**. Para pasar de una forma a la otra se usa el teorema chino del resto: si $\mathrm{mcd}(m,n)=1$, entonces $\mathbb{Z}_{mn} \cong \mathbb{Z}_m \oplus \mathbb{Z}_n$, por **producto de grupos cíclicos** de [[Producto directo de grupos]].

>[!general] De factores invariantes a divisores elementales
>>[!teorema] Teorema
>> Si $d=p_1^{e_1}\cdots p_s^{e_s}$ con los $p_j$ primos distintos, entonces $\mathbb{Z}_d \cong \mathbb{Z}_{p_1^{e_1}} \oplus \cdots \oplus \mathbb{Z}_{p_s^{e_s}}$.
>
>>[!demostracion] Demostración
>> Por inducción sobre $s$. Si $s=1$ no hay nada que hacer. Si $s>1$, $d=p_1^{e_1}·m$ con $\mathrm{mcd}(p_1^{e_1},m)=1$, así que $\mathbb{Z}_d \cong \mathbb{Z}_{p_1^{e_1}} \oplus \mathbb{Z}_m$ por **producto de grupos cíclicos**, y por la hipótesis de inducción, $\mathbb{Z}_m$ se descompone en los demás factores.

Por ejemplo, $\mathbb{Z}_2 \oplus \mathbb{Z}_6 \cong \mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_3$, y $\mathbb{Z}_{12} \cong \mathbb{Z}_4 \oplus \mathbb{Z}_3$. Al revés, de los divisores elementales se obtienen los factores invariantes juntando, para el último $d_k$, la mayor potencia de cada primo; para $d_{k-1}$, la siguiente; y así sucesivamente. Por ejemplo, con $\mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_4 \oplus \mathbb{Z}_3 \oplus \mathbb{Z}_9$, se ordenan las potencias de cada primo de mayor a menor, $4,2,2$ y $9,3$, y se multiplican por columnas: $d_3=4·9=36$, $d_2=2·3=6$ y $d_1=2$. Queda $\mathbb{Z}_2 \oplus \mathbb{Z}_6 \oplus \mathbb{Z}_{36}$, y en efecto $2 \mid 6 \mid 36$.

![[abelianos-de-divisores-a-factores.svg|Una tabla de tres columnas. La fila de p igual a 2 tiene 4, 2 y 2 en azul; la de p igual a 3 tiene 9 y 3 en verde y un 1 en gris; bajo una línea con un signo por, la fila naranja tiene los productos 36, 6 y 2, marcados d sub 3, d sub 2 y d sub 1, y al lado 2 divide a 6 divide a 36|460]]

*Las potencias de $2$, en azul, y de $3$, en verde, ordenadas de mayor a menor; donde falta una potencia se pone un $1$, en gris. El producto de cada columna, en naranjo, es un factor invariante, y como en cada fila las potencias bajan de izquierda a derecha, cada producto divide al de su izquierda.*

## Cómo calcular

Un grupo abeliano dado por generadores y relaciones se calcula con la forma normal de Smith.

**Ejemplo.** Sea $A$ el grupo abeliano generado por $a,b,c$ con las relaciones $2a+4b=0$, $2a+2c=0$ y $4b+2c=0$. Es decir, $A=\mathbb{Z}^3/N$ con $N=\langle(2,4,0),(2,0,2),(0,4,2)\rangle$. La matriz con esas columnas es

$$
\begin{pmatrix} 2 & 2 & 0 \\ 4 & 0 & 4 \\ 0 & 2 & 2 \end{pmatrix}.
$$

Restando la columna $1$ a la columna $2$, y luego $2$ veces la fila $1$ a la fila $2$, queda la primera fila y columna con $2$ en la esquina y ceros:

$$
\begin{pmatrix} 2 & 0 & 0 \\ 4 & -4 & 4 \\ 0 & 2 & 2 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 0 \\ 0 & -4 & 4 \\ 0 & 2 & 2 \end{pmatrix}.
$$

En el bloque $\begin{pmatrix} -4 & 4 \\ 2 & 2 \end{pmatrix}$, intercambiando filas, $\begin{pmatrix} 2 & 2 \\ -4 & 4 \end{pmatrix}$; sumando $2$ veces la fila $1$ a la fila $2$, $\begin{pmatrix} 2 & 2 \\ 0 & 8 \end{pmatrix}$; y restando la columna $1$ a la columna $2$, $\begin{pmatrix} 2 & 0 \\ 0 & 8 \end{pmatrix}$. La forma normal es $\mathrm{diag}(2,2,8)$, así que

$$
A \cong \mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_8,
$$

un grupo de $32$ elementos. Como comprobación, $|\det|$ de la matriz original es $|2(0-8)-2(8-0)+0|=32$.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Cuántos grupos abelianos de orden $72=2^3·3^2$ hay? Escríbelos con factores invariantes.
>>[!demostracion]- Solución
>> Con divisores elementales, la parte de $2$ es $\mathbb{Z}_8$, $\mathbb{Z}_4 \oplus \mathbb{Z}_2$ o $\mathbb{Z}_2^3$, y la de $3$ es $\mathbb{Z}_9$ o $\mathbb{Z}_3^2$: hay $3·2=6$ grupos. Con factores invariantes: $\mathbb{Z}_{72}$; $\mathbb{Z}_3 \oplus \mathbb{Z}_{24}$; $\mathbb{Z}_2 \oplus \mathbb{Z}_{36}$; $\mathbb{Z}_6 \oplus \mathbb{Z}_{12}$; $\mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_{18}$; y $\mathbb{Z}_2 \oplus \mathbb{Z}_6 \oplus \mathbb{Z}_6$.

>[!ejercicio] Ejercicio
> Demuestra que un grupo abeliano finito es cíclico si y solo si tiene un solo factor invariante.
>>[!demostracion]- Solución
>> Si tiene un solo factor invariante $d$, es $\mathbb{Z}_d$, que es cíclico. Si tiene dos o más, $d_1 \mid d_k$ con $d_1 \geq 2$, y todo elemento $x$ cumple $d_kx=0$, así que el orden de cada elemento es a lo más $d_k<d_1\cdots d_k=|A|$, y $A$ no es cíclico.

>[!ejercicio] Ejercicio
> Describe el grupo abeliano generado por $a,b$ con la relación $4a+6b=0$.
>>[!demostracion]- Solución
>> Es $\mathbb{Z}^2/\langle(4,6)\rangle$. La matriz de $2 \times 1$ con columna $(4,6)$ tiene forma normal $(2,0)$, porque $\mathrm{mcd}(4,6)=2$: restando la fila $1$ a la fila $2$ queda $(4,2)$, intercambiando, $(2,4)$, y restando $2$ veces, $(2,0)$. Luego el grupo es $\mathbb{Z}_2 \oplus \mathbb{Z}$, que es infinito y tiene torsión.
