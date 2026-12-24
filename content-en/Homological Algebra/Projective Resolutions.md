---
description: "Complexes of modules and their homology, which measures how far a complex is from being exact, and projective resolutions, which approximate a module by projective modules, with examples over Z and over Z_4."
---
In [[Hom Functors]] we saw that $\mathrm{Hom}$ turns an exact sequence into one that is only partly exact. To measure that failure we need two ideas. The first is **homology**, which measures how far a sequence is from being exact. The second is the **projective resolution**, which replaces a module by a chain of projective modules, on which $\mathrm{Hom}$ behaves well. Together they give the $\mathrm{Ext}$ and $\mathrm{Tor}$ functors.

## Complexes

>[!definicion] Definition
> A **complex** is a sequence of modules and homomorphisms
> $$
> \cdots \to C_{n+1} \xrightarrow{\ d_{n+1}\ } C_n \xrightarrow{\ d_n\ } C_{n-1} \to \cdots
> $$
> such that $d_n \circ d_{n+1}=0$ for all $n$. The $d_n$ are called **differentials**.

The condition $d_n \circ d_{n+1}=0$ says that $\mathrm{Im}\,d_{n+1} \subseteq \ker d_n$: it is the easy half of exactness. Every exact sequence is a complex, but not the other way around. For example,
$$
0 \to \mathbb{Z} \xrightarrow{\ \cdot 2\ } \mathbb{Z} \xrightarrow{\ 0\ } \mathbb{Z} \to 0
$$
is a complex, because any composition with $0$ gives $0$, but it is not exact at the second $\mathbb{Z}$: there the kernel is all of $\mathbb{Z}$ and the image is only the even numbers.

## Homology

>[!definicion] Definition
> The **homology** of a complex at position $n$ is the quotient module
> $$
> H_n=\frac{\ker d_n}{\mathrm{Im}\,d_{n+1}}.
> $$

![[homologica-homologia.svg|Three ovals C n+1, C n and C n-1; inside C n, a large orange region labeled kernel of d n, and inside it a turquoise region labeled image of d n+1, which blue arrows from C n+1 reach; orange arrows send the kernel to the point 0 in C n-1|520]]

*In a complex, the image arriving from the left, in turquoise, lies inside the kernel, in orange. Homology measures the orange part that is not turquoise.*

The complex is exact at $C_n$ if and only if $H_n=0$. So homology not only says whether a complex is exact, but also **how much** is missing: in the example above, the homology at the second $\mathbb{Z}$ is $\mathbb{Z}/2\mathbb{Z} \cong \mathbb{Z}_2$, which is small, because only the odd numbers are missing. The name comes from topology, where the homology of certain complexes counts the holes of a space.

## Projective resolutions

>[!definicion] Definition
> A **projective resolution** of a module $M$ is an exact sequence
> $$
> \cdots \to P_2 \xrightarrow{\ d_2\ } P_1 \xrightarrow{\ d_1\ } P_0 \xrightarrow{\ \varepsilon\ } M \to 0
> $$
> in which all the $P_i$ are [[Projective Modules]]. If they are all free, it is called a **free resolution**.

The idea is to approximate $M$ by modules that are well understood: $P_0$ covers $M$, $P_1$ covers the relations in $P_0$, $P_2$ the relations among those relations, and so on. It is the same idea as the presentation of a module from [[Direct Sums and Free Modules]], which already wrote every finitely generated module as a quotient $R^n/N$, repeated over and over.

>[!general] Existence of resolutions
>>[!teorema] Theorem
>> Every module has a free resolution.
>
>>[!demostracion] Proof
>> Let $F_0$ be the free module with a basis $\{e_m\}$ indexed by the elements of $M$, and let $\varepsilon: F_0 \to M$ be the homomorphism that sends $e_m$ to $m$, which is surjective. Let $K_0=\ker \varepsilon$. In the same way, there is a free module $F_1$ with a surjective homomorphism $F_1 \to K_0$, and we call $d_1: F_1 \to F_0$ that homomorphism followed by the inclusion $K_0 \subseteq F_0$. Then $\mathrm{Im}\,d_1=K_0=\ker \varepsilon$. Repeating with $K_1=\ker d_1$, and so on, we obtain an exact sequence of free modules.

## Examples

**$\mathbb{Z}_n$ over $\mathbb{Z}$.** The sequence from [[Exact Sequences]]
$$
0 \to \mathbb{Z} \xrightarrow{\ \cdot n\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}_n \to 0
$$
is a free resolution of $\mathbb{Z}_n$, with $P_0=P_1=\mathbb{Z}$ and $P_k=0$ for $k \geq 2$. It is short because the relations of $\mathbb{Z}_n$, the multiples of $n$, form a free module, with no relations of its own.

**$\mathbb{Z}_2$ over $\mathbb{Z}_4$.** Now the ring is $R=\mathbb{Z}_4$, and $\mathbb{Z}_2=\mathbb{Z}_4/\{0,2\}$ is a $\mathbb{Z}_4$-module. The resolution starts with the reduction $\mathbb{Z}_4 \to \mathbb{Z}_2$, whose kernel is $\{0,2\}$. That kernel is the image of multiplication by $2$ in $\mathbb{Z}_4$. But multiplication by $2$ in turn has kernel $\{0,2\}$, which is again the image of multiplication by $2$, and so on forever:
$$
\cdots \xrightarrow{\ \cdot 2\ } \mathbb{Z}_4 \xrightarrow{\ \cdot 2\ } \mathbb{Z}_4 \xrightarrow{\ \cdot 2\ } \mathbb{Z}_4 \to \mathbb{Z}_2 \to 0.
$$
It is exact at every place, because the kernel and the image of multiplication by $2$ are both $\{0,2\}$. This resolution never ends: over $\mathbb{Z}_4$, the relations among relations never run out.

![[homologica-resolucion-z4.svg|Four columns of dots: three copies of Z4 with the elements 0, 1, 2 and 3, and one copy of Z2 with 0 and 1. Blue arrows take each element of a Z4 to its double in the next one, and orange arrows take each element of the last Z4 to its remainder modulo 2. In each Z4, 0 and 2 are in turquoise|640]]

*The blue arrows multiply by $2$ and the orange ones reduce modulo $2$. In each $\mathbb{Z}_4$, the turquoise elements, $0$ and $2$, are both the ones that arrive from the left and the ones that the next arrow sends to $0$: that is why the sequence is exact everywhere.*

The difference with $\mathbb{Z}_n$ over $\mathbb{Z}$ lies in the first kernel. Over $\mathbb{Z}$, the kernel of the reduction, $n\mathbb{Z}$, is free, and the resolution stops. Over $\mathbb{Z}_4$, the kernel $\{0,2\}$ is a copy of $\mathbb{Z}_2$, the same module we started with, and that is why the process repeats in the same way at every step.

## Why we delete the module

A resolution is exact, so its homology is $0$ everywhere and tells us nothing. What we use is the complex left over when we **delete** $M$:
$$
\cdots \to P_2 \xrightarrow{\ d_2\ } P_1 \xrightarrow{\ d_1\ } P_0 \to 0.
$$
This complex is no longer exact at $P_0$, and its homology there is $P_0/\mathrm{Im}\,d_1=P_0/\ker \varepsilon \cong M$, by the first isomorphism theorem applied to $\varepsilon$, which is surjective. At the other places it is still $0$. So the deleted complex is made only of projectives and still "remembers" $M$: all the information about $M$ is in its homology at $P_0$. The strategy of [[The Ext Functors]] and [[The Tor Functors]] is to apply $\mathrm{Hom}$ or the tensor product to this complex, which has the advantage of being made of well-behaved modules, and to look at the homology that appears.

For example, with the resolution of $\mathbb{Z}_n$ over $\mathbb{Z}$, the deleted complex is $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z} \to 0$, whose homology is $0$ at the first place and $\mathbb{Z}/n\mathbb{Z}=\mathbb{Z}_n$ at the second.

A module has many different resolutions. The remarkable fact, which we use in [[The Ext Functors]] and in [[The Tor Functors]] without proving it, is that the homology obtained by applying $\mathrm{Hom}$ or the tensor product to them does not depend on the chosen resolution.

## Exercises

>[!ejercicio] Exercise
> Compute the homology of the complex $0 \to \mathbb{Z} \xrightarrow{\cdot 6} \mathbb{Z} \xrightarrow{\cdot 0} \mathbb{Z} \xrightarrow{\cdot 3} \mathbb{Z} \to 0$ at each of the four places.
>>[!demostracion]- Solution
>> Number them from left to right. At the first, $\ker(\cdot 6)=0$, so $H=0$. At the second, the kernel of multiplication by $0$ is all of $\mathbb{Z}$ and the image of multiplication by $6$ is $6\mathbb{Z}$, so $H \cong \mathbb{Z}_6$. At the third, $\ker(\cdot 3)=0$, so $H=0$. At the fourth, the kernel of the arrow to $0$ is all of $\mathbb{Z}$ and the image of multiplication by $3$ is $3\mathbb{Z}$, so $H \cong \mathbb{Z}_3$.

>[!ejercicio] Exercise
> Find a free resolution of $\mathbb{Z}_2 \oplus \mathbb{Z}_3$ over $\mathbb{Z}$ with $P_0=\mathbb{Z}^2$.
>>[!demostracion]- Solution
>> Let $\varepsilon: \mathbb{Z}^2 \to \mathbb{Z}_2 \oplus \mathbb{Z}_3$ be the reduction in each coordinate. Its kernel is $2\mathbb{Z} \oplus 3\mathbb{Z}$, which is the image of $d_1: \mathbb{Z}^2 \to \mathbb{Z}^2$, $d_1(x,y)=(2x,3y)$, and $d_1$ is injective. So $0 \to \mathbb{Z}^2 \xrightarrow{d_1} \mathbb{Z}^2 \xrightarrow{\varepsilon} \mathbb{Z}_2 \oplus \mathbb{Z}_3 \to 0$ is a free resolution.

>[!ejercicio] Exercise
> Prove that if $P$ is projective, then $0 \to P \xrightarrow{\mathrm{id}} P \to 0$ is a projective resolution of $P$, and that if a projective resolution of $M$ is $0 \to P_0 \to M \to 0$, then $M$ is projective.
>>[!demostracion]- Solution
>> The identity is injective and surjective, so the sequence is exact, with $P_0=P$ and $P_k=0$ for $k \geq 1$. Conversely, if $0 \to P_0 \xrightarrow{\varepsilon} M \to 0$ is exact, then $\varepsilon$ is injective and surjective, that is, an isomorphism, and a module isomorphic to a projective one is projective.
