---
description: "Projective modules, those from which every homomorphism can be lifted through a surjection; their characterization as direct summands of free modules; and a projective module over Z_6 that is not free."
---
In [[Hom Functors]] we saw that $\mathrm{Hom}(M,-)$ does not preserve surjections: the identity of $\mathbb{Z}_2$ cannot be lifted to $\mathbb{Z}$ through reduction modulo $2$. Projective modules are the ones that do not have this problem. Free modules are projective, and the interesting question is whether there are others.

## Definition

>[!definicion] Definition
> A module $P$ is **projective** if, for every surjective homomorphism $g: B \to C$ and every homomorphism $\varphi: P \to C$, there is a homomorphism $\psi: P \to B$ with $g \circ \psi=\varphi$.

![[homologica-levantamiento.svg|A triangle with P at the top, B at the bottom left and C at the bottom right; a blue arrow phi from P to C, an orange arrow g from B to C followed by an arrow from C to 0, and a dotted arrow psi from P to B|330]]

*Given $\varphi$ and the surjection $g$, the dotted arrow $\psi$ exists and closes the triangle: $g \circ \psi=\varphi$.*

The key word is **lift**: $\varphi$ sends the elements of $P$ to $C$, and $\psi$ chooses for each one an element of $B$ that projects to the same place, in a way compatible with the operations. Comparing with the left exactness theorem, saying that $P$ is projective is saying that, for every short exact sequence $0 \to A \to B \to C \to 0$,
$$
0 \to \mathrm{Hom}(P,A) \to \mathrm{Hom}(P,B) \to \mathrm{Hom}(P,C) \to 0
$$
is also short exact: the only thing missing was the surjectivity of the last arrow.

**A concrete lift.** Let $g: \mathbb{Z} \to \mathbb{Z}_4$ be the reduction modulo $4$, and let $\varphi: \mathbb{Z} \to \mathbb{Z}_4$ be the homomorphism with $\varphi(1)=3$, that is, $\varphi(k)=3k \bmod 4$. A lift $\psi: \mathbb{Z} \to \mathbb{Z}$ is determined by $\psi(1)$, and the only requirement is $g(\psi(1))=\varphi(1)=3$. $\psi(1)=3$ works, and then $\psi(k)=3k$, but so do $\psi(1)=7$ or $\psi(1)=-1$. So the lift is almost never unique: two lifts $\psi$ and $\psi'$ satisfy $g \circ (\psi-\psi')=0$, so they differ by something that lands in $\ker g$. The definition asks for some lift to exist. Here it worked because in $\mathbb{Z}$ it is enough to decide where $1$ goes, and nothing forces that choice to satisfy any relation; with $\mathbb{Z}_4$ in place of $P$ and $\varphi$ the identity, $1$ would have to go to an element $x$ with $4x=0$, and in $\mathbb{Z}$ the only one is $0$.

## Free modules are projective

>[!general] Every free module is projective
>>[!teorema] Theorem
>> If $F$ is a free module, then it is projective.
>
>>[!demostracion] Proof
>> Let $\{e_i\}$ be a basis of $F$, let $g: B \to C$ be surjective and let $\varphi: F \to C$. For each $i$, since $g$ is surjective, we choose $b_i \in B$ with $g(b_i)=\varphi(e_i)$. We define $\psi\left(\sum r_ie_i\right)=\sum r_ib_i$, which is a homomorphism by the uniqueness of coordinates. Then $g\left(\psi\left(\sum r_ie_i\right)\right)=\sum r_i\varphi(e_i)=\varphi\left(\sum r_ie_i\right)$.

This is the same argument with which, in [[Split Exact Sequences]], we saw that sequences that end with a free module split. On the other hand, $\mathbb{Z}_n$ with $n \geq 2$ is not a projective $\mathbb{Z}$-module: with $g: \mathbb{Z} \to \mathbb{Z}_n$ the reduction and $\varphi$ the identity, a lift would be a homomorphism $\mathbb{Z}_n \to \mathbb{Z}$ other than $0$, and there is none.

## Summands of free modules

>[!general] Characterization of projectives
>>[!teorema] Theorem
>> A module $P$ is projective if and only if there is a module $Q$ such that $P \oplus Q$ is free.
>
>>[!demostracion] Proof
>> **$\Rightarrow$.** Let $F$ be the free module with a basis $\{e_p\}$ indexed by the elements $p \in P$, and let $\pi: F \to P$ be the homomorphism that sends $e_p$ to $p$, which is surjective. Since $P$ is projective, the identity of $P$ lifts: there is $s: P \to F$ with $\pi \circ s=\mathrm{id}_P$. So the short exact sequence $0 \to \ker \pi \to F \xrightarrow{\pi} P \to 0$ has a section, and by the **splitting lemma**, $F \cong \ker \pi \oplus P$. It is enough to take $Q=\ker \pi$.
>>
>> **$\Leftarrow$.** Let $F=P \oplus Q$ be free, let $g: B \to C$ be surjective and let $\varphi: P \to C$. We extend $\varphi$ to $\tilde{\varphi}: F \to C$ with $\tilde{\varphi}(p,q)=\varphi(p)$. Since $F$ is free, it is projective, and there is $\tilde{\psi}: F \to B$ with $g \circ \tilde{\psi}=\tilde{\varphi}$. Let $\psi(p)=\tilde{\psi}(p,0)$. Then $g(\psi(p))=\tilde{\varphi}(p,0)=\varphi(p)$.

## A projective module that is not free

Over $\mathbb{Z}$, every finitely generated projective module is free: by the characterization, it is a summand of a free module, so it is torsion-free, and by the theorem in [[Finitely Generated Abelian Groups]] such a group is $\mathbb{Z}^n$. But over other rings there are projective modules that are not free.

Let $R=\mathbb{Z}_6$, as a module over itself, and let $P=\{0,3\}$ and $Q=\{0,2,4\}$. They are submodules, because multiplying a multiple of $3$ by any element gives a multiple of $3$, and the same goes for $2$. Every element of $\mathbb{Z}_6$ can be written uniquely as an element of $P$ plus one of $Q$: for example, $1=3+4$ and $5=3+2$. So $\mathbb{Z}_6=P \oplus Q$, as in the [[Chinese Remainder Theorem]], and $\mathbb{Z}_6$ is free with basis $\{1\}$. By the characterization, **$P$ is projective**.

It is striking that $2·3=0$ in $P$: the scalar $2 \neq 0$ annihilates all of $P$. Over $\mathbb{Z}$ this cannot happen in a projective module, because a summand of a free module has no torsion. Over $\mathbb{Z}_6$ it is no obstacle, because the ring itself, which is free, already has elements like that: $2·3=0$ in $\mathbb{Z}_6$.

But $P$ **is not free**: a free $\mathbb{Z}_6$-module with a basis of $n$ elements is isomorphic to $\mathbb{Z}_6^n$, which has $6^n$ elements, and $P$ has $2$. So projective modules are a wider class than free ones, and the difference between being projective and being free depends on the ring. Measuring how far a module is from being projective is the starting point of the $\mathrm{Ext}$ functors, which measure how much exactness is lost when we apply $\mathrm{Hom}$.

## Exercises

>[!ejercicio] Exercise
> Prove that if $P_1$ and $P_2$ are projective, then $P_1 \oplus P_2$ is projective.
>>[!demostracion]- Solution
>> By the characterization, there are $Q_1$ and $Q_2$ with $P_1 \oplus Q_1$ and $P_2 \oplus Q_2$ free. Then $(P_1 \oplus P_2) \oplus (Q_1 \oplus Q_2) \cong (P_1 \oplus Q_1) \oplus (P_2 \oplus Q_2)$, which is free: the union of the two bases is a basis. So $P_1 \oplus P_2$ is projective.

>[!ejercicio] Exercise
> Prove that if $P$ is projective, every short exact sequence $0 \to A \to B \to P \to 0$ splits.
>>[!demostracion]- Solution
>> Let $g: B \to P$ be the second arrow, which is surjective. Since $P$ is projective, the identity of $P$ lifts: there is $s: P \to B$ with $g \circ s=\mathrm{id}_P$. That $s$ is a section, so the sequence splits by the **splitting lemma**.

>[!ejercicio] Exercise
> Prove that $Q=\{0,2,4\}$ is also a projective $\mathbb{Z}_6$-module that is not free, and that $P \oplus P$ is not free.
>>[!demostracion]- Solution
>> $Q$ is projective by the same decomposition $\mathbb{Z}_6=P \oplus Q$, and it is not free because it has $3$ elements, which is not a power of $6$. $P \oplus P$ has $4$ elements, which is not a power of $6$ either, so it is not free, even though it is projective by the first exercise.
