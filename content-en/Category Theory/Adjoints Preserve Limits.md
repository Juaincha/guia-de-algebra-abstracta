---
description: "Why a right adjoint functor takes limits to limits, and a left adjoint takes colimits to colimits: the underlying set of a product of groups is the product of the sets, the free group on a disjoint union is a free product, and the forgetful functor cannot have a right adjoint."
---
In [[Free Objects and Adjunctions]] we saw that the free group $F$ is left adjoint to the forgetful functor $U: \mathbf{Grp} \to \mathbf{Set}$, and in [[Limits and Colimits]] we saw products, equalizers and their duals. Some facts seem unrelated: the underlying set of $G \times H$ is the Cartesian product of the sets, and the kernel of a homomorphism is, as a set, the preimage of the identity. In this article we see that both are cases of a single theorem: right adjoints preserve limits. It is one of the reasons why adjunctions are so useful.

Throughout the article, $F: \mathcal{D} \to \mathcal{C}$ is left adjoint to $U: \mathcal{C} \to \mathcal{D}$, with the natural bijection

$$
\mathrm{Hom}_{\mathcal{C}}(F(S),X) \cong \mathrm{Hom}_{\mathcal{D}}(S,U(X)).
$$

For an arrow $k: F(S) \to X$, we write $k^\sharp: S \to U(X)$ for the arrow corresponding to it, and for $s: S \to U(X)$, we write $s^\flat: F(S) \to X$. That the bijection is natural in $X$ says that, for an arrow $d: X \to X'$, we have $(d \circ k)^\sharp=U(d) \circ k^\sharp$.

## The theorem

>[!general] Right adjoints preserve limits
>>[!teorema] Theorem
>> If $(L,\ell_D)$ is a limit of a diagram in $\mathcal{C}$, then $(U(L),U(\ell_D))$ is a limit of the diagram obtained by applying $U$ to all its objects and arrows.
>
>>[!demostracion] Proof
>> _It is a cone._ For each arrow $d: D \to D'$ of the diagram, $d \circ \ell_D=\ell_{D'}$, and applying $U$, which respects compositions, $U(d) \circ U(\ell_D)=U(\ell_{D'})$.
>>
>> _Every cone goes through it._ Let $(S,s_D)$ be a cone over the diagram with $U$ applied, that is, $s_D: S \to U(D)$ with $U(d) \circ s_D=s_{D'}$. Moving to the other side of the bijection, the arrows $s_D^\flat: F(S) \to D$ form a cone over the original diagram: by naturality, $d \circ s_D^\flat$ corresponds to $U(d) \circ s_D=s_{D'}$, so $d \circ s_D^\flat=s_{D'}^\flat$. Since $L$ is a limit, there is a unique $h: F(S) \to L$ with $\ell_D \circ h=s_D^\flat$ for all $D$. Going back, $h^\sharp: S \to U(L)$ satisfies $U(\ell_D) \circ h^\sharp=(\ell_D \circ h)^\sharp=s_D$.
>>
>> _In a unique way._ If $t: S \to U(L)$ also satisfies $U(\ell_D) \circ t=s_D$, then $(\ell_D \circ t^\flat)^\sharp=U(\ell_D) \circ t=s_D$, so $\ell_D \circ t^\flat=s_D^\flat$. By the uniqueness of $h$, $t^\flat=h$, and since the bijection is bijective, $t=h^\sharp$.

Dually, reversing all the arrows:

>[!general] Left adjoints preserve colimits
>>[!teorema] Theorem
>> If $F$ is left adjoint to some functor, then $F$ takes colimits to colimits.

The proof is the same, reading each arrow backwards and using naturality in $S$ instead of in $X$.

## Examples

**The forgetful functor and products.** $U: \mathbf{Grp} \to \mathbf{Set}$ has a left adjoint, the free group, so it preserves products: the underlying set of $G \times H$ is the product of the sets $G$ and $H$, which is exactly how the [[Direct Product of Groups]] was defined. It also preserves equalizers: the equalizer of $f,g: G \to H$ in $\mathbf{Grp}$ is the set $\{x \mid f(x)=g(x)\}$, the same as in $\mathbf{Set}$.

**The free group and coproducts.** The free group $F$ is a left adjoint, so it preserves coproducts. In $\mathbf{Set}$, the coproduct is the disjoint union. In $\mathbf{Grp}$, the coproduct of two groups is their **free product**, the group of alternating words in the two. The theorem says that $F(S \sqcup T) \cong F(S) * F(T)$: the free group on $S \sqcup T$ is the free product of the free groups. For example, since the free group on one letter is $\mathbb{Z}$, by [[Free Groups]], the free group on two letters is the free product $\mathbb{Z} * \mathbb{Z}$.

**The side matters.** The free group preserves colimits, but it need not preserve limits. With $S=\{a\}$ and $T=\{b\}$, the product in $\mathbf{Set}$ is $S \times T=\{(a,b)\}$, with one element, so $F(S \times T) \cong \mathbb{Z}$. On the other hand, $F(S) \times F(T) \cong \mathbb{Z} \times \mathbb{Z}$, which is not cyclic: if $(m,n)$ generated it, we would have $(1,0)=k(m,n)$ and $(0,1)=k'(m,n)$ for some integers $k,k'$; the first equality gives $k \neq 0$ and $n=0$, and the second gives $k'n=1$, a contradiction. So $F$ does not take the product in $\mathbf{Set}$ to the product in $\mathbf{Grp}$, and by the theorem, $F$ is not right adjoint to any functor.

**A functor that is not an adjoint.** The theorem also helps show that a functor does **not** have an adjoint. The forgetful functor $U: \mathbf{Ab} \to \mathbf{Set}$ does not preserve coproducts: in $\mathbf{Ab}$, the coproduct of $\mathbb{Z}$ with itself is $\mathbb{Z} \oplus \mathbb{Z}$, which has infinitely many more elements than the disjoint union of two copies of $\mathbb{Z}$; for example, $(1,1)$ is in neither copy. Hence $U$ is not left adjoint to any functor.

![[categorias-adjuntos-limites.svg|Two columns. On the left, the forgetful functor U, from groups to sets, with an arrow taking the product G times H to the product of the sets U of G and U of H. On the right, the free group F, from sets to groups, with an arrow taking the disjoint union of S and T to the free product of F of S and F of T|560]]

*The forgetful functor, a right adjoint, preserves products; the free group, a left adjoint, preserves coproducts.*

## Exercises

>[!ejercicio] Exercise
> Use the theorem to prove that the forgetful functor $U: \mathbf{Grp} \to \mathbf{Set}$ takes the terminal object to the terminal object.
>>[!demostracion]- Solution
>> The terminal object is the limit of the empty diagram, by [[Limits and Colimits]]. Since $U$ has a left adjoint, it preserves that limit, so $U(\{e\})$, a one-element set, is terminal in $\mathbf{Set}$, as it should be.

>[!ejercicio] Exercise
> Prove that the free group on the empty set is the trivial group, using the theorem.
>>[!demostracion]- Solution
>> The empty set is the colimit of the empty diagram in $\mathbf{Set}$, its initial object. Since $F$ is a left adjoint, $F(\emptyset)$ is the initial object of $\mathbf{Grp}$, which is the trivial group: exactly one homomorphism goes out of it to each group.

>[!ejercicio] Exercise
> The abelianization $G \mapsto G^{\mathrm{ab}}$ is left adjoint to the inclusion $\mathbf{Ab} \to \mathbf{Grp}$. What does the theorem say about the abelianization of a free product?
>>[!demostracion]- Solution
>> The abelianization preserves coproducts. The coproduct in $\mathbf{Grp}$ is the free product, and in $\mathbf{Ab}$ it is the direct sum, so $(G * H)^{\mathrm{ab}} \cong G^{\mathrm{ab}} \oplus H^{\mathrm{ab}}$. For example, the abelianization of the free group on two letters, $\mathbb{Z} * \mathbb{Z}$, is $\mathbb{Z} \oplus \mathbb{Z}$.
