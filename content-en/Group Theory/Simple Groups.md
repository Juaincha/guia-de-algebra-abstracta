---
description: "Simple groups, which have no proper normal subgroups, with the classification of the abelian ones, the use of the Sylow theorems to rule out orders and the proof that A_5 is simple."
---
A normal subgroup $N$ lets us split a group $G$ into two smaller pieces: $N$ and the quotient $G/N$. Simple groups are the ones that can't be split this way, and that is why they are thought of as the "atoms" of the theory of finite groups. In this article we see which groups are the abelian simple groups, how the [[Sylow Theorems]] rule out many orders and why $A_5$, the rotation group of the icosahedron, is simple. Throughout the article, $(G,·)$ is a group with identity $e$.

## Definition

>[!definicion] Definition
> A group $G$ is **simple** if $G \neq \{e\}$ and its only normal subgroups are $\{e\}$ and $G$.

Every group has $\{e\}$ and $G$ as normal subgroups. A simple group is one that has no others.

## The abelian simple groups

>[!general] Abelian simple groups
>>[!teorema] Theorem
>> Let $G$ be an abelian group. Then $G$ is simple if and only if $G \cong \mathbb{Z}_p$ for some prime $p$.
>
>>[!demostracion] Proof
>> - _Direction $\Leftarrow$_: By **Lagrange's theorem**, the subgroups of $\mathbb{Z}_p$ have order $1$ or $p$, so they are $\{[0]\}$ and $\mathbb{Z}_p$. Hence $\mathbb{Z}_p$ is simple.
>> - _Direction $\Rightarrow$_: Let $G$ be simple and abelian. In an abelian group every subgroup is normal, because $g·h·g^{-1}=h$. Hence the only subgroups of $G$ are $\{e\}$ and $G$. Since $G \neq \{e\}$, there exists $a \neq e$, and $\langle a \rangle$ is a subgroup different from $\{e\}$, so $\langle a \rangle=G$, and $G$ is cyclic. If $G$ were infinite, it would be isomorphic to $\mathbb{Z}$ by the **classification of cyclic groups**, and $2\mathbb{Z}$ would be a subgroup different from $\{0\}$ and from $\mathbb{Z}$. Hence $G$ is finite, of order $n>1$. Let $q$ be a prime that divides $n$. By **Cauchy's theorem**, $G$ has a subgroup of order $q$, which is not $\{e\}$, so it is $G$ and $n=q$. Therefore $G \cong \mathbb{Z}_q$.

So the abelian simple groups are now all identified. The interesting ones are the nonabelian ones.

## Ruling out orders with Sylow

By **a Sylow subgroup is normal if and only if it is the only one**, if for some prime $p$ dividing $|G|$ we have $n_p=1$ and $|G|$ is not a power of $p$, then the Sylow $p$-subgroup is a normal subgroup different from $\{e\}$ and from $G$, and $G$ is not simple. Moreover, a $p$-group $G$ of order $p^n$ with $n \geq 2$ is not simple either. By **the center of a p-group is nontrivial** from [[Class Equation and Center of a Group]], $Z(G) \neq \{e\}$, and the center is always normal. If $Z(G) \neq G$, it is a normal subgroup different from $\{e\}$ and from $G$. If $Z(G)=G$, the group is abelian, and by the previous theorem it could only be simple if it were $\mathbb{Z}_p$, which has order $p$ and not $p^n$.

>[!general] There are no simple groups of order pq
>>[!teorema] Theorem
>> Let $p<q$ be primes and let $|G|=p·q$. Then $G$ is not simple.
>
>>[!demostracion] Proof
>> By the **third Sylow theorem**, $n_q$ divides $p$ and $n_q \equiv 1 \pmod q$. The divisors of $p$ are $1$ and $p$, and since $1<p<q$, $p \not\equiv 1 \pmod q$. Hence $n_q=1$, and the Sylow $q$-subgroup, which has order $q$, is normal. Since $1<q<p·q$, it is different from $\{e\}$ and from $G$. Therefore $G$ is not simple.

When the Sylow count leaves more than one possibility, sometimes we can finish by counting elements.

**Example: order 56.** Let $|G|=56=2^3·7$. By the **third Sylow theorem**, $n_7$ divides $8$ and $n_7 \equiv 1 \pmod 7$, so $n_7 \in \{1,8\}$. If $n_7=1$, the Sylow $7$-subgroup is normal and $G$ is not simple. So suppose that $n_7=8$. Two distinct Sylow $7$-subgroups share only the identity, because their intersection is a subgroup of both and, by **Lagrange's theorem**, has order $1$ or $7$. Each one has $6$ elements of order $7$, so $G$ has $8·6=48$ elements of order $7$, and there are $56-48=8$ elements of other orders left. A Sylow $2$-subgroup has $8$ elements, and none of them has order $7$, because their orders divide $8$. Hence each Sylow $2$-subgroup consists of exactly those $8$ elements, so there is only one, and it is normal. In both cases, $G$ is not simple.

In the exercise in [[Sylow Theorems]] we saw that every group of order $12$ has a normal Sylow subgroup, so there are no simple groups of order $12$ either. With arguments of this kind one can check that no group of order less than $60$ is simple, except those of prime order. The first nonabelian simple group has order $60$.

## Normal subgroups are unions of classes

To prove that a group is simple it helps to look at its conjugacy classes, which we studied in [[Class Equation and Center of a Group]].

>[!general] A normal subgroup is a union of conjugacy classes
>>[!teorema] Theorem
>> Let $N \trianglelefteq G$. If $x \in N$, then $\mathrm{cl}(x) \subseteq N$. That is, $N$ is the union of the conjugacy classes of its elements.
>
>>[!demostracion] Proof
>> Let $x \in N$. Every element of $\mathrm{cl}(x)$ is of the form $a·x·a^{-1}$ with $a \in G$, and by the **normality criterion**, $a·x·a^{-1} \in N$. Hence $\mathrm{cl}(x) \subseteq N$. Since each $x \in N$ is in its own class, $N$ is the union of the classes of its elements.

So, if $G$ is finite, the order of a normal subgroup is a sum of sizes of conjugacy classes that includes the class $\{e\}$, and moreover, by **Lagrange's theorem**, it divides $|G|$.

## Conjugating permutations

To count the classes of $A_5$ we need to know how permutations are conjugated. As we saw in [[Conjugacy Classes of the Symmetric Group]], conjugating is renaming.

>[!general] Conjugating a cycle renames its elements
>>[!teorema] Theorem
>> Let $\tau \in S_n$ and let $a_1,\dots,a_k$ be distinct elements. Then $\tau \circ (a_1a_2\cdots a_k) \circ \tau^{-1}=(\tau(a_1)\,\tau(a_2)\cdots\tau(a_k))$.
>
>>[!demostracion] Proof
>> Let $\sigma=(a_1\cdots a_k)$ and let $b \in \{1,\dots,n\}$. If $b=\tau(a_i)$ with $i<k$, then $\tau \circ \sigma \circ \tau^{-1}(b)=\tau(\sigma(a_i))=\tau(a_{i+1})$. Likewise, if $b=\tau(a_k)$, then $\tau \circ \sigma \circ \tau^{-1}(b)=\tau(a_1)$. If $b$ is none of the $\tau(a_i)$, then $\tau^{-1}(b)$ is none of the $a_i$, so $\sigma$ fixes it and $\tau \circ \sigma \circ \tau^{-1}(b)=\tau(\tau^{-1}(b))=b$. These are exactly the rules of the cycle $(\tau(a_1)\cdots\tau(a_k))$. Therefore both permutations are equal.

Since $\tau \circ (\alpha \circ \beta) \circ \tau^{-1}=(\tau \circ \alpha \circ \tau^{-1}) \circ (\tau \circ \beta \circ \tau^{-1})$, conjugating a permutation written in disjoint cycles renames each cycle, and the result has cycles of the same lengths. Conversely, if two permutations have disjoint cycles of the same lengths, we can choose $\tau$ sending the elements of one, cycle by cycle, to those of the other. Hence, in $S_n$, two permutations are conjugate if and only if their disjoint cycles have the same lengths.

## A₅ is simple

$A_5$ has $\frac{5!}{2}=60$ elements. According to their disjoint cycles, and using that a cycle of length $k$ has sign $(-1)^{k-1}$, as we saw in [[Sign of a Permutation and the Alternating Group]], the even permutations of $S_5$ are:

- The identity.
- The products of two disjoint transpositions, such as $(12)(34)$. There are $15$: the element that stays fixed is chosen in $5$ ways, and the other four are split into two pairs in $3$ ways.
- The 3-cycles, such as $(123)$. There are $20$: the three elements are chosen in $10$ ways, and with each choice there are $2$ cycles.
- The 5-cycles, such as $(12345)$. There are $24$: fixing $1$ at the start, the other four are ordered in $4!=24$ ways.

Indeed, $1+15+20+24=60$. By the above, each of these types is a conjugacy class of $S_5$. But in $A_5$ we can only conjugate by even permutations, so a class of $S_5$ could split into several classes of $A_5$. To count them we use the **size of a conjugacy class**, which says that $|\mathrm{cl}(x)|=[G:C_G(x)]$.

>[!general] Centralizers in A_n
>>[!teorema] Theorem
>> Let $\sigma \in A_n$. If $C_{S_n}(\sigma)$ contains an odd permutation, then the class of $\sigma$ in $A_n$ is equal to its class in $S_n$.
>
>>[!demostracion] Proof
>> Let $C=C_{S_n}(\sigma)$, and let $C'=C \cap A_n=C_{A_n}(\sigma)$, which is the kernel of the sign restricted to $C$. Since $C$ contains an odd permutation, the sign restricted to $C$ is surjective onto $\{1,-1\}$, and by the **consequence for finite groups** from [[First Isomorphism Theorem]], $|C|=2·|C'|$. By the **size of a conjugacy class**, the class of $\sigma$ in $A_n$ has $\frac{n!/2}{|C'|}=\frac{n!/2}{|C|/2}=\frac{n!}{|C|}$ elements, which is the size of its class in $S_n$. Since the class in $A_n$ is contained in the class in $S_n$ and both have the same size, they are equal.

Let's apply this to each type of even permutation of $S_5$:

- $(12)(34)$ commutes with the transposition $(12)$, which is odd. Hence its $15$ conjugates in $S_5$ form a single class in $A_5$.
- $(123)$ commutes with the transposition $(45)$, because they share no elements. Hence its $20$ conjugates form a single class in $A_5$.
- Let $\sigma=(12345)$. Its class in $S_5$ has $24$ elements, so $|C_{S_5}(\sigma)|=\frac{120}{24}=5$. Since $\langle \sigma \rangle \subseteq C_{S_5}(\sigma)$ and it has $5$ elements, $C_{S_5}(\sigma)=\langle \sigma \rangle$, which contains only even permutations. Hence $|C_{A_5}(\sigma)|=5$, and the class of $\sigma$ in $A_5$ has $\frac{60}{5}=12$ elements. The $24$ 5-cycles split into two classes of $12$, that of $(12345)$ and that of $(12345)^2=(13524)$.

Hence the conjugacy classes of $A_5$ have $1$, $15$, $20$, $12$ and $12$ elements.

The idea of the proof that follows is that a normal subgroup can't take elements one at a time: if it contains an element, it contains its whole class. So a normal subgroup of $A_5$ is built from whole classes, and it is enough to see that no combination of classes has a size compatible with **Lagrange's theorem**, except the two trivial ones.

![[simples-clases-a5.svg|A grid of sixty squares painted in five colors according to the conjugacy classes of A5, with a legend giving a representative of each class, its size and the rotation of the icosahedron that corresponds to it|660]]

*The $60$ permutations of $A_5$ separated into their conjugacy classes. If we view $A_5$ as the rotation group of the icosahedron, each class is a kind of rotation: about the axes joining opposite edges, opposite faces or opposite vertices. The legend gives a representative of each class, its size and its rotation angles, with $0^\circ$ for the identity.*

>[!general] A₅ is simple
>>[!teorema] Theorem
>> The group $A_5$ is simple.
>
>>[!demostracion] Proof
>> Let $N \trianglelefteq A_5$. By **a normal subgroup is a union of conjugacy classes**, $|N|$ is the sum of the sizes of some classes of $A_5$, and since $\mathrm{id} \in N$, the sum includes the class $\{\mathrm{id}\}$. That is, $|N|=1+s$, where $s$ is a sum of some of the numbers $15$, $20$, $12$ and $12$, each used at most once. The possible sums are:
>>
>> $$
>> 1,\ 13,\ 16,\ 21,\ 25,\ 28,\ 33,\ 36,\ 40,\ 45,\ 48,\ 60.
>> $$
>>
>> By **Lagrange's theorem**, $|N|$ divides $60$, whose divisors are $1,2,3,4,5,6,10,12,15,20,30$ and $60$. The only numbers that appear in both lists are $1$ and $60$. Hence $N=\{\mathrm{id}\}$ or $N=A_5$. Since $A_5 \neq \{\mathrm{id}\}$, therefore $A_5$ is simple.

One can prove, with more work, that $A_n$ is simple for every $n \geq 5$, and that $A_5$ is, up to isomorphism, the only simple group of order $60$. In contrast, $A_4$ is not simple, because we saw in [[Sylow Theorems]] that $V \trianglelefteq A_4$. That difference between $A_4$ and $A_5$ is the algebraic reason why there are formulas with radicals for solving equations of degree $4$, but not of degree $5$.

## Exercises

>[!ejercicio] Exercise
> Prove that there is no simple group of order $30$.
>>[!demostracion]- Solution
>> Let $|G|=30=2·3·5$ and suppose that $G$ is simple. By the **third Sylow theorem**, $n_5$ divides $6$ and $n_5 \equiv 1 \pmod 5$, so $n_5 \in \{1,6\}$, and $n_3$ divides $10$ and $n_3 \equiv 1 \pmod 3$, so $n_3 \in \{1,10\}$. Since $G$ is simple, no Sylow subgroup is normal, so $n_5=6$ and $n_3=10$. Two distinct Sylow $5$-subgroups share only the identity, by **Lagrange's theorem**, so the six of them contribute $6·4=24$ elements of order $5$. Likewise, the ten Sylow $3$-subgroups contribute $10·2=20$ elements of order $3$. Hence $G$ would have at least $24+20=44$ elements, which contradicts $|G|=30$. Therefore there is no simple group of order $30$.

>[!ejercicio] Exercise
> Let $\varphi: G \to G'$ be a homomorphism with $G$ simple. Prove that $\varphi$ is injective or sends all of $G$ to the identity.
>>[!demostracion]- Solution
>> As we saw in [[Normal Subgroups and Quotient Groups]], $\ker \varphi \trianglelefteq G$. Since $G$ is simple, $\ker \varphi=\{e\}$ or $\ker \varphi=G$. In the first case, by **injectivity and kernel**, $\varphi$ is injective. In the second, $\varphi(g)=e'$ for all $g \in G$.

>[!ejercicio] Exercise
> Compute the conjugacy classes of $S_4$ and check that its class equation is $24=1+6+3+8+6$.
>>[!demostracion]- Solution
>> By the theorem **conjugating a cycle renames its elements**, the classes of $S_4$ are the types of permutations according to the lengths of their disjoint cycles. The identity forms one class. There are $\binom{4}{2}=6$ transpositions. There are $3$ products of two disjoint transpositions. There are $4·2=8$ 3-cycles. There are $3!=6$ 4-cycles, fixing $1$ at the start. Since $1+6+3+8+6=24=|S_4|$, these are all the classes, and the identity is the only element of the center, so the class equation is $24=1+6+3+8+6$.
