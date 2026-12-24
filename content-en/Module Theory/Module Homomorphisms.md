---
description: "Module homomorphisms, which are the linear maps with scalars in a ring, their kernel and image, the first isomorphism theorem for modules, and why every cyclic module is a quotient R/I."
---
A module homomorphism is a map that respects addition and scalar multiplication, just like a linear map between vector spaces. Since it is in particular a homomorphism of abelian groups, everything from [[Homomorphisms and Isomorphisms]] and from the [[First Isomorphism Theorem]] applies, and we only need to add the scalars. Throughout the article, $R$ is a commutative ring and $M$, $N$ are $R$-modules.

## Definition

>[!definicion] Definition
> A **homomorphism of $R$-modules** is a map $\varphi: M \to N$ such that, for all $m,m' \in M$ and $r \in R$:
> 1. $\varphi(m+m')=\varphi(m)+\varphi(m')$.
> 2. $\varphi(rm)=r\varphi(m)$.
>
> If it is bijective, it is an **isomorphism**, and we write $M \cong N$.

If $R$ is a field, these are the linear maps. If $R=\mathbb{Z}$, the second condition follows from the first, so the homomorphisms of $\mathbb{Z}$-modules are the homomorphisms of abelian groups. By the first condition, $\varphi(0)=0$ and $\varphi(-m)=-\varphi(m)$, by the **properties of homomorphisms**.

**Examples.**
- **The projection.** If $N \subseteq M$ is a submodule, $\pi: M \to M/N$, $\pi(m)=m+N$, is a surjective homomorphism, by the definition of the operations on the quotient in [[Submodules and Quotient Modules]].
- **Multiplying by a scalar.** For $a \in R$, the map $M \to M$, $m \mapsto am$, is a homomorphism, because $a(rm)=r(am)$ since $R$ is commutative.
- **Sending $1$ to an element.** For $m \in M$, the map $R \to M$, $r \mapsto rm$, is a homomorphism, and its image is the cyclic submodule $\langle m \rangle$.

## Homomorphisms between modules of operators

In modules that come from an operator, as in [[Definition of a Module]], the condition on scalars has a concrete meaning. Let $V$ and $W$ be vector spaces over $K$, with operators $T: V \to V$ and $S: W \to W$, and their $K[x]$-modules.

>[!general] Homomorphisms that commute with the operator
>>[!teorema] Theorem
>> A map $\varphi: V \to W$ is a homomorphism of $K[x]$-modules if and only if it is linear and $\varphi \circ T=S \circ \varphi$.
>
>>[!demostracion] Proof
>> If $\varphi$ is a homomorphism, it respects multiplication by the constants of $K$, so it is linear, and with $r=x$, the condition $\varphi(x·v)=x·\varphi(v)$ says $\varphi(T(v))=S(\varphi(v))$. Conversely, if $\varphi \circ T=S \circ \varphi$, then $\varphi \circ T^2=S \circ \varphi \circ T=S^2 \circ \varphi$, and so $\varphi \circ T^k=S^k \circ \varphi$ for every $k$. Since $\varphi$ is linear, for $f=\sum c_kx^k$ we get $\varphi(f(T)v)=\sum c_k\varphi(T^kv)=\sum c_kS^k(\varphi(v))=f(S)\varphi(v)$.

In particular, if $V=W=K^n$ and the operators are matrices $A$ and $B$, a module isomorphism is an invertible matrix $P$ with $PA=BP$, that is, $B=PAP^{-1}$. So **the modules of $A$ and of $B$ are isomorphic if and only if $A$ and $B$ are similar**. For example, with $A=\begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$, $B=\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$ and $P=\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, one checks that $PA=BP=\begin{pmatrix} 2 & 3 \\ 0 & 3 \end{pmatrix}$. This observation is what turns questions about similarity of matrices into questions about modules, in [[Matrices and Canonical Forms]].

## Kernel and image

>[!general] The kernel and the image are submodules
>>[!teorema] Theorem
>> Let $\varphi: M \to N$ be a homomorphism. Then $\ker \varphi=\{m \in M \mid \varphi(m)=0\}$ is a submodule of $M$, $\mathrm{Im}\,\varphi=\varphi(M)$ is a submodule of $N$, and $\varphi$ is injective if and only if $\ker \varphi=\{0\}$.
>
>>[!demostracion] Proof
>> Since **the kernel and the image are subgroups** from [[Homomorphisms and Isomorphisms]], both are subgroups, and by **injectivity and kernel**, $\varphi$ is injective if and only if the kernel is trivial. They are closed under scalars: if $\varphi(m)=0$, then $\varphi(rm)=r\varphi(m)=0$, and $r\varphi(m)=\varphi(rm) \in \mathrm{Im}\,\varphi$.

## The first isomorphism theorem

>[!general] First Isomorphism Theorem for modules
>>[!teorema] Theorem
>> Let $\varphi: M \to N$ be a module homomorphism. Then $\overline{\varphi}: M/\ker \varphi \to \mathrm{Im}\,\varphi$, $\overline{\varphi}(m+\ker \varphi)=\varphi(m)$, is a module isomorphism. In particular, $M/\ker \varphi \cong \mathrm{Im}\,\varphi$.
>
>>[!demostracion] Proof
>> By the [[First Isomorphism Theorem]] for groups, $\overline{\varphi}$ is well defined, bijective and respects addition. It respects scalars: $\overline{\varphi}(r(m+\ker\varphi))=\overline{\varphi}(rm+\ker\varphi)=\varphi(rm)=r\varphi(m)$.

>[!general] Cyclic modules are quotients of R
>>[!teorema] Theorem
>> If $M=\langle m \rangle$ is cyclic, then $M \cong R/I$, where $I=\{r \in R \mid rm=0\}$ is an ideal of $R$, called the **annihilator** of $m$.
>
>>[!demostracion] Proof
>> The homomorphism $\varphi: R \to M$, $\varphi(r)=rm$, is surjective because $M=\langle m \rangle$, and its kernel is $I$. By the previous theorem, $I$ is a submodule of $R$, that is, an ideal, and $R/I \cong M$.

For example, the $\mathbb{Z}$-module $\mathbb{Z}_6$ is generated by $[1]$, whose annihilator is $6\mathbb{Z}$, and the theorem gives $\mathbb{Z}/6\mathbb{Z} \cong \mathbb{Z}_6$. In the $\mathbb{R}[x]$-module of the rotation $T$ from [[Definition of a Module]], the vector $e_1=(1,0)$ generates all of $\mathbb{R}^2$, because $x·e_1=T(e_1)=(0,1)$, and its annihilator is $\langle x^2+1 \rangle$, so that module is isomorphic to $\mathbb{R}[x]/\langle x^2+1 \rangle$.

## Exercises

>[!ejercicio] Exercise
> Prove that the composition of module homomorphisms is a homomorphism, and that the inverse of an isomorphism is one too.
>>[!demostracion]- Solution
>> If $\varphi: M \to N$ and $\psi: N \to P$ are homomorphisms, $\psi(\varphi(rm+m'))=\psi(r\varphi(m)+\varphi(m'))=r\psi(\varphi(m))+\psi(\varphi(m'))$. If $\varphi$ is bijective and $n=\varphi(m)$, $n'=\varphi(m')$, then $\varphi^{-1}(rn+n')=\varphi^{-1}(\varphi(rm+m'))=rm+m'=r\varphi^{-1}(n)+\varphi^{-1}(n')$.

>[!ejercicio] Exercise
> Prove that there is no homomorphism of $\mathbb{Z}$-modules from $\mathbb{Z}_3$ to $\mathbb{Z}$ other than $0$.
>>[!demostracion]- Solution
>> If $\varphi: \mathbb{Z}_3 \to \mathbb{Z}$ is a homomorphism, then $3\varphi([1])=\varphi(3·[1])=\varphi([0])=0$, so $\varphi([1])=0$ in $\mathbb{Z}$, and since $[1]$ generates $\mathbb{Z}_3$, $\varphi=0$. In general, a homomorphism sends torsion elements to torsion elements, and $\mathbb{Z}$ has no torsion except $0$.

>[!ejercicio] Exercise
> Let $\varphi: \mathbb{Z}^2 \to \mathbb{Z}$, $\varphi(a,b)=2a+3b$. Compute its kernel and image, and deduce an isomorphism.
>>[!demostracion]- Solution
>> The image contains $\varphi(-1,1)=1$, so it is all of $\mathbb{Z}$. The kernel consists of the $(a,b)$ with $2a=-3b$, that is, $b=2k$ and $a=-3k$: it is $\langle (-3,2) \rangle$. By the **first isomorphism theorem for modules**, $\mathbb{Z}^2/\langle(-3,2)\rangle \cong \mathbb{Z}$.
