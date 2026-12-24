---
description: "The sign of a permutation, which separates even permutations from odd ones, the alternating group A_n as its kernel, and the group A_4, which has no subgroups of order 6."
---
In [[Symmetric Group]] we saw that every permutation can be written as a composition of disjoint cycles. In this article we will see that, in addition, every permutation can be written using cycles of only two elements, and that, although there are many ways to do it, the number of those cycles is always even or always odd. This splits $S_n$ into two halves, and the half made up of even permutations is a very important subgroup: the alternating group. Throughout the article, permutations act on $\{1,2,\dots,n\}$ and are composed from right to left.

## Transpositions

>[!definicion] Definition
> A **transposition** is a cycle of two elements, $(ab)$ with $a \neq b$. That is, a permutation that swaps $a$ with $b$ and leaves all other elements fixed.

Since $(ab) \circ (ab)=\mathrm{id}$, every transposition is its own inverse.

>[!general] Every cycle is a product of transpositions
>>[!teorema] Theorem
>> Let $a_1,a_2,\dots,a_k$ be distinct elements, with $k \geq 2$. Then $(a_1a_2\cdots a_k)=(a_1a_k) \circ (a_1a_{k-1}) \circ \dots \circ (a_1a_3) \circ (a_1a_2)$, which is a composition of $k-1$ transpositions.
>
>>[!demostracion] Proof
>> Let's follow each element from right to left. The elements that are none of the $a_i$ do not move at any step, just as in the cycle. $a_1$ goes to $a_2$ in the first step, and since the other transpositions don't contain $a_2$, it stays there. Let $2 \leq i \leq k-1$. The transpositions before $(a_1a_i)$ don't contain $a_i$, so $a_i$ reaches $(a_1a_i)$ untouched, which sends it to $a_1$, and then $(a_1a_{i+1})$ sends it to $a_{i+1}$. The remaining transpositions don't contain $a_{i+1}$, so $a_i$ ends up at $a_{i+1}$. Finally, $a_k$ only appears in the last transposition, which sends it to $a_1$. So the composition sends $a_1 \mapsto a_2$, $a_i \mapsto a_{i+1}$ and $a_k \mapsto a_1$, just like the cycle. Therefore both permutations are equal.

For example, $(123)=(13) \circ (12)$ and $(1234)=(14) \circ (13) \circ (12)$. Combining this with the **fundamental decomposition theorem** from [[Symmetric Group]], every permutation other than the identity is a composition of transpositions: first we split it into disjoint cycles, and then we split each cycle into transpositions. The identity is too, because $\mathrm{id}=(12) \circ (12)$ when $n \geq 2$.

The decomposition is not unique. For example, $(123)=(13) \circ (12)=(12) \circ (23)$, and also $(123)=(13) \circ (12) \circ (23) \circ (23)$, with four transpositions. What does stay the same is that in all three decompositions the number of transpositions is even. To prove that this always happens, we need a way to measure parity that does not depend on the decomposition.

## Inversions and sign

>[!definicion] Definition
> Let $\sigma \in S_n$. An **inversion** of $\sigma$ is a pair $(i,j)$ with $1 \leq i<j \leq n$ and $\sigma(i)>\sigma(j)$. The **sign** of $\sigma$ is $\mathrm{sgn}(\sigma)=(-1)^{N(\sigma)}$, where $N(\sigma)$ is the number of inversions of $\sigma$. We say that $\sigma$ is **even** if $\mathrm{sgn}(\sigma)=1$ and **odd** if $\mathrm{sgn}(\sigma)=-1$.

Inversions can be counted with a drawing. We write $1,2,\dots,n$ in one row on top and another below, and join each $i$ on top with $\sigma(i)$ below. Two lines coming out of $i<j$ cross exactly when $\sigma(i)>\sigma(j)$, so the number of crossings is the number of inversions.

![[signo-cruces-s3.svg|Six diagrams of lines joining the numbers 1, 2 and 3 on top with those below; the first three in blue with 2, 2 and 0 crossings and the last three in orange with 1, 3 and 1 crossings|640]]

*The six permutations of $S_3$ drawn as lines, with their number of crossings underneath. The blue ones have an even number of crossings and are even; the orange ones have an odd number and are odd. In $(13)$ the three lines pass through the same point, but each pair of lines crosses once, so there are three crossings.*

To prove the properties of the sign, it is convenient to write it as a product. The idea is to compare each difference $j-i$ with the difference $\sigma(j)-\sigma(i)$ of the images. For example, for $\sigma=(12)$ in $S_3$, which sends $1 \mapsto 2$, $2 \mapsto 1$ and $3 \mapsto 3$:

$$
\frac{\sigma(2)-\sigma(1)}{2-1}·\frac{\sigma(3)-\sigma(1)}{3-1}·\frac{\sigma(3)-\sigma(2)}{3-2}=\frac{1-2}{1}·\frac{3-2}{2}·\frac{3-1}{1}=(-1)·\frac{1}{2}·2=-1.
$$

The numerators are the same differences as the denominators, $1$, $2$ and $1$, just in a different order and with a minus sign for each inversion. That is why the product always gives $\pm 1$, and the sign counts the inversions.

>[!general] Product formula
>>[!teorema] Theorem
>> For all $\sigma \in S_n$, $\mathrm{sgn}(\sigma)=\displaystyle\prod_{1 \leq i<j \leq n} \frac{\sigma(j)-\sigma(i)}{j-i}$.
>
>>[!demostracion] Proof
>> Let $P$ be the product on the right. Each factor is negative exactly when $\sigma(i)>\sigma(j)$, that is, when $(i,j)$ is an inversion. So $P$ has the sign of $(-1)^{N(\sigma)}$, and it is enough to see that $|P|=1$. The denominator is the product of $|j-i|$ over all pairs $\{i,j\}$ of distinct elements. Since $\sigma$ is bijective, as $\{i,j\}$ runs through all those pairs, $\{\sigma(i),\sigma(j)\}$ also runs through all of them, each one once. So the absolute value of the numerator is the product of $|l-k|$ over all pairs $\{k,l\}$, which equals the denominator. Therefore $|P|=1$ and $P=(-1)^{N(\sigma)}=\mathrm{sgn}(\sigma)$.

>[!general] The sign is a homomorphism
>>[!teorema] Theorem
>> The function $\mathrm{sgn}: (S_n,\circ) \to (\{1,-1\},·)$ is a homomorphism. That is, for all $\sigma,\tau \in S_n$, $\mathrm{sgn}(\tau \circ \sigma)=\mathrm{sgn}(\tau)·\mathrm{sgn}(\sigma)$.
>
>>[!demostracion] Proof
>> Let $\sigma,\tau \in S_n$. By the **product formula**, multiplying and dividing each factor by $\sigma(j)-\sigma(i)$, which is not zero because $\sigma$ is injective:
>>
>> $$
>> \mathrm{sgn}(\tau \circ \sigma)=\prod_{i<j} \frac{\tau(\sigma(j))-\tau(\sigma(i))}{j-i}=\prod_{i<j} \frac{\tau(\sigma(j))-\tau(\sigma(i))}{\sigma(j)-\sigma(i)} \cdot \prod_{i<j} \frac{\sigma(j)-\sigma(i)}{j-i}.
>> $$
>> The second product is $\mathrm{sgn}(\sigma)$. In the first, each factor has the form $\frac{\tau(l)-\tau(k)}{l-k}$ with $k=\sigma(i)$ and $l=\sigma(j)$, and this expression does not change if $k$ and $l$ are swapped. So each factor depends only on the pair $\{k,l\}$, and since $\sigma$ is bijective, as $\{i,j\}$ runs through all the pairs, so does $\{\sigma(i),\sigma(j)\}$. Thus the first product is $\prod_{k<l} \frac{\tau(l)-\tau(k)}{l-k}=\mathrm{sgn}(\tau)$. Therefore $\mathrm{sgn}(\tau \circ \sigma)=\mathrm{sgn}(\tau)·\mathrm{sgn}(\sigma)$.

>[!general] Transpositions are odd
>>[!teorema] Theorem
>> Let $a<b$. Then $\mathrm{sgn}((ab))=-1$.
>
>>[!demostracion] Proof
>> Let $\tau=(ab)$. Let's count its inversions. If a pair $(i,j)$ contains neither $a$ nor $b$, $\tau$ moves neither of them, so it is not an inversion. The pair $(a,b)$ is one, because $\tau(a)=b>a=\tau(b)$. Let $c$ satisfy $a<c<b$. The pairs $(a,c)$ and $(c,b)$ are inversions, because $\tau(a)=b>c=\tau(c)$ and $\tau(c)=c>a=\tau(b)$. Now let $c<a$ or $c>b$. If $c<a$, $\tau(c)=c$ is less than both $\tau(a)=b$ and $\tau(b)=a$, so $(c,a)$ and $(c,b)$ are not inversions, and if $c>b$, likewise, $(a,c)$ and $(b,c)$ are not either. So there are $1+2(b-a-1)$ inversions, which is an odd number. Therefore $\mathrm{sgn}((ab))=-1$.

Putting the two theorems together, we get what we were after.

>[!general] Parity does not depend on the decomposition
>>[!teorema] Theorem
>> If $\sigma=\tau_1 \circ \tau_2 \circ \dots \circ \tau_m$ with each $\tau_i$ a transposition, then $\mathrm{sgn}(\sigma)=(-1)^m$. In particular, if $\sigma$ can be written as a composition of $m$ transpositions and also of $m'$ transpositions, then $m$ and $m'$ have the same parity.
>
>>[!demostracion] Proof
>> Since **the sign is a homomorphism**, $\mathrm{sgn}(\sigma)=\mathrm{sgn}(\tau_1)·\mathrm{sgn}(\tau_2) \cdots \mathrm{sgn}(\tau_m)$, and since **transpositions are odd**, this is $(-1)^m$. If $\sigma$ is also a composition of $m'$ transpositions, by the same argument $(-1)^m=\mathrm{sgn}(\sigma)=(-1)^{m'}$. Therefore $m$ and $m'$ are both even or both odd.

In particular, since **every cycle is a product of transpositions**, a cycle of $k$ elements has sign $(-1)^{k-1}$: cycles of odd length are even and cycles of even length are odd. For example, $(123)$ is even and $(1234)$ is odd.

## The alternating group

>[!definicion] Definition
> The **alternating group** $A_n$ is the set of even permutations of $S_n$, that is, $A_n=\ker(\mathrm{sgn})$.

>[!general] Order of the alternating group
>>[!teorema] Theorem
>> Let $n \geq 2$. Then $A_n \trianglelefteq S_n$ and $|A_n|=\frac{n!}{2}$.
>
>>[!demostracion] Proof
>> Since $A_n$ is the kernel of the homomorphism $\mathrm{sgn}$, by what we saw in [[Normal Subgroups and Quotient Groups]], $A_n \trianglelefteq S_n$. Since $n \geq 2$, the transposition $(12)$ exists and $\mathrm{sgn}((12))=-1$. Also $\mathrm{sgn}(\mathrm{id})=1$. So the image of $\mathrm{sgn}$ is all of $\{1,-1\}$. By the **consequence for finite groups** from [[First Isomorphism Theorem]], $n!=|S_n|=|A_n|·2$. Therefore $|A_n|=\frac{n!}{2}$.

For example, $A_3=\{\mathrm{id},(123),(132)\}$, the three blue permutations in the figure. It is the cyclic subgroup $\langle (123) \rangle$, so $A_3 \cong \mathbb{Z}_3$.

## The group $A_4$

$A_4$ has $\frac{4!}{2}=12$ elements. To find them, we sort the permutations of $S_4$ by their decomposition into disjoint cycles and use that the sign of a cycle of length $k$ is $(-1)^{k-1}$:

- The identity is even.
- Transpositions, such as $(12)$, are odd.
- Cycles of three elements, such as $(123)$, are even. There are $8$: the three elements can be chosen in $4$ ways, and for each choice there are $2$ cycles.
- Products of two disjoint transpositions, such as $(12)(34)$, are even, because their sign is $(-1)·(-1)=1$. There are $3$: $(12)(34)$, $(13)(24)$ and $(14)(23)$.
- Cycles of four elements, such as $(1234)$, are odd.

So $A_4$ is made up of the identity, the $8$ cycles of three elements and the $3$ products of two disjoint transpositions, which add up to $12$.

This group has a geometric interpretation. Take a regular tetrahedron, like the one in the figure on the [[Group Theory/index|section's home page]], and number its vertices $1$, $2$, $3$ and $4$. Each rotation that leaves the tetrahedron unchanged permutes its vertices, so it is an element of $S_4$. A rotation by $120°$ around an axis through a vertex leaves that vertex fixed and moves the other three in a cycle, so it is a cycle of three elements. A rotation by $180°$ around an axis joining the midpoints of two opposite edges swaps the endpoints of each edge, so it is a product of two disjoint transpositions. Since there are four axes of the first kind with two rotations each, three axes of the second kind, and the rotation that moves nothing, these are exactly the $12$ permutations of $A_4$, and composing rotations is composing permutations. That is, $A_4$ is the rotation group of the tetrahedron. The reflections of the tetrahedron, on the other hand, swap two vertices, so they are transpositions and lie outside $A_4$.

## The converse of Lagrange is false

**Lagrange's theorem** from [[Cosets and Lagrange's Theorem]] says that the order of a subgroup divides the order of the group. One might ask whether, conversely, for each divisor $d$ of $|G|$ there is a subgroup of order $d$. This is true in [[Cyclic Groups]], but in general it is false, and $A_4$ is the smallest counterexample.

>[!general] $A_4$ has no subgroups of order 6
>>[!teorema] Theorem
>> There is no $H \leq A_4$ with $|H|=6$, even though $6$ divides $12$.
>
>>[!demostracion] Proof
>> Suppose there exists $H \leq A_4$ with $|H|=6$. By **Lagrange's theorem**, $[A_4:H]=\frac{12}{6}=2$, and since **subgroups of index 2 are normal**, $H \trianglelefteq A_4$. Then, since **the quotient is a group**, $A_4/H$ is a group of order $2$. Let $g \in A_4$. Since **the order of an element divides the order of the group**, the order of $gH$ in $A_4/H$ divides $2$, so $(gH)^2=H$, that is, $g^2H=H$ and $g^2 \in H$.
>>
>> Let $\sigma$ be a cycle of three elements. Since $\sigma^3=\mathrm{id}$, $\sigma=\sigma^4=(\sigma^2)^2$. Applying the above with $g=\sigma^2$, we get $\sigma \in H$. So $H$ contains the $8$ cycles of three elements and the identity, so $|H| \geq 9>6$, which is a contradiction. Therefore no such $H$ exists.

In [[Cauchy's Theorem]] and [[Sylow Theorems]] we will see which part of the converse is true: there are subgroups of order $p$ for each prime $p$ that divides the order of the group, and also of order equal to the largest power of $p$ that divides it.

## Exercises

>[!ejercicio] Exercise
> Compute the sign of $\sigma=\begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 3 & 5 & 4 & 1 & 2 \end{pmatrix}$ in two ways: by counting its inversions and by decomposing it into disjoint cycles.
>>[!demostracion]- Solution
>> The inversions are the pairs $(i,j)$ with $i<j$ and $\sigma(i)>\sigma(j)$. Since $\sigma(1)=3$, the pairs $(1,4)$ and $(1,5)$ are inversions. Since $\sigma(2)=5$, so are $(2,3)$, $(2,4)$ and $(2,5)$. Since $\sigma(3)=4$, so are $(3,4)$ and $(3,5)$. Since $\sigma(4)=1<2=\sigma(5)$, $(4,5)$ is not. So there are $7$ inversions and $\mathrm{sgn}(\sigma)=(-1)^7=-1$.
>>
>> By cycles, $1 \mapsto 3 \mapsto 4 \mapsto 1$ and $2 \mapsto 5 \mapsto 2$, so $\sigma=(134)(25)$. The cycle $(134)$ has sign $(-1)^2=1$ and $(25)$ has sign $-1$, so $\mathrm{sgn}(\sigma)=1·(-1)=-1$. Therefore $\sigma$ is odd, and both methods agree.

>[!ejercicio] Exercise
> Show that, for all $\sigma,\tau \in S_n$, $\mathrm{sgn}(\tau \circ \sigma \circ \tau^{-1})=\mathrm{sgn}(\sigma)$.
>>[!demostracion]- Solution
>> Since **the sign is a homomorphism**, $\mathrm{sgn}(\tau^{-1})·\mathrm{sgn}(\tau)=\mathrm{sgn}(\tau^{-1} \circ \tau)=\mathrm{sgn}(\mathrm{id})=1$, so $\mathrm{sgn}(\tau^{-1})=\mathrm{sgn}(\tau)$, since both are $1$ or $-1$. So $\mathrm{sgn}(\tau \circ \sigma \circ \tau^{-1})=\mathrm{sgn}(\tau)·\mathrm{sgn}(\sigma)·\mathrm{sgn}(\tau)=\mathrm{sgn}(\tau)^2·\mathrm{sgn}(\sigma)$. Since $\mathrm{sgn}(\tau)^2=1$, we conclude that $\mathrm{sgn}(\tau \circ \sigma \circ \tau^{-1})=\mathrm{sgn}(\sigma)$.

>[!ejercicio] Exercise
> Let $V=\{\mathrm{id},(12)(34),(13)(24),(14)(23)\}$. Show that $V \leq A_4$ and that $V$ is isomorphic to the Klein group from [[Cayley Tables]].
>>[!demostracion]- Solution
>> Let $a=(12)(34)$, $b=(13)(24)$ and $c=(14)(23)$. Each one swaps two pairs of elements, so $a^2=b^2=c^2=\mathrm{id}$. Let's compute $a \circ b$ by following each element from right to left: $1 \mapsto 3 \mapsto 4$, $2 \mapsto 4 \mapsto 3$, $3 \mapsto 1 \mapsto 2$ and $4 \mapsto 2 \mapsto 1$. So $a \circ b=(14)(23)=c$. In the same way we find that the product of two distinct elements of $\{a,b,c\}$ is always the third. So $V$ is closed under composition, contains $\mathrm{id}$ and each element is its own inverse, so $V \leq A_4$.
>>
>> Its table has the same shape as that of the Klein group: an identity, and three elements of order $2$ such that the product of two distinct ones is the third. Therefore, renaming each element as the corresponding element of the Klein group gives an isomorphism, and $V \cong \mathbb{Z}_2 \times \mathbb{Z}_2$, as we saw in [[Direct Product of Groups]].
