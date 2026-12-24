---
description: "Schur's lemma, which says that homomorphisms between irreducible representations are zero or isomorphisms and that those commuting with an irreducible are scalars, and its consequence: the irreducibles of an abelian group have degree 1."
---
Schur's lemma is a short observation with far-reaching consequences: almost everything that follows in this section, including the orthogonality relations of characters, rests on it. Throughout the article, $G$ is a finite group and representations are over $\mathbb{C}$, as in [[Definition of a Representation]].

## Review

A **homomorphism of representations** from $\rho: G \to GL(V)$ to $\sigma: G \to GL(W)$ is a linear map $T: V \to W$ with $T\rho(g)=\sigma(g)T$ for all $g$. A representation is **irreducible** if it is not $\{0\}$ and its only invariant subspaces are $\{0\}$ and itself, as in [[Subrepresentations and Maschke's Theorem]]. We also use that every complex square matrix has an eigenvalue: its characteristic polynomial $\det(xI-A)$ has degree $n \geq 1$, and by the **fundamental theorem of algebra**, which is proved in [[Fundamental Theorem of Algebra]], it has a root $\lambda$, for which $A-\lambda I$ is not invertible.

## The Lemma

>[!general] Schur's Lemma
>>[!teorema] Theorem
>> Let $V$ and $W$ be irreducible representations and let $T: V \to W$ be a homomorphism of representations.
>> 1. Either $T=0$ or $T$ is bijective. In particular, if $V$ and $W$ are not equivalent, $T=0$.
>> 2. If $V=W$, then $T=\lambda I$ for some $\lambda \in \mathbb{C}$.
>
>>[!demostracion] Proof
>> 1. The kernel of $T$ is invariant: if $T(v)=0$, then $T(\rho(g)v)=\sigma(g)T(v)=0$. Since $V$ is irreducible, $\ker T=\{0\}$ or $\ker T=V$. Likewise, the image of $T$ is invariant, because $\sigma(g)T(v)=T(\rho(g)v)$, so it is $\{0\}$ or $W$. If $T \neq 0$, then $\ker T \neq V$ and the image is not $\{0\}$; hence $\ker T=\{0\}$ and the image is $W$, that is, $T$ is bijective.
>> 2. Let $\lambda$ be an eigenvalue of $T$. The map $T-\lambda I$ is also a homomorphism of representations, because $I$ commutes with everything, and it is not bijective. By part 1, $T-\lambda I=0$.

Part 2 says something concrete about matrices. In the representation of the triangle, a matrix that commutes with $\rho(s)=\mathrm{diag}(1,-1)$ has to be diagonal, $\mathrm{diag}(a,b)$, and if it also commutes with $\rho(r)$, comparing the off-diagonal entries of $\mathrm{diag}(a,b)\rho(r)$ and $\rho(r)\mathrm{diag}(a,b)$ gives $a=b$. The lemma predicts this without doing the computation: an irreducible is so "rigid" that the only things that commute with all its matrices are the multiples of the identity.

Part 2 is the one that uses that the field is $\mathbb{C}$: over $\mathbb{R}$, the rotation by $90^\circ$ commutes with the representation of $\mathbb{Z}_4$ by rotations of the plane, which is irreducible over $\mathbb{R}$, and it is not a multiple of the identity. In detail, let $R=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and $\rho(k)=R^k$ on $\mathbb{R}^2$. An invariant line would be spanned by a real eigenvector of $R$, but $R$ turns every vector by $90^\circ$, so it has none: the representation is irreducible over $\mathbb{R}$. The matrix $T=R$ commutes with all the $R^k$ and is not $\lambda I$. The proof fails right at its first step, because the characteristic polynomial of $R$ is $x^2+1$, which has no real roots. Over $\mathbb{C}$, $R$ has the eigenvectors $(1,-i)$ and $(1,i)$, which span two invariant lines, and the representation splits into two of degree $1$.

## Abelian Groups

>[!general] The irreducibles of an abelian group have degree 1
>>[!teorema] Theorem
>> If $G$ is abelian, every irreducible representation of $G$ has degree $1$.
>
>>[!demostracion] Proof
>> Let $V$ be irreducible and let $h \in G$. Since $G$ is abelian, $\rho(h)\rho(g)=\rho(hg)=\rho(gh)=\rho(g)\rho(h)$ for all $g$, so $\rho(h)$ is a homomorphism of representations from $V$ to itself. By **Schur's lemma**, $\rho(h)=\lambda_hI$. Hence every subspace of $V$ is invariant, and since $V$ is irreducible, it has no subspaces other than $\{0\}$ and $V$, so $\dim V=1$.

With this we know all the irreducibles of a cyclic group.

>[!general] Irreducibles of a cyclic group
>>[!teorema] Theorem
>> Let $\omega=e^{2\pi i/n}$. The irreducible representations of $\mathbb{Z}_n$ are exactly the $n$ representations $\rho_j(k)=\omega^{jk}$, with $j=0,1,\dots,n-1$, and no two of them are equivalent.
>
>>[!demostracion] Proof
>> Each $\rho_j$ is a homomorphism, because $(\omega^j)^n=1$, and it has degree $1$, so it is irreducible. Let $\rho$ be irreducible. By the previous theorem, it has degree $1$, and it is determined by $\rho(1)$, because $\rho(k)=\rho(1)^k$. Since $\rho(1)^n=\rho(n·1)=\rho(0)=1$, $\rho(1)$ is an $n$-th root of unity, that is, $\rho(1)=\omega^j$ for some $j$, and $\rho=\rho_j$. Two representations of degree $1$ are equivalent only if they are equal, because $T\rho(g)T^{-1}=\rho(g)$ when everything is a number, and the $\rho_j$ are different because the numbers $\rho_j(1)=\omega^j$ are different.

In [[The Dual Group]] we look at the characters of any finite abelian group, and in [[The Finite Fourier Transform]] we use them to decompose functions on $\mathbb{Z}_n$.

## Exercises

>[!ejercicio] Exercise
> Find the four irreducible representations of the Klein group $V_4=\mathbb{Z}_2 \times \mathbb{Z}_2$.
>>[!demostracion]- Solution
>> They have degree $1$, and a representation of degree $1$ is determined by the images of $(1,0)$ and $(0,1)$, which must be $\pm 1$ because these elements have order $2$. The four choices of signs give homomorphisms, because $\rho(a,b)=\varepsilon_1^a\varepsilon_2^b$ respects sums. They are different, so they are not equivalent.

>[!ejercicio] Exercise
> Prove that if $V$ is irreducible, every element $z$ of the center $Z(G)$ acts as a scalar on $V$.
>>[!demostracion]- Solution
>> Since $z$ commutes with every $g$, $\rho(z)\rho(g)=\rho(g)\rho(z)$, so $\rho(z)$ is a homomorphism of representations from $V$ to itself, and by **Schur's lemma**, it is a scalar.

>[!ejercicio] Exercise
> Prove that the degree $2$ representation of $D_3$ given by the triangle has no eigenvector common to all the matrices $\rho(g)$, and deduce that it is irreducible.
>>[!demostracion]- Solution
>> The only eigenvectors of the matrix $\rho(s)=\mathrm{diag}(1,-1)$ are the multiples of $e_1$ and of $e_2$. Neither $e_1$ nor $e_2$ is an eigenvector of $\rho(r)$, because $\rho(r)e_1=(-\frac{1}{2},\frac{\sqrt{3}}{2})$ and $\rho(r)e_2=(-\frac{\sqrt{3}}{2},-\frac{1}{2})$ are not multiples of them. An invariant line would be spanned by a common eigenvector, so there is none, and since the space has dimension $2$, its only invariant subspaces are $\{0\}$ and itself.
