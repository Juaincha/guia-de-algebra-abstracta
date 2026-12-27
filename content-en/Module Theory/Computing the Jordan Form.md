---
description: "How to find the Jordan form of a matrix in practice: from the invariant factors, or by counting dimensions of kernels of (A - λI)^k, which tell how many blocks there are of each size. Includes how to build a Jordan basis with chains, and the powers of a Jordan block."
---
The **Jordan form** theorem, from [[Matrices and Canonical Forms]], says that over $\mathbb{C}$ every matrix is similar to a block diagonal matrix with Jordan blocks $J_e(\lambda)$, but it does not say which blocks or how to find the basis. In this article we see two ways of knowing which blocks appear, one with the invariant factors from [[Invariant Factors of a Matrix]] and another using only ranks of matrices, and how to build a Jordan basis. Throughout the article, $A$ is an $n \times n$ matrix over $\mathbb{C}$; eigenvalues and the characteristic polynomial are introduced from scratch in [[Determinants]].

## From the invariant factors

In [[Matrices and Canonical Forms]], each invariant factor $d_i$ splits, by the **Chinese remainder theorem for polynomials**, according to its roots: if $d_i=(x-\lambda_1)^{e_1}\cdots(x-\lambda_s)^{e_s}$, it contributes the blocks $J_{e_1}(\lambda_1),\dots,J_{e_s}(\lambda_s)$. The powers $(x-\lambda)^e$ that appear are called the **elementary divisors** of $A$.

For example, if the invariant factors are $x-2$ and $(x-2)^2(x+1)$, the elementary divisors are $x-2$, $(x-2)^2$ and $x+1$, and the Jordan form is

$$
J_1(2) \oplus J_2(2) \oplus J_1(-1)=\begin{pmatrix} 2 & & & \\ & 2 & 1 & \\ & & 2 & \\ & & & -1 \end{pmatrix}.
$$

This method is complete, but it requires computing a Smith form with polynomials. There is another one that only uses ranks of numerical matrices.

## Counting kernels

The idea can be seen in a single block. Let $N=J_e(\lambda)-\lambda I$, which has ones just above the diagonal and zeros elsewhere. In the basis $w_1,\dots,w_e$ of the block, $N$ sends $w_j$ to $w_{j-1}$ and $w_1$ to $0$: it is the chain $w_e \mapsto w_{e-1} \mapsto \cdots \mapsto w_1 \mapsto 0$. Applying $N^k$ goes down $k$ steps, so $N^k$ sends to $0$ exactly the first $k$ vectors of the chain, or all of them if the chain is shorter:

$$
\dim \ker N^k=\min(k,e).
$$

On the other hand, for a block $J_e(\mu)$ with $\mu \neq \lambda$, the matrix $J_e(\mu)-\lambda I$ is triangular with $\mu-\lambda \neq 0$ on the diagonal, so it is invertible and its kernel is $\{0\}$, as is the kernel of all its powers.

>[!general] Number of blocks of each size
>>[!teorema] Theorem
>> Let $\lambda$ be an eigenvalue of $A$, and let $r_k=\dim\ker(A-\lambda I)^k$, with $r_0=0$. For each $k \geq 1$, the number of Jordan blocks of $A$ with value $\lambda$ and size at least $k$ is $r_k-r_{k-1}$.
>
>>[!demostracion] Proof
>> If $B=PAP^{-1}$, then $(B-\lambda I)^k=P(A-\lambda I)^kP^{-1}$, and $v \mapsto Pv$ sends the kernel of one onto the kernel of the other, so $r_k$ does not change when $A$ is replaced by its Jordan form $J$. In $J$, the matrix $(J-\lambda I)^k$ is block diagonal, and its kernel is the sum of the kernels of the blocks. By the above,
>>
>> $$
>> r_k=\sum_{\text{blocks } J_e(\lambda)} \min(k,e).
>> $$
>>
>> When going from $k-1$ to $k$, the term $\min(k,e)$ goes up by $1$ if $e \geq k$ and does not change if $e<k$. Hence $r_k-r_{k-1}$ is the number of blocks with $e \geq k$.

A convenient way to organize the count is a dot diagram, with one column per block and one row for each value of $k$. Row $k$ has $r_k-r_{k-1}$ dots, and each column, read from bottom to top, is a chain of vectors that $A-\lambda I$ moves down one step at a time.

![[modulos-cadenas-jordan.svg|Four columns of dots of heights 3, 2, 2 and 1, one per Jordan block; downward arrows labeled A minus lambda I join the dots of each column and the last arrow of each one reaches 0; on the left, each row shows how many dots it has: r1 equals 4, r2 minus r1 equals 3, r3 minus r2 equals 1|560]]

*Blocks of sizes $3$, $2$, $2$ and $1$ for the same $\lambda$. Row $k$ has $r_k-r_{k-1}$ dots, which are the blocks of size at least $k$. Here $r_1=4$, $r_2=7$ and $r_3=8$.*

## An example with its basis

Let

$$
B=\begin{pmatrix} 1 & 1 & 0 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}.
$$

It is triangular with ones on the diagonal, so its only eigenvalue is $1$. The matrix $B-I$ sends $e_2 \mapsto e_1$ and $e_4 \mapsto e_2$, and $e_1$ and $e_3$ to $0$. So:
- $B-I$ has rank $2$, and $r_1=4-2=2$.
- $(B-I)^2$ sends $e_4 \mapsto e_1$ and everything else to $0$, so it has rank $1$ and $r_2=3$.
- $(B-I)^3=0$, and $r_3=4$.

The differences are $r_1-r_0=2$, $r_2-r_1=1$ and $r_3-r_2=1$: there are two blocks, one of size at least $3$ and another of size $1$. The Jordan form is $J_3(1) \oplus J_1(1)$.

For the basis, we go through the chains from the top. A vector that $(B-I)^2$ does not kill is $e_4$, and its chain is $e_4 \mapsto (B-I)e_4=e_2 \mapsto (B-I)e_2=e_1 \mapsto 0$. We still need an eigenvector that is not in that chain, and $e_3$ works. In the basis $e_1,e_2,e_4,e_3$, the matrix of $B$ is

$$
\begin{pmatrix} 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}=J_3(1) \oplus J_1(1).
$$

In general, the basis is built in the same way, one eigenvalue at a time. For each $\lambda$, with $N=A-\lambda I$:
1. Compute the $r_k$ until they stop growing, and with them the sizes of the blocks.
2. Go through the levels from the highest one down. At level $k$, choose as many new vectors as there are blocks of size exactly $k$, inside $\ker N^k$, so that no nontrivial combination of them and of the level-$k$ vectors of the chains already started lies in $\ker N^{k-1}$.
3. Each new vector $v$ starts a chain $v,\ Nv,\ N^2v,\dots,N^{k-1}v$, whose last vector is an eigenvector.

One can prove that the chains of all the eigenvalues, together, form a basis, and that in it, ordering each chain from the eigenvector upward, the matrix is the Jordan form. In the example, level $3$ gave $e_4$, level $2$ needed no new vectors, because there are no blocks of size exactly $2$, and level $1$ gave $e_3$, which is not a combination of $e_1$, the level-$1$ vector of the chain already started.

## Powers of a Jordan block

One reason to look for the Jordan form is to compute powers. If $A=PJP^{-1}$, then $A^m=PJ^mP^{-1}$, and the powers of $J$ are computed block by block. In a block, $J_e(\lambda)=\lambda I+N$ with $N^e=0$, and since $\lambda I$ and $N$ commute, the binomial theorem holds:

$$
J_e(\lambda)^m=\sum_{j=0}^{e-1}\binom{m}{j}\lambda^{m-j}N^j.
$$

For $e=2$, this is $J_2(\lambda)^m=\begin{pmatrix} \lambda^m & m\lambda^{m-1} \\ 0 & \lambda^m \end{pmatrix}$. The factor $m$ explains a phenomenon of recurrences. The sequence $a_{m+2}=4a_{m+1}-4a_m$ satisfies

$$
\begin{pmatrix} a_{m+1} \\ a_{m+2} \end{pmatrix}=\begin{pmatrix} 0 & 1 \\ -4 & 4 \end{pmatrix}\begin{pmatrix} a_m \\ a_{m+1} \end{pmatrix},
$$

and the matrix has characteristic polynomial $x^2-4x+4=(x-2)^2$. It is not $2I$, so it is not diagonalizable, and its Jordan form is $J_2(2)$. By the formula for powers, $a_m$ is a combination of $2^m$ and $m\,2^{m-1}$, that is, $a_m=(c+dm)\,2^m$. For example, with $a_0=1$ and $a_1=4$, we get $a_m=(1+m)\,2^m$: $a_2=12=4·4-4·1$.

## Exercises

>[!ejercicio] Exercise
> A $6 \times 6$ matrix $A$ has a single eigenvalue $\lambda$, with $r_1=3$, $r_2=5$ and $r_3=6$. What is its Jordan form?
>>[!demostracion]- Solution
>> The differences are $3$, $2$ and $1$: there are $3$ blocks, $2$ of size at least $2$ and $1$ of size at least $3$. The sizes are $3$, $2$ and $1$, and the form is $J_3(\lambda) \oplus J_2(\lambda) \oplus J_1(\lambda)$.

>[!ejercicio] Exercise
> Prove that a matrix is diagonalizable if and only if $r_1=r_2$ for each eigenvalue.
>>[!demostracion]- Solution
>> $A$ is diagonalizable if and only if all its blocks have size $1$, that is, if for each $\lambda$ there are no blocks of size at least $2$. By the **number of blocks of each size**, that means $r_2-r_1=0$.

>[!ejercicio] Exercise
> Find the Jordan form of $A=\begin{pmatrix} 3 & 1 \\ -1 & 1 \end{pmatrix}$ and a Jordan basis.
>>[!demostracion]- Solution
>> $\chi_A=(x-3)(x-1)+1=x^2-4x+4=(x-2)^2$. The matrix $A-2I=\begin{pmatrix} 1 & 1 \\ -1 & -1 \end{pmatrix}$ is not $0$ and has rank $1$, so $r_1=1$, there is a single block, and the form is $J_2(2)$. For the basis, $e_1$ is not in the kernel of $A-2I$, and its chain is $e_1 \mapsto (A-2I)e_1=(1,-1) \mapsto 0$. In the basis $w_1=(1,-1)$, $w_2=e_1$, the matrix is $J_2(2)$.
