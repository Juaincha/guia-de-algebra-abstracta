---
description: "Cómo calcular los factores invariantes de una matriz cuadrada: el módulo de un operador es el cociente por las columnas de xI - A, así que basta la forma normal de Smith de xI - A. De ahí salen el polinomio característico, el teorema de Cayley-Hamilton y un criterio para saber si dos matrices son semejantes."
---
En [[Matrices y formas canónicas]] vimos que un operador $T$ de un espacio $V$ de dimensión $n$ convierte a $V$ en un $K[x]$-módulo $V_T$, y que el teorema de estructura lo parte en sumandos $K[x]/\langle d_i \rangle$. Los polinomios $d_1 \mid \cdots \mid d_k$, los factores invariantes, determinan la forma canónica racional. Pero falta algo práctico: dada una matriz concreta, ¿cómo se calculan? En este artículo vemos que basta aplicar la [[Forma normal de Smith]] a una sola matriz, $xI-A$, con entradas en $K[x]$. En todo el artículo, $A=(a_{ij})$ es la matriz de $T$ en una base $v_1,\dots,v_n$, es decir, $T(v_j)=\sum_i a_{ij}v_i$.

## El módulo de un operador como cociente

En el [[Teorema de estructura de módulos]], todo módulo finitamente generado se escribe como $R^n/N$, y los factores invariantes salen de la forma de Smith de una matriz cuyas columnas generan $N$. Para $V_T$ hay una elección natural. Como $x·v_j=T(v_j)=\sum_i a_{ij}v_i$, los elementos $x\,e_j-\sum_i a_{ij}e_i$ de $K[x]^n$, que son las columnas de $xI-A$, describen exactamente cómo actúa $x$ sobre la base: son la "tabla de multiplicar por $x$". El teorema siguiente dice que esas relaciones bastan.

>[!general] Presentación del módulo de un operador
>>[!teorema] Teorema
>> Sea $N \subseteq K[x]^n$ el submódulo generado por las columnas de la matriz $xI-A$, que tiene entradas en $K[x]$. Luego $V_T \cong K[x]^n/N$ como $K[x]$-módulos.
>
>>[!demostracion] Demostración
>> Sea $\varphi: K[x]^n \to V_T$ dado por $\varphi(f_1,\dots,f_n)=f_1(T)v_1+\cdots+f_n(T)v_n$. Es un homomorfismo de $K[x]$-módulos, porque multiplicar por $x$ antes es aplicar $T$ después. Es sobreyectivo, porque ya los vectores constantes dan todas las combinaciones de la base.
>>
>> _$N$ está en el núcleo._ La columna $j$ de $xI-A$ es $x\,e_j-\sum_i a_{ij}e_i$, y $\varphi$ la manda en $T(v_j)-\sum_i a_{ij}v_i=0$.
>>
>> _Todo elemento es una constante módulo $N$._ Como $x\,e_j \equiv \sum_i a_{ij}e_i$ módulo $N$, multiplicar por $x$ un vector de constantes da, módulo $N$, otro vector de constantes. Repitiendo, cada $x^m e_j$ es congruente a un vector de constantes, y por lo tanto todo $w \in K[x]^n$ es $w=u+c$ con $u \in N$ y $c \in K^n$.
>>
>> _El núcleo es $N$._ Si $\varphi(w)=0$, con $w=u+c$ como antes, entonces $\varphi(c)=\varphi(w)-\varphi(u)=0$. Pero $\varphi(c)=c_1v_1+\cdots+c_nv_n$, y como los $v_i$ son una base, $c=0$. Luego $w=u \in N$. Por el **primer teorema de isomorfía para módulos**, $V_T \cong K[x]^n/N$.

Así, la receta es:

>[!general] Cálculo de los factores invariantes
>>[!teorema] Teorema
>> La forma normal de Smith de $xI-A$ sobre $K[x]$ es $\mathrm{diag}(1,\dots,1,d_1,\dots,d_k)$, con $d_1 \mid \cdots \mid d_k$ mónicos de grado al menos $1$, y los $d_i$ son los factores invariantes de $T$.
>
>>[!demostracion] Demostración
>> Por el teorema anterior y la demostración del **teorema de estructura**, $V_T$ es la suma de los $K[x]/\langle e_i \rangle$, donde $e_i$ recorre la diagonal de la forma de Smith. Ningún $e_i$ es $0$: si lo fuera, $V_T$ tendría un sumando $K[x]$, que tiene dimensión infinita sobre $K$. Multiplicando filas por constantes, cada $e_i$ se puede tomar mónico. Los que son constantes son $1$ y dan sumandos $\{0\}$, y los demás son los factores invariantes.

En el caso más simple, $n=1$ y $A=(a)$, la matriz $xI-A$ es $(x-a)$, y el teorema dice que $V_T \cong K[x]/\langle x-a \rangle$. Es correcto: $T$ es multiplicar por $a$, y en $K[x]/\langle x-a \rangle$ la clase de $x$ es la de $a$, así que multiplicar por $x$ es multiplicar por $a$.

## El polinomio característico y Cayley-Hamilton

El **polinomio característico** de $A$ es $\chi_A(x)=\det(xI-A)$, el determinante de una matriz con entradas en $K[x]$, que se calcula con la misma fórmula que sobre $\mathbb{R}$. Es mónico de grado $n$, y sus raíces son los valores propios de $A$.

Las operaciones elementales cambian el determinante de forma controlada: intercambiar dos filas lo cambia de signo, multiplicar una fila por una constante $c \neq 0$ lo multiplica por $c$, y sumar a una fila un múltiplo de otra no lo cambia. Así, el determinante de la forma de Smith es $\chi_A$ multiplicado por una constante distinta de cero, y como ambos son mónicos:

>[!general] El polinomio característico es el producto de los factores invariantes
>>[!teorema] Teorema
>> $\chi_A=d_1\,d_2\cdots d_k$. En particular, $\deg d_1+\cdots+\deg d_k=n$.

En [[Matrices y formas canónicas]] vimos que el último factor invariante $d_k$ es el polinomio mínimo de $T$, el mónico de menor grado con $d_k(T)=0$. Como $d_k$ divide al producto $\chi_A$, se obtiene uno de los teoremas más conocidos del álgebra lineal:

>[!general] Teorema de Cayley-Hamilton
>>[!teorema] Teorema
>> Toda matriz cuadrada es raíz de su polinomio característico: $\chi_A(A)=0$.
>
>>[!demostracion] Demostración
>> $\chi_A=d_k·g$ con $g=d_1\cdots d_{k-1}$, así que $\chi_A(A)=d_k(A)\,g(A)=0·g(A)=0$.

El teorema dice además algo más fino: el polinomio mínimo divide al característico, y ambos tienen las mismas raíces, porque cada $d_i$ divide a $d_k$.

## Un ejemplo completo

Sea $A$ la matriz de $3 \times 3$ con todas sus entradas iguales a $1$. Entonces

$$
xI-A=\begin{pmatrix} x-1 & -1 & -1 \\ -1 & x-1 & -1 \\ -1 & -1 & x-1 \end{pmatrix}.
$$

Llevémosla a la forma de Smith, buscando primero un $\pm 1$ para la esquina.
1. Intercambiamos las filas $1$ y $2$, y multiplicamos la nueva fila $1$ por $-1$: la primera fila queda $(1,\ 1-x,\ 1)$.
2. Restamos $(x-1)$ veces la fila $1$ a la fila $2$, y sumamos la fila $1$ a la fila $3$. La primera columna queda $(1,0,0)$, y las filas $2$ y $3$ quedan $(0,\ x^2-2x,\ -x)$ y $(0,\ -x,\ x)$.
3. Con operaciones de columnas, la primera fila queda $(1,0,0)$, y queda el bloque $\begin{pmatrix} x^2-2x & -x \\ -x & x \end{pmatrix}$.
4. Sumamos la fila $3$ a la fila $2$, que da $(x^2-3x,\ 0)$, y después sumamos la columna $3$ a la columna $2$, que da $\begin{pmatrix} x^2-3x & 0 \\ 0 & x \end{pmatrix}$.
5. Intercambiando, la forma de Smith es $\mathrm{diag}(1,\ x,\ x^2-3x)$, y efectivamente $x \mid x(x-3)$.

Los factores invariantes son $d_1=x$ y $d_2=x(x-3)$. De aquí sale todo:
- **Polinomio característico:** $\chi_A=x·x(x-3)=x^3-3x^2$.
- **Polinomio mínimo:** $x^2-3x$, es decir, $A^2=3A$, que se comprueba directamente: cada entrada de $A^2$ es $1+1+1=3$.
- **Forma canónica racional:** los bloques $C(x)=(0)$ y $C(x^2-3x)=\begin{pmatrix} 0 & 0 \\ 1 & 3 \end{pmatrix}$.
- **Forma de Jordan:** como el polinomio mínimo $x(x-3)$ no tiene raíces repetidas, $A$ es diagonalizable, semejante a $\mathrm{diag}(0,0,3)$.

## Matrices semejantes

Dos matrices $A$ y $B$ son semejantes si y solo si representan el mismo operador en bases distintas, y en ese caso sus módulos son isomorfos. Como los factores invariantes de un módulo son únicos, por lo que afirma el **teorema de estructura**:

>[!general] Criterio de semejanza
>>[!teorema] Teorema
>> Dos matrices $A,B \in K^{n \times n}$ son semejantes si y solo si $xI-A$ y $xI-B$ tienen la misma forma normal de Smith.

Por ejemplo, $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ e $I$ tienen el mismo polinomio característico, $(x-1)^2$, pero no son semejantes: los factores invariantes de la primera son solo $(x-1)^2$, y los de $I$ son $x-1$ y $x-1$. El polinomio característico no basta para decidir semejanza; los factores invariantes sí.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula la forma de Smith de $xI-A$ con $A=\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$.
>>[!demostracion]- Solución
>> $xI-A=\begin{pmatrix} x-2 & -1 \\ 0 & x-2 \end{pmatrix}$. Intercambiando columnas y multiplicando por $-1$ la primera, la esquina es $1$: $\begin{pmatrix} 1 & x-2 \\ 2-x & 0 \end{pmatrix}$. Sumando $(x-2)$ veces la fila $1$ a la fila $2$ y restando $(x-2)$ veces la columna $1$ a la columna $2$ queda $\mathrm{diag}(1,(x-2)^2)$. Hay un solo factor invariante, $(x-2)^2$.

>[!ejercicio] Ejercicio
> Usa el teorema de Cayley-Hamilton para calcular la inversa de $A=\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ sin resolver sistemas.
>>[!demostracion]- Solución
>> $\chi_A=x^2-3x+1$, porque la traza es $3$ y el determinante es $1$. Por Cayley-Hamilton, $A^2-3A+I=0$, es decir, $A(3I-A)=I$. Luego $A^{-1}=3I-A=\begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$.

>[!ejercicio] Ejercicio
> Demuestra que una matriz de $n \times n$ es semejante a su forma canónica racional, y deduce que $A$ y su traspuesta $A^t$ son semejantes.
>>[!demostracion]- Solución
>> La primera parte es la **forma canónica racional** de [[Matrices y formas canónicas]]. Para la segunda, $xI-A^t=(xI-A)^t$, y trasponer cambia operaciones de filas por operaciones de columnas, así que $xI-A$ y su traspuesta tienen la misma forma de Smith, que es diagonal y por lo tanto igual a su traspuesta. Por el **criterio de semejanza**, $A$ y $A^t$ son semejantes.
