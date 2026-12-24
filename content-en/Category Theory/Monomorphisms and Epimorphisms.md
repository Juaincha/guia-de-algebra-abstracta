---
description: "Monomorphisms and epimorphisms, which translate injective and surjective into the language of arrows, when they agree with those ideas, why the inclusion of Z into Q is a ring epimorphism without being surjective, and why being mono and epi is not enough to be an isomorphism."
---
In a category there are no elements, only objects and arrows. But ideas like "injective" and "surjective" are so useful that it pays to have a version that talks only about arrows. In this article we look at that version, monomorphisms and epimorphisms, when they agree with the usual ideas and when they do not.

## Review

- A **category** has objects, arrows between them, an associative composition and identities, as in [[Definition of a Category]].
- A function $f$ is **injective** if $f(a_1)=f(a_2)$ implies $a_1=a_2$, and **surjective** if it takes every value, as in [[Functions]].

## Canceling on the left and on the right

An injective function can be canceled on the left: if $f \circ g_1=f \circ g_2$, then $f(g_1(x))=f(g_2(x))$ for every $x$, and by injectivity $g_1(x)=g_2(x)$, so $g_1=g_2$. That property only talks about arrows, and it is the one taken as the definition.

>[!definicion] Definition
> Let $f:A \to B$ be an arrow of a category.
> 1. $f$ is a **monomorphism** if for every pair $g_1,g_2:X \to A$, $f \circ g_1=f \circ g_2$ implies $g_1=g_2$.
> 2. $f$ is an **epimorphism** if for every pair $h_1,h_2:B \to Y$, $h_1 \circ f=h_2 \circ f$ implies $h_1=h_2$.

![[categorias-mono-epi.svg|Two diagrams. At the top, two parallel arrows g1 and g2 from X to A, followed by f from A to B. At the bottom, f from A to B followed by two parallel arrows h1 and h2 from B to Y. To the right of each row, the hooked arrow symbol of a monomorphism and the double-headed arrow symbol of an epimorphism|520]]

*At the top, $f$ is a monomorphism, which is marked with $\hookrightarrow$ and cancels when it comes last. At the bottom, $f$ is an epimorphism, which is marked with $\twoheadrightarrow$ and cancels when it comes first.*

An epimorphism says that $f$ "covers" enough of $B$ that two arrows out of $B$ are determined by what they do on the image of $f$.

## In sets

>[!general] Monos and epis in sets
>>[!teorema] Theorem
>> In $\mathbf{Set}$, a function is a monomorphism if and only if it is injective, and an epimorphism if and only if it is surjective.
>
>>[!demostracion] Proof
>> We already saw that injective implies mono. Conversely, if $f$ is mono and $f(a_1)=f(a_2)$, let $g_1,g_2:\{\ast\} \to A$ with $g_1(\ast)=a_1$ and $g_2(\ast)=a_2$. Then $f \circ g_1=f \circ g_2$, so $g_1=g_2$ and $a_1=a_2$.
>>
>> If $f$ is surjective and $h_1 \circ f=h_2 \circ f$, every $b \in B$ is $f(a)$, and $h_1(b)=h_1(f(a))=h_2(f(a))=h_2(b)$. Conversely, if $f$ is not surjective, there is a $b_0 \notin \mathrm{Im}\,f$. Let $h_1,h_2:B \to \{0,1\}$, with $h_1$ constantly equal to $0$ and $h_2$ equal to $0$ except $h_2(b_0)=1$. Then $h_1 \circ f=h_2 \circ f$, because both are $0$ on the image of $f$, but $h_1 \neq h_2$. Hence $f$ is not epi.

## In abelian groups and modules

>[!general] Monos and epis in modules
>>[!teorema] Theorem
>> In the category of modules over a ring $R$, and in particular in that of abelian groups, a homomorphism is a monomorphism if and only if it is injective, and an epimorphism if and only if it is surjective.
>
>>[!demostracion] Proof
>> If $f:A \to B$ is mono, let $g_1$ be the inclusion $\ker f \to A$ and $g_2$ the zero homomorphism $\ker f \to A$. Then $f \circ g_1=0=f \circ g_2$, so $g_1=g_2$, and the inclusion is zero: $\ker f=\{0\}$. Hence $f$ is injective.
>>
>> If $f$ is epi, let $h_1$ be the projection $B \to B/\mathrm{Im}\,f$ and $h_2$ the zero homomorphism $B \to B/\mathrm{Im}\,f$. Then $h_1 \circ f=0=h_2 \circ f$, because the projection sends the image of $f$ to $0$. So $h_1=h_2=0$, which says that $B/\mathrm{Im}\,f=0$, that is, $\mathrm{Im}\,f=B$.
>>
>> The converse implications are as in sets.

In $\mathbf{Grp}$ it is also true that the monos are the injective homomorphisms, with the same argument as in $\mathbf{Set}$, replacing the set $\{\ast\}$ with $\mathbb{Z}$: if $f(a_1)=f(a_2)$, the homomorphisms $g_1,g_2: \mathbb{Z} \to A$ with $g_i(n)=a_i^n$ satisfy $f \circ g_1=f \circ g_2$, because $f(a_1^n)=f(a_1)^n=f(a_2)^n=f(a_2^n)$, so $g_1=g_2$, and evaluating at $1$, $a_1=a_2$. It is also true that the epis are the surjective ones, although the latter is harder, because the image of $f$ may not be normal and we cannot take the quotient. We do not include that proof.

## In rings, an epi that is not surjective

>[!general] The inclusion of Z into Q is an epimorphism
>>[!teorema] Theorem
>> In $\mathbf{Ring}$, the inclusion $\iota:\mathbb{Z} \to \mathbb{Q}$ is a monomorphism and an epimorphism, but it is not an isomorphism.
>
>>[!demostracion] Proof
>> It is mono because it is injective: if $\iota \circ g_1=\iota \circ g_2$, the two $g_i$ take the same values. It is not an isomorphism because it is not surjective.
>>
>> To see that it is epi, let $h_1,h_2:\mathbb{Q} \to R$ be ring homomorphisms that agree on $\mathbb{Z}$. For $n \neq 0$, since $h_i(n)\,h_i\big(\tfrac{1}{n}\big)=h_i(1)=1$, the element $h_i(n)$ is a unit of $R$ and $h_i\big(\tfrac{1}{n}\big)=h_i(n)^{-1}$. Since $h_1(n)=h_2(n)$ and the inverse is unique, $h_1\big(\tfrac{1}{n}\big)=h_2\big(\tfrac{1}{n}\big)$, and then $h_1\big(\tfrac{m}{n}\big)=h_1(m)h_1\big(\tfrac{1}{n}\big)=h_2\big(\tfrac{m}{n}\big)$. Hence $h_1=h_2$.

The idea is that a ring homomorphism out of $\mathbb{Q}$ is determined by what it does on $\mathbb{Z}$, because the inverses are forced. In the category, $\mathbb{Z}$ "covers" $\mathbb{Q}$, even though as a set it does not. The same happens with the inclusion of a domain into its [[Field of Fractions]].

## Split monos and epis

There are stronger versions, which in every category imply the previous ones.

>[!definicion] Definition
> An arrow $f:A \to B$ is a **split monomorphism** if it has a left inverse, $r:B \to A$ with $r \circ f=\mathrm{id}_A$, and a **split epimorphism** if it has a right inverse, $s:B \to A$ with $f \circ s=\mathrm{id}_B$.

If $r \circ f=\mathrm{id}_A$ and $f \circ g_1=f \circ g_2$, applying $r$ gives $g_1=g_2$, so a split mono is mono, and the same goes for epis. These are the names for the retraction and the section of [[Split Exact Sequences]]: in a short exact sequence $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ that splits, $f$ is a split mono and $g$ a split epi. In $\mathbf{Ab}$, multiplication by $2$ from $\mathbb{Z}$ to $\mathbb{Z}$ is mono, because it is injective, but it does not split: a left inverse $r: \mathbb{Z} \to \mathbb{Z}$ would satisfy $r(2)=1$, but $r(2)=r(1)+r(1)=2r(1)$ is even. It is the same reason why the sequence $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \to \mathbb{Z}_2 \to 0$ does not split.

>[!general] A split epi that is mono is an isomorphism
>>[!teorema] Theorem
>> If $f$ is a monomorphism and a split epimorphism, then it is an isomorphism.
>
>>[!demostracion] Proof
>> Let $s$ be such that $f \circ s=\mathrm{id}_B$. Then $f \circ (s \circ f)=(f \circ s) \circ f=f=f \circ \mathrm{id}_A$, and since $f$ is mono, $s \circ f=\mathrm{id}_A$. So $s$ is an inverse of $f$.

In $\mathbb{Z} \to \mathbb{Q}$ exactly this is missing: there is no ring homomorphism $s:\mathbb{Q} \to \mathbb{Z}$, because $s\big(\tfrac{1}{2}\big)$ would have to be an inverse of $2$ in $\mathbb{Z}$.

## Exercises

>[!ejercicio] Exercise
> Prove that the composition of two monomorphisms is a monomorphism.
>>[!demostracion]- Solution
>> Let $f:A \to B$ and $f':B \to C$ be monos. If $(f' \circ f) \circ g_1=(f' \circ f) \circ g_2$, by associativity $f' \circ (f \circ g_1)=f' \circ (f \circ g_2)$, and since $f'$ is mono, $f \circ g_1=f \circ g_2$. Since $f$ is mono, $g_1=g_2$.

>[!ejercicio] Exercise
> In the category of an ordered set, where there is at most one arrow between two objects, prove that every arrow is mono and epi. Which ones are isomorphisms?
>>[!demostracion]- Solution
>> Two arrows $g_1,g_2:X \to A$ with the same source and target are equal, because there is at most one, so the mono condition always holds, and so does the epi condition. An arrow $a \to b$ is an isomorphism if there is also an arrow $b \to a$, that is, if $a \leq b$ and $b \leq a$, which by antisymmetry gives $a=b$. So the only isomorphisms are the identities, even though every arrow is mono and epi.

>[!ejercicio] Exercise
> Prove that if $g \circ f$ is a monomorphism, then $f$ is a monomorphism.
>>[!demostracion]- Solution
>> If $f \circ x_1=f \circ x_2$, applying $g$ gives $(g \circ f) \circ x_1=(g \circ f) \circ x_2$, and since $g \circ f$ is mono, $x_1=x_2$.
