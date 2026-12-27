---
description: "Matrices over a field from scratch: addition, the product as composition of linear maps, why it is not commutative, the identity and the inverse matrix, the group GL_n(K) of invertible matrices, and the rotation and reflection matrices of the plane."
---
A rotation of the plane about the origin, a reflection in a line, a stretch in one direction: all these transformations send lines to lines and respect sums of vectors. A function like that is determined by very few numbers. For example, if $f$ is the quarter-turn rotation, it is enough to know that $f(1,0)=(0,1)$ and $f(0,1)=(-1,0)$ to know that $f(x,y)=x(0,1)+y(-1,0)=(-y,x)$ for every point. Those four numbers, arranged in a table, are a matrix.

Matrices are the way to compute with these functions. In the guide they appear in many places: the group $GL_n(K)$ of invertible matrices is one of the basic examples of a non-abelian group, the matrix ring is the main example of a noncommutative ring in [[Matrix Rings]], and in [[Definition of a Representation]] a group is studied by turning each element into a matrix. In this article we see what a matrix is, why the product of matrices is defined the way it is, why it is not commutative, when a matrix has an inverse, and the matrices of the rotations and reflections of the plane.

## Matrices over a field

The entries of a matrix are elements of a **field** $K$: a set in which we can add, subtract, multiply and divide by nonzero elements, with the usual rules. The examples the guide uses are $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ (see [[Complex Numbers]]) and $\mathbb{Z}_p$, the remainders modulo a prime $p$, in which we can divide because every nonzero remainder has an inverse, as we saw in [[Congruences]]. The general definition of a field is in [[Definition of a Field]], but for this article it is enough to think of $\mathbb{R}$; everything works the same over any field.

>[!definicion] Definition
> Let $m,n \geq 1$. An $m \times n$ **matrix** over $K$ is a table of $m$ rows and $n$ columns of elements of $K$,
> $$
> A=\begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n}\\ a_{21} & a_{22} & \cdots & a_{2n}\\ \vdots & & & \vdots\\ a_{m1} & a_{m2} & \cdots & a_{mn}\end{pmatrix}.
> $$
> The element $a_{ij}$ is in row $i$ and column $j$, and is called the $(i,j)$ **entry**. We write $A=(a_{ij})$. The set of these matrices is denoted $M_{m\times n}(K)$, and $M_n(K)$ if $m=n$, in which case we say the matrix is **square**.

Two matrices of the same size are **added** entry by entry, $(a_{ij})+(b_{ij})=(a_{ij}+b_{ij})$, and are **multiplied by a scalar** $\lambda \in K$ by multiplying each entry: $\lambda(a_{ij})=(\lambda a_{ij})$. The matrix with all entries $0$ is denoted $0$.

We write the vectors of $K^n$ as columns, that is, as $n \times 1$ matrices. The vectors
$$
e_1=\begin{pmatrix}1\\0\\ \vdots\\0\end{pmatrix},\quad e_2=\begin{pmatrix}0\\1\\ \vdots\\0\end{pmatrix},\quad \dots,\quad e_n=\begin{pmatrix}0\\ \vdots\\0\\1\end{pmatrix}
$$
are the **standard basis**: every vector can be written $v=x_1e_1+\cdots+x_ne_n$, where $x_1,\dots,x_n$ are its coordinates.

## Matrices and linear maps

>[!definicion] Definition
> A function $f:K^n \to K^m$ is **linear** if $f(u+v)=f(u)+f(v)$ and $f(\lambda v)=\lambda f(v)$ for all $u,v \in K^n$ and $\lambda \in K$.

The product of a matrix and a vector is defined so that each matrix is a linear map: if $A$ is $m \times n$ and $v \in K^n$ has coordinates $x_1,\dots,x_n$, then
$$
Av=x_1A_1+x_2A_2+\cdots+x_nA_n,
$$
where $A_1,\dots,A_n$ are the columns of $A$. In coordinates, entry $i$ of $Av$ is $a_{i1}x_1+\cdots+a_{in}x_n$: we run along row $i$ of $A$ multiplying by the coordinates of $v$ and add up. For example,
$$
\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5\\6\end{pmatrix}=5\begin{pmatrix}1\\3\end{pmatrix}+6\begin{pmatrix}2\\4\end{pmatrix}=\begin{pmatrix}17\\39\end{pmatrix}.
$$
In particular, $Ae_j=A_j$: **column $j$ of $A$ is the image of $e_j$**. This is the rule that lets us write down the matrix of a transformation: we compute where the basis vectors go and put them in as columns.

>[!general] Linear maps are matrices
>>[!teorema] Theorem
>> For each $m \times n$ matrix $A$, the function $v \mapsto Av$ is linear. Conversely, for each linear map $f:K^n \to K^m$ there is a unique matrix $A$ with $f(v)=Av$ for all $v$: the matrix whose column $j$ is $f(e_j)$.
>
>>[!demostracion] Proof
>> If $u$ and $v$ have coordinates $x_j$ and $y_j$, then $A(u+v)=\sum_j(x_j+y_j)A_j=\sum_jx_jA_j+\sum_jy_jA_j=Au+Av$, and similarly $A(\lambda v)=\lambda Av$. Conversely, let $f$ be linear and $A$ the matrix with columns $f(e_1),\dots,f(e_n)$. By linearity, $f(v)=f(x_1e_1+\cdots+x_ne_n)=x_1f(e_1)+\cdots+x_nf(e_n)=Av$. The matrix is unique, because if $f(v)=Bv$ for all $v$, then column $j$ of $B$ is $Be_j=f(e_j)$.

## The product of matrices

If $B$ is $m \times n$ and $A$ is $p \times m$, we can do $B$ first and then $A$: $v \mapsto A(Bv)$. A composition of linear maps is linear, so, by the previous theorem, it has a matrix. That matrix is, by definition, the product $AB$. Its column $k$ is the image of $e_k$, that is, $A(Be_k)=AB_k$: **column $k$ of $AB$ is $A$ times column $k$ of $B$**. In coordinates:

>[!definicion] Definition
> If $A=(a_{ij})$ is $p \times m$ and $B=(b_{jk})$ is $m \times n$, their **product** is the $p \times n$ matrix $AB$ with entries
> $$
> (AB)_{ik}=a_{i1}b_{1k}+a_{i2}b_{2k}+\cdots+a_{im}b_{mk}=\sum_{j=1}^m a_{ij}b_{jk}.
> $$

The $(i,k)$ entry is computed by running along row $i$ of $A$ and column $k$ of $B$ at the same time. For this to make sense, the number of columns of $A$ has to equal the number of rows of $B$. For example,
$$
\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}=\begin{pmatrix}1·0+2·1 & 1·1+2·0\\ 3·0+4·1 & 3·1+4·0\end{pmatrix}=\begin{pmatrix}2&1\\4&3\end{pmatrix}.
$$

Since $AB$ is the matrix of a composition and composition of functions is associative, the product of matrices is associative too: $(AB)C=A(BC)$, because both are the matrix of "do $C$, then $B$, then $A$". Checking it with the formula for the entries is a long computation. In the same way, $A(B+C)=AB+AC$ and $(A+B)C=AC+BC$.

## The product is not commutative

Functions do not commute in general: putting on your socks and then your shoes is not the same as the other way around. The same happens with matrices. Let $R$ be the quarter-turn rotation, $R(x,y)=(-y,x)$, and $S$ the reflection in the horizontal axis, $S(x,y)=(x,-y)$. Putting the images of $e_1$ and $e_2$ in as columns,
$$
R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad S=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad RS=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad SR=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}.
$$
So $RS \neq SR$. Geometrically, $RS$ first reflects in the horizontal axis and then rotates, and the result is the reflection in the diagonal $y=x$, which swaps the coordinates; on the other hand, $SR$ is the reflection in the diagonal $y=-x$. It is the same phenomenon as in [[Dihedral Group]], where $sr \neq rs$.

The product of matrices has another oddity: two nonzero matrices can have product $0$. For example, with $N=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ we have $N^2=0$, because $N$ sends $e_2$ to $e_1$ and $e_1$ to $0$. These oddities are studied in [[Matrix Rings]].

## The identity and the inverse matrix

The **identity matrix** $I=I_n$ is the $n \times n$ matrix with $1$ on the diagonal and $0$ off it. Its columns are $e_1,\dots,e_n$, so it is the matrix of the identity function, and therefore $AI=A$ and $IA=A$ for every $n \times n$ matrix $A$.

>[!definicion] Definition
> A square $n \times n$ matrix $A$ is **invertible** if there exists an $n \times n$ matrix $B$ with $AB=BA=I$. In that case, $B$ is called the **inverse** of $A$ and is denoted $A^{-1}$.

For example, $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ is invertible with inverse $\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$, as one checks by multiplying in both orders. On the other hand, $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ is not invertible: it sends $e_2$ to $0$, just as it sends $0$ to $0$, so it is not injective, and a function that is not injective has no inverse function. In terms of functions, $A$ is invertible if and only if the function $v \mapsto Av$ is bijective, and then $A^{-1}$ is the matrix of the inverse function. In [[Determinants]] we see a number that decides whether a matrix is invertible and a formula for the inverse of a $2 \times 2$ matrix.

>[!general] Properties of the inverse
>>[!teorema] Theorem
>> Let $A$ and $B$ be $n \times n$ matrices.
>> 1. If $A$ is invertible, its inverse is unique, and $A^{-1}$ is invertible with $(A^{-1})^{-1}=A$.
>> 2. If $A$ and $B$ are invertible, $AB$ is invertible and $(AB)^{-1}=B^{-1}A^{-1}$.
>
>>[!demostracion] Proof
>> 1. If $AB=BA=I$ and $AC=CA=I$, then $B=BI=B(AC)=(BA)C=IC=C$. That $A^{-1}$ is invertible with inverse $A$ is the same equality $AA^{-1}=A^{-1}A=I$ read the other way around.
>> 2. By associativity, $(AB)(B^{-1}A^{-1})=A(BB^{-1})A^{-1}=AIA^{-1}=AA^{-1}=I$, and similarly $(B^{-1}A^{-1})(AB)=I$.

The reversed order in $(AB)^{-1}=B^{-1}A^{-1}$ is natural: to undo "put on your socks and then your shoes" you have to take off your shoes first.

## The linear group

>[!definicion] Definition
> The set of invertible $n \times n$ matrices over $K$ is denoted $GL_n(K)$ and is called the **general linear group**.

The properties above say that $GL_n(K)$, with the product of matrices, satisfies:
- **It is closed:** the product of two invertible matrices is invertible.
- **It is associative**, because the product of matrices is.
- **It has an identity**, the identity matrix $I$, which is invertible.
- **It has inverses:** if $A \in GL_n(K)$, then $A^{-1} \in GL_n(K)$ too.

A set with an operation satisfying these four properties is a **group**, the central structure of [[Group Theory/index|Group Theory]], defined carefully in [[Definitions of a Group]]. For $n \geq 2$, the example of $R$ and $S$ shows that $GL_n(K)$ is not abelian, that is, its operation is not commutative. For $n=1$, a $1 \times 1$ matrix is an element $a \in K$, and it is invertible if and only if $a \neq 0$, so $GL_1(K)$ is the group of nonzero elements of $K$ under multiplication.

Over a finite field, $GL_n(K)$ is a finite group. For example, in $GL_2(\mathbb{Z}_2)$ the first column can be any nonzero vector of $\mathbb{Z}_2^2$, that is, $\binom10,\binom01,\binom11$, and the second any vector that is neither $0$ nor the first column, so there are $3·2=6$ invertible matrices. That this is the right condition is shown in the third exercise.

## Rotations and reflections of the plane

Let $R_\theta$ be the rotation of the plane by an angle $\theta$ about the origin. It takes $e_1=(1,0)$ to the point at angle $\theta$ on the circle of radius $1$, which is $(\cos\theta,\sin\theta)$, and $e_2=(0,1)$, which has angle $\frac{\pi}{2}$, to the point at angle $\theta+\frac{\pi}{2}$, which is $(-\sin\theta,\cos\theta)$. By the column rule,
$$
R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}.
$$
For $\theta=\frac{\pi}{2}$ we get the matrix $R$ from before.

Now let $S_\varphi$ be the reflection in the line through the origin at angle $\varphi$. A point of the circle at angle $\alpha$ is reflected to the point at angle $2\varphi-\alpha$, because the line lies exactly halfway between the two angles. So $e_1$, at angle $0$, goes to $(\cos 2\varphi,\sin 2\varphi)$, and $e_2$, at angle $\frac{\pi}{2}$, goes to the point at angle $2\varphi-\frac{\pi}{2}$, which is $(\sin 2\varphi,-\cos 2\varphi)$. Thus
$$
S_\varphi=\begin{pmatrix}\cos 2\varphi&\sin 2\varphi\\ \sin 2\varphi&-\cos 2\varphi\end{pmatrix}.
$$
For $\varphi=0$ it is the reflection $S$ in the horizontal axis.

![[complejos-rotacion-y-reflexion.svg|On the left a gray flag-shaped figure and its blue image rotated by an angle theta, with the arrows e1, e2 and their images; on the right the same gray figure and its green image reflected in a dotted orange line that makes an angle phi with the horizontal axis|560]]

*On the left, the rotation $R_\theta$ takes the gray figure to the blue one; the columns of $R_\theta$ are the images of $e_1$ and $e_2$. On the right, the reflection $S_\varphi$ in the orange line takes the gray figure to the green one, which ends up "flipped over".*

Composing rotations adds the angles, and the matrices confirm it: multiplying and using the addition formulas,
$$
R_\alpha R_\beta=\begin{pmatrix}\cos\alpha\cos\beta-\sin\alpha\sin\beta & -(\sin\alpha\cos\beta+\cos\alpha\sin\beta)\\ \sin\alpha\cos\beta+\cos\alpha\sin\beta & \cos\alpha\cos\beta-\sin\alpha\sin\beta\end{pmatrix}=R_{\alpha+\beta}.
$$
It is the same computation as the **product in polar form** of [[Polar Form and Roots of Unity]], and it is no coincidence: multiplying by $e^{i\theta}$ is rotating by $\theta$. In general, multiplying by $a+bi$ sends $x+yi$ to $(ax-by)+(bx+ay)i$, which in coordinates is the matrix $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$. Seen this way, the complex numbers are a special kind of $2 \times 2$ matrix.

The rotations $R_{2\pi k/n}$ and the reflections $S_{\pi k/n}$, with $0 \leq k \leq n-1$, are the $2n$ symmetries of the regular $n$-sided polygon with a vertex at $(1,0)$. So the dihedral group $D_n$ of [[Dihedral Group]] is a subgroup of $GL_2(\mathbb{R})$, and that is why it is the example in [[Representations of the Dihedral Groups]].

## Exercises

>[!ejercicio] Exercise
> Let $A=\begin{pmatrix}1&2\\0&1\end{pmatrix}$ and $B=\begin{pmatrix}1&0\\3&1\end{pmatrix}$. Compute $AB$, $BA$ and $A^n$ for $n \geq 1$.
>>[!demostracion]- Solution
>> $AB=\begin{pmatrix}1+6&2\\3&1\end{pmatrix}=\begin{pmatrix}7&2\\3&1\end{pmatrix}$ and $BA=\begin{pmatrix}1&2\\3&6+1\end{pmatrix}=\begin{pmatrix}1&2\\3&7\end{pmatrix}$, which are different. For the powers, $\begin{pmatrix}1&a\\0&1\end{pmatrix}\begin{pmatrix}1&b\\0&1\end{pmatrix}=\begin{pmatrix}1&a+b\\0&1\end{pmatrix}$, so by induction $A^n=\begin{pmatrix}1&2n\\0&1\end{pmatrix}$.

>[!ejercicio] Exercise
> Prove that $S_\varphi^2=I$ and that $S_\alpha S_\beta=R_{2(\alpha-\beta)}$: composing two reflections gives a rotation. Which rotation is $S_\varphi S_0$?
>>[!demostracion]- Solution
>> With $c=\cos 2\varphi$ and $s=\sin 2\varphi$, $S_\varphi^2=\begin{pmatrix}c&s\\s&-c\end{pmatrix}^2=\begin{pmatrix}c^2+s^2&cs-sc\\sc-cs&s^2+c^2\end{pmatrix}=I$. With $a=2\alpha$ and $b=2\beta$,
>> $$
>> S_\alpha S_\beta=\begin{pmatrix}\cos a\cos b+\sin a\sin b & \cos a\sin b-\sin a\cos b\\ \sin a\cos b-\cos a\sin b & \sin a\sin b+\cos a\cos b\end{pmatrix}=\begin{pmatrix}\cos(a-b)&-\sin(a-b)\\ \sin(a-b)&\cos(a-b)\end{pmatrix},
>> $$
>> by the subtraction formulas, and that is $R_{a-b}=R_{2(\alpha-\beta)}$. In particular, $S_\varphi S_0=R_{2\varphi}$.

>[!ejercicio] Exercise
> Prove that a $2 \times 2$ matrix $A$ over $\mathbb{Z}_2$ is invertible if and only if its columns are nonzero and distinct, and write down the $6$ matrices of $GL_2(\mathbb{Z}_2)$.
>>[!demostracion]- Solution
>> In $\mathbb{Z}_2^2$ there are four vectors, $0,e_1,e_2,e_1+e_2$, and the images under $A$ are $Av=x_1A_1+x_2A_2$ with $x_1,x_2 \in \{0,1\}$, that is, $0,A_1,A_2,A_1+A_2$. If $A_1=0$, $A_2=0$ or $A_1=A_2$ (and then $A_1+A_2=0$), two different vectors have the same image and $A$ is not invertible. If $A_1,A_2$ are nonzero and distinct, $A_1+A_2$ is the third nonzero vector, so the four images are distinct: $v \mapsto Av$ is bijective and $A$ is invertible. The six matrices are
>> $$
>> \begin{pmatrix}1&0\\0&1\end{pmatrix},\ \begin{pmatrix}0&1\\1&0\end{pmatrix},\ \begin{pmatrix}1&1\\0&1\end{pmatrix},\ \begin{pmatrix}1&0\\1&1\end{pmatrix},\ \begin{pmatrix}0&1\\1&1\end{pmatrix},\ \begin{pmatrix}1&1\\1&0\end{pmatrix}.
>> $$

>[!ejercicio] Exercise
> Prove that the matrices of the form $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$, with $a,b \in \mathbb{R}$, multiply like the complex numbers $a+bi$: the product of the matrices of $a+bi$ and $c+di$ is the matrix of $(a+bi)(c+di)$.
>>[!demostracion]- Solution
>> $\begin{pmatrix}a&-b\\b&a\end{pmatrix}\begin{pmatrix}c&-d\\d&c\end{pmatrix}=\begin{pmatrix}ac-bd&-(ad+bc)\\ad+bc&ac-bd\end{pmatrix}$, which is the matrix of the complex number $(ac-bd)+(ad+bc)i=(a+bi)(c+di)$. Sums also correspond, because they are computed entry by entry.
