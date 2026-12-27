---
description: "The determinant as signed area, the formulas for 2x2 and 3x3 matrices, the general definition with permutations, its properties (product, transpose, row operations), why A is invertible if and only if det A ≠ 0, and eigenvalues with the characteristic polynomial."
---
In [[Matrices]] we saw that a matrix may have no inverse, like $\begin{pmatrix}1&0\\0&0\end{pmatrix}$, which flattens the plane onto a line. How can we tell, by looking at the entries, whether a matrix is invertible? For a $2 \times 2$ matrix there is a geometric answer. The matrix sends the square of side $1$ to the parallelogram formed by its two columns, and it is invertible exactly when that parallelogram is not flattened, that is, when its area is not $0$. That area, with a sign, is the **determinant**.

In this article we look at the formulas for the determinant of $2 \times 2$ and $3 \times 3$ matrices, the general definition with permutations, its properties, the proof that $A$ is invertible if and only if $\det A \neq 0$, and its most important application: eigenvalues and the characteristic polynomial, which reappear in [[Matrices and Canonical Forms]] and in [[Representation Theory/index|Representation Theory]]. Throughout the article, $K$ is a field, such as $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ or $\mathbb{Z}_p$, and the matrices are square.

## The 2 × 2 case: a signed area

>[!definicion] Definition
> The **determinant** of a $2 \times 2$ matrix is
> $$
> \det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc.
> $$

The columns are $u=(a,c)$ and $v=(b,d)$. Let us write $u=|u|(\cos\alpha,\sin\alpha)$ and $v=|v|(\cos\beta,\sin\beta)$, as in [[Polar Form and Roots of Unity]]. Then
$$
ad-bc=|u||v|(\cos\alpha\sin\beta-\sin\alpha\cos\beta)=|u|\,|v|\sin(\beta-\alpha).
$$
The area of the parallelogram with sides $u$ and $v$ is the base $|u|$ times the height, and the height is $|v|\,|\sin(\beta-\alpha)|$. Hence **$|\det A|$ is the area of the parallelogram**, and the sign tells the orientation: it is positive if going from the direction of $u$ to that of $v$ means turning counterclockwise (the short way around), and negative if it means turning clockwise.

![[complejos-determinante-area.svg|Two panels: on the left the blue column 3,1 and the orange column 1,2 form a turquoise parallelogram of area 5 with a counterclockwise turning arrow; on the right the same columns in the other order form a purple parallelogram marked minus 5 with a clockwise turning arrow; in both, the gray square of side 1|560]]

*On the left, $\det\begin{pmatrix}3&1\\1&2\end{pmatrix}=6-1=5$: the gray square of area $1$ is transformed into the turquoise parallelogram of area $5$, and from the first column (blue) to the second (orange) we turn counterclockwise. On the right, swapping the columns keeps the same area but reverses the orientation, and the determinant is $-5$.*

In dimension $3$, the determinant is the signed volume of the parallelepiped formed by the three columns. Its formula has six terms:
$$
\det\begin{pmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}&a_{32}&a_{33}\end{pmatrix}=a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{13}a_{22}a_{31}-a_{12}a_{21}a_{33}-a_{11}a_{23}a_{32}.
$$
The positive terms are the diagonals going down to the right, counting those that "wrap around", and the negative ones are those going down to the left. For example,
$$
\det\begin{pmatrix}1&2&3\\0&1&4\\5&6&0\end{pmatrix}=0+40+0-15-0-24=1.
$$

## The general definition

In the $3 \times 3$ formula, each term takes exactly one entry from each row and from each column. Choosing one entry from each row without repeating columns is choosing a **permutation** $\sigma$ of $\{1,\dots,n\}$: in row $i$ we take column $\sigma(i)$. For example, $a_{12}a_{23}a_{31}$ corresponds to $\sigma(1)=2$, $\sigma(2)=3$, $\sigma(3)=1$. The sign of each term is the **sign** of the permutation, which is studied in [[Sign of a Permutation and the Alternating Group]]. We summarize: $S_n$ is the set of permutations of $\{1,\dots,n\}$, an **inversion** of $\sigma$ is a pair $i<j$ with $\sigma(i)>\sigma(j)$, and $\mathrm{sgn}(\sigma)=(-1)^{N}$, where $N$ is the number of inversions. That article proves the three facts we use:
1. $\mathrm{sgn}(\sigma\tau)=\mathrm{sgn}(\sigma)\,\mathrm{sgn}(\tau)$, where $\sigma\tau$ is the composition.
2. A **transposition**, which swaps two elements and fixes the rest, has sign $-1$.
3. $\mathrm{sgn}(\sigma^{-1})=\mathrm{sgn}(\sigma)$, which follows from 1, because $\mathrm{sgn}(\sigma)\mathrm{sgn}(\sigma^{-1})=\mathrm{sgn}(\mathrm{id})=1$.

>[!definicion] Definition
> The **determinant** of an $n \times n$ matrix $A=(a_{ij})$ is
> $$
> \det A=\sum_{\sigma \in S_n}\mathrm{sgn}(\sigma)\,a_{1\sigma(1)}a_{2\sigma(2)}\cdots a_{n\sigma(n)}.
> $$

For $n=2$ there are two permutations: the identity gives $a_{11}a_{22}$ and the transposition gives $-a_{12}a_{21}$, as before. For $n=3$ there are $6$ and we get the earlier formula. For $n=4$ there are already $24$ terms: the definition is for proving properties, and the properties are for computing.

## Properties

The **transpose** of $A$ is the matrix $A^{T}$ whose rows are the columns of $A$: $(A^T)_{ij}=a_{ji}$.

>[!general] Properties of the determinant
>>[!teorema] Theorem
>> Let $A$ be an $n \times n$ matrix.
>> 1. $\det A^T=\det A$.
>> 2. $\det A$ is linear in each row: if row $r$ is $\lambda u+\mu w$, then $\det A=\lambda\det A_u+\mu\det A_w$, where $A_u$ and $A_w$ are $A$ with row $r$ replaced by $u$ and by $w$.
>> 3. If two rows are swapped, the determinant changes sign.
>> 4. If two rows are equal, $\det A=0$.
>> 5. If a multiple of one row is added to another, the determinant does not change.
>> 6. If $A$ is triangular (all entries below the diagonal are $0$, or all those above), $\det A$ is the product of the diagonal. In particular, $\det I=1$.
>>
>> By part 1, parts 2 to 5 also hold for columns.
>
>>[!demostracion] Proof
>> 1. Reordering the factors of each term according to the column, $a_{1\sigma(1)}\cdots a_{n\sigma(n)}=a_{\sigma^{-1}(1)1}\cdots a_{\sigma^{-1}(n)n}$. Since $\sigma \mapsto \sigma^{-1}$ runs through all of $S_n$ and $\mathrm{sgn}(\sigma^{-1})=\mathrm{sgn}(\sigma)$, the sum is $\sum_\tau \mathrm{sgn}(\tau)\,a_{\tau(1)1}\cdots a_{\tau(n)n}=\det A^T$.
>> 2. Each term has exactly one factor from row $r$, which is $\lambda u_{\sigma(r)}+\mu w_{\sigma(r)}$. Distributing, the term splits into $\lambda$ times the term of $A_u$ plus $\mu$ times that of $A_w$.
>> 3. Let $\tau$ be the transposition of rows $r$ and $s$, and $B$ the matrix with those rows swapped, that is, $b_{ij}=a_{\tau(i)j}$. Reordering the factors with $i \mapsto \tau(i)$, $b_{1\sigma(1)}\cdots b_{n\sigma(n)}=a_{1\,\sigma\tau(1)}\cdots a_{n\,\sigma\tau(n)}$. Since $\rho=\sigma\tau$ runs through $S_n$ as $\sigma$ does, and $\mathrm{sgn}(\sigma)=\mathrm{sgn}(\rho\tau)=-\mathrm{sgn}(\rho)$, we get $\det B=-\det A$.
>> 4. Let $r$ and $s$ be the equal rows and $\tau$ their transposition. We group the permutations into pairs $\{\sigma,\sigma\tau\}$; they are pairs, because $\sigma\tau \neq \sigma$ and $(\sigma\tau)\tau=\sigma$. Since rows $r$ and $s$ are equal, the products for $\sigma$ and for $\sigma\tau$ are equal (the second takes from row $r$ what the first takes from row $s$, and vice versa), but their signs are opposite. Each pair adds up to $0$.
>> 5. If $\lambda$ times row $s$ is added to row $r$, by part 2 the determinant becomes $\det A+\lambda\det A'$, where $A'$ has row $s$ repeated in place $r$. By part 4, $\det A'=0$.
>> 6. Let $A$ be triangular with zeros below the diagonal, that is, $a_{ij}=0$ if $i>j$. If $\sigma \neq \mathrm{id}$, there is an $i$ with $\sigma(i)<i$, because if $\sigma(i) \geq i$ for all $i$, starting with $i=n$ we get $\sigma(n)=n$, then $\sigma(n-1)=n-1$, and so on. That term contains $a_{i\sigma(i)}=0$. Only the term of the identity remains, $a_{11}\cdots a_{nn}$. The other case follows from part 1.

In part 4 it is not enough to say that swapping the two equal rows gives $\det A=-\det A$: that only gives $2\det A=0$, and in $\mathbb{Z}_2$ we have $2=0$. The proof with pairs works over any field.

Parts 3, 5 and 6 give the practical way of computing: we do row operations until we reach a triangular matrix, keeping count of the swaps. For example, subtracting the first row from the second and from the third, and then $3$ times the second from the third,
$$
\det\begin{pmatrix}1&1&1\\1&2&3\\1&4&9\end{pmatrix}=\det\begin{pmatrix}1&1&1\\0&1&2\\0&3&8\end{pmatrix}=\det\begin{pmatrix}1&1&1\\0&1&2\\0&0&2\end{pmatrix}=2,
$$
which is the product of the diagonal, $1·1·2$.

>[!general] The determinant of a product
>>[!teorema] Theorem
>> For $n \times n$ matrices $A$ and $B$, $\det(AB)=\det A\,\det B$.
>
>>[!demostracion] Proof
>> Let $A_1,\dots,A_n$ be the columns of $A$. By [[Matrices]], column $k$ of $AB$ is $AB_k=\sum_j b_{jk}A_j$. Using that the determinant is linear in each column, we can expand column by column:
>> $$
>> \det(AB)=\sum_{f}b_{f(1)1}\,b_{f(2)2}\cdots b_{f(n)n}\,\det\big(A_{f(1)},\dots,A_{f(n)}\big),
>> $$
>> where $f$ runs over all functions from $\{1,\dots,n\}$ to itself and $(A_{f(1)},\dots,A_{f(n)})$ is the matrix with those columns. If $f$ is not injective, that matrix has two equal columns and its determinant is $0$. If $f=\sigma$ is a permutation, writing it as a composition of $t$ transpositions, the matrix $(A_{\sigma(1)},\dots,A_{\sigma(n)})$ is obtained from $A$ by $t$ column swaps, so its determinant is $(-1)^t\det A=\mathrm{sgn}(\sigma)\det A$. Hence
>> $$
>> \det(AB)=\det A\sum_{\sigma\in S_n}\mathrm{sgn}(\sigma)\,b_{\sigma(1)1}\cdots b_{\sigma(n)n}=\det A\,\det B^T=\det A\,\det B.
>> $$

Geometrically, $|\det A|$ is the factor by which $A$ multiplies areas, and doing $B$ and then $A$ multiplies them first by $|\det B|$ and then by $|\det A|$.

## Invertible matrices

>[!general] Invertibility and the determinant
>>[!teorema] Theorem
>> An $n \times n$ matrix $A$ is invertible if and only if $\det A \neq 0$. In that case, $\det(A^{-1})=\frac{1}{\det A}$. For $n=2$, if $ad-bc \neq 0$,
>> $$
>> \begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.
>> $$
>
>>[!demostracion] Proof
>> If $A$ is invertible, by **the determinant of a product**, $\det A\,\det(A^{-1})=\det(AA^{-1})=\det I=1$, so $\det A \neq 0$ and $\det(A^{-1})=\frac{1}{\det A}$. For $n=2$, multiplying,
>> $$
>> \begin{pmatrix}a&b\\c&d\end{pmatrix}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}=\begin{pmatrix}ad-bc&0\\0&ad-bc\end{pmatrix}=(ad-bc)I,
>> $$
>> and likewise in the other order, so if $ad-bc \neq 0$ the matrix in the statement is the inverse. For general $n$, suppose that $\det A \neq 0$. If a column of $A$ were a linear combination of the others, $A_r=\sum_{j\neq r}\lambda_jA_j$, by linearity in column $r$ the determinant would be a sum of determinants with a repeated column, that is, $0$. Hence the $n$ columns are linearly independent, and $n$ independent vectors of $K^n$ form a basis, by [[Vector Spaces over a Field]]. Thus every $w \in K^n$ can be written in a unique way as $w=x_1A_1+\cdots+x_nA_n=Av$: the function $v \mapsto Av$ is bijective. Its inverse is also linear (if $Av=w$ and $Av'=w'$, then $A(v+v')=w+w'$ and $A(\lambda v)=\lambda w$), so it has a matrix, which is $A^{-1}$.

For general $n$ there is also a formula for the inverse, using the so-called adjugate matrix, which generalizes the $2 \times 2$ one, but the guide does not need it.

The theorem says that $GL_n(K)$ consists of the matrices with nonzero determinant, and the product formula says that $\det:GL_n(K) \to K^{\times}$ respects products, where $K^\times$ is the group of nonzero elements of $K$. In the language of [[Homomorphisms and Isomorphisms]], $\det$ is a group homomorphism.

## Eigenvalues and the characteristic polynomial

The matrix $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ does something simple that cannot be seen in its entries: $A\binom11=\binom33$ and $A\binom{1}{-1}=\binom{1}{-1}$. It stretches the diagonal $y=x$ by $3$ and leaves the diagonal $y=-x$ fixed. The directions that a matrix only stretches describe it better than its entries do.

>[!definicion] Definition
> Let $A$ be an $n \times n$ matrix over $K$. An element $\lambda \in K$ is an **eigenvalue** of $A$ if there exists a $v \in K^n$, $v \neq 0$, with $Av=\lambda v$. Such a $v$ is an **eigenvector** with eigenvalue $\lambda$. The **characteristic polynomial** of $A$ is $p_A(x)=\det(xI-A)$.

In $xI-A$, the variable $x$ is on the diagonal, so the determinant formula gives a polynomial in $x$ of degree $n$, with leading coefficient $1$, which comes from the product of the diagonal. For $n=2$,
$$
p_A(x)=\det\begin{pmatrix}x-a&-b\\-c&x-d\end{pmatrix}=x^2-(a+d)x+(ad-bc).
$$

>[!general] Eigenvalues and the characteristic polynomial
>>[!teorema] Theorem
>> $\lambda \in K$ is an eigenvalue of $A$ if and only if $p_A(\lambda)=0$. In particular, an $n \times n$ matrix has at most $n$ eigenvalues.
>
>>[!demostracion] Proof
>> $Av=\lambda v$ is equivalent to $(\lambda I-A)v=0$. If there is such a $v \neq 0$, then $\lambda I-A$ is not invertible, because it sends both $v$ and $0$ to $0$, and by the previous theorem $p_A(\lambda)=\det(\lambda I-A)=0$. Conversely, if $\det(\lambda I-A)=0$, the proof of the previous theorem shows that the columns $C_1,\dots,C_n$ of $\lambda I-A$ are not independent: there are $x_1,\dots,x_n$, not all $0$, with $x_1C_1+\cdots+x_nC_n=0$, that is, $(\lambda I-A)v=0$ with $v=(x_1,\dots,x_n) \neq 0$. The last claim follows from the fact that a polynomial of degree $n$ has at most $n$ roots in a field, as we see in [[Polynomials over a Field]].

**A $2 \times 2$ example.** For $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, $p_A(x)=x^2-4x+3=(x-1)(x-3)$. The eigenvalues are $1$ and $3$. For $\lambda=3$ we solve $(3I-A)v=0$, that is, $\begin{pmatrix}1&-1\\-1&1\end{pmatrix}v=0$, which gives $v=\binom11$; for $\lambda=1$ we get $v=\binom{1}{-1}$. These are the two diagonals from the beginning.

**A $3 \times 3$ example.** Let $B=\begin{pmatrix}2&1&0\\1&3&1\\0&1&2\end{pmatrix}$. With the $3 \times 3$ formula,
$$
p_B(x)=\det\begin{pmatrix}x-2&-1&0\\-1&x-3&-1\\0&-1&x-2\end{pmatrix}=(x-2)^2(x-3)-(x-2)-(x-2)=(x-2)\big((x-2)(x-3)-2\big),
$$
and since $(x-2)(x-3)-2=x^2-5x+4=(x-1)(x-4)$, the eigenvalues are $1,2,4$. Solving each system gives the eigenvectors $(1,-1,1)$, $(1,0,-1)$ and $(1,2,1)$. For example, $B(1,2,1)=(2+2,\,1+6+1,\,2+2)=(4,8,4)=4\,(1,2,1)$.

**A rotation has no fixed directions.** The quarter-turn rotation $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ has $p_R(x)=x^2+1$, which has no real roots: no direction of the plane stays the same when rotated. But over $\mathbb{C}$ it has the roots $\pm i$, and for example $R\binom{1}{-i}=\binom{i}{1}=i\binom{1}{-i}$. This is general: by the [[Fundamental Theorem of Algebra]], every complex matrix has an eigenvalue. This is why [[Representation Theory/index|Representation Theory]] works over $\mathbb{C}$, and it is the starting point of the Jordan form in [[Matrices and Canonical Forms]].

## Exercises

>[!ejercicio] Exercise
> Prove that if $A$ is $n \times n$ and $\lambda \in K$, then $\det(\lambda A)=\lambda^n\det A$. Deduce that if $n$ is odd and $A^T=-A$ over $\mathbb{R}$, then $\det A=0$.
>>[!demostracion]- Solution
>> $\lambda A$ has each of its $n$ rows multiplied by $\lambda$, and by linearity in each row each one contributes a factor $\lambda$. If $A^T=-A$, then $\det A=\det A^T=\det(-A)=(-1)^n\det A=-\det A$, so $2\det A=0$ and, in $\mathbb{R}$, $\det A=0$.

>[!ejercicio] Exercise
> Compute the inverse of $\begin{pmatrix}3&1\\5&2\end{pmatrix}$ and check the result.
>>[!demostracion]- Solution
>> The determinant is $6-5=1$, so the inverse is $\begin{pmatrix}2&-1\\-5&3\end{pmatrix}$. Indeed, $\begin{pmatrix}3&1\\5&2\end{pmatrix}\begin{pmatrix}2&-1\\-5&3\end{pmatrix}=\begin{pmatrix}6-5&-3+3\\10-10&-5+6\end{pmatrix}=I$.

>[!ejercicio] Exercise
> Two matrices $A$ and $B$ are **similar** if $B=PAP^{-1}$ for some invertible $P$. Prove that similar matrices have the same determinant and the same characteristic polynomial.
>>[!demostracion]- Solution
>> By **the determinant of a product**, $\det B=\det P\,\det A\,\det(P^{-1})=\det P\,\det A\,\frac{1}{\det P}=\det A$. For the characteristic polynomial, $xI-B=P(xI)P^{-1}-PAP^{-1}=P(xI-A)P^{-1}$, and the same argument gives $\det(xI-B)=\det(xI-A)$. (The product formula holds for matrices whose entries are polynomials, because its proof uses only sums and products.)

>[!ejercicio] Exercise
> Compute the eigenvalues over $\mathbb{C}$ of the rotation $R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$ and those of the reflection $S_\varphi=\begin{pmatrix}\cos 2\varphi&\sin 2\varphi\\ \sin 2\varphi&-\cos 2\varphi\end{pmatrix}$ from [[Matrices]]. What is the determinant of each?
>>[!demostracion]- Solution
>> $p_{R_\theta}(x)=x^2-2\cos\theta\,x+1$, whose roots are $\cos\theta \pm \sqrt{\cos^2\theta-1}=\cos\theta \pm i\sin\theta$, that is, $e^{i\theta}$ and $e^{-i\theta}$. For the reflection, the trace $a+d$ is $0$ and $ad-bc=-\cos^2 2\varphi-\sin^2 2\varphi=-1$, so $p_{S_\varphi}(x)=x^2-1$ and the eigenvalues are $1$ (the mirror line, which stays fixed) and $-1$ (the perpendicular line, which gets flipped). The determinants are $\det R_\theta=\cos^2\theta+\sin^2\theta=1$ and $\det S_\varphi=-1$: rotations preserve orientation and reflections reverse it.
