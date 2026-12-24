---
description: "Natural transformations, which are the arrows between functors, with the examples of the determinant, the inclusion of a space into its double dual and the passage from a group to its abelianization, and the difference between an arbitrary isomorphism and a natural one."
---
In linear algebra one says that a finite-dimensional space $V$ is isomorphic to its dual $V^{\ast}$ and also to its double dual $V^{\ast\ast}$, but that the second isomorphism is "canonical" and the first is not. Natural transformations are the precise definition of that difference: a natural isomorphism is one that is defined in the same way for all objects and that is compatible with all arrows.

## The definition

>[!definicion] Definition
> Let $F,G: \mathcal{C} \to \mathcal{D}$ be two functors. A **natural transformation** $\eta: F \Rightarrow G$ assigns to each object $A$ of $\mathcal{C}$ an arrow $\eta_A: F(A) \to G(A)$ of $\mathcal{D}$, in such a way that, for every arrow $f: A \to B$ of $\mathcal{C}$,
>
> $$
> G(f) \circ \eta_A=\eta_B \circ F(f).
> $$
>
> If moreover each $\eta_A$ is an isomorphism, $\eta$ is a **natural isomorphism**.

The condition says that the square

![[categorias-cuadrado-natural.svg|A square with F of A at the top left, F of B at the top right, G of A at the bottom left and G of B at the bottom right; the horizontal arrows are F of f and G of f, and the vertical ones are eta sub A and eta sub B|360]]

*The naturality square: the two paths from $F(A)$ to $G(B)$ give the same arrow.*

**commutes**: it makes no difference whether we apply first $F(f)$ and then $\eta_B$, or first $\eta_A$ and then $G(f)$.

## Examples

**The determinant.** For each commutative ring $R$, the determinant is a group homomorphism $\det_R: GL_n(R) \to R^{\times}$, by the multiplicativity of the determinant; its image lies in the units because $\det(P)\det(P^{-1})=1$. If $\varphi: R \to S$ is a ring homomorphism, applying $\varphi$ to the entries and then taking the determinant gives the same as taking the determinant and then applying $\varphi$, because the determinant is a sum of products of entries and $\varphi$ respects sums and products. That is, $\det$ is a natural transformation $GL_n \Rightarrow (\,)^{\times}$ between functors $\mathbf{Ring} \to \mathbf{Grp}$.

**The passage to the abelianization.** For each group $G$, the projection $\pi_G: G \to G^{\mathrm{ab}}$, $a \mapsto a[G,G]$, is a homomorphism. If $f: G \to H$, both paths send $a$ to $f(a)[H,H]$, so $\pi$ is natural.

**The double dual.** For a space $V$ over $K$, let $\eta_V: V \to V^{\ast\ast}$ be the function $\eta_V(v)(\lambda)=\lambda(v)$: "evaluate at $v$".

>[!general] The double dual is natural
>>[!teorema] Theorem
>> $\eta$ is a natural transformation from the identity functor of $\mathbf{Vect}_K$ to the double dual functor, and on finite-dimensional spaces it is a natural isomorphism.
>
>>[!demostracion] Proof
>> _Naturality._ Let $T: V \to W$ be linear. The double dual sends $T$ to $T^{\ast\ast}$, with $T^{\ast\ast}(\xi)=\xi \circ T^{\ast}$. For $v \in V$ and $\mu \in W^{\ast}$,
>>
>> $$
>> T^{\ast\ast}(\eta_V(v))(\mu)=\eta_V(v)(T^{\ast}\mu)=\eta_V(v)(\mu \circ T)=\mu(T(v))=\eta_W(T(v))(\mu).
>> $$
>>
>> Hence $T^{\ast\ast} \circ \eta_V=\eta_W \circ T$.
>>
>> _Isomorphism._ Let $v_1,\dots,v_n$ be a basis of $V$ and let $\lambda_i \in V^{\ast}$ be the function that is $1$ at $v_i$ and $0$ at the other $v_j$. If $\eta_V(v)=0$, then $\lambda_i(v)=0$ for all $i$, and since $\lambda_i(v)$ is the $i$-th coordinate of $v$, $v=0$. So $\eta_V$ is injective. The $\lambda_i$ form a basis of $V^{\ast}$, because every $\lambda$ is $\sum\lambda(v_i)\lambda_i$, in a unique way, so $\dim V^{\ast}=n$ and, in the same way, $\dim V^{\ast\ast}=n$. An injective linear map between spaces of the same finite dimension is bijective.

On the other hand, to build an isomorphism $V \to V^{\ast}$ we have to choose a basis, like the $\lambda_i$ of the proof, and one can prove that there is no way of choosing it that is compatible with all linear maps. It cannot even be set up as a natural transformation, because the dual reverses the direction of arrows and the identity functor does not.

What can be set up, and fails, is a weaker version. If $T: V \to W$ is an isomorphism, $W$ is a copy of $V$ with other names, and a rule that does not depend on choices should give in $W$ the same as in $V$, translated by $T$. For a rule that assigns to each space $V$ an isomorphism $\varphi_V: V \to V^{\ast}$, that means
$$
\varphi_W(T(v))\big(T(w)\big)=\varphi_V(v)(w) \qquad \text{for all } v,w \in V,
$$
that is, $T^{\ast} \circ \varphi_W \circ T=\varphi_V$. Let us see that no rule satisfies this, already with $K=\mathbb{R}$ and $V=W=\mathbb{R}$. A linear map $\varphi_{\mathbb{R}}: \mathbb{R} \to \mathbb{R}^{\ast}$ has the form $\varphi_{\mathbb{R}}(v)(w)=c\,vw$ for some $c \in \mathbb{R}$, with $c \neq 0$ for it to be an isomorphism. With the isomorphism $T(v)=2v$, the condition says $c\,(2v)(2w)=c\,vw$, that is, $4c=c$, and then $c=0$, a contradiction. On the other hand, for the double dual the corresponding condition holds for all linear maps, and that is what the theorem says.

## Exercises

>[!ejercicio] Exercise
> Write the naturality square of the determinant for the homomorphism $\varphi: \mathbb{Z} \to \mathbb{Z}_2$, $\varphi(a)=[a]$, applied to $P=\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$.
>>[!demostracion]- Solution
>> $\det P=2-1=1$, and $\varphi(1)=[1]$. Along the other path, $\varphi(P)=\begin{pmatrix} [0] & [1] \\ [1] & [1] \end{pmatrix}$, whose determinant is $[0]-[1]=[1]$. Both paths give $[1]$.

>[!ejercicio] Exercise
> Let $\eta: F \Rightarrow G$ and $\theta: G \Rightarrow H$ be natural transformations. Prove that $(\theta \circ \eta)_A=\theta_A \circ \eta_A$ defines a natural transformation $F \Rightarrow H$.
>>[!demostracion]- Solution
>> For $f: A \to B$, $H(f) \circ \theta_A \circ \eta_A=\theta_B \circ G(f) \circ \eta_A=\theta_B \circ \eta_B \circ F(f)$, using first the naturality of $\theta$ and then that of $\eta$.

>[!ejercicio] Exercise
> Prove that the center is not a functor $\mathbf{Grp} \to \mathbf{Grp}$ with the restriction of homomorphisms: give a homomorphism $f: G \to H$ that does not send $Z(G)$ into $Z(H)$.
>>[!demostracion]- Solution
>> Let $f: \mathbb{Z}_2 \to S_3$ be the homomorphism that sends $1$ to the transposition $(1\,2)$. The center of $\mathbb{Z}_2$ is all of $\mathbb{Z}_2$, because it is abelian, but $(1\,2)$ is not in $Z(S_3)=\{e\}$. So the restriction of $f$ is not an arrow $Z(\mathbb{Z}_2) \to Z(S_3)$, and the center does not define a functor in this way.
