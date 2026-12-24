---
description: "Las matrices cuadradas como el ejemplo principal de anillo no conmutativo: las unidades matriciales E_ij y su regla de multiplicación, divisores de cero y nilpotentes, el centro de M_n(K), y un anillo de funciones donde un elemento tiene inverso por un lado pero no por el otro."
---
En [[Definición de anillo]] vimos que $M_2(\mathbb{R})$ es un anillo y que en él $AB$ y $BA$ pueden ser distintos. Ese ejemplo no es una rareza: las matrices son el anillo no conmutativo más importante, y casi todos los fenómenos nuevos de esta sección se pueden ver en ellas.

## El anillo de matrices

Sea $R$ un anillo. El conjunto $M_n(R)$ de las matrices de $n \times n$ con entradas en $R$ es un anillo con la suma entrada por entrada y el producto
$$
(AB)_{ik}=\sum_{j=1}^n a_{ij}b_{jk}.
$$
La suma es la de $R^{n^2}$, así que forma un grupo abeliano. La matriz identidad $I$, con $1$ en la diagonal y $0$ en el resto, es el neutro multiplicativo. La asociatividad sale de reordenar una suma doble, usando la asociatividad y la distributividad de $R$:
$$
((AB)C)_{il}=\sum_k\Big(\sum_j a_{ij}b_{jk}\Big)c_{kl}=\sum_j\sum_k a_{ij}b_{jk}c_{kl}=\sum_j a_{ij}\Big(\sum_k b_{jk}c_{kl}\Big)=(A(BC))_{il},
$$
y la distributividad se demuestra de la misma manera. Cuando $R=K$ es un cuerpo, $M_n(K)$ es el anillo de las funciones lineales $K^n \to K^n$, y el producto de matrices es la composición de esas funciones.

## Las unidades matriciales

Para calcular en $M_n(R)$ conviene usar unas matrices muy simples.

>[!definicion] Definición
> Para $1 \leq i,j \leq n$, la **unidad matricial** $E_{ij}$ es la matriz con un $1$ en la fila $i$ y la columna $j$, y $0$ en todas las demás entradas.

Toda matriz es una combinación de ellas: $A=\sum_{i,j}a_{ij}E_{ij}$. Y su producto sigue una regla muy fácil de recordar.

>[!general] Regla de las unidades matriciales
>>[!teorema] Teorema
>> $E_{ij}E_{kl}=E_{il}$ si $j=k$, y $E_{ij}E_{kl}=0$ si $j \neq k$.
>
>>[!demostracion] Demostración
>> La entrada $(r,t)$ del producto es $\sum_s (E_{ij})_{rs}(E_{kl})_{st}$. El primer factor es $1$ solo si $r=i$ y $s=j$, y el segundo solo si $s=k$ y $t=l$. Luego la suma tiene un término no nulo, igual a $1$, solo cuando $r=i$, $t=l$ y $j=k$.

![[no-conmutativos-unidades-matriciales.svg|Tres matrices de tres por tres con ceros, y un uno en una casilla de color: E12 con el uno en la fila 1 y columna 2, por E23 con el uno en la fila 2 y columna 3, igual a E13 con el uno en la fila 1 y columna 3|500]]

*Los índices "se encadenan": de $1$ a $2$ y de $2$ a $3$ da de $1$ a $3$. Si los índices del medio no coinciden, el producto es $0$.*

Con esta regla se ven de inmediato las diferencias con los anillos conmutativos:
- **No conmuta.** $E_{12}E_{21}=E_{11}$, pero $E_{21}E_{12}=E_{22}$.
- **Divisores de cero.** $E_{11}E_{22}=0$, aunque ninguno de los dos es $0$.
- **Nilpotentes.** $E_{12}^2=E_{12}E_{12}=0$, porque $2 \neq 1$. Un elemento $a \neq 0$ con $a^m=0$ para algún $m$ se llama **nilpotente**. En un dominio de integridad, como $\mathbb{Z}$, no hay nilpotentes.

## Las unidades de M_n(K)

Las unidades de $M_n(K)$, con $K$ un cuerpo, son las matrices invertibles, y forman un grupo con la multiplicación, el **grupo lineal general** $GL_n(K)$. De álgebra lineal sabemos que una matriz es invertible si y solo si su determinante no es $0$, y que si $AB=I$ entonces también $BA=I$. Esta última propiedad parece evidente, pero depende de que las matrices sean finitas: en anillos no conmutativos más generales un elemento puede tener inverso por un lado y no por el otro.

Las matrices que no son invertibles, en cambio, son divisores de cero. Si $A \neq 0$ tiene determinante $0$, de álgebra lineal sabemos que existe un vector columna $v \neq 0$ con $Av=0$. Sea $B$ la matriz cuyas $n$ columnas son todas iguales a $v$. Entonces $B \neq 0$, y cada columna de $AB$ es $Av=0$, así que $AB=0$. Por ejemplo,
$$
\begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}\begin{pmatrix} 2 & 2 \\ -1 & -1 \end{pmatrix}=\begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}.
$$
Así, en $M_n(K)$ toda matriz distinta de $0$ es una unidad o un divisor de cero, igual que en los anillos conmutativos finitos de [[Dominios de integridad y cuerpos]]. La diferencia es que en $M_n(K)$ el elemento $B$ que anula a $A$ puede tener que ir a un lado específico: $E_{12}E_{11}=0$, pero $E_{11}E_{12}=E_{12} \neq 0$.

**Un inverso por un solo lado.** Sea $V$ el espacio vectorial de las sucesiones reales $(x_1,x_2,x_3,\dots)$, y sea $\mathrm{End}(V)$ el conjunto de las funciones lineales $V \to V$, con la suma de funciones y la composición como producto. Es un anillo, por la misma cuenta que para las matrices. Sean
$$
D(x_1,x_2,x_3,\dots)=(0,x_1,x_2,\dots), \qquad T(x_1,x_2,x_3,\dots)=(x_2,x_3,x_4,\dots),
$$
que corren la sucesión a la derecha y a la izquierda. Entonces $T \circ D$ es la identidad: correr a la derecha y luego a la izquierda devuelve la sucesión original. Pero $D \circ T(x_1,x_2,\dots)=(0,x_2,x_3,\dots)$, que borra $x_1$, así que $D \circ T$ no es la identidad. Luego $T$ es un inverso de $D$ por la izquierda, pero $D$ no tiene inverso por la derecha: si $D \circ S$ fuera la identidad, toda sucesión empezaría con $0$.

## El centro

El **centro** de un anillo $R$ es $Z(R)=\{z \in R \mid zr=rz \text{ para todo } r \in R\}$, los elementos que conmutan con todo. Un anillo es conmutativo si y solo si $Z(R)=R$. En las matrices el centro es lo más pequeño posible.

>[!general] El centro de M_n(K)
>>[!teorema] Teorema
>> Sea $K$ un cuerpo. Entonces $Z(M_n(K))=\{\lambda I \mid \lambda \in K\}$, las matrices escalares.
>
>>[!demostracion] Demostración
>> Las matrices escalares conmutan con todo, porque $(\lambda I)A=\lambda A=A(\lambda I)$. Ahora sea $A$ en el centro. Para cada $i,j$, la matriz $A$ conmuta con $E_{ij}$. La entrada $(k,l)$ de $AE_{ij}$ es $a_{ki}$ si $l=j$ y $0$ si no, y la de $E_{ij}A$ es $a_{jl}$ si $k=i$ y $0$ si no. Comparando las entradas $(k,j)$:
>> $$
>> a_{ki}=\begin{cases} a_{jj} & \text{si } k=i, \\ 0 & \text{si } k \neq i. \end{cases}
>> $$
>> Con $k \neq i$, todas las entradas fuera de la diagonal son $0$. Con $k=i$, $a_{ii}=a_{jj}$ para todo $i,j$, así que todas las entradas de la diagonal son iguales a un mismo $\lambda$, y $A=\lambda I$.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $E_{23}E_{31}E_{12}$ y $E_{12}E_{31}E_{23}$ en $M_3(\mathbb{R})$.
>>[!demostracion]- Solución
>> Encadenando índices, $E_{23}E_{31}=E_{21}$ y $E_{21}E_{12}=E_{22}$. En cambio, $E_{12}E_{31}=0$, porque $2 \neq 3$, así que el segundo producto es $0$.

>[!ejercicio] Ejercicio
> Demuestra que las matrices triangulares superiores $\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}$, con $a,b,c \in \mathbb{R}$, forman un subanillo de $M_2(\mathbb{R})$ que no es conmutativo.
>>[!demostracion]- Solución
>> Contienen a $I$, y la diferencia de dos de ellas es triangular superior. El producto también:
>> $$
>> \begin{pmatrix} a & b \\ 0 & c \end{pmatrix}\begin{pmatrix} a' & b' \\ 0 & c' \end{pmatrix}=\begin{pmatrix} aa' & ab'+bc' \\ 0 & cc' \end{pmatrix}.
>> $$
>> No es conmutativo porque $E_{11}$ y $E_{12}$ son triangulares superiores, y $E_{11}E_{12}=E_{12}$ mientras que $E_{12}E_{11}=0$.

>[!ejercicio] Ejercicio
> Sea $N$ un elemento nilpotente de un anillo, con $N^m=0$. Demuestra que $1-N$ es una unidad.
>>[!demostracion]- Solución
>> Como en la suma geométrica, $(1-N)(1+N+N^2+\cdots+N^{m-1})=1-N^m=1$, porque los términos intermedios se cancelan de a pares. Lo mismo pasa multiplicando en el otro orden, así que $1+N+\cdots+N^{m-1}$ es el inverso de $1-N$. Por ejemplo, $I-E_{12}$ tiene inverso $I+E_{12}$.
