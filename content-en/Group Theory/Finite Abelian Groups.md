---
description: "The fundamental theorem of finite abelian groups, which says that every finite abelian group is a direct product of cyclic groups of prime power order, with its proof and how to use it to list the abelian groups of a given order."
---
In [[Direct Product of Groups]] we saw how to build new abelian groups from cyclic groups, such as $\mathbb{Z}_2 \times \mathbb{Z}_4$ or $\mathbb{Z}_3 \times \mathbb{Z}_5$. The fundamental theorem of finite abelian groups says that this is how all of them arise: any finite abelian group is, up to isomorphism, a product of cyclic groups. This lets us make the complete list of the abelian groups of a given order. Throughout the article, $(G,·)$ is a finite abelian group with identity $e$.

## Internal products

To recognize that a group is a direct product without building the isomorphism by hand, we use the following criterion.

>[!general] Internal direct product
>>[!teorema] Theorem
>> Let $H,K \leq G$ with $H \cap K=\{e\}$ and $HK=G$. Then $G \cong H \times K$.
>
>>[!demostracion] Proof
>> Since $G$ is abelian, $H$ and $K$ are normal and all their elements commute. Let $\varphi: H \times K \to G$ be defined by $\varphi(h,k)=h·k$. It is a homomorphism, because $\varphi((h,k)·(h',k'))=h·h'·k·k'=h·k·h'·k'=\varphi(h,k)·\varphi(h',k')$. If $h·k=e$, then $h=k^{-1} \in H \cap K=\{e\}$, so $h=k=e$, and by **injectivity and kernel**, $\varphi$ is injective. Since $HK=G$, every element of $G$ is of the form $h·k=\varphi(h,k)$, so $\varphi$ is surjective. Therefore $G \cong H \times K$.

This is the same argument we used in [[Sylow Theorems]] for the groups of order $15$, where we had to prove that $H$ and $K$ commuted. Here that comes for free because $G$ is abelian.

## First step: separating by primes

>[!general] Decomposition into Sylow subgroups
>>[!teorema] Theorem
>> Let $|G|=p_1^{k_1} \cdots p_r^{k_r}$, with $p_1,\dots,p_r$ distinct primes, and let $P_i$ be the Sylow $p_i$-subgroup of $G$. Then $G \cong P_1 \times P_2 \times \cdots \times P_r$.
>
>>[!demostracion] Proof
>> Since $G$ is abelian, each $P_i$ is normal, and by **a Sylow subgroup is normal if and only if it is the only one**, it is the only Sylow $p_i$-subgroup, so the statement makes sense. We prove it by induction on $r$. If $r=1$, $G=P_1$. Let $r \geq 2$, and let $H=P_1$ and $K=P_2 \cdots P_r=\{x_2 \cdots x_r \mid x_i \in P_i\}$, which is a subgroup by the same argument as in **the product with a normal subgroup is a subgroup** from [[Second and Third Isomorphism Theorems]], applied several times.
>>
>> Let $m=p_2^{k_2} \cdots p_r^{k_r}$. Every element $x_2 \cdots x_r$ of $K$ satisfies $(x_2 \cdots x_r)^m=x_2^m \cdots x_r^m=e$, because $G$ is abelian and the order of each $x_i$ divides $p_i^{k_i}$, which divides $m$. Hence the order of each element of $K$ divides $m$. If a prime $q$ divided $|K|$ without dividing $m$, by **Cauchy's theorem** $K$ would have an element of order $q$, which is impossible. Since moreover $|K|$ divides $|G|$, $|K|$ divides $m$. On the other hand, each $P_i$ with $i \geq 2$ is contained in $K$, so, by **Lagrange's theorem**, $p_i^{k_i}$ divides $|K|$, and so $m$ divides $|K|$. Hence $|K|=m$.
>>
>> Since $|H \cap K|$ divides $|H|=p_1^{k_1}$ and $|K|=m$, which is not a multiple of $p_1$, $H \cap K=\{e\}$. By the **size of the product**, $|HK|=\frac{p_1^{k_1}·m}{1}=|G|$, and $HK=G$.
>>
>> By the **internal direct product**, $G \cong P_1 \times K$. By the induction hypothesis, applied to the abelian group $K$ of order $m$, whose Sylow subgroups are $P_2,\dots,P_r$, $K \cong P_2 \times \cdots \times P_r$. Therefore $G \cong P_1 \times P_2 \times \cdots \times P_r$.

So it's enough to understand abelian $p$-groups.

## Second step: abelian p-groups

The idea is to split off a cyclic subgroup as large as possible and repeat.

That the element have maximal order is essential, and an example shows why. In $\mathbb{Z}_4 \times \mathbb{Z}_2$, the element $a=([1],[0])$ has order $4$, the maximum, and it splits off: with $K=\langle ([0],[1]) \rangle$ we have $\langle a \rangle \cap K=\{e\}$ and $\langle a \rangle K$ has $4·2=8$ elements, the whole group. In contrast, $b=([2],[0])$ has order $2$ and cannot be split off. A complement would have to be a subgroup of order $4$ that doesn't contain $b$. But the subgroups of order $4$ are $\langle ([1],[0]) \rangle$, $\langle ([1],[1]) \rangle$ and $\{e,([2],[0]),([0],[1]),([2],[1])\}$, and all three contain $b$, because $2·([1],[1])=([2],[0])$. An element that is "twice another one" is trapped inside a larger cyclic group.

The proof of the following theorem has three steps. First it finds an element $c$ of order $p$ outside $\langle a \rangle$. Then it passes to the quotient by $H=\langle c \rangle$, which is a smaller group, and checks that there $aH$ still has maximal order, so by induction it can be split off with a complement $\overline{K}$. Finally it lifts that complement to $G$ and checks that it is still a complement of $\langle a \rangle$. That $c$ lies outside $\langle a \rangle$ is what lets us shrink the group without $a$ losing order in the quotient.

>[!general] Splitting off a cyclic group of maximal order
>>[!teorema] Theorem
>> Let $G$ be an abelian $p$-group and let $a \in G$ be an element of maximal order $p^n$. Then there exists $K \leq G$ with $\langle a \rangle \cap K=\{e\}$ and $\langle a \rangle K=G$. In particular, $G \cong \langle a \rangle \times K$.
>
>>[!demostracion] Proof
>> By strong induction on $|G|$. If $G=\langle a \rangle$, it's enough to take $K=\{e\}$. Suppose that $G \neq \langle a \rangle$, and that the theorem holds for abelian $p$-groups of smaller order.
>>
>> We choose $b \in G$ with $b \notin \langle a \rangle$ and of the smallest possible order. Since the order of $b^p$ is less than that of $b$, by the choice of $b$, $b^p \in \langle a \rangle$, so $b^p=a^i$ for some $i$. Since $p^n$ is the maximal order, $b^{p^n}=e$, so $a^{i·p^{n-1}}=(b^p)^{p^{n-1}}=e$, and $p^n$ divides $i·p^{n-1}$. Hence $p$ divides $i$, say $i=p·j$. Let $c=a^{-j}·b$. Since $b \notin \langle a \rangle$, $c \notin \langle a \rangle$, and $c^p=a^{-pj}·b^p=a^{-i}·a^i=e$, using that $G$ is abelian. Hence $c$ has order $p$. Let $H=\langle c \rangle$. Since $|H|=p$ and $c \notin \langle a \rangle$, $H \cap \langle a \rangle=\{e\}$.
>>
>> Consider $\overline{G}=G/H$, of order less than $|G|$. The order of $aH$ is $p^n$: if $(aH)^{p^{n-1}}=H$, then $a^{p^{n-1}} \in H \cap \langle a \rangle=\{e\}$, which contradicts that $a$ has order $p^n$. Moreover, the order of each $gH$ divides that of $g$, which is at most $p^n$. Hence $aH$ has maximal order in $\overline{G}$, and by the induction hypothesis there exists $\overline{K} \leq \overline{G}$ with $\langle aH \rangle \cap \overline{K}=\{H\}$ and $\langle aH \rangle \overline{K}=\overline{G}$. Let $K=\{g \in G \mid gH \in \overline{K}\}$, which by the **subgroups of a quotient** from [[Sylow Theorems]] is a subgroup of $G$ containing $H$.
>>
>> Let's see that $\langle a \rangle \cap K=\{e\}$. If $a^t \in K$, then $a^tH \in \langle aH \rangle \cap \overline{K}=\{H\}$, so $a^t \in H \cap \langle a \rangle=\{e\}$. Let's see that $\langle a \rangle K=G$. Let $g \in G$. Since $gH \in \langle aH \rangle \overline{K}$, there exist $s \in \mathbb{Z}$ and $kH \in \overline{K}$ with $gH=a^sH·kH=(a^s·k)H$, so $g=a^s·k·h$ for some $h \in H$. Since $H \subseteq K$, $k·h \in K$, and $g \in \langle a \rangle K$. By the **internal direct product**, therefore $G \cong \langle a \rangle \times K$.

>[!general] Abelian p-groups are products of cyclic groups
>>[!teorema] Theorem
>> Every abelian $p$-group is isomorphic to a product $\mathbb{Z}_{p^{n_1}} \times \mathbb{Z}_{p^{n_2}} \times \cdots \times \mathbb{Z}_{p^{n_s}}$.
>
>>[!demostracion] Proof
>> By induction on $|G|$. If $|G|=1$, it is the empty product. If not, let $a$ be an element of maximal order $p^{n_1}$. By the previous theorem, $G \cong \langle a \rangle \times K$ with $|K|<|G|$, and by the **classification of cyclic groups**, $\langle a \rangle \cong \mathbb{Z}_{p^{n_1}}$. By the induction hypothesis, $K$ is isomorphic to a product of groups $\mathbb{Z}_{p^{n_i}}$. Therefore so is $G$.

## The fundamental theorem

Putting the two steps together we get the main result.

>[!general] Fundamental Theorem of Finite Abelian Groups
>>[!teorema] Theorem
>> Every finite abelian group is isomorphic to a direct product of cyclic groups of prime power order:
>>
>> $$
>> G \cong \mathbb{Z}_{p_1^{n_1}} \times \mathbb{Z}_{p_2^{n_2}} \times \cdots \times \mathbb{Z}_{p_s^{n_s}},
>> $$
>>
>> where the primes $p_i$ are not necessarily distinct.
>
>>[!demostracion] Proof
>> By the **decomposition into Sylow subgroups**, $G$ is isomorphic to the product of its Sylow subgroups, which are abelian $p$-groups. By **abelian p-groups are products of cyclic groups**, each of them is a product of groups $\mathbb{Z}_{p^{n}}$. Therefore $G$ is a product of cyclic groups of prime power order.

One can also prove that this decomposition is unique up to the order of the factors. For example, $\mathbb{Z}_4 \times \mathbb{Z}_2$ and $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$ are not isomorphic, because the first has an element of order $4$ and the second doesn't.

In practice, to see that two of these products are not isomorphic it is enough to count elements, because an isomorphism preserves the order of each element. For example, for the five abelian groups of order $16=2^4$, we count how many elements satisfy $2x=0$ and how many satisfy $4x=0$, writing the groups additively. In $\mathbb{Z}_{2^n}$, with $n \geq 1$, there are $2$ elements with $2x=0$, and there are $4$ with $4x=0$ if $n \geq 2$, or $2$ if $n=1$. In a product, $2x=0$ and $4x=0$ hold coordinate by coordinate, so the counts for each factor multiply:

| Group | $2x=0$ | $4x=0$ |
| --- | :---: | :---: |
| $\mathbb{Z}_{16}$ | $2$ | $4$ |
| $\mathbb{Z}_8 \times \mathbb{Z}_2$ | $4$ | $8$ |
| $\mathbb{Z}_4 \times \mathbb{Z}_4$ | $4$ | $16$ |
| $\mathbb{Z}_4 \times \mathbb{Z}_2 \times \mathbb{Z}_2$ | $8$ | $16$ |
| $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$ | $16$ | $16$ |

No two rows are the same, so the five groups are different.

## Listing the abelian groups of an order

The theorem turns a question about groups into a counting question. An abelian $p$-group of order $p^k$ is $\mathbb{Z}_{p^{n_1}} \times \cdots \times \mathbb{Z}_{p^{n_s}}$ with $n_1+\cdots+n_s=k$. Hence there are as many abelian $p$-groups of order $p^k$ as there are ways of writing $k$ as a sum of positive integers regardless of order, which are called **partitions** of $k$.

![[abelianos-particiones-orden-8.svg|Three diagrams of boxes: a row of three blue boxes for Z8, a row of two and another of one green box for Z4 times Z2, and three rows of one orange box for Z2 times Z2 times Z2|560]]

*The three partitions of $3$, drawn with one row per summand, correspond to the three abelian groups of order $2^3=8$.*

**Order 8.** The partitions of $3$ are $3$, $2+1$ and $1+1+1$. Hence the abelian groups of order $8$ are $\mathbb{Z}_8$, $\mathbb{Z}_4 \times \mathbb{Z}_2$ and $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$.

**Order 72.** Since $72=2^3·3^2$, the group is the product of an abelian group of order $8$ and one of order $9$. There are $3$ options for the first and $2$ for the second, $\mathbb{Z}_9$ and $\mathbb{Z}_3 \times \mathbb{Z}_3$, because the partitions of $2$ are $2$ and $1+1$. Hence there are $3·2=6$ abelian groups of order $72$:

$$
\begin{aligned}
&\mathbb{Z}_8 \times \mathbb{Z}_9, && \mathbb{Z}_4 \times \mathbb{Z}_2 \times \mathbb{Z}_9, && \mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_9,\\
&\mathbb{Z}_8 \times \mathbb{Z}_3 \times \mathbb{Z}_3, && \mathbb{Z}_4 \times \mathbb{Z}_2 \times \mathbb{Z}_3 \times \mathbb{Z}_3, && \mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_3 \times \mathbb{Z}_3.
\end{aligned}
$$

**Squarefree order.** If $n=p_1 \cdots p_r$ with distinct primes, each exponent is $1$, which has only one partition. Hence the only abelian group of order $n$ is $\mathbb{Z}_{p_1} \times \cdots \times \mathbb{Z}_{p_r}$, which by the **product of cyclic groups** is $\mathbb{Z}_n$. For example, every abelian group of order $30$ is cyclic.

## Exercises

>[!ejercicio] Exercise
> List the abelian groups of order $36$, up to isomorphism, and say which ones are cyclic.
>>[!demostracion]- Solution
>> Since $36=2^2·3^2$ and the partitions of $2$ are $2$ and $1+1$, there are $2$ options for the part of order $4$ and $2$ for the part of order $9$. The groups are $\mathbb{Z}_4 \times \mathbb{Z}_9$, $\mathbb{Z}_4 \times \mathbb{Z}_3 \times \mathbb{Z}_3$, $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_9$ and $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_3 \times \mathbb{Z}_3$. Only the first is cyclic: by the **product of cyclic groups**, $\mathbb{Z}_4 \times \mathbb{Z}_9 \cong \mathbb{Z}_{36}$, because $\gcd(4,9)=1$. The other three have a factor $\mathbb{Z}_2 \times \mathbb{Z}_2$ or $\mathbb{Z}_3 \times \mathbb{Z}_3$, which is not cyclic, so no element has order $36$.

>[!ejercicio] Exercise
> Let $U=\{1,2,4,7,8,11,13,14\}$ with multiplication modulo $15$, which is an abelian group of order $8$. Which of the three abelian groups of order $8$ is it isomorphic to?
>>[!demostracion]- Solution
>> Let's compute the orders, reducing modulo $15$. Since $2^2=4$, $2^3=8$ and $2^4=16 \equiv 1$, $2$ has order $4$. Likewise, $7^2=49 \equiv 4$ and $8^2=64 \equiv 4$, and since $4^2=16 \equiv 1$, $7$ and $8$ have order $4$, and $4$ has order $2$. Since $11^2=121 \equiv 1$ and $14^2=196 \equiv 1$, $11$ and $14$ have order $2$, and since $13^2=169 \equiv 4$, $13$ has order $4$. Hence $U$ has elements of order $4$ but none of order $8$. Since $\mathbb{Z}_8$ has an element of order $8$ and $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$ has no elements of order $4$, and isomorphisms preserve the order of elements, therefore $U \cong \mathbb{Z}_4 \times \mathbb{Z}_2$.

>[!ejercicio] Exercise
> Let $n$ be the number of abelian groups of order $p^5$, with $p$ prime. Compute $n$.
>>[!demostracion]- Solution
>> It is the number of partitions of $5$: $5$, $4+1$, $3+2$, $3+1+1$, $2+2+1$, $2+1+1+1$ and $1+1+1+1+1$. Hence $n=7$, and it doesn't depend on $p$.
