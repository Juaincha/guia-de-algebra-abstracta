---
description: "El teorema de estructura de los módulos finitamente generados sobre un dominio euclidiano: todo módulo así es una suma directa de una parte libre R^r y de cíclicos R/(d_i) con d_1 | d_2 | ..., demostrado con la forma normal de Smith."
---
Este es el resultado central de la sección. Dice que, sobre un dominio euclidiano como $\mathbb{Z}$ o $K[x]$, todo módulo finitamente generado se arma con piezas muy simples: copias de $R$ y cocientes $R/\langle d \rangle$. La demostración junta todo lo anterior: la presentación de [[Sumas directas y módulos libres]] y la [[Forma normal de Smith]]. En todo el artículo, $R$ es un dominio euclidiano.

## Los submódulos de R^n

>[!general] Los submódulos de R^n son finitamente generados
>>[!teorema] Teorema
>> Todo submódulo $N$ de $R^n$ está generado por a lo más $n$ elementos.
>
>>[!demostracion] Demostración
>> Por inducción sobre $n$. Si $n=1$, los submódulos de $R$ son sus ideales, que son principales porque **todo dominio euclidiano es un DIP**, de [[Dominios de ideales principales]]. Sea $n>1$, y sea $\pi: R^n \to R$ la última coordenada. Su imagen $\pi(N)$ es un ideal, así que $\pi(N)=\langle a \rangle$; sea $v \in N$ con $\pi(v)=a$. El núcleo $N'=N \cap (R^{n-1} \times \{0\})$ es un submódulo de una copia de $R^{n-1}$, así que, por la hipótesis de inducción, está generado por $n-1$ elementos $w_1,\dots,w_{n-1}$. Sea $u \in N$. Como $\pi(u)=ca$ para algún $c$, el elemento $u-cv$ está en $N'$, así que $u=cv+\sum r_iw_i$. Luego $N=\langle v,w_1,\dots,w_{n-1} \rangle$.

## El teorema

>[!general] Teorema de estructura
>>[!teorema] Teorema
>> Sea $M$ un $R$-módulo finitamente generado. Luego existen $r \geq 0$ y elementos $d_1,\dots,d_k \in R$, distintos de $0$, no unidades y con $d_1 \mid d_2 \mid \cdots \mid d_k$, tales que
>>
>> $$
>> M \cong R^r \oplus R/\langle d_1 \rangle \oplus \cdots \oplus R/\langle d_k \rangle.
>> $$
>
>>[!demostracion] Demostración
>> Por la **presentación de un módulo finitamente generado**, $M \cong R^n/N$, donde $N$ es un submódulo de $R^n$. Por el teorema anterior, $N=\langle v_1,\dots,v_m \rangle$. Sea $A$ la matriz de $n \times m$ cuyas columnas son los $v_j$. Por la **forma normal de Smith**, $PAQ=D=\mathrm{diag}(d_1,\dots,d_s,0,\dots)$ con $P,Q$ invertibles y $d_1 \mid \cdots \mid d_s$.
>>
>> _Las columnas de $AQ$ también generan $N$._ Cada columna de $AQ$ es una combinación de las columnas de $A$, así que está en $N$, y como $A=(AQ)Q^{-1}$, cada $v_j$ es combinación de las columnas de $AQ$.
>>
>> _Cambio de base._ Como $P$ es invertible, $\varphi(v)=Pv$ es un isomorfismo de $R^n$ en sí mismo, que manda $N$ en el submódulo generado por las columnas de $PAQ=D$, es decir, $\varphi(N)=\langle d_1e_1,\dots,d_se_s \rangle$. Luego
>>
>> $$
>> M \cong R^n/N \cong R^n/\langle d_1e_1,\dots,d_se_s \rangle.
>> $$
>>
>> _El cociente._ La función $R^n \to R/\langle d_1 \rangle \oplus \cdots \oplus R/\langle d_s \rangle \oplus R^{n-s}$, que manda $(x_1,\dots,x_n)$ en $(x_1+\langle d_1 \rangle,\dots,x_s+\langle d_s \rangle,x_{s+1},\dots,x_n)$, es un homomorfismo sobreyectivo con núcleo $\langle d_1e_1,\dots,d_se_s \rangle$. Por el **primer teorema de isomorfía para módulos**, el cociente es isomorfo a esa suma directa. Por último, si algún $d_i$ es una unidad, $R/\langle d_i \rangle=\{0\}$ y se puede quitar, y como los $d_i$ se dividen sucesivamente, los que son unidades son los primeros. Llamando $r=n-s$, queda la forma del teorema.

En palabras, la demostración hace dos cambios a la vez. Las operaciones de columnas, la matriz $Q$, cambian los generadores de $N$ por otros que generan lo mismo. Las operaciones de filas, la matriz $P$, cambian la base de $R^n$. Se sigue hasta que los generadores de $N$ son múltiplos de los vectores de la base, $d_1e_1,\dots,d_se_s$, y en esa situación el cociente se lee coordenada por coordenada, como en la figura de [[Submódulos y cocientes de módulos]].

Se puede demostrar que $r$ y los $d_i$, salvo unidades, quedan determinados por $M$. El número $r$ es el **rango** de $M$, y los $d_i$ son sus **factores invariantes**.

## La parte libre y la torsión

Cada sumando $R/\langle d_i \rangle$ es de torsión, porque $d_i$ lo anula, y $R^r$ es libre de torsión. Esto da una descripción sin elegir bases:

>[!general] Libre más torsión
>>[!teorema] Teorema
>> Sea $M$ finitamente generado y sea $T(M)$ el submódulo de sus elementos de torsión. Luego $T(M) \cong R/\langle d_1 \rangle \oplus \cdots \oplus R/\langle d_k \rangle$ y $M/T(M) \cong R^r$. En particular, un módulo finitamente generado sin torsión es libre.
>
>>[!demostracion] Demostración
>> En $R^r \oplus R/\langle d_1 \rangle \oplus \cdots$, un elemento $(v,x_1,\dots,x_k)$ es de torsión si y solo si $v=0$: si $cv=0$ con $c \neq 0$, entonces $v=0$, porque $R$ es un dominio; y si $v=0$, el producto $d_1\cdots d_k$ anula al elemento. Luego la torsión es la suma de los cíclicos, y el cociente por ella es $R^r$.

## Un ejemplo

Sea $M=\mathbb{Z}^2/N$ con $N=\langle (2,-1),(1,2) \rangle$. La matriz con esas columnas es $\begin{pmatrix} 2 & 1 \\ -1 & 2 \end{pmatrix}$, cuya forma normal de Smith es $\mathrm{diag}(1,5)$, por un ejercicio de [[Forma normal de Smith]]. Luego $M \cong \mathbb{Z}/\langle 1 \rangle \oplus \mathbb{Z}/\langle 5 \rangle \cong \mathbb{Z}_5$.

![[modulos-red-cociente-z5.svg|La cuadrícula de puntos enteros del plano con los puntos del submódulo generado por 2 menos 1 y 1 2 marcados en naranjo; un cuadrado inclinado de área 5 con vértices en esos puntos contiene exactamente cinco puntos enteros, uno de cada clase|440]]

*Los puntos de $N$, en naranjo, forman una red de cuadrados inclinados de área $5$. Cada cuadrado contiene un representante de cada una de las $5$ clases de $\mathbb{Z}^2/N$, que en la figura tienen colores distintos.*

## Un ejemplo con parte libre

Cuando hay menos relaciones que generadores, aparece una parte libre. Sea $M=\mathbb{Z}^3/N$ con $N=\langle (2,0,0),(0,4,6) \rangle$. La matriz con esas columnas es de $3 \times 2$:

$$
\begin{pmatrix} 2 & 0 \\ 0 & 4 \\ 0 & 6 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & 4 \\ 0 & 2 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & 0 \\ 0 & 2 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & 2 \\ 0 & 0 \end{pmatrix},
$$

restando la fila $2$ a la fila $3$, después $2$ veces la fila $3$ a la fila $2$, e intercambiando las filas $2$ y $3$. Aquí $n=3$ y hay $s=2$ factores invariantes, ambos iguales a $2$, así que el rango es $r=3-2=1$ y

$$
M \cong \mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}.
$$

Se puede confirmar mirando las coordenadas por separado. La primera relación solo toca la primera coordenada, que queda módulo $2$ y da un $\mathbb{Z}_2$. Las otras dos coordenadas forman $\mathbb{Z}^2/\langle (4,6) \rangle$, y como $(4,6)=2·(2,3)$ con $(2,3)$ parte de una base de $\mathbb{Z}^2$, por ejemplo junto con $(1,1)$, ese cociente es $\mathbb{Z}_2 \oplus \mathbb{Z}$. En palabras: una relación entre dos generadores "gasta" una dimensión y deja la otra libre, y como la relación es $2$ veces algo, además deja un elemento de orden $2$, la clase de $(0,2,3)$.

## Ejercicios

>[!ejercicio] Ejercicio
> Describe $\mathbb{Z}^2/\langle(2,4),(6,8)\rangle$.
>>[!demostracion]- Solución
>> La matriz con esas columnas es $\begin{pmatrix} 2 & 6 \\ 4 & 8 \end{pmatrix}$, que es la traspuesta de la del ejemplo de [[Forma normal de Smith]]; con las mismas operaciones, cambiando filas por columnas, su forma normal es $\mathrm{diag}(2,4)$. Luego el cociente es $\mathbb{Z}_2 \oplus \mathbb{Z}_4$, que tiene $8$ elementos.

>[!ejercicio] Ejercicio
> Demuestra que un submódulo de $R^n$ es libre de rango a lo más $n$.
>>[!demostracion]- Solución
>> En la demostración del teorema, $N$ es isomorfo, mediante $\varphi$, a $\langle d_1e_1,\dots,d_se_s \rangle$, y los $d_ie_i$ son linealmente independientes, porque $\sum c_id_ie_i=0$ da $c_id_i=0$ y, como $d_i \neq 0$ y $R$ es un dominio, $c_i=0$. Luego $N$ es libre con una base de $s \leq n$ elementos.

>[!ejercicio] Ejercicio
> ¿Es $\mathbb{Z}_4$ isomorfo a $\mathbb{Z}_2 \oplus \mathbb{Z}_2$? Explícalo con factores invariantes.
>>[!demostracion]- Solución
>> No. $\mathbb{Z}_4$ tiene el factor invariante $4$, y $\mathbb{Z}_2 \oplus \mathbb{Z}_2$ tiene los factores invariantes $2,2$. Directamente, $\mathbb{Z}_4$ tiene un elemento de orden $4$ y en $\mathbb{Z}_2 \oplus \mathbb{Z}_2$ todo elemento cumple $2x=0$.
