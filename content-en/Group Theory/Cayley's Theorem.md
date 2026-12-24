---
description: "Cayley's theorem, which says that every group is isomorphic to a group of permutations, with its proof based on multiplication by a fixed element and examples in Z_4 and D_3."
---
In [[Bijectivity of the Product and Order]] we saw that multiplying all the elements of a group by a fixed element $a$ only moves them around: the function $L_a(x)=a·x$ is a permutation of the group. In 1854, Arthur Cayley realized that this is enough to view **any** group as a group of permutations. That is, groups of permutations, like those in [[Symmetric Group]], contain all other groups inside them. Throughout the article, $(G,·)$ is a group with identity $e$.

## The permutation group of a set

In [[Symmetric Group]] we worked with the permutations of $\{1,2,\dots,n\}$. Now we need the permutations of an arbitrary set, such as $G$ itself.

>[!definicion] Definition
> Let $X$ be a nonempty set. A **permutation** of $X$ is a bijective function $\sigma: X \to X$. The set of all permutations of $X$ is denoted $S_X$.

>[!general] Permutation group of a set
>>[!teorema] Theorem
>> Let $X$ be a nonempty set. Then $(S_X,\circ)$ is a group.
>
>>[!demostracion] Proof
>> Let $\alpha,\beta,\gamma \in S_X$.
>>
>> 1. The composition of two bijections is a bijection, so $\alpha \circ \beta \in S_X$. So there is **closure**.
>> 2. Composition of functions is associative: $(\alpha \circ \beta) \circ \gamma=\alpha \circ (\beta \circ \gamma)$. So there is **associativity**.
>> 3. The identity $\mathrm{id}(x)=x$ is a bijection and satisfies $\mathrm{id} \circ \alpha=\alpha$. So there is an **identity**.
>> 4. Since $\alpha$ is bijective, it has an inverse function $\alpha^{-1}: X \to X$, which is also bijective and satisfies $\alpha^{-1} \circ \alpha=\mathrm{id}$. So there are **inverses**.
>>
>> Having gathered the four axioms, $(S_X,\circ)$ is a group.

When $X=\{1,2,\dots,n\}$, $S_X$ is the group $S_n$ from [[Symmetric Group]].

## The theorem

>[!general] Cayley's Theorem
>>[!teorema] Theorem
>> Every group $G$ is isomorphic to a subgroup of $S_G$.
>
>>[!demostracion] Proof
>> We define $\lambda: G \to S_G$ by $\lambda(a)=L_a$, where $L_a(x)=a·x$. By the **bijectivity of the product**, each $L_a$ is a bijection from $G$ to $G$, so $\lambda(a) \in S_G$ and $\lambda$ is well defined.
>>
>> Let's see that $\lambda$ is a homomorphism. Let $a,b \in G$. For all $x \in G$, $L_{a·b}(x)=a·b·x=L_a(b·x)=L_a(L_b(x))=(L_a \circ L_b)(x)$. Since the two functions agree at every $x$, $L_{a·b}=L_a \circ L_b$, that is, $\lambda(a·b)=\lambda(a) \circ \lambda(b)$.
>>
>> Let's see that $\lambda$ is injective. Let $a \in \ker \lambda$, that is, $L_a=\mathrm{id}$. Evaluating at $e$, $a=a·e=L_a(e)=\mathrm{id}(e)=e$. So $\ker \lambda=\{e\}$, and by **injectivity and kernel**, $\lambda$ is injective.
>>
>> Therefore $\lambda$ is a bijection between $G$ and $\mathrm{Im}\,\lambda$. Since **the kernel and the image are subgroups**, $\mathrm{Im}\,\lambda \leq S_G$, and $\lambda$, viewed as a function from $G$ to $\mathrm{Im}\,\lambda$, is an isomorphism. So $G \cong \mathrm{Im}\,\lambda$, a subgroup of $S_G$.

The references to **injectivity and kernel** and to **the kernel and the image are subgroups** are theorems from [[Homomorphisms and Isomorphisms]]. In [[Group Actions and the Orbit-Stabilizer Theorem]] we will see that $\lambda$ is a special case of a more general idea, that of a group acting on a set.

## A Cayley table is its permutations

The theorem has a very concrete reading. The permutation $L_a$ sends each $x$ to $a·x$, which is exactly what appears in the row of $a$ of the [[Cayley Tables|Cayley table]]. That is, each row of the table, read as "the column header goes to what is in the cell", is a permutation of the group, and Cayley's theorem says that these permutations form a group isomorphic to the original one.

For example, in $\mathbb{Z}_4$, adding $[1]$ moves each class to the next one, so $L_{[1]}$ is the cycle $([0]\,[1]\,[2]\,[3])$. Likewise:

![[cayley-permutaciones-z4.svg|Four diagrams with the classes of Z4 on a circle: the first with each class fixed, the second with arrows that advance one position, the third with arrows between opposite classes and the fourth with arrows that go back one position|640]]

*The four permutations $L_{[0]}$, $L_{[1]}$, $L_{[2]}$ and $L_{[3]}$ of $\mathbb{Z}_4$, in cycle notation. By Cayley's theorem, these four permutations form a group isomorphic to $\mathbb{Z}_4$.*

In $D_3$, with the elements $e,r,r^2,s,rs,r^2s$ from the table in [[Cayley Tables]], the row of $r$ gives $L_r=(e\ r\ r^2)(s\ rs\ r^2s)$, as in the figure in [[Bijectivity of the Product and Order]], and the row of $s$ gives $L_s=(e\ s)(r\ r^2s)(r^2\ rs)$.

## Consequence for finite groups

If $G$ has $n$ elements, $S_G$ is "the same" group as $S_n$: we just number the elements of $G$.

>[!general] Every finite group lives inside $S_n$
>>[!teorema] Theorem
>> If $|G|=n$, then $G$ is isomorphic to a subgroup of $S_n$.
>
>>[!demostracion] Proof
>> Since $|G|=n$, there exists a bijection $f: G \to \{1,2,\dots,n\}$, which numbers the elements of $G$. We define $\Phi: S_G \to S_n$ by $\Phi(\sigma)=f \circ \sigma \circ f^{-1}$. As a composition of bijections, $\Phi(\sigma)$ is a bijection of $\{1,\dots,n\}$, so $\Phi(\sigma) \in S_n$. It is a homomorphism: $\Phi(\sigma \circ \tau)=f \circ \sigma \circ \tau \circ f^{-1}=(f \circ \sigma \circ f^{-1}) \circ (f \circ \tau \circ f^{-1})=\Phi(\sigma) \circ \Phi(\tau)$, using that $f^{-1} \circ f=\mathrm{id}$. It is bijective, because $\Psi(\pi)=f^{-1} \circ \pi \circ f$ is its inverse function. So $S_G \cong S_n$.
>>
>> By **Cayley's theorem**, $G \cong H$ for some $H \leq S_G$. Composing with $\Phi$, $G \cong \Phi(H)$, and $\Phi(H)=\mathrm{Im}\,(\Phi \circ \lambda) \leq S_n$. Therefore $G$ is isomorphic to a subgroup of $S_n$.

The theorem is important in theory, but it is not very efficient: $S_n$ has $n!$ elements, far more than $G$. For example, $\mathbb{Z}_6$ sits inside $S_6$, which has $720$ elements, although in fact it already fits inside $S_5$, which has $120$: the permutation $\sigma=(12)(345)$ has order $6$ and generates a copy of $\mathbb{Z}_6$. Indeed, $(12)$ and $(345)$ share no elements, so they commute, and $\sigma^k=(12)^k(345)^k$. The first factor moves only $1$ and $2$, and the second only $3$, $4$ and $5$, so $\sigma^k=\mathrm{id}$ if and only if $(12)^k=\mathrm{id}$ and $(345)^k=\mathrm{id}$, that is, if $2 \mid k$ and $3 \mid k$. The smallest natural number $k$ that satisfies both is $6$.

## Exercises

>[!ejercicio] Exercise
> Write the permutations $L_e$, $L_a$, $L_b$ and $L_c$ of the Klein group $V$ from [[Cayley Tables]] in cycle notation.
>>[!demostracion]- Solution
>> Reading the rows of the table of $V$: $L_e=\mathrm{id}$, $L_a=(e\ a)(b\ c)$, $L_b=(e\ b)(a\ c)$ and $L_c=(e\ c)(a\ b)$. For example, in the row of $a$, $a·e=a$, $a·a=e$, $a·b=c$ and $a·c=b$, so $L_a$ swaps $e$ with $a$ and $b$ with $c$. Notice that each one is its own inverse, like each element of $V$.

>[!ejercicio] Exercise
> Each symmetry of the equilateral triangle moves its vertices $1$, $2$ and $3$. Show that this gives an isomorphism $D_3 \cong S_3$.
>>[!demostracion]- Solution
>> For each $g \in D_3$, let $\rho(g) \in S_3$ be the permutation of $\{1,2,3\}$ that says where $g$ sends each vertex. Doing $h$ and then $g$ moves the vertices as $\rho(g) \circ \rho(h)$, so $\rho(g \circ h)=\rho(g) \circ \rho(h)$ and $\rho$ is a homomorphism. If $\rho(g)=\mathrm{id}$, $g$ leaves all three vertices in place, and the only symmetry that does that is $e$. So $\ker \rho=\{e\}$, and by **injectivity and kernel**, $\rho$ is injective. Since $|D_3|=6=3!=|S_3|$, an injective function between sets of $6$ elements is also surjective. Therefore $\rho$ is an isomorphism, and $D_3 \cong S_3$. For $n \geq 4$ this no longer happens: $|D_n|=2n$ is less than $|S_n|=n!$.
