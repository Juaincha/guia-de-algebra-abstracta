---
description: "The cosets of a subgroup, why they form a partition of the group and how that proves Lagrange's theorem, with its consequences for the order of elements."
---
In the exercise in [[Bijectivity of the Product and Order]] we found the orders of all the elements of $\mathbb{Z}_{12}$, and they all turned out to be divisors of $12$. In [[Cyclic Groups]] we saw that the subgroups of a cyclic group with $n$ elements have a number of elements that divides $n$. Neither of these is a coincidence: they are consequences of **Lagrange's theorem**, one of the most important results in the theory of finite groups. To prove it, we will go back to [[Equivalence Relations]] and [[Partitions]]. Throughout the article, $(G,·)$ is a group with identity $e$ and $H \leq G$.

## Cosets

>[!definicion] Definition
> Let $a \in G$. The **left coset** of $H$ containing $a$ is $aH \coloneqq \{a·h \mid h \in H\}$. The **right coset** is $Ha \coloneqq \{h·a \mid h \in H\}$. In additive notation, they are written $a+H$ and $H+a$.

For example, in $(\mathbb{Z},+)$ with $H=3\mathbb{Z}$, the coset $1+3\mathbb{Z}=\{\dots,-5,-2,1,4,7,\dots\}$ is exactly the equivalence class $[1]$ of congruence modulo $3$. The cosets of $3\mathbb{Z}$ are $0+3\mathbb{Z}$, $1+3\mathbb{Z}$ and $2+3\mathbb{Z}$, which form the partition of $\mathbb{Z}$ we saw in [[Partitions]].

In a group that is not abelian, the left and right cosets can be different. In $D_3$, with $H=\langle s \rangle=\{e,s\}$:

- Left: $eH=\{e,s\}$, $rH=\{r,rs\}$ and $r^2H=\{r^2,r^2s\}$.
- Right: $He=\{e,s\}$, $Hr=\{r,sr\}=\{r,r^2s\}$ and $Hr^2=\{r^2,sr^2\}=\{r^2,rs\}$, using that $sr^k=r^{-k}s$.

![[lagrange-clases-laterales-d3.svg|Two columns with the six elements of D3 grouped in pairs in colored ellipses: on the left r goes with rs and r squared with r squared s, and on the right r goes with r squared s and r squared with rs|620]]

*The left and right cosets of $\langle s \rangle$ in $D_3$. In both cases, the three cosets divide $D_3$ into parts of two elements, but the parts are not the same.*

The same thing happens in both cases: the cosets don't overlap, they cover the whole group and they have the same size as $H$. That is what we will now prove.

## Cosets form a partition

>[!general] Cosets are equivalence classes
>>[!teorema] Theorem
>> The relation on $G$ defined by $a \sim b \iff a^{-1}·b \in H$ is an equivalence relation, and the equivalence class of each $a \in G$ is $[a]=aH$.
>
>>[!demostracion] Proof
>> 1. Let $a \in G$. Since $a^{-1}·a=e \in H$, $a \sim a$. So there is **reflexivity**.
>>
>> 2. Let $a,b \in G$ with $a \sim b$, that is, $a^{-1}·b \in H$. Since $H$ is a subgroup, $(a^{-1}·b)^{-1} \in H$. By the **inverse of a product** and the **inverse of the inverse**, $(a^{-1}·b)^{-1}=b^{-1}·(a^{-1})^{-1}=b^{-1}·a$. So $b^{-1}·a \in H$, that is, $b \sim a$. So there is **symmetry**.
>>
>> 3. Let $a,b,c \in G$ with $a \sim b$ and $b \sim c$, that is, $a^{-1}·b \in H$ and $b^{-1}·c \in H$. By closure in $H$, $(a^{-1}·b)·(b^{-1}·c)=a^{-1}·c \in H$, that is, $a \sim c$. So there is **transitivity**.
>>
>> Having gathered the three conditions, $\sim$ is an equivalence relation. Now let $a \in G$. If $b \in [a]$, then $a^{-1}·b=h$ for some $h \in H$, and multiplying by $a$ on the left, $b=a·h \in aH$. Conversely, if $b=a·h \in aH$, then $a^{-1}·b=h \in H$, so $b \in [a]$. Therefore $[a]=aH$.

By the **correspondence theorem** from [[Partitions]], the left cosets of $H$ form a partition of $G$: each element of $G$ lies in exactly one of them. In particular, two cosets $aH$ and $bH$ are either equal or have no elements in common. The same argument, with $a \sim b \iff a·b^{-1} \in H$, works for right cosets.

>[!general] All cosets have the same size
>>[!teorema] Theorem
>> For all $a \in G$, the function $f: H \to aH$ defined by $f(h)=a·h$ is a bijection. In particular, if $H$ is finite, $|aH|=|H|$.
>
>>[!demostracion] Proof
>> Let $h_1,h_2 \in H$ with $f(h_1)=f(h_2)$, that is, $a·h_1=a·h_2$. By **left cancellation**, $h_1=h_2$, so $f$ is injective. By the definition of $aH$, every element of $aH$ has the form $a·h=f(h)$ with $h \in H$, so $f$ is surjective. Hence $f$ is a bijection.

## Lagrange's theorem

>[!definicion] Definition
> The **index** of $H$ in $G$, denoted $[G:H]$, is the number of distinct left cosets of $H$ in $G$.

>[!general] Lagrange's Theorem
>>[!teorema] Theorem
>> Let $G$ be a finite group and $H \leq G$. Then $|G|=[G:H]·|H|$. In particular, $|H|$ divides $|G|$.
>
>>[!demostracion] Proof
>> Let $k=[G:H]$ and let $a_1H,a_2H,\dots,a_kH$ be the distinct left cosets of $H$. Since they form a partition of $G$, each element of $G$ lies in exactly one of them, so $|G|=|a_1H|+|a_2H|+\dots+|a_kH|$. Since **all cosets have the same size**, each term equals $|H|$. So $|G|=k·|H|=[G:H]·|H|$, and therefore $|H|$ divides $|G|$.

In words, the cosets of $H$ are copies of $H$, all the same size, that cover $G$ without overlapping, like identical tiles covering a floor. That is why the size of a tile has to divide the size of the floor. For example, a group with $10$ elements can only have subgroups with $1$, $2$, $5$ or $10$ elements, and never one with $4$, no matter what its operation is like.

Lagrange's theorem is named after Joseph-Louis Lagrange, who in 1771, long before the definition of a group existed, studied how a polynomial changes when its variables are permuted, and found a version of this result.

## Consequences

>[!general] The order of an element divides the order of the group
>>[!teorema] Theorem
>> Let $G$ be a finite group and let $a \in G$. Then $\mathrm{ord}(a)$ divides $|G|$, and $a^{|G|}=e$.
>
>>[!demostracion] Proof
>> By the **size of the subgroup generated** from [[Subgroups]], $|\langle a \rangle|=\mathrm{ord}(a)$. Since $\langle a \rangle \leq G$, by **Lagrange's theorem**, $\mathrm{ord}(a)$ divides $|G|$. So $|G|=\mathrm{ord}(a)·k$ for some $k \in \mathbb{N}$, and by the **product of exponents**, $a^{|G|}=(a^{\mathrm{ord}(a)})^k=e^k=e$.

>[!general] Groups of prime order
>>[!teorema] Theorem
>> Let $G$ be a group with $|G|=p$, where $p$ is prime. Then $G$ is cyclic, and every element other than $e$ generates it.
>
>>[!demostracion] Proof
>> Let $a \in G$ with $a \neq e$. By the previous theorem, $\mathrm{ord}(a)$ divides $p$, so $\mathrm{ord}(a)=1$ or $\mathrm{ord}(a)=p$. Since $a \neq e$, $\mathrm{ord}(a) \neq 1$. So $\mathrm{ord}(a)=p=|G|$, and by the theorem on **finite cyclic groups** from [[Cyclic Groups]], $a$ generates $G$.

For example, every group with $5$ elements is cyclic, and in $\mathbb{Z}_5$ any class other than $[0]$ is a generator.

We must be careful with the converse: $d$ dividing $|G|$ does **not** guarantee that $G$ has a subgroup with $d$ elements. In cyclic groups it does happen, as we saw in [[Cyclic Groups]], but there is a group with $12$ elements, made up of the rotations of the tetrahedron on the [[Group Theory/index|Group Theory]] page, that has no subgroup with $6$ elements. We prove it in [[Sign of a Permutation and the Alternating Group]], where that group appears under the name $A_4$.

## Exercises

>[!ejercicio] Exercise
> Write out the cosets of $H=\langle [4] \rangle$ in $\mathbb{Z}_{12}$ and check Lagrange's theorem.
>>[!demostracion]- Solution
>> $H=\{[0],[4],[8]\}$. Its cosets are:
>> - $[0]+H=\{[0],[4],[8]\}$.
>> - $[1]+H=\{[1],[5],[9]\}$.
>> - $[2]+H=\{[2],[6],[10]\}$.
>> - $[3]+H=\{[3],[7],[11]\}$.
>>
>> Any other coset coincides with one of these. For example, $[5]+H=\{[5],[9],[1]\}=[1]+H$. So $[\mathbb{Z}_{12}:H]=4$, and indeed $|\mathbb{Z}_{12}|=12=4·3=[\mathbb{Z}_{12}:H]·|H|$.

>[!ejercicio] Exercise
> Show that every group with $4$ elements is cyclic or satisfies $x^2=e$ for all $x$.
>>[!demostracion]- Solution
>> Let $G$ have $|G|=4$ and let $x \in G$. Since **the order of an element divides the order of the group**, $\mathrm{ord}(x) \in \{1,2,4\}$. If some element has order $4$, by the theorem on **finite cyclic groups**, $G$ is cyclic. If not, every element has order $1$ or $2$, and in both cases $x^2=e$.
>>
>> In the first case, $G$ is like $\mathbb{Z}_4$. In the second, if $a$ and $b$ are two elements different from $e$ and from each other, $a·a=e$ and $b·b=e$, and the exercise in [[Cayley Tables]] shows that the table of $G$ is that of the Klein group. This proves that every group of order $4$ is one of those two, up to the names of its elements.

>[!ejercicio] Exercise
> Let $p$ be prime and let $G$ be a group with $|G|=p$. Show that the only subgroups of $G$ are $\{e\}$ and $G$.
>>[!demostracion]- Solution
>> Let $H \leq G$. By **Lagrange's theorem**, $|H|$ divides $p$, so $|H|=1$ or $|H|=p$. If $|H|=1$, since $e \in H$, $H=\{e\}$. If $|H|=p$, since $H \subseteq G$ and both have $p$ elements, $H=G$.
