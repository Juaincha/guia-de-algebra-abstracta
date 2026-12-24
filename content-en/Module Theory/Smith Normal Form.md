---
description: "Matrices with entries in a ring, elementary row and column operations, and the Smith normal form: every matrix over a Euclidean domain can be brought to a diagonal d_1, d_2, ... with each d_i dividing the next."
---
Over a field, every matrix can be brought by row and column operations to a diagonal matrix with ones and zeros, and the number of ones is the rank. Over a ring like $\mathbb{Z}$ we cannot divide, and the best we can achieve is a diagonal of numbers that successively divide each other. That is the Smith normal form, and it is the computation behind the [[Structure Theorem for Modules]]. Throughout the article, $R$ is a **Euclidean domain** with norm $\delta$, as in [[Euclidean Domains]]: an integral domain where, for $a$ and $b \neq 0$, there exist $q,r$ with $a=qb+r$ and $r=0$ or $\delta(r)<\delta(b)$. The examples are $\mathbb{Z}$, with $\delta(a)=|a|$, and $K[x]$, with $\delta(f)=\deg f$.

Why do we care about diagonalizing? Because a diagonal matrix can be read off immediately. If the columns of $\begin{pmatrix} 2 & 0 \\ 0 & 4 \end{pmatrix}$ are the relations of a module, the module is $\mathbb{Z}^2/\langle (2,0),(0,4) \rangle \cong \mathbb{Z}_2 \oplus \mathbb{Z}_4$, for the same reason as in the figure in [[Submodules and Quotient Modules]], where $\langle (2,0),(0,3) \rangle$ gives $\mathbb{Z}_2 \oplus \mathbb{Z}_3$. With an arbitrary matrix, such as $\begin{pmatrix} 6 & 4 \\ 4 & 6 \end{pmatrix}$, we cannot see which module results; with its Smith form, we can. That connection is developed in [[Structure Theorem for Modules]].

## Matrices over a ring

An $n \times m$ matrix with entries in $R$ is added and multiplied just as over $\mathbb{R}$, with the formula $(AB)_{ij}=\sum_k A_{ik}B_{kj}$, and the product is associative by the same computation. An $n \times m$ matrix $A$ defines a module homomorphism $R^m \to R^n$, $v \mapsto Av$, writing the elements of $R^m$ as columns. A square matrix $P$ is **invertible** if there is a $P^{-1}$ with $PP^{-1}=P^{-1}P=I$; in that case, $v \mapsto Pv$ is an isomorphism from $R^n$ to itself.

>[!definicion] Definition
> The **elementary row operations** on a matrix are:
> 1. Swapping two rows.
> 2. Adding to a row a multiple $c \in R$ of another row.
> 3. Multiplying a row by a unit $u \in R^{\times}$.
>
> The elementary column operations are defined in the same way.

Each row operation amounts to multiplying on the left by an invertible matrix: the one obtained by applying that operation to the identity. For example, adding $c$ times row $j$ to row $i$ amounts to multiplying by $I+cE_{ij}$, where $E_{ij}$ has a $1$ in position $(i,j)$ and zeros elsewhere, and its inverse is $I-cE_{ij}$. Swapping rows is undone by swapping them again, and multiplying by $u$ is undone by multiplying by $u^{-1}$. Likewise, column operations amount to multiplying on the right by invertible matrices. So, if $D$ is obtained from $A$ by elementary operations, then $D=PAQ$ with $P$ and $Q$ invertible.

## The theorem

>[!general] Smith normal form
>>[!teorema] Theorem
>> Every $n \times m$ matrix $A$ with entries in $R$ can be brought by elementary row and column operations to a matrix
>>
>> $$
>> D=\begin{pmatrix} d_1 & & & & \\ & \ddots & & & \\ & & d_k & & \\ & & & 0 & \\ & & & & \ddots \end{pmatrix},
>> $$
>>
>> with zeros off the diagonal, $d_1,\dots,d_k$ different from $0$ and $d_1 \mid d_2 \mid \cdots \mid d_k$. That is, $D=PAQ$ with $P,Q$ invertible.
>
>>[!demostracion] Proof
>> By induction on the size of the matrix. If $A=0$, there is nothing to do. If not, we will make the $(1,1)$ entry divide all the others and make the rest of the first row and of the first column $0$. To do this we repeat the following step.
>>
>> _Step._ By swapping rows and columns, we put in position $(1,1)$ an entry other than $0$ with the smallest possible norm; call it $a$.
>> - If some entry $b$ of the first column is not a multiple of $a$, we divide: $b=qa+r$ with $r \neq 0$ and $\delta(r)<\delta(a)$. Subtracting $q$ times row $1$ from the row of $b$, we get $r$ in its place. We start the step over, now with an entry of norm less than $\delta(a)$.
>> - The same if an entry of the first row is not a multiple of $a$, with columns.
>> - If all the entries of the first row and the first column are multiples of $a$, by subtracting multiples of row $1$ and of column $1$ we make them $0$. If now some other entry $b$ is not a multiple of $a$, we add its row to row $1$, and $b$ ends up in the first row without being a multiple of $a$: we go back to the first case.
>>
>> Each time we start over, the norm of the $(1,1)$ entry strictly decreases, and a sequence of natural numbers cannot decrease forever. Hence at some point the $(1,1)$ entry is a $d_1$ that divides all the others, and the rest of the first row and column is $0$:
>>
>> $$
>> \begin{pmatrix} d_1 & 0 \\ 0 & A' \end{pmatrix}.
>> $$
>>
>> The entries of $A'$ are multiples of $d_1$. By the induction hypothesis, $A'$ can be brought to a form $\mathrm{diag}(d_2,\dots,d_k,0,\dots)$ with operations that do not touch the first row or the first column. Those operations only add multiples of rows and columns of $A'$, whose entries are multiples of $d_1$, so $d_2$ is still a multiple of $d_1$. Therefore $d_1 \mid d_2 \mid \cdots \mid d_k$.

One can prove that the $d_i$ are determined by $A$ up to multiplication by units: they are called the **invariant factors** of $A$. In $\mathbb{Z}$, choosing them positive, they are unique. For the first one, the reason is simple.

>[!general] The first invariant factor
>>[!teorema] Theorem
>> If $A \neq 0$, the ideal generated by the entries of $A$ is $\langle d_1 \rangle$. That is, $d_1$ is the greatest common divisor of the entries of $A$, up to a unit.
>
>>[!demostracion] Proof
>> Let $I(A)$ be the ideal generated by the entries of $A$. An elementary operation replaces each entry by a combination with coefficients in $R$ of entries of $A$, so the new matrix $A'$ satisfies $I(A') \subseteq I(A)$. Since each elementary operation is undone by another elementary operation, also $I(A) \subseteq I(A')$. Hence $I(A)=I(D)$, and since $d_1$ divides all the entries of $D$, $I(D)=\langle d_1 \rangle$.

With a little more work, the same argument with the determinants of the $i \times i$ submatrices shows that $d_1d_2\cdots d_i$ is the greatest common divisor of those determinants, and from there comes the uniqueness of all the $d_i$. For a $2 \times 2$ matrix with determinant other than $0$, this gives a quick way to compute them: $d_1$ is the greatest common divisor of the entries and $d_1d_2$ is $\det A$ up to a unit.

## An example

Let $A=\begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}$ over $\mathbb{Z}$. The entry with the smallest absolute value is $2$, which is already in $(1,1)$ and divides $4$ and $6$. Subtracting $3$ times row $1$ from row $2$, and then $2$ times column $1$ from column $2$:

$$
\begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix} \to \begin{pmatrix} 2 & 4 \\ 0 & -4 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & -4 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & 4 \end{pmatrix},
$$

where the last step multiplies row $2$ by the unit $-1$. The invariant factors are $2$ and $4$.

In that example we did not need to divide. Let us look at one where we do. Let $B=\begin{pmatrix} 6 & 4 \\ 4 & 6 \end{pmatrix}$. The entry with the smallest absolute value is $4$; swapping the columns we put it in $(1,1)$. The first row now contains $6$, which is not a multiple of $4$: since $6=1·4+2$, we subtract column $1$ from column $2$, and the remainder $2$ appears. That $2$ is smaller than $4$, so the step starts over with it:

$$
\begin{pmatrix} 6 & 4 \\ 4 & 6 \end{pmatrix} \to \begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix} \to \begin{pmatrix} 4 & 2 \\ 6 & -2 \end{pmatrix} \to \begin{pmatrix} 2 & 4 \\ -2 & 6 \end{pmatrix} \to \begin{pmatrix} 2 & 4 \\ 0 & 10 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & 10 \end{pmatrix}.
$$

The steps are: swap columns, subtract column $1$ from column $2$, swap columns, add row $1$ to row $2$, and subtract $2$ times column $1$ from column $2$. The invariant factors are $2$ and $10$. It is the Euclidean algorithm, applied to the entries of the matrix. A check: the elementary operations we used change the determinant at most by a sign, and indeed $\det B=36-16=20=2·10$. And by **the first invariant factor**, $d_1$ had to be $\gcd(6,4,4,6)=2$.

## Exercises

>[!ejercicio] Exercise
> Compute the Smith normal form of $\begin{pmatrix} 2 & 1 \\ -1 & 2 \end{pmatrix}$ over $\mathbb{Z}$.
>>[!demostracion]- Solution
>> Swapping the columns, the entry $1$ ends up in $(1,1)$: $\begin{pmatrix} 1 & 2 \\ 2 & -1 \end{pmatrix}$. Subtracting $2$ times row $1$ from row $2$: $\begin{pmatrix} 1 & 2 \\ 0 & -5 \end{pmatrix}$. Subtracting $2$ times column $1$ from column $2$ and changing the sign of row $2$: $\begin{pmatrix} 1 & 0 \\ 0 & 5 \end{pmatrix}$. The invariant factors are $1$ and $5$.

>[!ejercicio] Exercise
> Compute the Smith normal form of $\begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$ over $\mathbb{Z}$.
>>[!demostracion]- Solution
>> The matrix is diagonal, but $2 \nmid 3$. Adding row $2$ to row $1$: $\begin{pmatrix} 2 & 3 \\ 0 & 3 \end{pmatrix}$. Subtracting column $1$ from column $2$: $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$. Swapping columns, $\begin{pmatrix} 1 & 2 \\ 3 & 0 \end{pmatrix}$, and clearing the first row and column, $\begin{pmatrix} 1 & 0 \\ 0 & -6 \end{pmatrix}$, which after a sign change gives $\mathrm{diag}(1,6)$. This is the Chinese remainder theorem: $\mathbb{Z}_2 \oplus \mathbb{Z}_3 \cong \mathbb{Z}_6$.

>[!ejercicio] Exercise
> Prove that if $P$ is invertible over $\mathbb{Z}$, then $\det P=\pm 1$.
>>[!demostracion]- Solution
>> The determinant is multiplicative, with the same proof as over $\mathbb{R}$, so $\det P·\det P^{-1}=\det I=1$. Since both determinants are integers, $\det P$ is a unit of $\mathbb{Z}$, that is, $\pm 1$.
