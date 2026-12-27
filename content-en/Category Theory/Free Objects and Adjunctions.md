---
description: "Free objects, defined by the universal property of extending functions to homomorphisms, with free modules, polynomial rings and free groups, and the adjunction between building the free object and forgetting the structure."
---
A free module $R^n$ has a very useful property: to define a homomorphism out of it, it is enough to say where the basis vectors go, and any choice works. Polynomial rings have the same property with their variables. This universal property defines **free objects**, and written in the language of functors it is the most important example of an **adjunction**.

## The universal property

>[!definicion] Definition
> Let $U: \mathcal{C} \to \mathbf{Set}$ be a forgetful functor and let $S$ be a set. A **free object** on $S$ is an object $F(S)$ of $\mathcal{C}$ with a function $\iota: S \to U(F(S))$ such that, for every object $X$ of $\mathcal{C}$ and every function $f: S \to U(X)$, there exists a **unique** arrow $\bar{f}: F(S) \to X$ with $U(\bar{f}) \circ \iota=f$.

In other words: any assignment of the elements of $S$ to elements of $X$ extends in a unique way to a homomorphism $F(S) \to X$. As with the product, the same computation as in the **uniqueness of the product**, from [[Products and Coproducts]], proves that the free object is unique up to a unique isomorphism.

![[categorias-objeto-libre.svg|On the left, under Set, a triangle: a green arrow iota from S to U of F of S, a blue arrow f from S to U of X, and a dashed orange arrow U of f bar from U of F of S to U of X. On the right, under C, a dashed orange arrow f bar from F of S to X|480]]

*The function $f$, in blue, extends to a unique arrow $\bar f: F(S) \to X$ of $\mathcal{C}$, in dashed orange, such that the triangle on the left commutes: following $\iota$, in green, and then $U(\bar f)$ is the same as following $f$.*

## Examples

**Free modules.** Let $R^S$ be the module of functions $S \to R$ that are $0$ except at finitely many points, with the basis $\{e_s\}$, where $e_s$ is $1$ at $s$ and $0$ elsewhere. With $\iota(s)=e_s$, it is the free $R$-module on $S$: given $f: S \to M$, the only option is $\bar{f}\left(\sum r_se_s\right)=\sum r_sf(s)$, and it is a homomorphism. If $S$ has $n$ elements, it is the $R^n$ of [[Direct Sums and Free Modules]].

**Polynomial rings.** In $\mathbf{Ring}$, the ring $\mathbb{Z}[x_1,\dots,x_n]$ is the free ring on $\{x_1,\dots,x_n\}$: given elements $a_1,\dots,a_n$ of a ring $R$, the only homomorphism $\mathbb{Z}[x_1,\dots,x_n] \to R$ that sends each $x_i$ to $a_i$ is **evaluating** at $(a_1,\dots,a_n)$, as in [[Hilbert's Basis Theorem]]. It is unique because a ring homomorphism sends $1$ to $1$, and therefore it is determined on the integers, on the variables, and on their sums and products.

**Free groups.** In $\mathbf{Grp}$ there are free objects too. The free group on $S$ consists of the **reduced words** in the letters $s$ and $s^{-1}$, with $s \in S$: finite sequences in which $s$ never appears next to $s^{-1}$. They are multiplied by putting them together and canceling the pairs $ss^{-1}$ and $s^{-1}s$ that end up adjacent. For example, with $S=\{a,b\}$, $(ab^{-1})·(ba)=ab^{-1}ba=aa$, and $(ab)·(b^{-1}a^{-1})$ is the empty word, the identity. Its universal property says that, choosing any pair of elements $x,y$ of a group $X$, there is a unique homomorphism that sends $a \mapsto x$ and $b \mapsto y$: the one that replaces each letter by its image, like $ab^{-1} \mapsto xy^{-1}$. The free group on one element is isomorphic to $\mathbb{Z}$, and on two elements it is no longer abelian. That this multiplication is well defined and associative is not obvious, because cancellations can be done in different orders; it is proved carefully in [[Free Groups]].

**Abelian groups.** In $\mathbf{Ab}$, the free group on $S$ is the free $\mathbb{Z}$-module $\mathbb{Z}^S$. For example, the free abelian group on two elements is $\mathbb{Z}^2$.

**A non-example: fields.** In the category of fields, with field homomorphisms, there is no free field on one element $s$. If there were one, the function $s \mapsto 0$ would extend to field homomorphisms $F(\{s\}) \to \mathbb{Q}$ and $F(\{s\}) \to \mathbb{Z}_2$. But a field homomorphism respects the characteristic, by [[Characteristic and Prime Field]], so $F(\{s\})$ would have characteristic $0$ and $2$ at the same time. One way to think about it: groups, rings and modules are defined by equations that hold for all elements, and that is what allows their free objects to be built from words or polynomials; fields ask for inverses only of the nonzero elements, and that construction no longer works.

## Adjunctions

If the free object $F(S)$ exists for every set $S$, the universal property says that there is a bijection

$$
\mathrm{Hom}_{\mathcal{C}}(F(S),X) \longleftrightarrow \mathrm{Hom}_{\mathbf{Set}}(S,U(X)), \qquad \bar{f} \mapsto U(\bar{f}) \circ \iota.
$$

The arrows **out of** the free object correspond to the functions **out of** the set.

>[!definicion] Definition
> Two functors $F: \mathcal{D} \to \mathcal{C}$ and $U: \mathcal{C} \to \mathcal{D}$ are **adjoint**, with $F$ left adjoint to $U$, if for every $S$ in $\mathcal{D}$ and $X$ in $\mathcal{C}$ there is a bijection $\mathrm{Hom}_{\mathcal{C}}(F(S),X) \cong \mathrm{Hom}_{\mathcal{D}}(S,U(X))$ that is natural in $S$ and in $X$.

Being **natural in $X$** means that, for an arrow $k: X \to Y$, composing with $k$ on the left-hand side corresponds to composing with $U(k)$ on the right-hand side; and **natural in $S$**, that for $u: S' \to S$, composing with $F(u)$ on the left corresponds to composing with $u$ on the right. In words: the bijection does not depend on what things are called, and it can be carried along any arrow.

>[!general] Free is left adjoint to forgetful
>>[!teorema] Theorem
>> If there is a free object $F(S)$ for each set $S$, then $F$ is a functor $\mathbf{Set} \to \mathcal{C}$, left adjoint to the forgetful functor $U$.
>
>>[!demostracion] Proof
>> _$F$ is a functor._ Let $u: S \to T$ be a function. The composition $\iota_T \circ u: S \to U(F(T))$ extends in a unique way to an arrow $F(u): F(S) \to F(T)$ with $U(F(u)) \circ \iota_S=\iota_T \circ u$. For $\mathrm{id}_S$, the arrow $\mathrm{id}_{F(S)}$ satisfies the equation, so by uniqueness, $F(\mathrm{id}_S)=\mathrm{id}_{F(S)}$. For $v: T \to W$, both $F(v) \circ F(u)$ and $F(v \circ u)$ extend $\iota_W \circ v \circ u$, so they are equal.
>>
>> _The bijection is natural._ The bijection sends $\bar{f}$ to $U(\bar{f}) \circ \iota_S$. For an arrow $k: X \to Y$, composing with $k$ on one side corresponds to composing with $U(k)$ on the other, because $U(k \circ \bar{f}) \circ \iota_S=U(k) \circ (U(\bar{f}) \circ \iota_S)$. For a function $u: S' \to S$, composing with $F(u)$ corresponds to composing with $u$, because $U(\bar{f} \circ F(u)) \circ \iota_{S'}=U(\bar{f}) \circ \iota_S \circ u$, by the equation that defines $F(u)$.

There are many other adjunctions in the guide. The abelianization $\mathbf{Grp} \to \mathbf{Ab}$ is left adjoint to the inclusion $\mathbf{Ab} \to \mathbf{Grp}$: the homomorphisms from $G^{\mathrm{ab}}$ to an abelian group $A$ correspond to the homomorphisms from $G$ to $A$, because every homomorphism from $G$ to an abelian group sends the commutators to the identity.

## Exercises

>[!ejercicio] Exercise
> How many homomorphisms are there from $\mathbb{Z}^2$ to $\mathbb{Z}_6$? And from $\mathbb{Z}[x]$ to $\mathbb{Z}_6$?
>>[!demostracion]- Solution
>> $\mathbb{Z}^2$ is the free abelian group on two elements, so the homomorphisms correspond to the functions from a two-element set to $\mathbb{Z}_6$: there are $6^2=36$. $\mathbb{Z}[x]$ is the free ring on one variable, so the ring homomorphisms correspond to the choice of the image of $x$: there are $6$.

>[!ejercicio] Exercise
> Prove that the free group on one element $s$ is isomorphic to $\mathbb{Z}$.
>>[!demostracion]- Solution
>> The reduced words in $s$ and $s^{-1}$ never have $s$ next to $s^{-1}$, so they are $s^n$ ($n$ letters $s$), $s^{-n}$ ($n$ letters $s^{-1}$) or the empty word. The function that sends $s^n$ to $n$ is a bijection with $\mathbb{Z}$, and multiplying two words and canceling corresponds to adding the exponents.

>[!ejercicio] Exercise
> Use the abelianization adjunction to count the homomorphisms from $S_3$ to $\mathbb{Z}_4$.
>>[!demostracion]- Solution
>> They correspond to the homomorphisms from $S_3^{\mathrm{ab}} \cong \mathbb{Z}_2$, from [[Functors]], to $\mathbb{Z}_4$. A homomorphism out of $\mathbb{Z}_2$ sends $1$ to an element $x$ with $2x=0$: $x=0$ or $x=2$. There are $2$.
