---
description: "When two categories are the same for all practical purposes: equivalences of categories, the example of finite-dimensional vector spaces and matrices, and the criterion that a functor is an equivalence if it is full, faithful and essentially surjective."
---
In linear algebra one often says that "a space of dimension $n$ is the same as $K^n$" and that "a linear map is the same as a matrix". But this is not literally true: a space of polynomials of degree less than $3$ is not $K^3$, and a linear map only becomes a matrix after choosing bases. Even so, everything one wants to know about finite-dimensional spaces can be computed with matrices. Category theory has a precise language for this: the two categories are **equivalent**. In this article we look at the definition, that example, and a practical criterion for recognizing equivalences.

We use [[Natural Transformations]] and natural isomorphisms, in which each component is an isomorphism.

## Isomorphism is not the right notion

Two categories $\mathcal{C}$ and $\mathcal{D}$ are **isomorphic** if there are functors $F: \mathcal{C} \to \mathcal{D}$ and $G: \mathcal{D} \to \mathcal{C}$ with $G \circ F=\mathrm{id}$ and $F \circ G=\mathrm{id}$. That is too strong a requirement. Let $\mathbf{Vect}_{\mathrm{fd}}$ be the category of finite-dimensional vector spaces over $K$, with linear maps, and let $\mathbf{Mat}$ be the category whose objects are the natural numbers $0,1,2,\dots$ and whose arrows from $n$ to $m$ are the $m \times n$ matrices, composed by matrix multiplication. In $\mathbf{Mat}$ there is only one object for each dimension, while in $\mathbf{Vect}_{\mathrm{fd}}$ there are infinitely many different spaces of dimension $3$, so they cannot be isomorphic. But that difference does not matter: the spaces of dimension $3$ are all isomorphic to each other.

## The definition

>[!definicion] Definition
> A functor $F: \mathcal{C} \to \mathcal{D}$ is an **equivalence of categories** if there exist a functor $G: \mathcal{D} \to \mathcal{C}$ and two natural isomorphisms
>
> $$
> \eta: \mathrm{id}_{\mathcal{C}} \Rightarrow G \circ F, \qquad \varepsilon: F \circ G \Rightarrow \mathrm{id}_{\mathcal{D}}.
> $$
>
> In that case, $\mathcal{C}$ and $\mathcal{D}$ are **equivalent**.

That is, instead of asking that going there and back gives exactly the same thing, we ask that it gives something isomorphic, in a way that is compatible with the arrows.

**Matrices and spaces.** Let $F: \mathbf{Mat} \to \mathbf{Vect}_{\mathrm{fd}}$ be the functor that sends $n$ to $K^n$ and a matrix $A$ to the function $v \mapsto Av$. For the other direction, we choose, for each finite-dimensional space $V$, a basis $\mathcal{B}_V$. Let $G(V)=\dim V$, and for $T: V \to W$, let $G(T)$ be the matrix of $T$ in the chosen bases. $G$ is a functor, because the matrix of a composition is the product of the matrices. Now:
- $G(F(n))=\dim K^n=n$, so $G \circ F$ is the identity on objects. If we also choose the standard basis for $K^n$, it is the identity on arrows too, and $\eta$ is the identity.
- $F(G(V))=K^{\dim V}$, which is not $V$, but there is an isomorphism $\varepsilon_V: K^{\dim V} \to V$ that sends each coordinate vector to the vector with those coordinates in $\mathcal{B}_V$. That $\varepsilon$ is natural says that $T \circ \varepsilon_V=\varepsilon_W \circ G(T)$: applying $T$ to a vector is the same as multiplying its coordinates by the matrix of $T$. That is exactly the definition of the matrix of $T$.

So $\mathbf{Vect}_{\mathrm{fd}}$ and $\mathbf{Mat}$ are equivalent. The equivalence depends on choosing bases, but the result does not.

![[categorias-equivalencia-matrices.svg|On the left, the category of finite-dimensional vector spaces, with several spaces of dimension 3 drawn as points grouped in a cloud; on the right, the category of matrices, with a single point labeled 3. An arrow G takes the whole cloud to the point 3, and an arrow F takes 3 to K cubed, one of the points of the cloud|560]]

*An equivalence can merge into a single object all the objects that are isomorphic to each other. The spaces of dimension $3$ all go to $3$, and $3$ comes back as $K^3$.*

## A criterion

In the example, what made the equivalence work was that $F$ is bijective on arrows, because a matrix is the same as a linear map between $K^n$ and $K^m$, and that every space is isomorphic to some $K^n$. This is general.

>[!definicion] Definition
> A functor $F: \mathcal{C} \to \mathcal{D}$ is:
> - **faithful** if, for each pair of objects $X,X'$, the function $\mathrm{Hom}(X,X') \to \mathrm{Hom}(F(X),F(X'))$ is injective;
> - **full** if that function is surjective;
> - **essentially surjective** if every object of $\mathcal{D}$ is isomorphic to $F(X)$ for some $X$.

>[!general] Equivalence criterion
>>[!teorema] Theorem
>> A functor is an equivalence if and only if it is full, faithful and essentially surjective.
>
>>[!demostracion] Proof
>> _An equivalence satisfies all three._ If $Y$ is an object of $\mathcal{D}$, $\varepsilon_Y: F(G(Y)) \to Y$ is an isomorphism, so $F$ is essentially surjective. To see that it is faithful, if $F(f)=F(f')$ with $f,f': X \to X'$, then $G(F(f))=G(F(f'))$, and by the naturality of $\eta$, $f=\eta_{X'}^{-1} \circ G(F(f)) \circ \eta_X=f'$. By the same argument, $G$ is faithful. To see that $F$ is full, given $g: F(X) \to F(X')$, let $f=\eta_{X'}^{-1} \circ G(g) \circ \eta_X$. By the naturality of $\eta$, $G(F(f))=\eta_{X'} \circ f \circ \eta_X^{-1}=G(g)$, and since $G$ is faithful, $F(f)=g$.
>>
>> _The three give an equivalence._ For each $Y$ in $\mathcal{D}$, we choose an object $G(Y)$ and an isomorphism $\varepsilon_Y: F(G(Y)) \to Y$, which exist because $F$ is essentially surjective. For $g: Y \to Y'$, the arrow $\varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y: F(G(Y)) \to F(G(Y'))$ is $F$ of a unique arrow, because $F$ is full and faithful, and that arrow is $G(g)$. Defined this way, $G$ respects compositions: if $g': Y' \to Y''$, then
>> $$
>> F(G(g') \circ G(g))=F(G(g')) \circ F(G(g))=(\varepsilon_{Y''}^{-1} \circ g' \circ \varepsilon_{Y'}) \circ (\varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y)=\varepsilon_{Y''}^{-1} \circ (g' \circ g) \circ \varepsilon_Y,
>> $$
>> so $G(g') \circ G(g)$ is the unique arrow whose image is $\varepsilon_{Y''}^{-1} \circ (g' \circ g) \circ \varepsilon_Y$, that is, $G(g' \circ g)$. In the same way, $G(\mathrm{id}_Y)=\mathrm{id}_{G(Y)}$, because $F(\mathrm{id}_{G(Y)})=\mathrm{id}=\varepsilon_Y^{-1} \circ \mathrm{id}_Y \circ \varepsilon_Y$. Thus $G$ is a functor, and the same equation $F(G(g))=\varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y$ says that $\varepsilon$ is natural. Finally, for $X$ in $\mathcal{C}$, $\varepsilon_{F(X)}^{-1}: F(X) \to F(G(F(X)))$ is $F$ of a unique arrow $\eta_X: X \to G(F(X))$. Its inverse is the arrow whose image is $\varepsilon_{F(X)}$, because $F$ is faithful and respects compositions. What remains is the naturality of $\eta$: for $f: X \to X'$ we have to show that $G(F(f)) \circ \eta_X=\eta_{X'} \circ f$. Since $F$ is faithful, it is enough to show that the two arrows have the same image under $F$:
>> $$
>> F(G(F(f))) \circ F(\eta_X)=(\varepsilon_{F(X')}^{-1} \circ F(f) \circ \varepsilon_{F(X)}) \circ \varepsilon_{F(X)}^{-1}=\varepsilon_{F(X')}^{-1} \circ F(f)=F(\eta_{X'}) \circ F(f).
>> $$

With the criterion, the matrix example is immediate: $F$ is full and faithful because the linear maps $K^n \to K^m$ are exactly the multiplications by $m \times n$ matrices, and it is essentially surjective because every space of dimension $n$ is isomorphic to $K^n$.

## What an equivalence preserves

A property defined only in terms of objects and arrows, like being an isomorphism, a product, a terminal object or a limit, is preserved by equivalences. That is why, to study finite-dimensional spaces, it is enough to study matrices, and vice versa. On the other hand, "having exactly one object of each size" is not preserved, and it is not an interesting property from the point of view of categories.

## Exercises

>[!ejercicio] Exercise
> Let $\mathbf{FinSet}$ be the category of finite sets with all functions, and let $\mathcal{N}$ be the category with one object $[n]=\{1,\dots,n\}$ for each $n \geq 0$ and the functions between them. Prove that the inclusion $\mathcal{N} \to \mathbf{FinSet}$ is an equivalence.
>>[!demostracion]- Solution
>> It is full and faithful, because the arrows between $[n]$ and $[m]$ are the same functions in both categories. It is essentially surjective, because a finite set with $n$ elements is in bijection with $[n]$, and a bijection is an isomorphism in $\mathbf{FinSet}$. By the criterion, it is an equivalence.

>[!ejercicio] Exercise
> Prove that an equivalence takes isomorphisms to isomorphisms and that, if $F(f)$ is an isomorphism, then so is $f$.
>>[!demostracion]- Solution
>> Every functor takes isomorphisms to isomorphisms, by **functors preserve isomorphisms** from [[Functors]]. Conversely, if $F(f)$, with $f: X \to X'$, has an inverse $g$, since $F$ is full, $g=F(f')$ for some $f'$. Then $F(f' \circ f)=g \circ F(f)=\mathrm{id}=F(\mathrm{id}_X)$, and since $F$ is faithful, $f' \circ f=\mathrm{id}_X$. In the same way, $f \circ f'=\mathrm{id}_{X'}$.

>[!ejercicio] Exercise
> Let $\mathcal{C}$ be the category with a single object $\ast$ and a single arrow, and let $\mathcal{D}$ be the category with two objects $A$, $B$, their identities, and two arrows $A \to B$ and $B \to A$ that are inverse to each other. Are they equivalent? Are they isomorphic?
>>[!demostracion]- Solution
>> The functor that sends $\ast$ to $A$ is faithful and full, because $\mathrm{Hom}(A,A)$ has only the identity: if it had another arrow, it would be the composition of the two arrows between $A$ and $B$, which is the identity. It is essentially surjective, because $B \cong A$. Hence they are equivalent. They are not isomorphic, because they have different numbers of objects.
