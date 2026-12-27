---
description: "El carácter de una representación, que es la función que da la traza de cada matriz, por qué las matrices de un grupo finito son diagonalizables con valores propios raíces de la unidad, y las propiedades básicas de los caracteres con los ejemplos de S_3."
---
Una representación de grado $n$ asigna a cada elemento del grupo una matriz de $n \times n$, y eso es mucha información, que además depende de la base. El carácter guarda solo un número por elemento, la traza, que no depende de la base. Lo sorprendente es que ese número alcanza: en [[Relaciones de ortogonalidad]] veremos que el carácter determina la representación. En todo el artículo, $G$ es un grupo finito y las representaciones son sobre $\mathbb{C}$, como en [[Definición de representación]].

## La traza

La **traza** de una matriz cuadrada $A$ es la suma de su diagonal, $\mathrm{tr}(A)=\sum_i A_{ii}$. Cumple $\mathrm{tr}(A+B)=\mathrm{tr}(A)+\mathrm{tr}(B)$ y

$$
\mathrm{tr}(AB)=\sum_i\sum_k A_{ik}B_{ki}=\sum_k\sum_i B_{ki}A_{ik}=\mathrm{tr}(BA).
$$

En particular, $\mathrm{tr}(PAP^{-1})=\mathrm{tr}(AP^{-1}P)=\mathrm{tr}(A)$, así que la traza de una función lineal $V \to V$ no depende de la base en que se escribe. Si $A=PDP^{-1}$ con $D$ diagonal, la traza de $A$ es la de $D$, es decir, la suma de los valores propios de $A$ que aparecen en la diagonal de $D$.

## Las matrices de un grupo finito son diagonalizables

La idea de la demostración se ve con $m=2$. Si $A^2=I$, todo vector se parte en dos pedazos:

$$
v=\frac{v+Av}{2}+\frac{v-Av}{2}.
$$

El primer pedazo cumple $A\frac{v+Av}{2}=\frac{Av+v}{2}$, así que es $0$ o un vector propio de valor propio $1$, y el segundo cumple $A\frac{v-Av}{2}=-\frac{v-Av}{2}$, de valor propio $-1$. Así, los vectores propios generan todo. Los polinomios $\frac{x+1}{2}$ y $\frac{1-x}{2}$ que aparecen valen $1$ en una de las raíces de $x^2-1$ y $0$ en la otra. La demostración general usa polinomios así para las $m$ raíces de $x^m-1$.

>[!general] Diagonalización de un elemento
>>[!teorema] Teorema
>> Sea $A$ una matriz compleja de $n \times n$ con $A^m=I$ para algún $m \geq 1$. Luego $\mathbb{C}^n$ tiene una base de vectores propios de $A$, y sus valores propios son raíces $m$-ésimas de la unidad.
>
>>[!demostracion] Demostración
>> Sean $\zeta_1,\dots,\zeta_m$ las $m$ raíces $m$-ésimas de la unidad, que son distintas, y sea
>>
>> $$
>> L_j(x)=\prod_{i \neq j}\frac{x-\zeta_i}{\zeta_j-\zeta_i}.
>> $$
>>
>> Cada $L_j$ vale $1$ en $\zeta_j$ y $0$ en los demás $\zeta_i$. El polinomio $L_1+\cdots+L_m-1$ tiene grado menor que $m$ y se anula en las $m$ raíces, así que es $0$, por la cantidad de raíces de un polinomio de [[Polinomios sobre un cuerpo]]. Luego $\sum_j L_j(A)=I$, y todo $v$ es $v=\sum_j L_j(A)v$.
>>
>> Además, $(x-\zeta_j)L_j(x)$ es un múltiplo constante de $\prod_i(x-\zeta_i)=x^m-1$, así que $(A-\zeta_jI)L_j(A)v=0$: cada $L_j(A)v$ es $0$ o un vector propio de valor propio $\zeta_j$. Así, los vectores propios de $A$ generan $\mathbb{C}^n$, y por **de un generador se obtiene una base**, de [[Espacios vectoriales sobre un cuerpo]], hay una base formada por ellos. Por último, si $Av=\lambda v$ con $v \neq 0$, entonces $v=A^mv=\lambda^mv$, y $\lambda^m=1$.

Si $\rho$ es una representación y $g$ tiene orden $m$, entonces $\rho(g)^m=\rho(g^m)=I$, y el teorema se aplica a $\rho(g)$.

**Ejemplo.** En la representación del triángulo de [[Definición de representación]], la rotación $\rho(r)$ cumple $\rho(r)^3=I$, así que sus valores propios son raíces cúbicas de la unidad. Sobre $\mathbb{R}$ no tiene vectores propios, porque gira todo vector del plano en $120^\circ$, pero sobre $\mathbb{C}$ sí. Con $\omega=e^{2\pi i/3}=-\frac{1}{2}+\frac{\sqrt{3}}{2}i$,
$$
\rho(r)\begin{pmatrix} 1 \\ -i \end{pmatrix}=\begin{pmatrix} -\tfrac{1}{2}+\tfrac{\sqrt{3}}{2}i \\ \tfrac{\sqrt{3}}{2}+\tfrac{1}{2}i \end{pmatrix}=\omega\begin{pmatrix} 1 \\ -i \end{pmatrix}, \qquad \rho(r)\begin{pmatrix} 1 \\ i \end{pmatrix}=\omega^2\begin{pmatrix} 1 \\ i \end{pmatrix},
$$
donde la segunda cuenta es la primera con todo conjugado, porque $\rho(r)$ tiene entradas reales. En la base $(1,-i)$, $(1,i)$, la rotación es la matriz diagonal con $\omega$ y $\omega^2$, y su traza es $\omega+\omega^2=-1$, la misma que la de $\rho(r)$ en la base original. Por eso conviene trabajar sobre $\mathbb{C}$: ahí toda matriz $\rho(g)$ se diagonaliza.

![[representaciones-valores-propios-rotacion.svg|La circunferencia unitaria del plano complejo con las tres raíces cúbicas de la unidad: 1 en gris, y omega y omega al cuadrado en azul con flechas desde el origen; la suma de esas dos flechas, completada con un paralelogramo punteado, es una flecha naranja que llega a menos 1|420]]

*Los valores propios de $\rho(r)$ son $\omega$ y $\omega^2$, en azul, sobre la circunferencia de radio $1$. Su suma, en naranjo, es $-1$, que es la traza de $\rho(r)$: el carácter suma los valores propios.*

## El carácter

>[!definicion] Definición
> El **carácter** de una representación $\rho: G \to GL(V)$ es la función $\chi_\rho: G \to \mathbb{C}$, $\chi_\rho(g)=\mathrm{tr}\,\rho(g)$.

>[!general] Propiedades de los caracteres
>>[!teorema] Teorema
>> Sea $\chi$ el carácter de una representación $\rho$ de grado $n$. Para todo $g,h \in G$:
>> 1. $\chi(e)=n$.
>> 2. $\chi(hgh^{-1})=\chi(g)$: el carácter es constante en cada clase de conjugación.
>> 3. $\chi(g^{-1})=\overline{\chi(g)}$.
>> 4. Las representaciones equivalentes tienen el mismo carácter, y el carácter de una suma directa es la suma de los caracteres.
>
>>[!demostracion] Demostración
>> 1. $\rho(e)=I$, cuya traza es $n$.
>> 2. $\mathrm{tr}\,\rho(hgh^{-1})=\mathrm{tr}(\rho(h)\rho(g)\rho(h)^{-1})=\mathrm{tr}\,\rho(g)$.
>> 3. Por la **diagonalización de un elemento**, en alguna base $\rho(g)$ es diagonal, con valores propios $\lambda_1,\dots,\lambda_n$ que son raíces de la unidad. En esa base, $\rho(g^{-1})=\rho(g)^{-1}$ es diagonal con entradas $\lambda_i^{-1}$. Como $|\lambda_i|=1$, se tiene $\lambda_i^{-1}=\overline{\lambda_i}$, y $\chi(g^{-1})=\sum\overline{\lambda_i}=\overline{\chi(g)}$.
>> 4. Si $\sigma(g)=P\rho(g)P^{-1}$, las trazas coinciden. La matriz de una suma directa es diagonal por bloques, y su traza es la suma de las trazas de los bloques.

Una función $G \to \mathbb{C}$ constante en cada clase de conjugación se llama una **función de clase**. Así, los caracteres son funciones de clase, y para describir uno basta dar su valor en cada clase de conjugación, como en [[Ecuación de clases y centro de un grupo]].

## Los caracteres de S_3

$S_3$ tiene tres clases de conjugación: $\{e\}$, las tres transposiciones y los dos $3$-ciclos.

- **Trivial:** $\chi_1=1$ en todas partes.
- **Signo:** $\chi_2$ vale $1$ en $e$, $-1$ en las transposiciones y $1$ en los $3$-ciclos.
- **Permutación:** la matriz de permutación de $\sigma$ tiene un $1$ en la diagonal por cada punto que $\sigma$ deja fijo. Así, el carácter cuenta los puntos fijos: vale $3$, $1$ y $0$ en las tres clases.
- **Triángulo:** con las matrices de [[Definición de representación]], $\mathrm{tr}\,\rho(e)=2$, $\mathrm{tr}\,\rho(s)=0$ y $\mathrm{tr}\,\rho(r)=-1$. Las reflexiones son las transposiciones y las rotaciones son los $3$-ciclos, así que $\chi_3$ vale $2$, $0$ y $-1$.

| | $e$ | $(1\,2)$ | $(1\,2\,3)$ |
|---|---|---|---|
| trivial | $1$ | $1$ | $1$ |
| signo | $1$ | $-1$ | $1$ |
| permutación | $3$ | $1$ | $0$ |
| triángulo | $2$ | $0$ | $-1$ |

El carácter de permutación es la suma de los caracteres trivial y del triángulo, como corresponde a la descomposición $\mathbb{C}^3=L \oplus W$ de [[Subrepresentaciones y teorema de Maschke]].

**La representación regular.** Su carácter es $\chi_{\mathrm{reg}}(e)=|G|$ y $\chi_{\mathrm{reg}}(g)=0$ si $g \neq e$, porque si $g \neq e$, entonces $gx \neq x$ para todo $x$, y la matriz de permutación de $g$ no tiene unos en la diagonal.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $|\chi(g)| \leq \chi(e)$, con igualdad si $\rho(g)$ es un escalar.
>>[!demostracion]- Solución
>> En una base donde $\rho(g)$ es diagonal, $\chi(g)=\lambda_1+\cdots+\lambda_n$ con $|\lambda_i|=1$, así que $|\chi(g)| \leq \sum|\lambda_i|=n=\chi(e)$. Si $\rho(g)=\lambda I$, entonces $|\chi(g)|=n|\lambda|=n$.

>[!ejercicio] Ejercicio
> Demuestra que el carácter de una representación de un grupo cuyos elementos cumplen $g^2=e$ toma solo valores enteros.
>>[!demostracion]- Solución
>> Los valores propios de $\rho(g)$ cumplen $\lambda^2=1$, así que son $\pm 1$, y su suma es un entero.

>[!ejercicio] Ejercicio
> Calcula el carácter de la representación de $\mathbb{Z}_4$ en $\mathbb{C}^2$ por rotaciones, $\rho(k)=R^k$ con $R=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
>>[!demostracion]- Solución
>> $R^0=I$, $R$, $R^2=-I$ y $R^3=-R$ tienen trazas $2$, $0$, $-2$ y $0$. Como $R$ tiene valores propios $i$ y $-i$, el carácter es la suma de los caracteres de grado $1$ que mandan $1$ en $i$ y en $-i$: $(1,i,-1,-i)+(1,-i,-1,i)=(2,0,-2,0)$.
