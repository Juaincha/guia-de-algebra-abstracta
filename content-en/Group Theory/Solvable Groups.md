---
description: "Solvable groups, which are built in abelian steps, the examples S_3 and S_4, why subgroups and quotients of a solvable group are solvable, and why S_n is not solvable for n greater than or equal to 5."
---
To know when an equation can be solved with radicals, Galois needed a property of groups that today is called being solvable. The idea is that a solvable group can be built in steps, where each step is an abelian group.

Why abelian steps? Solving an equation by radicals means adjoining roots one at a time: first $\sqrt{d}$, then $\sqrt[3]{\cdots}$, and so on. In [[Solvability by Radicals]] we will see that adjoining a single root $\sqrt[n]{a}$ produces an extension whose Galois group is abelian, in fact cyclic. By the [[Fundamental Theorem of Galois Theory]], a tower of fields corresponds to a chain of subgroups, so a formula with radicals gives a chain of subgroups with abelian steps. The definition below captures exactly that.

## Definition

>[!definicion] Definition
> A group $G$ is **solvable** if there exists a chain of subgroups
>
> $$
> \{e\}=G_0 \trianglelefteq G_1 \trianglelefteq \cdots \trianglelefteq G_n=G
> $$
>
> in which each $G_{i-1}$ is normal in $G_i$ and each quotient $G_i/G_{i-1}$ is abelian.

We don't require $G_{i-1}$ to be normal in all of $G$, only in the next one in the chain.

**Examples.**
- Every abelian group is solvable, with the chain $\{e\} \trianglelefteq G$.
- $S_3$ is solvable, with $\{e\} \trianglelefteq A_3 \trianglelefteq S_3$: $A_3$ is normal because it has index $2$, $A_3 \cong \mathbb{Z}_3$ is abelian and $S_3/A_3 \cong \mathbb{Z}_2$ is abelian.
- $S_4$ is solvable, with $\{e\} \trianglelefteq V \trianglelefteq A_4 \trianglelefteq S_4$, where $V=\{e,(1\,2)(3\,4),(1\,3)(2\,4),(1\,4)(2\,3)\}$ is the Klein group. $V$ is abelian and normal in $A_4$, because conjugating a product of two disjoint transpositions gives another such product, by the theorem **conjugating a cycle renames its elements** from [[Simple Groups]]. The quotient $A_4/V$ has order $3$, so it is cyclic, and $S_4/A_4$ has order $2$.

![[grupos-resoluble-s4.svg|A column with S4 at the top, then A4, V and the identity at the bottom, with their orders 24, 12, 4 and 1 on the left; next to each segment, in a colored box, the quotient: S4 over A4 isomorphic to Z2, A4 over V isomorphic to Z3, and V isomorphic to Z2 times Z2|440]]

*The chain of $S_4$. Each segment is an abelian step: the quotient of each group by the next one, in the turquoise, orange and green boxes, is $\mathbb{Z}_2$, $\mathbb{Z}_3$ or $\mathbb{Z}_2 \times \mathbb{Z}_2$. The orders, on the left, are divided at each step by the order of the quotient.*

The chain can be lengthened: $\{e\} \trianglelefteq \langle(1\,2)(3\,4)\rangle \trianglelefteq V \trianglelefteq A_4 \trianglelefteq S_4$ also satisfies the definition, because $V$ is abelian and all its subgroups are normal in it. But $\langle(1\,2)(3\,4)\rangle$ is not normal in $S_4$: conjugating $(1\,2)(3\,4)$ by $(1\,3)$ gives $(3\,2)(1\,4)$, which is not in that subgroup. That is why the definition only asks for normality in the next step.

## Subgroups and quotients

>[!general] Subgroups of a solvable group are solvable
>>[!teorema] Theorem
>> If $G$ is solvable and $H \leq G$, then $H$ is solvable.
>
>>[!demostracion] Proof
>> Let $\{e\}=G_0 \trianglelefteq \cdots \trianglelefteq G_n=G$ be a chain as in the definition, and let $H_i=H \cap G_i$. If $h \in H_{i}$ and $x \in H_{i-1}$, then $hxh^{-1} \in H$ and, since $G_{i-1}$ is normal in $G_i$, $hxh^{-1} \in G_{i-1}$, so $H_{i-1} \trianglelefteq H_i$. To see that $H_i/H_{i-1}$ is abelian, consider the homomorphism $H_i \to G_i/G_{i-1}$, $h \mapsto hG_{i-1}$. Its kernel is $H_i \cap G_{i-1}=H_{i-1}$, so, by the [[First Isomorphism Theorem]], $H_i/H_{i-1}$ is isomorphic to a subgroup of $G_i/G_{i-1}$, which is abelian. Therefore $H$ is solvable.

>[!general] Quotients of a solvable group are solvable
>>[!teorema] Theorem
>> If $G$ is solvable and $N \trianglelefteq G$, then $G/N$ is solvable. More generally, the image of a solvable group under a homomorphism is solvable.
>
>>[!demostracion] Proof
>> Let $\varphi: G \to Q$ be a surjective homomorphism, and let $Q_i=\varphi(G_i)$. If $\varphi(g) \in Q_i$ and $\varphi(x) \in Q_{i-1}$ with $g \in G_i$ and $x \in G_{i-1}$, then $\varphi(g)\varphi(x)\varphi(g)^{-1}=\varphi(gxg^{-1}) \in Q_{i-1}$, so $Q_{i-1} \trianglelefteq Q_i$. The function $G_i/G_{i-1} \to Q_i/Q_{i-1}$, $gG_{i-1} \mapsto \varphi(g)Q_{i-1}$, is well defined, because if $gG_{i-1}=g'G_{i-1}$, then $g^{-1}g' \in G_{i-1}$ and $\varphi(g)^{-1}\varphi(g')=\varphi(g^{-1}g') \in Q_{i-1}$. It is a homomorphism because $\varphi$ is one, and it is surjective because $Q_i=\varphi(G_i)$, so $Q_i/Q_{i-1}$ is an image of an abelian group, and it is abelian. Taking $\varphi$ to be the projection $G \to G/N$ gives the case of the quotient.

>[!general] Solvable in parts
>>[!teorema] Theorem
>> Let $N \trianglelefteq G$. If $N$ and $G/N$ are solvable, then $G$ is solvable.
>
>>[!demostracion] Proof
>> Let $\{e\}=N_0 \trianglelefteq \cdots \trianglelefteq N_k=N$ be a chain for $N$, and let $\{N\}=Q_0 \trianglelefteq \cdots \trianglelefteq Q_m=G/N$ be a chain for $G/N$, whose first term is the identity $N$ of $G/N$. Let $\pi: G \to G/N$ be the projection and let $H_j=\{g \in G \mid \pi(g) \in Q_j\}$, so that $H_0=N$ and $H_m=G$. Each $H_j$ is a subgroup, and $H_{j-1} \trianglelefteq H_j$: if $g \in H_j$ and $x \in H_{j-1}$, then $\pi(gxg^{-1})=\pi(g)\pi(x)\pi(g)^{-1} \in Q_{j-1}$, because $Q_{j-1} \trianglelefteq Q_j$. The function $H_j \to Q_j/Q_{j-1}$, $h \mapsto \pi(h)Q_{j-1}$, is a surjective homomorphism, because $\pi(H_j)=Q_j$, and its kernel is $H_{j-1}$. By the [[First Isomorphism Theorem]], $H_j/H_{j-1} \cong Q_j/Q_{j-1}$, which is abelian. The chain $\{e\}=N_0 \trianglelefteq \cdots \trianglelefteq N_k=N=H_0 \trianglelefteq H_1 \trianglelefteq \cdots \trianglelefteq H_m=G$ shows that $G$ is solvable.

## The large symmetric groups are not solvable

>[!general] S_n is not solvable for n ≥ 5
>>[!teorema] Theorem
>> For $n \geq 5$, the group $S_n$ is not solvable.
>
>>[!demostracion] Proof
>> By **$A_5$ is simple**, from [[Simple Groups]], the only normal subgroups of $A_5$ are $\{e\}$ and $A_5$. In a chain for $A_5$, each step where the group changes goes from $\{e\}$ to $A_5$, with quotient $A_5$, which is not abelian. Hence $A_5$ is not solvable. Since $A_5 \leq S_5$, by **subgroups of a solvable group are solvable**, $S_5$ is not solvable. For $n \geq 5$, the permutations of $\{1,\dots,n\}$ that fix $6,\dots,n$ form a copy of $S_5$ inside $S_n$, so $S_n$ is not solvable either.

This is the group-theoretic fact behind the nonexistence of a formula with radicals for equations of degree $5$, as we see in [[Solvability by Radicals]].

## Exercises

>[!ejercicio] Exercise
> Prove that the dihedral group $D_n$ is solvable for all $n$.
>>[!demostracion]- Solution
>> Let $R=\langle r \rangle$ be the subgroup of rotations, which is cyclic of order $n$ and has index $2$ in $D_n$, so it is normal. The chain $\{e\} \trianglelefteq R \trianglelefteq D_n$ has quotients $R \cong \mathbb{Z}_n$ and $D_n/R \cong \mathbb{Z}_2$, both abelian.

>[!ejercicio] Exercise
> Prove that every group of order $pq$, with $p<q$ primes, is solvable.
>>[!demostracion]- Solution
>> By the [[Sylow Theorems]], the number of Sylow $q$-subgroups divides $p$ and is congruent to $1$ modulo $q$. Since $p<q$, that number is $1$, so the Sylow $q$-subgroup $Q$ is normal. $Q$ has order $q$ and $G/Q$ has order $p$, so both are cyclic, and by **solvable in parts**, $G$ is solvable.

>[!ejercicio] Exercise
> Prove that every finite $p$-group is solvable. (Use that the center of a nontrivial $p$-group is nontrivial, from [[Class Equation and Center of a Group]].)
>>[!demostracion]- Solution
>> By induction on $|G|=p^k$. If $k=0$ it is trivial. If $k \geq 1$, the center $Z(G)$ is nontrivial, abelian and normal. Hence $Z(G)$ is solvable, and $G/Z(G)$ is a $p$-group of smaller order, solvable by the induction hypothesis. By **solvable in parts**, $G$ is solvable.
