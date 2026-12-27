---
description: "What a representation of a finite group is: a homomorphism from the group into the invertible matrices, with the trivial, sign, permutation, regular and triangle examples, and when two representations are equivalent."
---
An abstract group is easier to understand when we see it act. In [[Group Actions and the Orbit-Stabilizer Theorem]] the group acts on a set; in a representation it acts on a vector space, through linear transformations. This lets us use all of linear algebra, starting with traces, to study the group. Throughout this section, $G$ is a finite group and vector spaces are finite-dimensional over $\mathbb{C}$.

## Review

Recall from [[Homomorphisms and Isomorphisms]] that a group **homomorphism** is a function $\varphi: G \to H$ with $\varphi(ab)=\varphi(a)\varphi(b)$; it sends the identity to the identity and inverses to inverses. For a vector space $V$, the **general linear group** $GL(V)$ is the set of bijective linear maps $V \to V$ under composition. If $V=\mathbb{C}^n$, $GL(V)$ is the group $GL_n(\mathbb{C})$ of invertible $n \times n$ matrices (see [[Matrices]]).

## The Definition

>[!definicion] Definition
> A **representation** of $G$ is a homomorphism $\rho: G \to GL(V)$. The space $V$ is the **space** of the representation, and its dimension is the **degree** of the representation.

That is, to each $g \in G$ there corresponds an invertible linear map $\rho(g)$, in such a way that $\rho(gh)=\rho(g)\rho(h)$ and $\rho(e)=I$. We will write $g·v$ instead of $\rho(g)(v)$ when there is no risk of confusion. Choosing a basis of $V$, each $\rho(g)$ is a matrix, so a representation of degree $n$ is the same thing as a homomorphism $G \to GL_n(\mathbb{C})$.

## Examples

1. **The trivial representation.** $\rho(g)=1$ for all $g$, on $V=\mathbb{C}$.
2. **The sign.** By [[Sign of a Permutation and the Alternating Group]], $\mathrm{sgn}: S_n \to \{\pm 1\}$ is a homomorphism, and $\{\pm 1\} \subseteq GL_1(\mathbb{C})$. It is a representation of degree $1$.
3. **Cyclic groups.** Take $\mathbb{Z}_n$ and let $\omega$ be an $n$-th root of unity. The function $\rho(k)=\omega^k$ is well defined because $\omega^n=1$, and it is a homomorphism because $\omega^{k+l}=\omega^k\omega^l$. There is one for each of the $n$ $n$-th roots of unity.
4. **Permutation representations.** If $G$ acts on a finite set $X$, let $V$ be the space with basis $\{e_x \mid x \in X\}$ and let $\rho(g)(e_x)=e_{g·x}$. Each $\rho(g)$ permutes the basis, so it is invertible, and $\rho(gh)(e_x)=e_{gh·x}=\rho(g)\rho(h)(e_x)$. For example, $S_3$ acts on $\{1,2,3\}$, which gives a representation of degree $3$ by permutation matrices. For instance, the transposition $(1\,2)$ swaps $e_1$ and $e_2$ and fixes $e_3$, and the cycle $(1\,2\,3)$ sends $e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$; their matrices have these images as columns:
$$
\rho\big((1\,2)\big)=\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad \rho\big((1\,2\,3)\big)=\begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}.
$$
5. **The regular representation.** It is the permutation representation of $G$ acting on itself from the left, $g·x=gx$. Its space has a basis $\{e_x \mid x \in G\}$, so its degree is $|G|$.
6. **The symmetries of the triangle.** The dihedral group $D_3$, from [[Dihedral Group]], consists of the symmetries of an equilateral triangle centered at the origin of $\mathbb{R}^2$. Each symmetry is a linear map of the plane, and extending it to $\mathbb{C}^2$ with the same matrices gives a representation of degree $2$:
$$
\rho(r)=\begin{pmatrix} -\tfrac{1}{2} & -\tfrac{\sqrt{3}}{2} \\ \tfrac{\sqrt{3}}{2} & -\tfrac{1}{2} \end{pmatrix}, \qquad \rho(s)=\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}.
$$

![[representaciones-triangulo.svg|An equilateral triangle centered at the origin with one vertex on the horizontal axis; a curved arrow indicates the rotation r by 120 degrees and a dotted line the horizontal axis of the reflection s|380]]

*The rotation $r$ by $120^\circ$ and the reflection $s$ in the horizontal axis generate $D_3$, and their matrices define the representation of degree $2$.*

## Equivalent Representations

Two representations can be the same one written in different bases.

>[!definicion] Definition
> Two representations $\rho: G \to GL(V)$ and $\sigma: G \to GL(W)$ are **equivalent** if there is a bijective linear map $T: V \to W$ with $T\rho(g)=\sigma(g)T$ for all $g \in G$. In terms of matrices, $\sigma(g)=P\rho(g)P^{-1}$ with the same invertible $P$ for all $g$.

The condition $T\rho(g)=\sigma(g)T$ says that it makes no difference whether we act with $g$ and then translate with $T$, or translate first and act afterwards. If $T$ is bijective, $T$ is a "dictionary" between $V$ and $W$ that respects the action, and the two representations are the same up to the names of the vectors.

**Example.** Let $\mathbb{Z}_2=\{0,1\}$. The representation $\rho$ on $\mathbb{C}^2$ that swaps the coordinates, $\rho(1)(x,y)=(y,x)$, and the representation $\sigma$ with $\sigma(1)(x,y)=(x,-y)$ look different, but they are equivalent. Let $T(x,y)=(x+y,\,x-y)$, which is bijective. Then
$$
T\rho(1)(x,y)=T(y,x)=(x+y,\,y-x), \qquad \sigma(1)T(x,y)=\sigma(1)(x+y,\,x-y)=(x+y,\,y-x),
$$
and for $0$ both maps are the identity. What $T$ does is write vectors in the basis $(1,1)$, $(1,-1)$, in which the swap fixes the first and changes the sign of the second. On the other hand, the trivial representation and the one with $\rho(1)=-1$, both of degree $1$, are not equivalent: in degree $1$, $T$ is a number other than $0$ and $T\rho(g)T^{-1}=\rho(g)$, so two representations of degree $1$ are equivalent only if they are equal.

A linear map $T$ with $T\rho(g)=\sigma(g)T$ for all $g$, bijective or not, is called a **homomorphism of representations**: it commutes with the action of the group.

**Representations and modules.** A representation is the same thing as a module over the group ring. The **group algebra** $\mathbb{C}[G]$ is the space with basis $\{g \mid g \in G\}$, with the product that extends the one of $G$ using distributivity. For example, in $\mathbb{C}[\mathbb{Z}_2]$, with $\mathbb{Z}_2=\{e,g\}$ and $g^2=e$, we have $(e+g)(e-g)=e-g+g-g^2=0$: this ring has zero divisors, even though $\mathbb{C}$ has none. If $V$ is a representation, $V$ is a $\mathbb{C}[G]$-module with $\left(\sum a_gg\right)·v=\sum a_g\,\rho(g)(v)$, and conversely. Thus representations are a special case of [[Definition of a Module]], although $\mathbb{C}[G]$ is not commutative if $G$ is not abelian.

## Exercises

>[!ejercicio] Exercise
> Check that the matrices $\rho(r)$ and $\rho(s)$ of the triangle satisfy $\rho(r)^3=I$, $\rho(s)^2=I$ and $\rho(s)\rho(r)\rho(s)=\rho(r)^{-1}$.
>>[!demostracion]- Solution
>> $\rho(r)$ is the rotation by $120^\circ$, and three rotations by $120^\circ$ make a full turn, so $\rho(r)^3=I$. $\rho(s)$ changes the sign of the second coordinate, and doing that twice is the identity. Finally, $\rho(s)\rho(r)\rho(s)$ is the matrix $\rho(r)$ with the signs of the off-diagonal entries changed, which is the rotation by $-120^\circ$, that is, $\rho(r)^{-1}$. These are the relations of $D_3$, and that is why $\rho$ is a homomorphism.

>[!ejercicio] Exercise
> Prove that if $\rho$ is a representation of degree $1$ of $G$, then $\rho(g)$ is a $|G|$-th root of unity for all $g$.
>>[!demostracion]- Solution
>> A representation of degree $1$ is a homomorphism $G \to \mathbb{C}^{\times}$. By **the order of an element divides the order of the group**, from [[Cosets and Lagrange's Theorem]], $g^{|G|}=e$, so $\rho(g)^{|G|}=\rho(g^{|G|})=\rho(e)=1$.

>[!ejercicio] Exercise
> Prove that the regular representation of $G$ is **faithful**: if $\rho(g)=I$, then $g=e$.
>>[!demostracion]- Solution
>> Let $g$ be such that $\rho(g)=I$. Then $e_g=\rho(g)(e_e)=e_e$, because $\rho(g)$ sends $e_e$ to $e_{g·e}=e_g$. Since the $e_x$ form a basis, $e_g=e_e$ forces $g=e$. Thus every finite group is isomorphic to a group of matrices, in the same way that Cayley's theorem makes it isomorphic to a group of permutations.
