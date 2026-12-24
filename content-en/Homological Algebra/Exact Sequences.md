---
description: "Exact sequences of modules, where the image of each arrow is the kernel of the next; short exact sequences, which describe a module built from a submodule and a quotient; and the example of Z_4 and Z_2×Z_2, which have the same pieces without being isomorphic."
---
When $N$ is a submodule of $M$, the module $M$ is "split" into two pieces: $N$ and the quotient $M/N$. In the language of homomorphisms, this is the inclusion $N \to M$, which is injective, followed by the projection $M \to M/N$, which is surjective and whose kernel is exactly $N$. Exact sequences are the way to write this situation, and many similar ones, with arrows.

## Exactness

>[!definicion] Definition
> A sequence of modules and homomorphisms
> $$
> A \xrightarrow{\ f\ } B \xrightarrow{\ g\ } C
> $$
> is **exact at $B$** if $\mathrm{Im}\,f=\ker g$. A longer sequence $M_0 \to M_1 \to \cdots \to M_k$ is **exact** if it is exact at every module that has an arrow coming in and an arrow going out.

![[homologica-exactitud.svg|Three ovals A, B and C; blue arrows f send A to a turquoise region inside B labeled image of f equals kernel of g, and orange arrows g send that region to the point 0 in C|500]]

*The turquoise region is at the same time everything that arrives from $A$ and everything that $g$ sends to $0$.*

The equality $\mathrm{Im}\,f=\ker g$ has two parts. The inclusion $\mathrm{Im}\,f \subseteq \ker g$ says that $g \circ f=0$: what comes from $A$ vanishes in $C$. The reverse inclusion, $\ker g \subseteq \mathrm{Im}\,f$, is the one with real content: everything that vanishes in $C$ comes from $A$.

The module $0$, with a single element, shows up a lot at the ends. There is a unique homomorphism $0 \to B$, which has image $\{0\}$, and a unique homomorphism $C \to 0$, which has kernel $C$. With that, two simple cases already say something:
- $0 \to A \xrightarrow{f} B$ is exact if and only if $\ker f=\{0\}$, that is, if $f$ is **injective**.
- $B \xrightarrow{g} C \to 0$ is exact if and only if $\mathrm{Im}\,g=C$, that is, if $g$ is **surjective**.

Putting the two together, $0 \to A \xrightarrow{f} B \to 0$ is exact if and only if $f$ is an **isomorphism**, and $0 \to A \to 0$ is exact if and only if $A=0$. So a statement like "$f$ is injective and $g$ is surjective" can be written as a single exact sequence, and that is why this language is used so much: many different conditions become a single kind of statement.

**A non-example.** The sequence
$$
\mathbb{Z} \xrightarrow{\ \cdot 2\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}_4,
$$
with $\pi$ the reduction modulo $4$, is **not** exact at the middle $\mathbb{Z}$. The image of the first arrow is $2\mathbb{Z}$ and the kernel of the second is $4\mathbb{Z}$. One of the two inclusions holds, $4\mathbb{Z} \subseteq 2\mathbb{Z}$: everything that vanishes in $\mathbb{Z}_4$ comes from the first arrow. The other fails: $2$ is in the image of multiplication by $2$, and $\pi(2)=2 \neq 0$, so not even $\pi \circ (\cdot 2)=0$ holds. To fix it we have to change one of the two arrows: with the reduction modulo $2$ instead of modulo $4$, or with multiplication by $4$ instead of by $2$, the sequence is exact.

## Short exact sequences

>[!definicion] Definition
> A **short exact sequence** is an exact sequence of the form
> $$
> 0 \to A \xrightarrow{\ f\ } B \xrightarrow{\ g\ } C \to 0.
> $$
> That is, $f$ is injective, $g$ is surjective and $\mathrm{Im}\,f=\ker g$.

The model example is the one from the beginning: if $N$ is a submodule of $M$, the sequence
$$
0 \to N \xrightarrow{\ \iota\ } M \xrightarrow{\ \pi\ } M/N \to 0,
$$
with the inclusion $\iota(n)=n$ and the projection $\pi(m)=m+N$, is short exact, because $\ker \pi=N=\mathrm{Im}\,\iota$. The next theorem says that every short exact sequence is this one, under other names.

>[!general] The pieces of a short exact sequence
>>[!teorema] Theorem
>> Let $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ be exact. Then $f(A)$ is a submodule of $B$ isomorphic to $A$, and $B/f(A) \cong C$.
>
>>[!demostracion] Proof
>> $f$ is injective, so it is an isomorphism from $A$ onto its image $f(A)$, which is a submodule by [[Module Homomorphisms]]. By the **First Isomorphism Theorem for modules**, since $g$ is surjective, $B/\ker g \cong C$, and $\ker g=f(A)$ by exactness.

So a short exact sequence says that $B$ has a submodule that is a copy of $A$, and that taking the quotient by it leaves $C$. We say that $B$ is an **extension** of $C$ by $A$.

## Examples

**The multiples of $n$.** With $\mathbb{Z}$ as a $\mathbb{Z}$-module and $n \geq 1$,
$$
0 \to \mathbb{Z} \xrightarrow{\ \cdot n\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}_n \to 0
$$
is short exact: multiplying by $n$ is injective, reduction modulo $n$ is surjective, and its kernel is the multiples of $n$, which are the image of multiplication by $n$. Here $A$ and $B$ are the same module, even though $f$ is not the identity.

**Two extensions with the same pieces.** The two sequences
$$
0 \to \mathbb{Z}_2 \xrightarrow{\ 1 \mapsto 2\ } \mathbb{Z}_4 \xrightarrow{\ \text{mod } 2\ } \mathbb{Z}_2 \to 0, \qquad 0 \to \mathbb{Z}_2 \xrightarrow{\ 1 \mapsto (1,0)\ } \mathbb{Z}_2 \times \mathbb{Z}_2 \xrightarrow{\ (a,b) \mapsto b\ } \mathbb{Z}_2 \to 0
$$
are short exact. In the first, the image of $1 \mapsto 2$ is $\{0,2\}$, and these are exactly the even elements, which vanish modulo $2$. In the second, the image is $\{(0,0),(1,0)\}$, which is the kernel of the second coordinate.

![[homologica-z4-y-klein.svg|On the left, the elements 0, 1, 2 and 3 of Z4 in a cycle of arrows, with 0 and 2 in turquoise; on the right, the elements 00, 10, 01 and 11 of Z2 times Z2 in a square, with 00 and 10 in turquoise|460]]

*In both groups, the copy of $\mathbb{Z}_2$ is the turquoise half, and the quotient by it is $\mathbb{Z}_2$. But $\mathbb{Z}_4$ has an element of order $4$, and $\mathbb{Z}_2 \times \mathbb{Z}_2$ does not.*

The ends are the same, and the middle modules are not isomorphic. In other words, **the pieces do not determine the module**: knowing that $B$ has a submodule isomorphic to $A$ with quotient isomorphic to $C$ does not tell us what $B$ is. Classifying all the ways to build $B$ from $A$ and $C$ is called the **extension problem**, and it is one of the questions that motivate this section. In [[Split Exact Sequences]] we see when the answer is the simplest one, $B \cong A \oplus C$.

## Exercises

>[!ejercicio] Exercise
> Let $\varphi: M \to N$ be a homomorphism, and let $\mathrm{coker}\,\varphi=N/\mathrm{Im}\,\varphi$, the **cokernel** of $\varphi$. Prove that the sequence
> $$
> 0 \to \ker \varphi \xrightarrow{\ \iota\ } M \xrightarrow{\ \varphi\ } N \xrightarrow{\ \pi\ } \mathrm{coker}\,\varphi \to 0
> $$
> is exact, with $\iota$ the inclusion and $\pi$ the projection.
>>[!demostracion]- Solution
>> At $\ker \varphi$: $\iota$ is injective. At $M$: $\mathrm{Im}\,\iota=\ker \varphi$. At $N$: $\ker \pi=\mathrm{Im}\,\varphi$, by the definition of the quotient. At $\mathrm{coker}\,\varphi$: $\pi$ is surjective.

>[!ejercicio] Exercise
> Let $0 \to A \to B \to C \to 0$ be a short exact sequence of finite abelian groups. Prove that $|B|=|A|·|C|$.
>>[!demostracion]- Solution
>> By the theorem on the pieces, $B$ has a subgroup $f(A)$ with $|A|$ elements and $B/f(A) \cong C$. By [[Cosets and Lagrange's Theorem|Lagrange's theorem]], $|B|=|f(A)|·|B/f(A)|=|A|·|C|$.

>[!ejercicio] Exercise
> If $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ is a short exact sequence of finite-dimensional vector spaces, prove that $\dim B=\dim A+\dim C$.
>>[!demostracion]- Solution
>> This is the rank–nullity theorem of linear algebra applied to $g$: $\dim B=\dim \ker g+\dim \mathrm{Im}\,g$. By exactness, $\ker g=f(A)$, which has the same dimension as $A$ because $f$ is injective, and $\mathrm{Im}\,g=C$ because $g$ is surjective.
