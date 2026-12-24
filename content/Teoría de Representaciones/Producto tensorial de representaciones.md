---
description: "El producto tensorial de dos representaciones, que tiene como carácter el producto de los caracteres, con el producto de Kronecker de matrices, la regla de la traza, y cómo sirve para fabricar representaciones nuevas a partir de las conocidas, con los ejemplos de S_3 y D_4."
---
Dadas dos representaciones de un grupo, la suma directa de [[Subrepresentaciones y teorema de Maschke]] da otra, cuyo carácter es la suma de los caracteres. En este artículo vemos una segunda construcción, el producto tensorial, cuyo carácter es el **producto** de los caracteres. Con ella se fabrican representaciones nuevas a partir de las conocidas, y al descomponerlas aparecen a veces irreducibles que no se habían encontrado.

En todo el artículo, $G$ es un grupo finito y las representaciones son sobre $\mathbb{C}$.

## Repaso

- Una representación de grado $d$ es un homomorfismo $\rho:G \to GL_d(\mathbb{C})$, y su **carácter** es $\chi(g)=\mathrm{tr}\,\rho(g)$.
- Con $\langle \varphi,\psi \rangle=\frac{1}{|G|}\sum_g \varphi(g)\overline{\psi(g)}$, la cantidad de veces que una irreducible con carácter $\psi$ aparece en una representación con carácter $\chi$ es $\langle \chi,\psi \rangle$, por **multiplicidades** de [[Relaciones de ortogonalidad]].

## El producto de Kronecker

>[!definicion] Definición
> El **producto de Kronecker** de una matriz $A$ de $m \times m$ y una matriz $B$ de $n \times n$ es la matriz de $mn \times mn$ formada por bloques, donde el bloque $(i,j)$ es $a_{ij}B$:
> $$
> A \otimes B=\begin{pmatrix} a_{11}B & \cdots & a_{1m}B \\ \vdots & \ddots & \vdots \\ a_{m1}B & \cdots & a_{mm}B \end{pmatrix}.
> $$

![[representaciones-kronecker.svg|Una matriz de 4 por 4 dividida en cuatro bloques de 2 por 2, cada bloque de un color distinto y rotulado a11 B, a12 B, a21 B y a22 B; a la izquierda, las matrices A y B de 2 por 2 que se multiplican|560]]

*Para $2 \times 2$, el producto de Kronecker reemplaza cada entrada $a_{ij}$ de $A$ por la matriz $a_{ij}B$.*

Por ejemplo,
$$
\begin{pmatrix}1&2\\0&3\end{pmatrix} \otimes \begin{pmatrix}0&1\\1&0\end{pmatrix}=\begin{pmatrix}0&1&0&2\\1&0&2&0\\0&0&0&3\\0&0&3&0\end{pmatrix}.
$$

>[!general] Propiedades del producto de Kronecker
>>[!teorema] Teorema
>> 1. $(A \otimes B)(A' \otimes B')=(AA') \otimes (BB')$.
>> 2. $I_m \otimes I_n=I_{mn}$, y si $A$ y $B$ son invertibles, $(A \otimes B)^{-1}=A^{-1} \otimes B^{-1}$.
>> 3. $\mathrm{tr}(A \otimes B)=\mathrm{tr}(A)\,\mathrm{tr}(B)$.
>
>>[!demostracion] Demostración
>> 1. El bloque $(i,j)$ del producto de las dos matrices de bloques es $\sum_k (a_{ik}B)(a'_{kj}B')=\big(\sum_k a_{ik}a'_{kj}\big)BB'$, que es el bloque $(i,j)$ de $(AA') \otimes (BB')$.
>> 2. La primera parte es inmediata de la definición. Para la segunda, por el punto 1, $(A \otimes B)(A^{-1} \otimes B^{-1})=I_m \otimes I_n=I_{mn}$.
>> 3. La diagonal de $A \otimes B$ está formada por las diagonales de los bloques $a_{ii}B$, así que su traza es $\sum_i a_{ii}\,\mathrm{tr}(B)=\mathrm{tr}(A)\,\mathrm{tr}(B)$.

## El producto tensorial

>[!definicion] Definición
> Si $\rho:G \to GL_m(\mathbb{C})$ y $\sigma:G \to GL_n(\mathbb{C})$ son representaciones, su **producto tensorial** es
> $$
> \rho \otimes \sigma:G \to GL_{mn}(\mathbb{C}), \qquad (\rho \otimes \sigma)(g)=\rho(g) \otimes \sigma(g).
> $$

Por los puntos 1 y 2 de **propiedades del producto de Kronecker**, $\rho \otimes \sigma$ es un homomorfismo:
$$
(\rho\otimes\sigma)(gh)=\rho(g)\rho(h) \otimes \sigma(g)\sigma(h)=\big(\rho(g)\otimes\sigma(g)\big)\big(\rho(h)\otimes\sigma(h)\big).
$$
Sin matrices, es la acción de $G$ en el producto tensorial de espacios vectoriales $V \otimes W$, como en [[Producto tensorial]], dada por $g·(v \otimes w)=(g·v) \otimes (g·w)$. Las matrices son las de esa acción en la base $v_i \otimes w_j$.

>[!general] Carácter del producto tensorial
>>[!teorema] Teorema
>> Si $\rho$ y $\sigma$ tienen caracteres $\chi$ y $\psi$, el carácter de $\rho \otimes \sigma$ es el producto $\chi\psi$, es decir, $g \mapsto \chi(g)\psi(g)$.
>
>>[!demostracion] Demostración
>> Por el punto 3 de **propiedades del producto de Kronecker**, $\mathrm{tr}\big(\rho(g)\otimes\sigma(g)\big)=\mathrm{tr}\,\rho(g)\,\mathrm{tr}\,\sigma(g)=\chi(g)\psi(g)$.

En particular, el producto de dos caracteres siempre es un carácter. Para la suma pasaba lo mismo, pero no para la resta: $\chi-\psi$ casi nunca es un carácter.

## Tensorizar por una de grado 1

El caso más simple es cuando $\sigma=\lambda$ tiene grado $1$. Entonces $\rho \otimes \lambda$ es $g \mapsto \lambda(g)\rho(g)$: se multiplica cada matriz por el número $\lambda(g)$.

>[!general] Tensorizar por grado 1 conserva la irreducibilidad
>>[!teorema] Teorema
>> Si $\rho$ es irreducible con carácter $\chi$ y $\lambda$ tiene grado $1$, entonces $\rho \otimes \lambda$ es irreducible.
>
>>[!demostracion] Demostración
>> $\lambda(g)$ es una raíz de la unidad, porque $\lambda(g)^{|G|}=\lambda(g^{|G|})=1$, así que $|\lambda(g)|=1$. Luego
>> $$
>> \langle \chi\lambda,\chi\lambda \rangle=\frac{1}{|G|}\sum_g |\chi(g)|^2|\lambda(g)|^2=\langle \chi,\chi \rangle=1.
>> $$

Así, las representaciones de grado $1$ se pueden usar para mover las irreducibles de un lugar a otro. A veces el resultado es nuevo, y a veces es la misma: en $S_3$, la de grado $2$ por la del signo tiene carácter $2·1$, $0·(-1)$, $-1·1$, que es otra vez el de grado $2$.

Que sean equivalentes no quiere decir que las matrices sean iguales. Con las matrices del triángulo de [[Definición de representación]], la representación $\rho \otimes \mathrm{sgn}$ manda $r$ en $\rho(r)$, porque $r$ es par, y $s$ en $-\rho(s)=\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}$, que no es $\rho(s)$. La matriz $P$ que las traduce es la rotación en $90^\circ$, $P=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$: conmuta con $\rho(r)$, porque dos rotaciones del plano conmutan, y $P\rho(s)P^{-1}=-\rho(s)$, porque girar en $90^\circ$ cambia el eje horizontal de la reflexión por el vertical. Así, $P\rho(g)P^{-1}=\mathrm{sgn}(g)\rho(g)$ para $g=r$ y $g=s$, y por lo tanto para todo $g$, porque $r$ y $s$ generan $D_3$.

## Descomponer un producto

**En $S_3$.** Sea $\chi_3$ el carácter de grado $2$, que vale $2$, $0$ y $-1$ en la identidad, las transposiciones y los $3$-ciclos. Entonces $\chi_3^2$ vale $4$, $0$ y $1$, y
$$
\langle \chi_3^2,\chi_{\mathrm{triv}} \rangle=\tfrac{1}{6}(4+0+2)=1,\quad \langle \chi_3^2,\chi_{\mathrm{sgn}} \rangle=\tfrac{1}{6}(4+0+2)=1,\quad \langle \chi_3^2,\chi_3 \rangle=\tfrac{1}{6}(8+0-2)=1.
$$
Así, $\rho_3 \otimes \rho_3$ es la suma de las tres irreducibles de $S_3$, una vez cada una. Los grados lo confirman: $4=1+1+2$.

**En $D_4$.** En la tabla de [[Tablas de caracteres]], el carácter $\chi_5$ de grado $2$ vale $2$, $-2$, $0$, $0$, $0$. Su cuadrado vale $4$, $4$, $0$, $0$, $0$, que es la suma de los cuatro caracteres de grado $1$: los cuatro valen $1$ en $e$ y en $r^2$, y en cada una de las otras tres clases, dos valen $1$ y dos valen $-1$. Así, $\rho_5 \otimes \rho_5$ es la suma de las cuatro representaciones de grado $1$.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $\begin{pmatrix}0&1\\1&0\end{pmatrix} \otimes \begin{pmatrix}a&b\\c&d\end{pmatrix}$ y comprueba la regla de la traza.
>>[!demostracion]- Solución
>> $$
>> \begin{pmatrix}0&0&a&b\\0&0&c&d\\a&b&0&0\\c&d&0&0\end{pmatrix}.
>> $$
>> Su traza es $0$, y $\mathrm{tr}\begin{pmatrix}0&1\\1&0\end{pmatrix}\cdot(a+d)=0\cdot(a+d)=0$.

>[!ejercicio] Ejercicio
> En $D_5$, con la tabla de [[Representaciones de los grupos diedrales]], descompón $\rho_1 \otimes \rho_1$ usando $\varphi^2=\varphi+1$.
>>[!demostracion]- Solución
>> $\chi_1^2$ vale $4$, $(\varphi-1)^2=\varphi^2-2\varphi+1=2-\varphi$, $\varphi^2=\varphi+1$ y $0$ en $e$, $r$, $r^2$ y $s$. Comparando con la tabla, $\chi_{\mathrm{triv}}+\chi_{\mathrm{sgn}}+\chi_2$ vale $1+1+2=4$, $1+1-\varphi=2-\varphi$, $1+1+\varphi-1=\varphi+1$ y $1-1+0=0$. Son iguales, así que $\rho_1 \otimes \rho_1$ es la suma de la trivial, la del signo y $\rho_2$.

>[!ejercicio] Ejercicio
> Demuestra que si $\lambda$ y $\mu$ tienen grado $1$, entonces $\lambda \otimes \mu$ tiene grado $1$, y que con este producto las representaciones de grado $1$ forman un grupo.
>>[!demostracion]- Solución
>> El grado de $\lambda \otimes \mu$ es $1·1=1$, y su valor en $g$ es $\lambda(g)\mu(g)$. El producto es asociativo y conmutativo, la trivial es el neutro, y el inverso de $\lambda$ es $g \mapsto \lambda(g)^{-1}=\overline{\lambda(g)}$, que también es un homomorfismo. Para un grupo abeliano, este es el grupo dual de [[El grupo dual]].
