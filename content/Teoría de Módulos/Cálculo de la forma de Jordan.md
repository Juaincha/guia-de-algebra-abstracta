---
description: "Cómo encontrar la forma de Jordan de una matriz en la práctica: desde los factores invariantes, o contando dimensiones de núcleos de (A - λI)^k, que dicen cuántos bloques hay de cada tamaño. Incluye cómo construir una base de Jordan con cadenas, y las potencias de un bloque de Jordan."
---
El teorema de la **forma de Jordan**, de [[Matrices y formas canónicas]], dice que sobre $\mathbb{C}$ toda matriz es semejante a una matriz diagonal por bloques de Jordan $J_e(\lambda)$, pero no dice cuáles bloques ni cómo encontrar la base. En este artículo vemos dos maneras de saber qué bloques aparecen, una con los factores invariantes de [[Factores invariantes de una matriz]] y otra solo con rangos de matrices, y cómo construir una base de Jordan. En todo el artículo, $A$ es una matriz de $n \times n$ sobre $\mathbb{C}$; los valores propios y el polinomio característico se presentan desde cero en [[Determinantes]].

## Desde los factores invariantes

En [[Matrices y formas canónicas]], cada factor invariante $d_i$ se parte, por el **teorema chino para polinomios**, según sus raíces: si $d_i=(x-\lambda_1)^{e_1}\cdots(x-\lambda_s)^{e_s}$, aporta los bloques $J_{e_1}(\lambda_1),\dots,J_{e_s}(\lambda_s)$. Las potencias $(x-\lambda)^e$ que aparecen se llaman **divisores elementales** de $A$.

Por ejemplo, si los factores invariantes son $x-2$ y $(x-2)^2(x+1)$, los divisores elementales son $x-2$, $(x-2)^2$ y $x+1$, y la forma de Jordan es

$$
J_1(2) \oplus J_2(2) \oplus J_1(-1)=\begin{pmatrix} 2 & & & \\ & 2 & 1 & \\ & & 2 & \\ & & & -1 \end{pmatrix}.
$$

Este método es completo, pero obliga a calcular una forma de Smith con polinomios. Hay otro que solo usa rangos de matrices numéricas.

## Contando núcleos

La idea se ve en un solo bloque. Sea $N=J_e(\lambda)-\lambda I$, que tiene unos justo arriba de la diagonal y ceros en el resto. En la base $w_1,\dots,w_e$ del bloque, $N$ manda $w_j$ en $w_{j-1}$ y $w_1$ en $0$: es la cadena $w_e \mapsto w_{e-1} \mapsto \cdots \mapsto w_1 \mapsto 0$. Aplicar $N^k$ baja $k$ pasos, así que $N^k$ manda a $0$ exactamente los $k$ primeros vectores de la cadena, o todos si la cadena es más corta:

$$
\dim \ker N^k=\min(k,e).
$$

En cambio, para un bloque $J_e(\mu)$ con $\mu \neq \lambda$, la matriz $J_e(\mu)-\lambda I$ es triangular con $\mu-\lambda \neq 0$ en la diagonal, así que es invertible y su núcleo es $\{0\}$, igual que el de todas sus potencias.

>[!general] Cantidad de bloques de cada tamaño
>>[!teorema] Teorema
>> Sea $\lambda$ un valor propio de $A$, y sea $r_k=\dim\ker(A-\lambda I)^k$, con $r_0=0$. Para cada $k \geq 1$, la cantidad de bloques de Jordan de $A$ con valor $\lambda$ y tamaño al menos $k$ es $r_k-r_{k-1}$.
>
>>[!demostracion] Demostración
>> Si $B=PAP^{-1}$, entonces $(B-\lambda I)^k=P(A-\lambda I)^kP^{-1}$, y $v \mapsto Pv$ manda el núcleo de una en el de la otra, así que $r_k$ no cambia al reemplazar $A$ por su forma de Jordan $J$. En $J$, la matriz $(J-\lambda I)^k$ es diagonal por bloques, y su núcleo es la suma de los núcleos de cada bloque. Por lo anterior,
>>
>> $$
>> r_k=\sum_{\text{bloques } J_e(\lambda)} \min(k,e).
>> $$
>>
>> Al pasar de $k-1$ a $k$, el término $\min(k,e)$ sube en $1$ si $e \geq k$ y no cambia si $e<k$. Luego $r_k-r_{k-1}$ es la cantidad de bloques con $e \geq k$.

Una forma cómoda de ordenar la cuenta es un diagrama de puntos, con una columna por bloque y una fila por cada valor de $k$. La fila $k$ tiene $r_k-r_{k-1}$ puntos, y cada columna, leída de abajo hacia arriba, es una cadena de vectores que $A-\lambda I$ baja un paso a la vez.

![[modulos-cadenas-jordan.svg|Cuatro columnas de puntos de alturas 3, 2, 2 y 1, una por bloque de Jordan; flechas hacia abajo marcadas A menos lambda I unen los puntos de cada columna y la última flecha de cada una llega a 0; a la izquierda, cada fila indica cuántos puntos tiene: r1 igual 4, r2 menos r1 igual 3, r3 menos r2 igual 1|560]]

*Bloques de tamaños $3$, $2$, $2$ y $1$ para un mismo $\lambda$. La fila $k$ tiene $r_k-r_{k-1}$ puntos, que son los bloques de tamaño al menos $k$. Aquí $r_1=4$, $r_2=7$ y $r_3=8$.*

## Un ejemplo con su base

Sea

$$
B=\begin{pmatrix} 1 & 1 & 0 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}.
$$

Es triangular con unos en la diagonal, así que su único valor propio es $1$. La matriz $B-I$ manda $e_2 \mapsto e_1$ y $e_4 \mapsto e_2$, y a $e_1$ y $e_3$ en $0$. Así:
- $B-I$ tiene rango $2$, y $r_1=4-2=2$.
- $(B-I)^2$ manda $e_4 \mapsto e_1$ y lo demás a $0$, así que tiene rango $1$ y $r_2=3$.
- $(B-I)^3=0$, y $r_3=4$.

Las diferencias son $r_1-r_0=2$, $r_2-r_1=1$ y $r_3-r_2=1$: hay dos bloques, uno de tamaño al menos $3$ y otro de tamaño $1$. La forma de Jordan es $J_3(1) \oplus J_1(1)$.

Para la base, se recorren las cadenas desde arriba. Un vector que $(B-I)^2$ no anula es $e_4$, y su cadena es $e_4 \mapsto (B-I)e_4=e_2 \mapsto (B-I)e_2=e_1 \mapsto 0$. Falta un vector propio que no esté en esa cadena, y sirve $e_3$. En la base $e_1,e_2,e_4,e_3$, la matriz de $B$ es

$$
\begin{pmatrix} 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}=J_3(1) \oplus J_1(1).
$$

En general, la base se arma de la misma manera, un valor propio a la vez. Para cada $\lambda$, con $N=A-\lambda I$:
1. Se calculan los $r_k$ hasta que dejen de crecer, y con ellos los tamaños de los bloques.
2. Se recorren los niveles desde el más alto. En el nivel $k$, se eligen tantos vectores nuevos como bloques de tamaño exactamente $k$ haya, dentro de $\ker N^k$, de modo que ninguna combinación no trivial de ellos y de los vectores de nivel $k$ de las cadenas ya empezadas esté en $\ker N^{k-1}$.
3. Cada vector nuevo $v$ empieza una cadena $v,\ Nv,\ N^2v,\dots,N^{k-1}v$, cuyo último vector es propio.

Se puede demostrar que las cadenas de todos los valores propios, juntas, forman una base, y que en ella, ordenando cada cadena desde el vector propio hacia arriba, la matriz es la forma de Jordan. En el ejemplo, el nivel $3$ dio $e_4$, el nivel $2$ no necesitó vectores nuevos, porque no hay bloques de tamaño exactamente $2$, y el nivel $1$ dio $e_3$, que no es combinación de $e_1$, el vector de nivel $1$ de la cadena ya empezada.

## Potencias de un bloque de Jordan

Una razón para buscar la forma de Jordan es calcular potencias. Si $A=PJP^{-1}$, entonces $A^m=PJ^mP^{-1}$, y las potencias de $J$ se calculan bloque por bloque. En un bloque, $J_e(\lambda)=\lambda I+N$ con $N^e=0$, y como $\lambda I$ y $N$ conmutan, vale el binomio:

$$
J_e(\lambda)^m=\sum_{j=0}^{e-1}\binom{m}{j}\lambda^{m-j}N^j.
$$

Para $e=2$, esto es $J_2(\lambda)^m=\begin{pmatrix} \lambda^m & m\lambda^{m-1} \\ 0 & \lambda^m \end{pmatrix}$. El factor $m$ explica un fenómeno de las recurrencias. La sucesión $a_{m+2}=4a_{m+1}-4a_m$ cumple

$$
\begin{pmatrix} a_{m+1} \\ a_{m+2} \end{pmatrix}=\begin{pmatrix} 0 & 1 \\ -4 & 4 \end{pmatrix}\begin{pmatrix} a_m \\ a_{m+1} \end{pmatrix},
$$

y la matriz tiene polinomio característico $x^2-4x+4=(x-2)^2$. No es $2I$, así que no es diagonalizable, y su forma de Jordan es $J_2(2)$. Por la fórmula de las potencias, $a_m$ es una combinación de $2^m$ y $m\,2^{m-1}$, es decir, $a_m=(c+dm)\,2^m$. Por ejemplo, con $a_0=1$ y $a_1=4$, se obtiene $a_m=(1+m)\,2^m$: $a_2=12=4·4-4·1$.

## Ejercicios

>[!ejercicio] Ejercicio
> Una matriz $A$ de $6 \times 6$ tiene un solo valor propio $\lambda$, con $r_1=3$, $r_2=5$ y $r_3=6$. ¿Cuál es su forma de Jordan?
>>[!demostracion]- Solución
>> Las diferencias son $3$, $2$ y $1$: hay $3$ bloques, $2$ de tamaño al menos $2$ y $1$ de tamaño al menos $3$. Los tamaños son $3$, $2$ y $1$, y la forma es $J_3(\lambda) \oplus J_2(\lambda) \oplus J_1(\lambda)$.

>[!ejercicio] Ejercicio
> Demuestra que una matriz es diagonalizable si y solo si $r_1=r_2$ para cada valor propio.
>>[!demostracion]- Solución
>> $A$ es diagonalizable si y solo si todos sus bloques tienen tamaño $1$, es decir, si para cada $\lambda$ no hay bloques de tamaño al menos $2$. Por la **cantidad de bloques de cada tamaño**, eso es $r_2-r_1=0$.

>[!ejercicio] Ejercicio
> Encuentra la forma de Jordan de $A=\begin{pmatrix} 3 & 1 \\ -1 & 1 \end{pmatrix}$ y una base de Jordan.
>>[!demostracion]- Solución
>> $\chi_A=(x-3)(x-1)+1=x^2-4x+4=(x-2)^2$. La matriz $A-2I=\begin{pmatrix} 1 & 1 \\ -1 & -1 \end{pmatrix}$ no es $0$ y tiene rango $1$, así que $r_1=1$, hay un solo bloque, y la forma es $J_2(2)$. Para la base, $e_1$ no está en el núcleo de $A-2I$, y su cadena es $e_1 \mapsto (A-2I)e_1=(1,-1) \mapsto 0$. En la base $w_1=(1,-1)$, $w_2=e_1$, la matriz es $J_2(2)$.
