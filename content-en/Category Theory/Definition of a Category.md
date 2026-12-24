---
description: "What a category is: objects, arrows between them and an associative composition with identities, with the examples of sets, groups, rings and vector spaces, and isomorphisms as invertible arrows."
---
Throughout the guide the same pattern shows up again and again: there are structures, like groups, rings or modules, and functions between them that respect the structure, the homomorphisms. Homomorphisms can be composed, the identity is one of them, and an isomorphism is a homomorphism with an inverse. Category theory takes that pattern as its object of study. Instead of looking at what is inside a group, it looks at how the group relates to the other groups through its arrows.

## The definition

>[!definicion] Definition
> A **category** $\mathcal{C}$ consists of:
> 1. A collection of **objects**.
> 2. For each pair of objects $A,B$, a set $\mathrm{Hom}(A,B)$ of **arrows** or **morphisms** from $A$ to $B$. An arrow $f \in \mathrm{Hom}(A,B)$ is written $f: A \to B$.
> 3. For each $f: A \to B$ and $g: B \to C$, a **composition** $g \circ f: A \to C$.
> 4. For each object $A$, an **identity** arrow $\mathrm{id}_A: A \to A$.
>
> These must satisfy:
> - **Associativity:** $h \circ (g \circ f)=(h \circ g) \circ f$ whenever the compositions make sense.
> - **Identities:** $f \circ \mathrm{id}_A=f$ and $\mathrm{id}_B \circ f=f$ for every $f: A \to B$.

![[categorias-composicion.svg|Three objects A, B and C in a row, with an arrow f from A to B, an arrow g from B to C, and a curved arrow g composed with f that goes directly from A to C|420]]

*Two arrows that chain together, $f: A \to B$ and $g: B \to C$, compose into an arrow $g \circ f: A \to C$. It is read from right to left, like composition of functions: first $f$, then $g$.*

To see the definition in a familiar case: in groups, the objects are the groups, the arrows are the homomorphisms, composing means composing functions, and the identity is the function $a \mapsto a$. Associativity and the rules for identities are the usual ones for functions. The definition keeps only that: it does not say what the objects are on the inside, only how the arrows chain together.

We say "collection" and not "set" because, for example, there is no set of all sets; for what we will do here, that difference does not matter.

## Examples

- **Sets.** The category $\mathbf{Set}$ has sets as objects and functions as arrows, with the usual composition.
- **Groups.** The category $\mathbf{Grp}$ has groups as objects and the homomorphisms of [[Homomorphisms and Isomorphisms]] as arrows. The composition of homomorphisms is a homomorphism: $(g \circ f)(ab)=g(f(a)f(b))=g(f(a))\,g(f(b))$. The category $\mathbf{Ab}$ of abelian groups is defined in the same way.
- **Rings.** The category $\mathbf{Ring}$ of commutative rings with identity and the ring homomorphisms of [[Ring Homomorphisms]].
- **Vector spaces and modules.** For a field $K$, $\mathbf{Vect}_K$ has the vector spaces over $K$ and the linear maps. For a ring $R$, $R\text{-}\mathbf{Mod}$ has the $R$-modules and their homomorphisms, from [[Module Homomorphisms]].
- **An ordered set.** A set with an order relation $\leq$, as in [[Order Relations]], is a category: the objects are its elements, and there is a unique arrow $a \to b$ if $a \leq b$, and none otherwise. The identity exists by reflexivity and composition by transitivity.
- **A group.** A group $G$ is a category with a single object $\ast$, with $\mathrm{Hom}(\ast,\ast)=G$ and composition given by the group operation. The identity is the identity element, and associativity is that of the group.

The last two examples show that arrows need not be functions.

For something to be a category, all four pieces have to be checked, and it is easy for one of them to fail. Two non-examples:
- **The integers with the strict order.** If we put an arrow $a \to b$ when $a<b$, composition exists, because $a<b$ and $b<c$ give $a<c$. But there are no identities: we would need an arrow $a \to a$, that is, $a<a$, which is false. That is why the example of ordered sets uses $\leq$ and not $<$.
- **Groups with the homomorphisms that are not isomorphisms.** There are no identities here either, because $\mathrm{id}_G$ is an isomorphism. Moreover, composition can leave the collection: the inclusion $i: \mathbb{Z} \to \mathbb{Z} \times \mathbb{Z}$, $i(n)=(n,0)$, and the projection $p: \mathbb{Z} \times \mathbb{Z} \to \mathbb{Z}$, $p(m,n)=m$, are not isomorphisms, but $p \circ i=\mathrm{id}_{\mathbb{Z}}$ is.

## Isomorphisms

>[!definicion] Definition
> An arrow $f: A \to B$ is an **isomorphism** if there exists $g: B \to A$ with $g \circ f=\mathrm{id}_A$ and $f \circ g=\mathrm{id}_B$. In that case, $A$ and $B$ are **isomorphic**, and we write $A \cong B$.

>[!general] The inverse is unique
>>[!teorema] Theorem
>> If $f: A \to B$ is an isomorphism, the arrow $g$ in the definition is unique. It is called the **inverse** of $f$ and is written $f^{-1}$.
>
>>[!demostracion] Proof
>> Let $g$ and $g'$ be two arrows with that property. Then $g=g \circ \mathrm{id}_B=g \circ (f \circ g')=(g \circ f) \circ g'=\mathrm{id}_A \circ g'=g'$.

It is the same computation that proves that the inverse in a group is unique, in [[Basic Properties]]. In $\mathbf{Grp}$, the isomorphisms are the usual group isomorphisms: a bijective homomorphism has an inverse function, and that inverse is automatically a homomorphism. In the category of a group $G$, every arrow is an isomorphism.

## Exercises

>[!ejercicio] Exercise
> Prove that the composition of two isomorphisms is an isomorphism, with $(g \circ f)^{-1}=f^{-1} \circ g^{-1}$.
>>[!demostracion]- Solution
>> By associativity, $(f^{-1} \circ g^{-1}) \circ (g \circ f)=f^{-1} \circ (g^{-1} \circ g) \circ f=f^{-1} \circ f=\mathrm{id}$, and likewise in the other order.

>[!ejercicio] Exercise
> In the category of an ordered set, when is $a \to b$ an isomorphism?
>>[!demostracion]- Solution
>> We need an arrow $b \to a$, that is, $b \leq a$. Since also $a \leq b$, antisymmetry gives $a=b$. Hence the only isomorphisms are the identities.

>[!ejercicio] Exercise
> Let $f,g: \mathbb{Q} \to R$ be ring homomorphisms that agree on $\mathbb{Z}$. Prove that $f=g$.
>>[!demostracion]- Solution
>> Let $\frac{a}{b} \in \mathbb{Q}$. Since $f(b)f\left(\frac{1}{b}\right)=f(1)=1$, we have $f\left(\frac{1}{b}\right)=f(b)^{-1}$, and the same with $g$. Since $f(a)=g(a)$ and $f(b)=g(b)$, we get $f\left(\frac{a}{b}\right)=f(a)f(b)^{-1}=g(a)g(b)^{-1}=g\left(\frac{a}{b}\right)$. So the inclusion $\mathbb{Z} \to \mathbb{Q}$ behaves as if it were surjective, even though it is not: the properties of arrows in a category do not always match those of functions.
