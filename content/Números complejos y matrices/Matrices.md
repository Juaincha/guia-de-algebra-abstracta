---
description: "Las matrices sobre un cuerpo desde cero: la suma, el producto como composición de funciones lineales, por qué no es conmutativo, la identidad y la matriz inversa, el grupo GL_n(K) de las matrices invertibles, y las matrices de rotación y de reflexión del plano."
---
Un giro del plano en torno al origen, una reflexión en una recta, un estiramiento en una dirección: todas estas transformaciones mandan rectas en rectas y respetan las sumas de vectores. Una función así queda determinada por muy pocos números. Por ejemplo, si $f$ es el giro de un cuarto de vuelta, basta saber que $f(1,0)=(0,1)$ y $f(0,1)=(-1,0)$ para saber que $f(x,y)=x(0,1)+y(-1,0)=(-y,x)$ para todo punto. Esos cuatro números, ordenados en un cuadro, son una matriz.

Las matrices son la forma de calcular con estas funciones. En la guía aparecen en muchos lugares: el grupo $GL_n(K)$ de las matrices invertibles es uno de los ejemplos básicos de grupo no abeliano, el anillo de matrices es el ejemplo principal de anillo no conmutativo en [[Anillos de matrices]], y en [[Definición de representación]] un grupo se estudia convirtiendo cada elemento en una matriz. En este artículo vemos qué es una matriz, por qué el producto de matrices se define como se define, por qué no es conmutativo, cuándo una matriz tiene inversa, y las matrices de los giros y las reflexiones del plano.

## Matrices sobre un cuerpo

Las entradas de una matriz son elementos de un **cuerpo** $K$: un conjunto en que se puede sumar, restar, multiplicar y dividir por elementos no nulos, con las reglas usuales. Los ejemplos que usa la guía son $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ (ver [[Números complejos]]) y $\mathbb{Z}_p$, los restos módulo un primo $p$, en que se puede dividir porque todo resto no nulo tiene inverso, como vimos en [[Congruencias]]. La definición general de cuerpo está en [[Definición de cuerpo]], pero para este artículo basta pensar en $\mathbb{R}$; todo funciona igual en cualquier cuerpo.

>[!definicion] Definición
> Sean $m,n \geq 1$. Una **matriz** de $m \times n$ sobre $K$ es un cuadro de $m$ filas y $n$ columnas de elementos de $K$,
> $$
> A=\begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n}\\ a_{21} & a_{22} & \cdots & a_{2n}\\ \vdots & & & \vdots\\ a_{m1} & a_{m2} & \cdots & a_{mn}\end{pmatrix}.
> $$
> El elemento $a_{ij}$ está en la fila $i$ y la columna $j$, y se llama **entrada** $(i,j)$. Escribimos $A=(a_{ij})$. El conjunto de estas matrices se denota $M_{m\times n}(K)$, y $M_n(K)$ si $m=n$, en cuyo caso decimos que la matriz es **cuadrada**.

Dos matrices del mismo tamaño se **suman** entrada por entrada, $(a_{ij})+(b_{ij})=(a_{ij}+b_{ij})$, y se **multiplican por un escalar** $\lambda \in K$ multiplicando cada entrada: $\lambda(a_{ij})=(\lambda a_{ij})$. La matriz con todas las entradas $0$ se denota $0$.

Los vectores de $K^n$ los escribimos como columnas, es decir, como matrices de $n \times 1$. Los vectores
$$
e_1=\begin{pmatrix}1\\0\\ \vdots\\0\end{pmatrix},\quad e_2=\begin{pmatrix}0\\1\\ \vdots\\0\end{pmatrix},\quad \dots,\quad e_n=\begin{pmatrix}0\\ \vdots\\0\\1\end{pmatrix}
$$
son la **base canónica**: todo vector se escribe $v=x_1e_1+\cdots+x_ne_n$, donde $x_1,\dots,x_n$ son sus coordenadas.

## Matrices y funciones lineales

>[!definicion] Definición
> Una función $f:K^n \to K^m$ es **lineal** si $f(u+v)=f(u)+f(v)$ y $f(\lambda v)=\lambda f(v)$ para todo $u,v \in K^n$ y $\lambda \in K$.

El producto de una matriz por un vector se define de modo que cada matriz sea una función lineal: si $A$ es de $m \times n$ y $v \in K^n$ tiene coordenadas $x_1,\dots,x_n$, entonces
$$
Av=x_1A_1+x_2A_2+\cdots+x_nA_n,
$$
donde $A_1,\dots,A_n$ son las columnas de $A$. En coordenadas, la entrada $i$ de $Av$ es $a_{i1}x_1+\cdots+a_{in}x_n$: se recorre la fila $i$ de $A$ multiplicando por las coordenadas de $v$ y se suma. Por ejemplo,
$$
\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5\\6\end{pmatrix}=5\begin{pmatrix}1\\3\end{pmatrix}+6\begin{pmatrix}2\\4\end{pmatrix}=\begin{pmatrix}17\\39\end{pmatrix}.
$$
En particular, $Ae_j=A_j$: **la columna $j$ de $A$ es la imagen de $e_j$**. Esta es la regla que permite escribir la matriz de una transformación: se calcula dónde quedan los vectores de la base y se ponen como columnas.

>[!general] Las funciones lineales son matrices
>>[!teorema] Teorema
>> Para cada matriz $A$ de $m \times n$, la función $v \mapsto Av$ es lineal. Al revés, para cada función lineal $f:K^n \to K^m$ hay una única matriz $A$ con $f(v)=Av$ para todo $v$: la matriz cuya columna $j$ es $f(e_j)$.
>
>>[!demostracion] Demostración
>> Si $u$ y $v$ tienen coordenadas $x_j$ y $y_j$, entonces $A(u+v)=\sum_j(x_j+y_j)A_j=\sum_jx_jA_j+\sum_jy_jA_j=Au+Av$, y del mismo modo $A(\lambda v)=\lambda Av$. Al revés, sea $f$ lineal y $A$ la matriz con columnas $f(e_1),\dots,f(e_n)$. Por la linealidad, $f(v)=f(x_1e_1+\cdots+x_ne_n)=x_1f(e_1)+\cdots+x_nf(e_n)=Av$. La matriz es única, porque si $f(v)=Bv$ para todo $v$, entonces la columna $j$ de $B$ es $Be_j=f(e_j)$.

## El producto de matrices

Si $B$ es de $m \times n$ y $A$ es de $p \times m$, podemos hacer primero $B$ y después $A$: $v \mapsto A(Bv)$. Una composición de funciones lineales es lineal, así que, por el teorema anterior, tiene una matriz. Esa matriz es, por definición, el producto $AB$. Su columna $k$ es la imagen de $e_k$, es decir, $A(Be_k)=AB_k$: **la columna $k$ de $AB$ es $A$ por la columna $k$ de $B$**. En coordenadas:

>[!definicion] Definición
> Si $A=(a_{ij})$ es de $p \times m$ y $B=(b_{jk})$ es de $m \times n$, su **producto** es la matriz $AB$ de $p \times n$ con entradas
> $$
> (AB)_{ik}=a_{i1}b_{1k}+a_{i2}b_{2k}+\cdots+a_{im}b_{mk}=\sum_{j=1}^m a_{ij}b_{jk}.
> $$

La entrada $(i,k)$ se calcula recorriendo la fila $i$ de $A$ y la columna $k$ de $B$ al mismo tiempo. Para que esto tenga sentido, la cantidad de columnas de $A$ tiene que ser la cantidad de filas de $B$. Por ejemplo,
$$
\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}=\begin{pmatrix}1·0+2·1 & 1·1+2·0\\ 3·0+4·1 & 3·1+4·0\end{pmatrix}=\begin{pmatrix}2&1\\4&3\end{pmatrix}.
$$

Como $AB$ es la matriz de una composición y la composición de funciones es asociativa, el producto de matrices también lo es: $(AB)C=A(BC)$, porque las dos son la matriz de "hacer $C$, después $B$, después $A$". Verificarlo con la fórmula de las entradas es una cuenta larga. Del mismo modo, $A(B+C)=AB+AC$ y $(A+B)C=AC+BC$.

## El producto no es conmutativo

Las funciones no conmutan en general: ponerse los calcetines y después los zapatos no es lo mismo que al revés. Lo mismo pasa con las matrices. Sea $R$ el giro de un cuarto de vuelta, $R(x,y)=(-y,x)$, y $S$ la reflexión en el eje horizontal, $S(x,y)=(x,-y)$. Poniendo como columnas las imágenes de $e_1$ y $e_2$,
$$
R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad S=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad RS=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad SR=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}.
$$
Así, $RS \neq SR$. Geométricamente, $RS$ refleja primero en el eje horizontal y después gira, y el resultado es la reflexión en la diagonal $y=x$, que intercambia las coordenadas; en cambio, $SR$ es la reflexión en la diagonal $y=-x$. Es el mismo fenómeno que en [[Grupo diedral]], donde $sr \neq rs$.

El producto de matrices tiene otra rareza: dos matrices no nulas pueden tener producto $0$. Por ejemplo, con $N=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ se tiene $N^2=0$, porque $N$ manda $e_2$ en $e_1$ y $e_1$ en $0$. Estas rarezas se estudian en [[Anillos de matrices]].

## La identidad y la matriz inversa

La **matriz identidad** $I=I_n$ es la matriz de $n \times n$ con $1$ en la diagonal y $0$ fuera de ella. Sus columnas son $e_1,\dots,e_n$, así que es la matriz de la función identidad, y por lo tanto $AI=A$ e $IA=A$ para toda matriz $A$ de $n \times n$.

>[!definicion] Definición
> Una matriz cuadrada $A$ de $n \times n$ es **invertible** si existe una matriz $B$ de $n \times n$ con $AB=BA=I$. En ese caso, $B$ se llama la **inversa** de $A$ y se denota $A^{-1}$.

Por ejemplo, $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ es invertible con inversa $\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$, como se comprueba multiplicando en los dos órdenes. En cambio, $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ no es invertible: manda $e_2$ en $0$, igual que manda $0$ en $0$, así que no es inyectiva, y una función que no es inyectiva no tiene función inversa. En términos de funciones, $A$ es invertible si y solo si la función $v \mapsto Av$ es biyectiva, y entonces $A^{-1}$ es la matriz de la función inversa. En [[Determinantes]] vemos un número que decide si una matriz es invertible y una fórmula para la inversa de una matriz de $2 \times 2$.

>[!general] Propiedades de la inversa
>>[!teorema] Teorema
>> Sean $A$ y $B$ matrices de $n \times n$.
>> 1. Si $A$ es invertible, su inversa es única, y $A^{-1}$ es invertible con $(A^{-1})^{-1}=A$.
>> 2. Si $A$ y $B$ son invertibles, $AB$ es invertible y $(AB)^{-1}=B^{-1}A^{-1}$.
>
>>[!demostracion] Demostración
>> 1. Si $AB=BA=I$ y $AC=CA=I$, entonces $B=BI=B(AC)=(BA)C=IC=C$. Que $A^{-1}$ es invertible con inversa $A$ es la misma igualdad $AA^{-1}=A^{-1}A=I$ leída al revés.
>> 2. Por la asociatividad, $(AB)(B^{-1}A^{-1})=A(BB^{-1})A^{-1}=AIA^{-1}=AA^{-1}=I$, y del mismo modo $(B^{-1}A^{-1})(AB)=I$.

El orden invertido en $(AB)^{-1}=B^{-1}A^{-1}$ es natural: para deshacer "ponerse los calcetines y después los zapatos" hay que sacarse primero los zapatos.

## El grupo lineal

>[!definicion] Definición
> El conjunto de las matrices invertibles de $n \times n$ sobre $K$ se denota $GL_n(K)$ y se llama el **grupo lineal general**.

Las propiedades anteriores dicen que $GL_n(K)$, con el producto de matrices, cumple:
- **Es cerrado:** el producto de dos matrices invertibles es invertible.
- **Es asociativo**, porque el producto de matrices lo es.
- **Tiene neutro**, la identidad $I$, que es invertible.
- **Tiene inversos:** si $A \in GL_n(K)$, también $A^{-1} \in GL_n(K)$.

Un conjunto con una operación que cumple estas cuatro propiedades es un **grupo**, la estructura central de la [[Teoría de Grupos/index|Teoría de Grupos]], que se define con cuidado en [[Definiciones de grupo]]. Para $n \geq 2$, el ejemplo de $R$ y $S$ muestra que $GL_n(K)$ no es abeliano, es decir, que su operación no es conmutativa. Para $n=1$, una matriz de $1 \times 1$ es un elemento $a \in K$, y es invertible si y solo si $a \neq 0$, así que $GL_1(K)$ es el grupo de los elementos no nulos de $K$ con el producto.

Sobre un cuerpo finito, $GL_n(K)$ es un grupo finito. Por ejemplo, en $GL_2(\mathbb{Z}_2)$ la primera columna puede ser cualquier vector no nulo de $\mathbb{Z}_2^2$, es decir, $\binom10,\binom01,\binom11$, y la segunda cualquier vector que no sea $0$ ni la primera columna, así que hay $3·2=6$ matrices invertibles. Que esa sea la condición correcta se ve en el tercer ejercicio.

## Giros y reflexiones del plano

Sea $R_\theta$ el giro del plano en un ángulo $\theta$ en torno al origen. Lleva $e_1=(1,0)$ al punto de ángulo $\theta$ de la circunferencia de radio $1$, que es $(\cos\theta,\sin\theta)$, y $e_2=(0,1)$, que tiene ángulo $\frac{\pi}{2}$, al punto de ángulo $\theta+\frac{\pi}{2}$, que es $(-\sin\theta,\cos\theta)$. Por la regla de las columnas,
$$
R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}.
$$
Para $\theta=\frac{\pi}{2}$ se obtiene la matriz $R$ de antes.

Sea ahora $S_\varphi$ la reflexión en la recta que pasa por el origen con ángulo $\varphi$. Un punto de la circunferencia con ángulo $\alpha$ se refleja en el punto con ángulo $2\varphi-\alpha$, porque la recta queda justo en medio de los dos ángulos. Luego $e_1$, de ángulo $0$, va a $(\cos 2\varphi,\sin 2\varphi)$, y $e_2$, de ángulo $\frac{\pi}{2}$, va al punto de ángulo $2\varphi-\frac{\pi}{2}$, que es $(\sin 2\varphi,-\cos 2\varphi)$. Así,
$$
S_\varphi=\begin{pmatrix}\cos 2\varphi&\sin 2\varphi\\ \sin 2\varphi&-\cos 2\varphi\end{pmatrix}.
$$
Para $\varphi=0$ es la reflexión $S$ en el eje horizontal.

![[complejos-rotacion-y-reflexion.svg|A la izquierda una figura gris en forma de bandera y su imagen azul girada un ángulo theta, con las flechas e1, e2 y sus imágenes; a la derecha la misma figura gris y su imagen verde reflejada en una recta naranja punteada que forma un ángulo phi con el eje horizontal|560]]

*A la izquierda, el giro $R_\theta$ lleva la figura gris a la azul; las columnas de $R_\theta$ son las imágenes de $e_1$ y $e_2$. A la derecha, la reflexión $S_\varphi$ en la recta naranja lleva la figura gris a la verde, que queda "dada vuelta".*

Componer giros suma los ángulos, y las matrices lo confirman: multiplicando y usando las fórmulas de la suma,
$$
R_\alpha R_\beta=\begin{pmatrix}\cos\alpha\cos\beta-\sin\alpha\sin\beta & -(\sin\alpha\cos\beta+\cos\alpha\sin\beta)\\ \sin\alpha\cos\beta+\cos\alpha\sin\beta & \cos\alpha\cos\beta-\sin\alpha\sin\beta\end{pmatrix}=R_{\alpha+\beta}.
$$
Es la misma cuenta que el **producto en forma polar** de [[Forma polar y raíces de la unidad]], y no es casualidad: multiplicar por $e^{i\theta}$ es girar en $\theta$. En general, multiplicar por $a+bi$ manda $x+yi$ en $(ax-by)+(bx+ay)i$, que en coordenadas es la matriz $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$. Los números complejos son, vistos así, un tipo especial de matrices de $2 \times 2$.

Los giros $R_{2\pi k/n}$ y las reflexiones $S_{\pi k/n}$, con $0 \leq k \leq n-1$, son las $2n$ simetrías del polígono regular de $n$ lados con un vértice en $(1,0)$. Así, el grupo diedral $D_n$ de [[Grupo diedral]] es un subgrupo de $GL_2(\mathbb{R})$, y por eso es el ejemplo de [[Representaciones de los grupos diedrales]].

## Ejercicios

>[!ejercicio] Ejercicio
> Sean $A=\begin{pmatrix}1&2\\0&1\end{pmatrix}$ y $B=\begin{pmatrix}1&0\\3&1\end{pmatrix}$. Calcula $AB$, $BA$ y $A^n$ para $n \geq 1$.
>>[!demostracion]- Solución
>> $AB=\begin{pmatrix}1+6&2\\3&1\end{pmatrix}=\begin{pmatrix}7&2\\3&1\end{pmatrix}$ y $BA=\begin{pmatrix}1&2\\3&6+1\end{pmatrix}=\begin{pmatrix}1&2\\3&7\end{pmatrix}$, que son distintas. Para las potencias, $\begin{pmatrix}1&a\\0&1\end{pmatrix}\begin{pmatrix}1&b\\0&1\end{pmatrix}=\begin{pmatrix}1&a+b\\0&1\end{pmatrix}$, así que por inducción $A^n=\begin{pmatrix}1&2n\\0&1\end{pmatrix}$.

>[!ejercicio] Ejercicio
> Demuestra que $S_\varphi^2=I$ y que $S_\alpha S_\beta=R_{2(\alpha-\beta)}$: componer dos reflexiones da un giro. ¿Qué giro es $S_\varphi S_0$?
>>[!demostracion]- Solución
>> Con $c=\cos 2\varphi$ y $s=\sin 2\varphi$, $S_\varphi^2=\begin{pmatrix}c&s\\s&-c\end{pmatrix}^2=\begin{pmatrix}c^2+s^2&cs-sc\\sc-cs&s^2+c^2\end{pmatrix}=I$. Con $a=2\alpha$ y $b=2\beta$,
>> $$
>> S_\alpha S_\beta=\begin{pmatrix}\cos a\cos b+\sin a\sin b & \cos a\sin b-\sin a\cos b\\ \sin a\cos b-\cos a\sin b & \sin a\sin b+\cos a\cos b\end{pmatrix}=\begin{pmatrix}\cos(a-b)&-\sin(a-b)\\ \sin(a-b)&\cos(a-b)\end{pmatrix},
>> $$
>> por las fórmulas de la resta, y eso es $R_{a-b}=R_{2(\alpha-\beta)}$. En particular, $S_\varphi S_0=R_{2\varphi}$.

>[!ejercicio] Ejercicio
> Demuestra que una matriz $A$ de $2 \times 2$ sobre $\mathbb{Z}_2$ es invertible si y solo si sus columnas son no nulas y distintas, y escribe las $6$ matrices de $GL_2(\mathbb{Z}_2)$.
>>[!demostracion]- Solución
>> En $\mathbb{Z}_2^2$ hay cuatro vectores, $0,e_1,e_2,e_1+e_2$, y las imágenes de $A$ son $Av=x_1A_1+x_2A_2$ con $x_1,x_2 \in \{0,1\}$, es decir, $0,A_1,A_2,A_1+A_2$. Si $A_1=0$, $A_2=0$ o $A_1=A_2$ (y entonces $A_1+A_2=0$), dos vectores distintos tienen la misma imagen y $A$ no es invertible. Si $A_1,A_2$ son no nulos y distintos, $A_1+A_2$ es el tercer vector no nulo, así que las cuatro imágenes son distintas: $v \mapsto Av$ es biyectiva y $A$ es invertible. Las seis matrices son
>> $$
>> \begin{pmatrix}1&0\\0&1\end{pmatrix},\ \begin{pmatrix}0&1\\1&0\end{pmatrix},\ \begin{pmatrix}1&1\\0&1\end{pmatrix},\ \begin{pmatrix}1&0\\1&1\end{pmatrix},\ \begin{pmatrix}0&1\\1&1\end{pmatrix},\ \begin{pmatrix}1&1\\1&0\end{pmatrix}.
>> $$

>[!ejercicio] Ejercicio
> Demuestra que las matrices de la forma $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$, con $a,b \in \mathbb{R}$, se multiplican como los complejos $a+bi$: el producto de las matrices de $a+bi$ y $c+di$ es la matriz de $(a+bi)(c+di)$.
>>[!demostracion]- Solución
>> $\begin{pmatrix}a&-b\\b&a\end{pmatrix}\begin{pmatrix}c&-d\\d&c\end{pmatrix}=\begin{pmatrix}ac-bd&-(ad+bc)\\ad+bc&ac-bd\end{pmatrix}$, que es la matriz del complejo $(ac-bd)+(ad+bc)i=(a+bi)(c+di)$. La suma también se corresponde, porque se hace entrada por entrada.
