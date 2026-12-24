---
description: "How a linear operator turns a vector space into a K[x]-module, and how the structure theorem gives the rational canonical form of a matrix and, over C, the Jordan form."
---
In [[Definition of a Module]] we saw that a linear operator $T: V \to V$ turns the space $V$ into a $K[x]$-module, with $x$ acting as $T$. Since $K[x]$ is a Euclidean domain, the [[Structure Theorem for Modules]] applies, and what it says, translated into matrices, is that every operator has a basis in which its matrix is very simple. That is the theory of canonical forms in linear algebra, which comes out here as a special case. Throughout the article, $K$ is a field, $V$ is a vector space over $K$ of dimension $n$, and $T: V \to V$ is linear.

## The module of an operator

Let $V_T$ be the $K[x]$-module with $f·v=f(T)(v)$. It is finitely generated, because a basis of $V$ generates it even using only constants. Moreover, it is torsion:

>[!general] The module of an operator is torsion
>>[!teorema] Theorem
>> There is a polynomial $g \neq 0$ with $g(T)=0$. In particular, every $v \in V_T$ is a torsion element.
>
>>[!demostracion] Proof
>> The linear maps from $V$ to $V$ form a vector space of dimension $n^2$, because each one is determined by its matrix. Hence the $n^2+1$ maps $I,T,T^2,\dots,T^{n^2}$ are linearly dependent, by the **exchange lemma** from [[Vector Spaces over a Field]]: $c_0I+c_1T+\cdots+c_{n^2}T^{n^2}=0$ with some $c_i \neq 0$. With $g=\sum c_ix^i$, we have $g(T)=0$, and $g·v=0$ for every $v$.

By the structure theorem, with no free part:

$$
V_T \cong K[x]/\langle d_1 \rangle \oplus \cdots \oplus K[x]/\langle d_k \rangle,
$$

with $d_1 \mid \cdots \mid d_k$, which we can take monic by multiplying by constants. They are the **invariant factors** of $T$. The last one, $d_k$, is the **minimal polynomial** of $T$: the monic polynomial of smallest degree with $d_k(T)=0$. Indeed, $d_k$ annihilates each summand $K[x]/\langle d_i \rangle$, because $d_i \mid d_k$, so $d_k·v=0$ for every $v$, that is, $d_k(T)=0$. And if $f(T)=0$, then $f$ annihilates in particular the class of $1$ in the last summand, $K[x]/\langle d_k \rangle$, that is, $f·1=f \in \langle d_k \rangle$, so $d_k \mid f$. Hence $d_k$ divides every polynomial that annihilates $T$, and it is the one of smallest degree. In [[Invariant Factors of a Matrix]] we see how to compute them from the matrix of $T$.

## The rational canonical form

Each summand is cyclic, and in a cyclic module the matrix of $x$ is easy to write down.

>[!general] The companion matrix
>>[!teorema] Theorem
>> Let $d=x^m+c_{m-1}x^{m-1}+\cdots+c_1x+c_0$. In the $K[x]$-module $K[x]/\langle d \rangle$, the classes of $1,x,\dots,x^{m-1}$ form a basis over $K$, and the matrix of multiplication by $x$ in that basis is the **companion matrix**
>>
>> $$
>> C(d)=\begin{pmatrix} 0 & 0 & \cdots & 0 & -c_0 \\ 1 & 0 & \cdots & 0 & -c_1 \\ 0 & 1 & \cdots & 0 & -c_2 \\ \vdots & & \ddots & & \vdots \\ 0 & 0 & \cdots & 1 & -c_{m-1} \end{pmatrix}.
>> $$
>
>>[!demostracion] Proof
>> By **division with remainder**, each class has a unique representative of degree less than $m$, so $1,x,\dots,x^{m-1}$ is a basis, as in the **field of an irreducible polynomial** from [[Finite Fields]], whose proof about the basis does not use irreducibility. Multiplying by $x$ sends $x^j$ to $x^{j+1}$ for $j<m-1$, which gives the ones below the diagonal, and sends $x^{m-1}$ to $x^m=-c_0-c_1x-\cdots-c_{m-1}x^{m-1}$, because $d=0$ in the quotient, which gives the last column.

Putting together the bases of the summands, we get:

>[!general] Rational canonical form
>>[!teorema] Theorem
>> There is a basis of $V$ in which the matrix of $T$ is the block diagonal matrix with blocks $C(d_1),\dots,C(d_k)$, where $d_1 \mid \cdots \mid d_k$ are the invariant factors of $T$.

Since the invariant factors of a module are unique, two $n \times n$ matrices $A$ and $B$ are **similar**, that is, $B=PAP^{-1}$ with $P$ invertible, if and only if they have the same invariant factors. The reason is that, by **homomorphisms that commute with the operator**, from [[Module Homomorphisms]], an invertible matrix $P$ with $PA=BP$ is the same as an isomorphism between the $K[x]$-module of $A$ and that of $B$, and two modules are isomorphic exactly when they have the same invariant factors.

**Example.** The rotation $T(a,b)=(-b,a)$ of $\mathbb{R}^2$, whose module we saw in [[Module Homomorphisms]] to be $\mathbb{R}[x]/\langle x^2+1 \rangle$, has a single invariant factor, $x^2+1$, and its rational canonical form is $C(x^2+1)=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, which is its own matrix in the standard basis.

## The Jordan form

Over $\mathbb{C}$, every polynomial factors into factors of degree $1$, by the fundamental theorem of algebra, and each summand can be split further.

>[!general] Chinese Remainder Theorem for polynomials
>>[!teorema] Theorem
>> If $f,g \in K[x]$ have no common factors of degree at least $1$, then $K[x]/\langle fg \rangle \cong K[x]/\langle f \rangle \oplus K[x]/\langle g \rangle$ as $K[x]$-modules.
>
>>[!demostracion] Proof
>> The homomorphism $h \mapsto (h+\langle f \rangle,h+\langle g \rangle)$ has kernel $\langle f \rangle \cap \langle g \rangle$, which is $\langle fg \rangle$, because if $f \mid h$ and $g \mid h$, then by unique factorization from [[Unique Factorization]], $fg \mid h$. To see that it is surjective: since $\langle f,g \rangle$ is principal and its generator divides $f$ and $g$, it is a constant, so $uf+vg=1$ for some $u,v$. Given $(a,b)$, the polynomial $h=a\,vg+b\,uf$ satisfies $h \equiv a$ modulo $f$, because $vg \equiv 1$, and $h \equiv b$ modulo $g$. By the **first isomorphism theorem for modules**, we have the isomorphism.

So, if $d_i=(x-\lambda_1)^{e_1}\cdots(x-\lambda_s)^{e_s}$ with the $\lambda_j$ distinct, the summand $\mathbb{C}[x]/\langle d_i \rangle$ is the sum of the $\mathbb{C}[x]/\langle (x-\lambda_j)^{e_j} \rangle$. In each of them, the basis $w_1=(x-\lambda)^{e-1},\ w_2=(x-\lambda)^{e-2},\dots,w_e=1$ satisfies $x·w_1=\lambda w_1$, because $(x-\lambda)^e=0$, and $x·w_j=\lambda w_j+w_{j-1}$ for $j \geq 2$, because $x=\lambda+(x-\lambda)$. The matrix of $x$ in that basis is the **Jordan block**

$$
J_e(\lambda)=\begin{pmatrix} \lambda & 1 & & \\ & \lambda & \ddots & \\ & & \ddots & 1 \\ & & & \lambda \end{pmatrix}.
$$

A Jordan block describes a chain of vectors. For example, with $A=\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ and $\lambda=2$, let $w_2=e_2=(0,1)$ and $w_1=(A-2I)w_2=(1,0)$. Then $Aw_1=2w_1$, so $w_1$ is an eigenvector, but $Aw_2=(1,2)=2w_2+w_1$: the vector $w_2$ is almost an eigenvector, except that $A$ adds $w_1$ to it. Applying $A-\lambda I$ goes down the chain $w_2 \mapsto w_1 \mapsto 0$, and a block of size $e$ is a chain of $e$ such vectors. When all the chains have length $1$, all the basis vectors are eigenvectors and the matrix is diagonal.

>[!general] Jordan form
>>[!teorema] Theorem
>> Every linear operator on a finite-dimensional space over $\mathbb{C}$ has a basis in which its matrix is block diagonal, with Jordan blocks $J_e(\lambda)$, where the $\lambda$ are the eigenvalues of $T$.

In [[Computing the Jordan Form]] we see how to find the blocks and the basis in practice. In particular, $T$ is diagonalizable if and only if all the blocks have size $1$, that is, if and only if the minimal polynomial $d_k$ has no repeated roots. For example, the rotation has minimal polynomial $x^2+1=(x-i)(x+i)$, so over $\mathbb{C}$ it is similar to $\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}$.

## Exercises

>[!ejercicio] Exercise
> Let $T$ be the operator on $\mathbb{C}^2$ with matrix $A=\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$. Prove that $V_T \cong \mathbb{C}[x]/\langle (x-2)^2 \rangle$ and that $A$ is not diagonalizable.
>>[!demostracion]- Solution
>> The vector $e_2=(0,1)$ satisfies $x·e_2=Ae_2=(1,2)$, which is not a multiple of $e_2$, so $e_2$ and $x·e_2$ form a basis and $V_T$ is cyclic. The annihilator of $e_2$ contains $(x-2)^2$, because $(A-2I)^2=0$, and no polynomial of degree $1$, because $x·e_2$ is not a multiple of $e_2$. Hence $V_T \cong \mathbb{C}[x]/\langle (x-2)^2 \rangle$, with a single Jordan block of size $2$, and $A$ is not diagonalizable.

>[!ejercicio] Exercise
> Write the companion matrix of $x^3-2$ and check that its cube is $2I$.
>>[!demostracion]- Solution
>> With $c_0=-2$ and $c_1=c_2=0$, $C=\begin{pmatrix} 0 & 0 & 2 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$. This matrix sends $e_1 \mapsto e_2 \mapsto e_3 \mapsto 2e_1$, so $C^3$ sends each $e_i$ to $2e_i$, that is, $C^3=2I$, in agreement with $x^3=2$ in $\mathbb{Q}[x]/\langle x^3-2 \rangle$.

>[!ejercicio] Exercise
> Prove that an $n \times n$ matrix $A$ with $A^2=A$ is diagonalizable over any field.
>>[!demostracion]- Solution
>> The polynomial $x^2-x=x(x-1)$ annihilates $T$, so the minimal polynomial divides it: it is $x$, $x-1$ or $x(x-1)$, and in every case it has no repeated roots and factors into factors of degree $1$. By the **Chinese remainder theorem for polynomials**, each invariant factor gives summands $K[x]/\langle x \rangle$ or $K[x]/\langle x-1 \rangle$, of dimension $1$, on which $x$ acts as $0$ or as $1$. Hence in a suitable basis the matrix is diagonal with zeros and ones.
