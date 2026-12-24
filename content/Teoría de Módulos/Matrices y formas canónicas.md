---
description: "Cómo un operador lineal convierte a un espacio vectorial en un K[x]-módulo, y cómo el teorema de estructura da la forma canónica racional de una matriz y, sobre C, la forma de Jordan."
---
En [[Definición de módulo]] vimos que un operador lineal $T: V \to V$ convierte al espacio $V$ en un $K[x]$-módulo, con $x$ actuando como $T$. Como $K[x]$ es un dominio euclidiano, el [[Teorema de estructura de módulos]] se aplica, y lo que dice, traducido a matrices, es que todo operador tiene una base donde su matriz es muy simple. Esa es la teoría de las formas canónicas del álgebra lineal, que sale aquí como un caso particular. En todo el artículo, $K$ es un cuerpo, $V$ es un espacio vectorial sobre $K$ de dimensión $n$, y $T: V \to V$ es lineal.

## El módulo de un operador

Sea $V_T$ el $K[x]$-módulo con $f·v=f(T)(v)$. Es finitamente generado, porque una base de $V$ lo genera incluso usando solo constantes. Además, es de torsión:

>[!general] El módulo de un operador es de torsión
>>[!teorema] Teorema
>> Existe un polinomio $g \neq 0$ con $g(T)=0$. En particular, todo $v \in V_T$ es de torsión.
>
>>[!demostracion] Demostración
>> Las funciones lineales de $V$ en $V$ forman un espacio vectorial de dimensión $n^2$, porque cada una queda determinada por su matriz. Luego las $n^2+1$ funciones $I,T,T^2,\dots,T^{n^2}$ son linealmente dependientes, por el **lema del intercambio** de [[Espacios vectoriales sobre un cuerpo]]: $c_0I+c_1T+\cdots+c_{n^2}T^{n^2}=0$ con algún $c_i \neq 0$. Con $g=\sum c_ix^i$, se tiene $g(T)=0$, y $g·v=0$ para todo $v$.

Por el teorema de estructura, sin parte libre:

$$
V_T \cong K[x]/\langle d_1 \rangle \oplus \cdots \oplus K[x]/\langle d_k \rangle,
$$

con $d_1 \mid \cdots \mid d_k$, que podemos tomar mónicos, multiplicando por constantes. Son los **factores invariantes** de $T$. El último, $d_k$, es el **polinomio mínimo** de $T$: el polinomio mónico de menor grado con $d_k(T)=0$. En efecto, $d_k$ anula a cada sumando $K[x]/\langle d_i \rangle$, porque $d_i \mid d_k$, así que $d_k·v=0$ para todo $v$, es decir, $d_k(T)=0$. Y si $f(T)=0$, entonces $f$ anula en particular a la clase de $1$ en el último sumando, $K[x]/\langle d_k \rangle$, es decir, $f·1=f \in \langle d_k \rangle$, así que $d_k \mid f$. Luego $d_k$ divide a todo polinomio que anula a $T$, y es el de menor grado. En [[Factores invariantes de una matriz]] vemos cómo calcularlos a partir de la matriz de $T$.

## La forma canónica racional

Cada sumando es cíclico, y en un módulo cíclico la matriz de $x$ es fácil de escribir.

>[!general] La matriz compañera
>>[!teorema] Teorema
>> Sea $d=x^m+c_{m-1}x^{m-1}+\cdots+c_1x+c_0$. En el $K[x]$-módulo $K[x]/\langle d \rangle$, las clases de $1,x,\dots,x^{m-1}$ son una base sobre $K$, y la matriz de la multiplicación por $x$ en esa base es la **matriz compañera**
>>
>> $$
>> C(d)=\begin{pmatrix} 0 & 0 & \cdots & 0 & -c_0 \\ 1 & 0 & \cdots & 0 & -c_1 \\ 0 & 1 & \cdots & 0 & -c_2 \\ \vdots & & \ddots & & \vdots \\ 0 & 0 & \cdots & 1 & -c_{m-1} \end{pmatrix}.
>> $$
>
>>[!demostracion] Demostración
>> Por la **división con resto**, cada clase tiene un único representante de grado menor que $m$, así que $1,x,\dots,x^{m-1}$ es una base, como en **cuerpo de un polinomio irreducible** de [[Cuerpos finitos]], cuya demostración de la base no usa la irreducibilidad. Multiplicar por $x$ manda $x^j$ en $x^{j+1}$ para $j<m-1$, lo que da los unos bajo la diagonal, y manda $x^{m-1}$ en $x^m=-c_0-c_1x-\cdots-c_{m-1}x^{m-1}$, porque $d=0$ en el cociente, lo que da la última columna.

Juntando las bases de los sumandos, se obtiene:

>[!general] Forma canónica racional
>>[!teorema] Teorema
>> Existe una base de $V$ en la que la matriz de $T$ es la matriz por bloques diagonal con bloques $C(d_1),\dots,C(d_k)$, donde $d_1 \mid \cdots \mid d_k$ son los factores invariantes de $T$.

Como los factores invariantes de un módulo son únicos, dos matrices $A$ y $B$ de $n \times n$ son **semejantes**, es decir, $B=PAP^{-1}$ con $P$ invertible, si y solo si tienen los mismos factores invariantes. La razón es que, por **homomorfismos que conmutan con el operador**, de [[Homomorfismos de módulos]], una matriz invertible $P$ con $PA=BP$ es lo mismo que un isomorfismo entre el $K[x]$-módulo de $A$ y el de $B$, y dos módulos son isomorfos exactamente cuando tienen los mismos factores invariantes.

**Ejemplo.** La rotación $T(a,b)=(-b,a)$ de $\mathbb{R}^2$, cuyo módulo en [[Homomorfismos de módulos]] vimos que es $\mathbb{R}[x]/\langle x^2+1 \rangle$, tiene un solo factor invariante, $x^2+1$, y su forma canónica racional es $C(x^2+1)=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, que es su propia matriz en la base usual.

## La forma de Jordan

Sobre $\mathbb{C}$, todo polinomio se factoriza en factores de grado $1$, por el teorema fundamental del álgebra, y cada sumando se puede partir más.

>[!general] Teorema chino para polinomios
>>[!teorema] Teorema
>> Si $f,g \in K[x]$ no tienen factores comunes de grado al menos $1$, entonces $K[x]/\langle fg \rangle \cong K[x]/\langle f \rangle \oplus K[x]/\langle g \rangle$ como $K[x]$-módulos.
>
>>[!demostracion] Demostración
>> El homomorfismo $h \mapsto (h+\langle f \rangle,h+\langle g \rangle)$ tiene núcleo $\langle f \rangle \cap \langle g \rangle$, que es $\langle fg \rangle$, porque si $f \mid h$ y $g \mid h$, por la factorización única de [[Factorización única]], $fg \mid h$. Para ver que es sobreyectivo, como $\langle f,g \rangle$ es principal y su generador divide a $f$ y a $g$, es una constante, así que $uf+vg=1$ para algunos $u,v$. Dado $(a,b)$, el polinomio $h=a\,vg+b\,uf$ cumple $h \equiv a$ módulo $f$, porque $vg \equiv 1$, y $h \equiv b$ módulo $g$. Por el **primer teorema de isomorfía para módulos**, se tiene el isomorfismo.

Así, si $d_i=(x-\lambda_1)^{e_1}\cdots(x-\lambda_s)^{e_s}$ con los $\lambda_j$ distintos, el sumando $\mathbb{C}[x]/\langle d_i \rangle$ es la suma de los $\mathbb{C}[x]/\langle (x-\lambda_j)^{e_j} \rangle$. En cada uno de ellos, la base $w_1=(x-\lambda)^{e-1},\ w_2=(x-\lambda)^{e-2},\dots,w_e=1$ cumple $x·w_1=\lambda w_1$, porque $(x-\lambda)^e=0$, y $x·w_j=\lambda w_j+w_{j-1}$ para $j \geq 2$, porque $x=\lambda+(x-\lambda)$. La matriz de $x$ en esa base es el **bloque de Jordan**

$$
J_e(\lambda)=\begin{pmatrix} \lambda & 1 & & \\ & \lambda & \ddots & \\ & & \ddots & 1 \\ & & & \lambda \end{pmatrix}.
$$

Un bloque de Jordan describe una cadena de vectores. Por ejemplo, con $A=\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ y $\lambda=2$, sean $w_2=e_2=(0,1)$ y $w_1=(A-2I)w_2=(1,0)$. Entonces $Aw_1=2w_1$, así que $w_1$ es un vector propio, pero $Aw_2=(1,2)=2w_2+w_1$: el vector $w_2$ casi es propio, salvo que $A$ le agrega $w_1$. Aplicar $A-\lambda I$ baja por la cadena $w_2 \mapsto w_1 \mapsto 0$, y un bloque de tamaño $e$ es una cadena de $e$ vectores así. Cuando todas las cadenas tienen largo $1$, todos los vectores de la base son propios y la matriz es diagonal.

>[!general] Forma de Jordan
>>[!teorema] Teorema
>> Todo operador lineal de un espacio de dimensión finita sobre $\mathbb{C}$ tiene una base en la que su matriz es diagonal por bloques, con bloques de Jordan $J_e(\lambda)$, donde los $\lambda$ son los valores propios de $T$.

En [[Cálculo de la forma de Jordan]] vemos cómo encontrar los bloques y la base en la práctica. En particular, $T$ es diagonalizable si y solo si todos los bloques tienen tamaño $1$, es decir, si y solo si el polinomio mínimo $d_k$ no tiene raíces repetidas. Por ejemplo, la rotación tiene polinomio mínimo $x^2+1=(x-i)(x+i)$, así que sobre $\mathbb{C}$ es semejante a $\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $T$ el operador de $\mathbb{C}^2$ con matriz $A=\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$. Demuestra que $V_T \cong \mathbb{C}[x]/\langle (x-2)^2 \rangle$ y que $A$ no es diagonalizable.
>>[!demostracion]- Solución
>> El vector $e_2=(0,1)$ cumple $x·e_2=Ae_2=(1,2)$, que no es múltiplo de $e_2$, así que $e_2$ y $x·e_2$ son una base y $V_T$ es cíclico. El anulador de $e_2$ contiene a $(x-2)^2$, porque $(A-2I)^2=0$, y no a ningún polinomio de grado $1$, porque $x·e_2$ no es múltiplo de $e_2$. Luego $V_T \cong \mathbb{C}[x]/\langle (x-2)^2 \rangle$, con un solo bloque de Jordan de tamaño $2$, y $A$ no es diagonalizable.

>[!ejercicio] Ejercicio
> Escribe la matriz compañera de $x^3-2$ y verifica que su cubo es $2I$.
>>[!demostracion]- Solución
>> Con $c_0=-2$ y $c_1=c_2=0$, $C=\begin{pmatrix} 0 & 0 & 2 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$. Esta matriz manda $e_1 \mapsto e_2 \mapsto e_3 \mapsto 2e_1$, así que $C^3$ manda cada $e_i$ en $2e_i$, es decir, $C^3=2I$, como corresponde a que $x^3=2$ en $\mathbb{Q}[x]/\langle x^3-2 \rangle$.

>[!ejercicio] Ejercicio
> Demuestra que una matriz $A$ de $n \times n$ con $A^2=A$ es diagonalizable sobre cualquier cuerpo.
>>[!demostracion]- Solución
>> El polinomio $x^2-x=x(x-1)$ anula a $T$, así que el polinomio mínimo lo divide: es $x$, $x-1$ o $x(x-1)$, y en todos los casos no tiene raíces repetidas y se factoriza en factores de grado $1$. Por el **teorema chino para polinomios**, cada factor invariante da sumandos $K[x]/\langle x \rangle$ o $K[x]/\langle x-1 \rangle$, de dimensión $1$, en los que $x$ actúa como $0$ o como $1$. Luego en una base adecuada la matriz es diagonal con ceros y unos.
