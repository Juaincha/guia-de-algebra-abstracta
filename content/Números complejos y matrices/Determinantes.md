---
description: "El determinante como área con signo, las fórmulas para matrices de 2x2 y 3x3, la definición general con permutaciones, sus propiedades (producto, traspuesta, operaciones de filas), por qué A es invertible si y solo si det A ≠ 0, y los valores propios con el polinomio característico."
---
En [[Matrices]] vimos que una matriz puede no tener inversa, como $\begin{pmatrix}1&0\\0&0\end{pmatrix}$, que aplasta el plano sobre una recta. ¿Cómo se sabe, mirando las entradas, si una matriz es invertible? Para una matriz de $2 \times 2$ hay una respuesta geométrica. La matriz manda el cuadrado de lado $1$ en el paralelogramo que forman sus dos columnas, y es invertible exactamente cuando ese paralelogramo no está aplastado, es decir, cuando tiene área distinta de $0$. Esa área, con un signo, es el **determinante**.

En este artículo vemos las fórmulas del determinante para matrices de $2 \times 2$ y $3 \times 3$, la definición general con permutaciones, sus propiedades, la demostración de que $A$ es invertible si y solo si $\det A \neq 0$, y su aplicación más importante: los valores propios y el polinomio característico, que reaparecen en [[Matrices y formas canónicas]] y en [[Teoría de Representaciones/index|Teoría de Representaciones]]. En todo el artículo, $K$ es un cuerpo, como $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ o $\mathbb{Z}_p$, y las matrices son cuadradas.

## El caso 2 × 2: un área con signo

>[!definicion] Definición
> El **determinante** de una matriz de $2 \times 2$ es
> $$
> \det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc.
> $$

Las columnas son $u=(a,c)$ y $v=(b,d)$. Escribamos $u=|u|(\cos\alpha,\sin\alpha)$ y $v=|v|(\cos\beta,\sin\beta)$, como en [[Forma polar y raíces de la unidad]]. Entonces
$$
ad-bc=|u||v|(\cos\alpha\sin\beta-\sin\alpha\cos\beta)=|u|\,|v|\sin(\beta-\alpha).
$$
El área del paralelogramo de lados $u$ y $v$ es la base $|u|$ por la altura, y la altura es $|v|\,|\sin(\beta-\alpha)|$. Luego **$|\det A|$ es el área del paralelogramo**, y el signo dice la orientación: es positivo si para ir de la dirección de $u$ a la de $v$ se gira en sentido antihorario (por el lado más corto), y negativo si se gira en sentido horario.

![[complejos-determinante-area.svg|Dos paneles: a la izquierda las columnas azul 3,1 y naranja 1,2 forman un paralelogramo turquesa de área 5 con una flecha de giro antihoraria; a la derecha las mismas columnas en el otro orden forman un paralelogramo morado marcado con menos 5 y una flecha de giro horaria; en ambos, el cuadrado gris de lado 1|560]]

*A la izquierda, $\det\begin{pmatrix}3&1\\1&2\end{pmatrix}=6-1=5$: el cuadrado gris de área $1$ se transforma en el paralelogramo turquesa de área $5$, y de la primera columna (azul) a la segunda (naranjo) se gira en sentido antihorario. A la derecha, al intercambiar las columnas el área es la misma pero la orientación se invierte, y el determinante es $-5$.*

En dimensión $3$, el determinante es el volumen con signo del paralelepípedo que forman las tres columnas. Su fórmula tiene seis términos:
$$
\det\begin{pmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}&a_{32}&a_{33}\end{pmatrix}=a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{13}a_{22}a_{31}-a_{12}a_{21}a_{33}-a_{11}a_{23}a_{32}.
$$
Los términos positivos son las diagonales que bajan hacia la derecha, contando las que "dan la vuelta", y los negativos, las que bajan hacia la izquierda. Por ejemplo,
$$
\det\begin{pmatrix}1&2&3\\0&1&4\\5&6&0\end{pmatrix}=0+40+0-15-0-24=1.
$$

## La definición general

En la fórmula de $3 \times 3$, cada término toma exactamente una entrada de cada fila y de cada columna. Elegir una entrada de cada fila sin repetir columnas es elegir una **permutación** $\sigma$ de $\{1,\dots,n\}$: en la fila $i$ se toma la columna $\sigma(i)$. Por ejemplo, $a_{12}a_{23}a_{31}$ corresponde a $\sigma(1)=2$, $\sigma(2)=3$, $\sigma(3)=1$. El signo de cada término es el **signo** de la permutación, que se estudia en [[Signo de una permutación y grupo alternante]]. Lo resumimos: $S_n$ es el conjunto de las permutaciones de $\{1,\dots,n\}$, una **inversión** de $\sigma$ es un par $i<j$ con $\sigma(i)>\sigma(j)$, y $\mathrm{sgn}(\sigma)=(-1)^{N}$, donde $N$ es la cantidad de inversiones. En ese artículo se demuestran los tres hechos que usamos:
1. $\mathrm{sgn}(\sigma\tau)=\mathrm{sgn}(\sigma)\,\mathrm{sgn}(\tau)$, donde $\sigma\tau$ es la composición.
2. Una **transposición**, que intercambia dos elementos y deja fijos los demás, tiene signo $-1$.
3. $\mathrm{sgn}(\sigma^{-1})=\mathrm{sgn}(\sigma)$, lo que sale de 1, porque $\mathrm{sgn}(\sigma)\mathrm{sgn}(\sigma^{-1})=\mathrm{sgn}(\mathrm{id})=1$.

>[!definicion] Definición
> El **determinante** de una matriz $A=(a_{ij})$ de $n \times n$ es
> $$
> \det A=\sum_{\sigma \in S_n}\mathrm{sgn}(\sigma)\,a_{1\sigma(1)}a_{2\sigma(2)}\cdots a_{n\sigma(n)}.
> $$

Para $n=2$ hay dos permutaciones: la identidad da $a_{11}a_{22}$ y la transposición da $-a_{12}a_{21}$, como antes. Para $n=3$ hay $6$ y se obtiene la fórmula anterior. Para $n=4$ ya hay $24$ términos: la definición sirve para demostrar propiedades, y las propiedades, para calcular.

## Propiedades

La **traspuesta** de $A$ es la matriz $A^{T}$ que tiene como filas las columnas de $A$: $(A^T)_{ij}=a_{ji}$.

>[!general] Propiedades del determinante
>>[!teorema] Teorema
>> Sea $A$ una matriz de $n \times n$.
>> 1. $\det A^T=\det A$.
>> 2. $\det A$ es lineal en cada fila: si la fila $r$ es $\lambda u+\mu w$, entonces $\det A=\lambda\det A_u+\mu\det A_w$, donde $A_u$ y $A_w$ son $A$ con la fila $r$ cambiada por $u$ y por $w$.
>> 3. Si se intercambian dos filas, el determinante cambia de signo.
>> 4. Si dos filas son iguales, $\det A=0$.
>> 5. Si a una fila se le suma un múltiplo de otra, el determinante no cambia.
>> 6. Si $A$ es triangular (todas las entradas bajo la diagonal son $0$, o todas las de arriba), $\det A$ es el producto de la diagonal. En particular, $\det I=1$.
>>
>> Por la parte 1, las partes 2 a 5 también valen para columnas.
>
>>[!demostracion] Demostración
>> 1. Reordenando los factores de cada término según la columna, $a_{1\sigma(1)}\cdots a_{n\sigma(n)}=a_{\sigma^{-1}(1)1}\cdots a_{\sigma^{-1}(n)n}$. Como $\sigma \mapsto \sigma^{-1}$ recorre todo $S_n$ y $\mathrm{sgn}(\sigma^{-1})=\mathrm{sgn}(\sigma)$, la suma es $\sum_\tau \mathrm{sgn}(\tau)\,a_{\tau(1)1}\cdots a_{\tau(n)n}=\det A^T$.
>> 2. Cada término tiene exactamente un factor de la fila $r$, que es $\lambda u_{\sigma(r)}+\mu w_{\sigma(r)}$. Distribuyendo, el término se separa en $\lambda$ por el término de $A_u$ más $\mu$ por el de $A_w$.
>> 3. Sea $\tau$ la transposición de las filas $r$ y $s$, y $B$ la matriz con esas filas intercambiadas, es decir, $b_{ij}=a_{\tau(i)j}$. Reordenando los factores con $i \mapsto \tau(i)$, $b_{1\sigma(1)}\cdots b_{n\sigma(n)}=a_{1\,\sigma\tau(1)}\cdots a_{n\,\sigma\tau(n)}$. Como $\rho=\sigma\tau$ recorre $S_n$ cuando $\sigma$ lo hace, y $\mathrm{sgn}(\sigma)=\mathrm{sgn}(\rho\tau)=-\mathrm{sgn}(\rho)$, se obtiene $\det B=-\det A$.
>> 4. Sean $r$ y $s$ las filas iguales y $\tau$ su transposición. Agrupamos las permutaciones en pares $\{\sigma,\sigma\tau\}$; son pares, porque $\sigma\tau \neq \sigma$ y $(\sigma\tau)\tau=\sigma$. Como las filas $r$ y $s$ son iguales, los productos de $\sigma$ y de $\sigma\tau$ son iguales (el segundo toma de la fila $r$ lo que el primero toma de la fila $s$, y al revés), pero sus signos son opuestos. Cada par suma $0$.
>> 5. Si a la fila $r$ se le suma $\lambda$ veces la fila $s$, por la parte 2 el determinante pasa a ser $\det A+\lambda\det A'$, donde $A'$ tiene la fila $s$ repetida en el lugar $r$. Por la parte 4, $\det A'=0$.
>> 6. Sea $A$ triangular con ceros bajo la diagonal, es decir, $a_{ij}=0$ si $i>j$. Si $\sigma \neq \mathrm{id}$, hay un $i$ con $\sigma(i)<i$, porque si $\sigma(i) \geq i$ para todo $i$, empezando por $i=n$ se obtiene $\sigma(n)=n$, luego $\sigma(n-1)=n-1$, y así sucesivamente. Ese término contiene $a_{i\sigma(i)}=0$. Queda solo el término de la identidad, $a_{11}\cdots a_{nn}$. El otro caso sale de la parte 1.

En la parte 4 no basta decir que intercambiar las dos filas iguales da $\det A=-\det A$: eso solo da $2\det A=0$, y en $\mathbb{Z}_2$ se tiene $2=0$. La demostración con pares funciona en cualquier cuerpo.

Las partes 3, 5 y 6 dan la forma práctica de calcular: se hacen operaciones de filas hasta llegar a una matriz triangular, contando los intercambios. Por ejemplo, restando la primera fila a la segunda y a la tercera, y después $3$ veces la segunda a la tercera,
$$
\det\begin{pmatrix}1&1&1\\1&2&3\\1&4&9\end{pmatrix}=\det\begin{pmatrix}1&1&1\\0&1&2\\0&3&8\end{pmatrix}=\det\begin{pmatrix}1&1&1\\0&1&2\\0&0&2\end{pmatrix}=2,
$$
que es el producto de la diagonal, $1·1·2$.

>[!general] El determinante de un producto
>>[!teorema] Teorema
>> Para matrices $A$ y $B$ de $n \times n$, $\det(AB)=\det A\,\det B$.
>
>>[!demostracion] Demostración
>> Sean $A_1,\dots,A_n$ las columnas de $A$. Por [[Matrices]], la columna $k$ de $AB$ es $AB_k=\sum_j b_{jk}A_j$. Usando que el determinante es lineal en cada columna, se puede desarrollar columna por columna:
>> $$
>> \det(AB)=\sum_{f}b_{f(1)1}\,b_{f(2)2}\cdots b_{f(n)n}\,\det\big(A_{f(1)},\dots,A_{f(n)}\big),
>> $$
>> donde $f$ recorre todas las funciones de $\{1,\dots,n\}$ en sí mismo y $(A_{f(1)},\dots,A_{f(n)})$ es la matriz con esas columnas. Si $f$ no es inyectiva, esa matriz tiene dos columnas iguales y su determinante es $0$. Si $f=\sigma$ es una permutación, escribiéndola como composición de $t$ transposiciones, la matriz $(A_{\sigma(1)},\dots,A_{\sigma(n)})$ se obtiene de $A$ con $t$ intercambios de columnas, así que su determinante es $(-1)^t\det A=\mathrm{sgn}(\sigma)\det A$. Luego
>> $$
>> \det(AB)=\det A\sum_{\sigma\in S_n}\mathrm{sgn}(\sigma)\,b_{\sigma(1)1}\cdots b_{\sigma(n)n}=\det A\,\det B^T=\det A\,\det B.
>> $$

Geométricamente, $|\det A|$ es el factor por el que $A$ multiplica las áreas, y hacer $B$ y luego $A$ las multiplica primero por $|\det B|$ y luego por $|\det A|$.

## Matrices invertibles

>[!general] Invertibilidad y determinante
>>[!teorema] Teorema
>> Una matriz $A$ de $n \times n$ es invertible si y solo si $\det A \neq 0$. En ese caso, $\det(A^{-1})=\frac{1}{\det A}$. Para $n=2$, si $ad-bc \neq 0$,
>> $$
>> \begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.
>> $$
>
>>[!demostracion] Demostración
>> Si $A$ es invertible, por **el determinante de un producto**, $\det A\,\det(A^{-1})=\det(AA^{-1})=\det I=1$, así que $\det A \neq 0$ y $\det(A^{-1})=\frac{1}{\det A}$. Para $n=2$, multiplicando,
>> $$
>> \begin{pmatrix}a&b\\c&d\end{pmatrix}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}=\begin{pmatrix}ad-bc&0\\0&ad-bc\end{pmatrix}=(ad-bc)I,
>> $$
>> y lo mismo en el otro orden, así que si $ad-bc \neq 0$ la matriz del enunciado es la inversa. Para $n$ general, supongamos que $\det A \neq 0$. Si una columna de $A$ fuera combinación lineal de las otras, $A_r=\sum_{j\neq r}\lambda_jA_j$, por la linealidad en la columna $r$ el determinante sería una suma de determinantes con una columna repetida, es decir, $0$. Luego las $n$ columnas son linealmente independientes, y $n$ vectores independientes de $K^n$ forman una base, por [[Espacios vectoriales sobre un cuerpo]]. Así, todo $w \in K^n$ se escribe de una única manera como $w=x_1A_1+\cdots+x_nA_n=Av$: la función $v \mapsto Av$ es biyectiva. Su inversa también es lineal (si $Av=w$ y $Av'=w'$, entonces $A(v+v')=w+w'$ y $A(\lambda v)=\lambda w$), así que tiene una matriz, que es $A^{-1}$.

Para $n$ general también hay una fórmula para la inversa, con la llamada matriz adjunta, que generaliza la de $2 \times 2$, pero la guía no la necesita.

El teorema dice que $GL_n(K)$ son las matrices de determinante no nulo, y la fórmula del producto dice que $\det:GL_n(K) \to K^{\times}$ respeta los productos, donde $K^\times$ es el grupo de los elementos no nulos de $K$. En el lenguaje de [[Homomorfismos e isomorfismos]], $\det$ es un homomorfismo de grupos.

## Valores propios y polinomio característico

La matriz $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ hace algo simple que no se ve en sus entradas: $A\binom11=\binom33$ y $A\binom{1}{-1}=\binom{1}{-1}$. Estira por $3$ la diagonal $y=x$ y deja fija la diagonal $y=-x$. Las direcciones que una matriz solo estira la describen mejor que sus entradas.

>[!definicion] Definición
> Sea $A$ una matriz de $n \times n$ sobre $K$. Un $\lambda \in K$ es un **valor propio** de $A$ si existe un $v \in K^n$, $v \neq 0$, con $Av=\lambda v$. Un tal $v$ es un **vector propio** de valor propio $\lambda$. El **polinomio característico** de $A$ es $p_A(x)=\det(xI-A)$.

En $xI-A$, la variable $x$ está en la diagonal, así que la fórmula del determinante da un polinomio en $x$ de grado $n$, con coeficiente principal $1$, que viene del producto de la diagonal. Para $n=2$,
$$
p_A(x)=\det\begin{pmatrix}x-a&-b\\-c&x-d\end{pmatrix}=x^2-(a+d)x+(ad-bc).
$$

>[!general] Valores propios y polinomio característico
>>[!teorema] Teorema
>> $\lambda \in K$ es un valor propio de $A$ si y solo si $p_A(\lambda)=0$. En particular, una matriz de $n \times n$ tiene a lo más $n$ valores propios.
>
>>[!demostracion] Demostración
>> $Av=\lambda v$ equivale a $(\lambda I-A)v=0$. Si hay un $v \neq 0$ así, $\lambda I-A$ no es invertible, porque manda $v$ y $0$ en $0$, y por el teorema anterior $p_A(\lambda)=\det(\lambda I-A)=0$. Al revés, si $\det(\lambda I-A)=0$, la demostración del teorema anterior muestra que las columnas $C_1,\dots,C_n$ de $\lambda I-A$ no son independientes: hay $x_1,\dots,x_n$, no todos $0$, con $x_1C_1+\cdots+x_nC_n=0$, es decir, $(\lambda I-A)v=0$ con $v=(x_1,\dots,x_n) \neq 0$. La última afirmación sale de que un polinomio de grado $n$ tiene a lo más $n$ raíces en un cuerpo, como se ve en [[Polinomios sobre un cuerpo]].

**Ejemplo de $2 \times 2$.** Para $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, $p_A(x)=x^2-4x+3=(x-1)(x-3)$. Los valores propios son $1$ y $3$. Para $\lambda=3$ se resuelve $(3I-A)v=0$, es decir, $\begin{pmatrix}1&-1\\-1&1\end{pmatrix}v=0$, que da $v=\binom11$; para $\lambda=1$ se obtiene $v=\binom{1}{-1}$. Son las dos diagonales del comienzo.

**Ejemplo de $3 \times 3$.** Sea $B=\begin{pmatrix}2&1&0\\1&3&1\\0&1&2\end{pmatrix}$. Con la fórmula de $3 \times 3$,
$$
p_B(x)=\det\begin{pmatrix}x-2&-1&0\\-1&x-3&-1\\0&-1&x-2\end{pmatrix}=(x-2)^2(x-3)-(x-2)-(x-2)=(x-2)\big((x-2)(x-3)-2\big),
$$
y como $(x-2)(x-3)-2=x^2-5x+4=(x-1)(x-4)$, los valores propios son $1,2,4$. Resolviendo cada sistema se obtienen los vectores propios $(1,-1,1)$, $(1,0,-1)$ y $(1,2,1)$. Por ejemplo, $B(1,2,1)=(2+2,\,1+6+1,\,2+2)=(4,8,4)=4\,(1,2,1)$.

**Un giro no tiene direcciones fijas.** El giro de un cuarto de vuelta $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ tiene $p_R(x)=x^2+1$, que no tiene raíces reales: ninguna dirección del plano queda igual al girarla. Pero sobre $\mathbb{C}$ tiene las raíces $\pm i$, y por ejemplo $R\binom{1}{-i}=\binom{i}{1}=i\binom{1}{-i}$. Esto es general: por el [[Teorema fundamental del álgebra]], toda matriz compleja tiene un valor propio. Es la razón por la que la [[Teoría de Representaciones/index|Teoría de Representaciones]] trabaja sobre $\mathbb{C}$, y el punto de partida de la forma de Jordan en [[Matrices y formas canónicas]].

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que si $A$ es de $n \times n$ y $\lambda \in K$, entonces $\det(\lambda A)=\lambda^n\det A$. Deduce que si $n$ es impar y $A^T=-A$ sobre $\mathbb{R}$, entonces $\det A=0$.
>>[!demostracion]- Solución
>> $\lambda A$ tiene cada una de sus $n$ filas multiplicada por $\lambda$, y por la linealidad en cada fila cada una saca un factor $\lambda$. Si $A^T=-A$, entonces $\det A=\det A^T=\det(-A)=(-1)^n\det A=-\det A$, así que $2\det A=0$ y, en $\mathbb{R}$, $\det A=0$.

>[!ejercicio] Ejercicio
> Calcula la inversa de $\begin{pmatrix}3&1\\5&2\end{pmatrix}$ y comprueba el resultado.
>>[!demostracion]- Solución
>> El determinante es $6-5=1$, así que la inversa es $\begin{pmatrix}2&-1\\-5&3\end{pmatrix}$. En efecto, $\begin{pmatrix}3&1\\5&2\end{pmatrix}\begin{pmatrix}2&-1\\-5&3\end{pmatrix}=\begin{pmatrix}6-5&-3+3\\10-10&-5+6\end{pmatrix}=I$.

>[!ejercicio] Ejercicio
> Dos matrices $A$ y $B$ son **semejantes** si $B=PAP^{-1}$ para alguna $P$ invertible. Demuestra que matrices semejantes tienen el mismo determinante y el mismo polinomio característico.
>>[!demostracion]- Solución
>> Por **el determinante de un producto**, $\det B=\det P\,\det A\,\det(P^{-1})=\det P\,\det A\,\frac{1}{\det P}=\det A$. Para el polinomio característico, $xI-B=P(xI)P^{-1}-PAP^{-1}=P(xI-A)P^{-1}$, y el mismo argumento da $\det(xI-B)=\det(xI-A)$. (La fórmula del producto vale para matrices con entradas polinomios, porque su demostración solo usa sumas y productos.)

>[!ejercicio] Ejercicio
> Calcula los valores propios del giro $R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$ sobre $\mathbb{C}$ y los de la reflexión $S_\varphi=\begin{pmatrix}\cos 2\varphi&\sin 2\varphi\\ \sin 2\varphi&-\cos 2\varphi\end{pmatrix}$ de [[Matrices]]. ¿Cuál es el determinante de cada una?
>>[!demostracion]- Solución
>> $p_{R_\theta}(x)=x^2-2\cos\theta\,x+1$, cuyas raíces son $\cos\theta \pm \sqrt{\cos^2\theta-1}=\cos\theta \pm i\sin\theta$, es decir, $e^{i\theta}$ y $e^{-i\theta}$. Para la reflexión, la traza $a+d$ es $0$ y $ad-bc=-\cos^2 2\varphi-\sin^2 2\varphi=-1$, así que $p_{S_\varphi}(x)=x^2-1$ y los valores propios son $1$ (la recta del espejo, que queda fija) y $-1$ (la recta perpendicular, que se da vuelta). Los determinantes son $\det R_\theta=\cos^2\theta+\sin^2\theta=1$ y $\det S_\varphi=-1$: los giros conservan la orientación y las reflexiones la invierten.
