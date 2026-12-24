---
description: "Simple modules, which have no proper submodules, and semisimple modules, which are direct sums of simple ones: their characterization by the fact that every submodule has a complement, the examples of vector spaces and of Z_n with n squarefree, and the relation with Maschke's theorem."
---
In a vector space, every subspace has a complement: if $W \subseteq V$, there is a $W'$ with $V=W \oplus W'$, obtained by extending a basis of $W$ to one of $V$. In modules this fails: in the $\mathbb{Z}$-module $\mathbb{Z}_4$, the submodule $\{0,2\}$ has no complement. The submodules of $\mathbb{Z}_4$ are only $\{0\}$, $\{0,2\}$ and $\mathbb{Z}_4$, and none of them works: $\{0\}$ added to $\{0,2\}$ does not give all of $\mathbb{Z}_4$, and $\mathbb{Z}_4$ meets $\{0,2\}$ in something other than $0$. In $\mathbb{Z}_2 \oplus \mathbb{Z}_2$, which is a vector space over $\mathbb{Z}_2$, on the other hand, the line $\{(0,0),(1,0)\}$ has two complements, $\{(0,0),(0,1)\}$ and $\{(0,0),(1,1)\}$. The modules in which it does work are called semisimple, and they are exactly those that are built by gluing together simple modules, the ones that cannot be split. In this article we see that equivalence, for Noetherian modules. Throughout the article, $R$ is a commutative ring with identity.

## Review

By [[Direct Sums and Free Modules]], if $N_1,\dots,N_k$ are submodules of $M$ and every $m \in M$ can be written in a unique way as $n_1+\cdots+n_k$ with $n_i \in N_i$, we write $M=N_1 \oplus \cdots \oplus N_k$, the **internal direct sum**. With two submodules, $M=N \oplus N'$ if and only if $N+N'=M$ and $N \cap N'=0$: if $n+n'=m+m'$, then $n-m=m'-n'$ lies in $N \cap N'$. In that case we say that $N'$ is a **complement** of $N$.

By [[Noetherian Modules]], $M$ is **Noetherian** if all its submodules are finitely generated, and then every nonempty family of submodules has a maximal element. We will also use the **correspondence theorem** from that article: the submodules of $M/N$ are the $L/N$ with $N \subseteq L \subseteq M$.

## Simple modules

>[!definicion] Definition
> An $R$-module $S$ is **simple** if $S \neq 0$ and its only submodules are $0$ and $S$.

>[!general] The simple modules
>>[!teorema] Theorem
>> An $R$-module is simple if and only if it is isomorphic to $R/\mathfrak{m}$ for some maximal ideal $\mathfrak{m}$.
>
>>[!demostracion] Proof
>> Let $S$ be simple and let $s \in S$ be different from $0$. Since $\langle s \rangle$ is a submodule other than $0$, it is all of $S$. Since **cyclic modules are quotients of $R$**, from [[Module Homomorphisms]], $S \cong R/I$, with $I$ the annihilator of $s$. By the **correspondence theorem**, the submodules of $R/I$ are the $J/I$ with $J$ an ideal between $I$ and $R$. So $R/I$ is simple if and only if $I \neq R$ and there are no ideals strictly between $I$ and $R$, that is, if $I$ is maximal.

**Examples.**
- The simple $\mathbb{Z}$-modules are the $\mathbb{Z}_p$ with $p$ prime, because the maximal ideals of $\mathbb{Z}$ are the $p\mathbb{Z}$. This is the same as saying that an abelian group with no proper subgroups has prime order.
- Over a field $K$, the only maximal ideal is $0$, so the simple $K$-modules are the spaces of dimension $1$.
- The $\mathbb{R}[x]$-module of the rotation $T(a,b)=(-b,a)$ from [[Definition of a Module]] is simple, because a quarter-turn rotation fixes no line. By the theorem it is $\mathbb{R}[x]/\langle x^2+1 \rangle$, as we saw in [[Module Homomorphisms]].

Between simple modules there are very few homomorphisms, as in [[Schur's Lemma]] for representations.

>[!general] Homomorphisms between simple modules
>>[!teorema] Theorem
>> If $S$ and $T$ are simple, every homomorphism $\varphi: S \to T$ is $0$ or an isomorphism.
>
>>[!demostracion] Proof
>> $\ker\varphi$ is a submodule of $S$, so it is $0$ or $S$. If it is $S$, $\varphi=0$. If it is $0$, $\varphi$ is injective, and its image is a submodule of $T$ other than $0$, so it is $T$. Hence $\varphi$ is bijective.

## Semisimple modules

>[!definicion] Definition
> An $R$-module $M$ is **semisimple** if it is a direct sum of finitely many simple submodules: $M=S_1 \oplus \cdots \oplus S_k$. The module $0$ is semisimple, with $k=0$.

**Examples.**
- A vector space of dimension $n$ is semisimple: if $v_1,\dots,v_n$ is a basis, it is the direct sum of the lines $\langle v_i \rangle$.
- $\mathbb{Z}_6=\{0,3\} \oplus \{0,2,4\}$, with summands of orders $2$ and $3$, which are simple. More generally, $\mathbb{Z}_{30} \cong \mathbb{Z}_2 \oplus \mathbb{Z}_3 \oplus \mathbb{Z}_5$, by the [[Chinese Remainder Theorem]].
- $\mathbb{Z}_4$ is not semisimple: its only simple submodule is $\{0,2\}$, which is not all of $\mathbb{Z}_4$.
- $\mathbb{Z}$ is not semisimple: it has no simple submodules, because if $n \neq 0$, the submodule $n\mathbb{Z}$ contains $2n\mathbb{Z}$, which is different from $0$ and from $n\mathbb{Z}$.

To prove the characterization we need a rule for intersecting with a direct sum.

>[!general] Modular Law
>>[!teorema] Theorem
>> Let $N$, $N'$ and $L$ be submodules of $M$ with $M=N \oplus N'$ and $N \subseteq L$. Then $L=N \oplus (L \cap N')$. In particular, if every submodule of $M$ has a complement, the same holds for every submodule of $L$.
>
>>[!demostracion] Proof
>> If $l \in L$, we write $l=n+n'$ with $n \in N$ and $n' \in N'$. Since $N \subseteq L$, $n'=l-n \in L$, so $n' \in L \cap N'$. Hence $L=N+(L \cap N')$, and the intersection $N \cap (L \cap N')$ lies in $N \cap N'=0$.
>>
>> For the second part, let $P$ be a submodule of $L$. It has a complement $P'$ in $M$, and since $P \subseteq L$, the first part gives $L=P \oplus (L \cap P')$.

>[!general] Characterization of semisimple modules
>>[!teorema] Theorem
>> Let $M$ be a Noetherian $R$-module. The following are equivalent:
>> 1. $M$ is the sum of its simple submodules.
>> 2. $M$ is semisimple.
>> 3. Every submodule of $M$ has a complement.
>
>>[!demostracion] Proof
>> _From 1 to 2._ Among the submodules of the form $S_1+\cdots+S_k$, with the $S_i$ simple, there is a maximal one, because $M$ is Noetherian. If it were not all of $M$, since $M$ is the sum of its simple submodules, there would be a simple $S$ outside it, and adding it would give a larger one. Hence $M=S_1+\cdots+S_k$. Now we go through the $S_i$ in order, keeping those that intersect the sum of the previously chosen ones only in $0$. If $S_i$ is not chosen, its intersection with that sum is a submodule of $S_i$ other than $0$, so it is all of $S_i$, and $S_i$ is already inside the sum. At the end, the sum of the chosen ones contains all the $S_i$, so it is $M$, and it is direct, because each chosen one intersects the sum of the previous ones only in $0$.
>>
>> _From 2 to 3._ Let $M=S_1 \oplus \cdots \oplus S_k$ and let $N$ be a submodule. Among the sets $J \subseteq \{1,\dots,k\}$ such that $N \cap \bigoplus_{j \in J} S_j=0$, which include the empty set, choose one with the largest number of elements, and let $P=N+\bigoplus_{j \in J} S_j$. Let us see that each $S_i$ lies in $P$. For $i \in J$ this is clear. If $i \notin J$ and $S_i \cap P=0$, then $J \cup \{i\}$ also satisfies the condition: if $n=d+s$ with $n \in N$, $d \in \bigoplus_J S_j$ and $s \in S_i$, then $s=n-d \in S_i \cap P=0$, and $n=d \in N \cap \bigoplus_J S_j=0$. That contradicts $J$ being the largest. Hence $S_i \cap P \neq 0$, and since $S_i$ is simple, $S_i \subseteq P$. So $P=M$, and $\bigoplus_{j \in J} S_j$ is a complement of $N$.
>>
>> _From 3 to 1._ Let $N$ be the sum of all the simple submodules of $M$, and let $N'$ be a complement. Suppose that $N' \neq 0$, and let $t \in N'$ be different from $0$. The submodule $\langle t \rangle$ is Noetherian and different from $0$, so among its submodules other than $\langle t \rangle$, which include $0$, there is a maximal one, $L$. By the **modular law**, $L$ has a complement inside $\langle t \rangle$: $\langle t \rangle=L \oplus L'$. That $L'$ is simple: it is isomorphic to $\langle t \rangle/L$, by the **first isomorphism theorem for modules** applied to the projection $L \oplus L' \to L'$, and by the **correspondence theorem** the submodules of $\langle t \rangle/L$ come from the submodules between $L$ and $\langle t \rangle$, which are only those two. But then $L' \subseteq N$, since it is simple, and $L' \subseteq N'$, so $L' \subseteq N \cap N'=0$, a contradiction. Hence $N'=0$ and $M=N$.

Without the Noetherian hypothesis the theorem is still true, with direct sums of infinitely many simple modules, but the proof uses [[Zorn's Lemma]] instead of the chain condition.

>[!general] Submodules and quotients of a semisimple module
>>[!teorema] Theorem
>> If $M$ is Noetherian and semisimple, every submodule and every quotient of $M$ is semisimple.
>
>>[!demostracion] Proof
>> Let $N$ be a submodule. It is Noetherian, by **Noetherian in parts** from [[Noetherian Modules]], and by the **modular law** all its submodules have a complement, so it is semisimple by the **characterization**. If $N'$ is a complement of $N$, the projection $N \oplus N' \to N'$ has kernel $N$, so $M/N \cong N'$, which is semisimple by the above.

## The semisimple cyclic groups

![[modulos-reticulos-z30-z12.svg|Two diagrams of submodules joined by lines according to inclusion. On the left, those of Z30 form a cube, with zero at the bottom, the ones generated by 15, 10 and 6 in blue, then the ones generated by 5, 3 and 2, and Z30 at the top. On the right, those of Z12: zero at the bottom, the one generated by 6 in orange and the one generated by 4 in blue, then the ones generated by 3 and 2, and Z12 at the top|560]]

*The submodules of $\mathbb{Z}_{30}$ and of $\mathbb{Z}_{12}$, from bottom to top according to inclusion. The simple ones are in color. In $\mathbb{Z}_{30}$, every submodule has a complement. In $\mathbb{Z}_{12}$, the simple submodule $\langle 6 \rangle=\{0,6\}$, in orange, does not: every submodule other than $0$ that does not contain it is $\langle 4 \rangle$, and $\langle 6 \rangle+\langle 4 \rangle=\langle 2 \rangle$ is not all of $\mathbb{Z}_{12}$.*

>[!general] When Z_n is semisimple
>>[!teorema] Theorem
>> The $\mathbb{Z}$-module $\mathbb{Z}_n$, with $n \geq 2$, is semisimple if and only if $n$ is **squarefree**, that is, no $p^2$ with $p$ prime divides $n$.
>
>>[!demostracion] Proof
>> If $n=p_1\cdots p_k$ with distinct primes, by the [[Chinese Remainder Theorem]], $\mathbb{Z}_n \cong \mathbb{Z}_{p_1} \oplus \cdots \oplus \mathbb{Z}_{p_k}$, a sum of simple modules.
>>
>> If $p^2 \mid n$, let $N=\langle n/p \rangle$, the submodule of order $p$. By [[Cyclic Groups]], it is the only subgroup of order $p$ of $\mathbb{Z}_n$. If it had a complement $N'$, then $|N'|=n/p$, which is a multiple of $p$. By [[Cauchy's Theorem]], $N'$ would have an element of order $p$, and the subgroup it generates, of order $p$, would be $N$. Then $N \subseteq N'$, and $N \cap N'=N \neq 0$, a contradiction. By the **characterization**, $\mathbb{Z}_n$ is not semisimple.

## The relation with Maschke's theorem

In [[Subrepresentations and Maschke's Theorem]] we saw that, for a finite group $G$, every subrepresentation of a complex representation of $G$ has an invariant complement, and that, therefore, every representation is a direct sum of irreducible ones. That is the same idea as in this article. A representation of $G$ is a module over the **group algebra** $\mathbb{C}[G]$, the ring of combinations $\sum_g a_g\,g$, and the subrepresentations and the irreducible representations are its submodules and its simple modules. Maschke's theorem says that all finite-dimensional $\mathbb{C}[G]$-modules are semisimple. The only difference is that $\mathbb{C}[G]$ is not commutative if $G$ is not abelian, but the proofs in this article do not use commutativity, except for the description of the simple modules as $R/\mathfrak{m}$.

## Exercises

>[!ejercicio] Exercise
> Which of the $\mathbb{Z}$-modules $\mathbb{Z}_8$, $\mathbb{Z}_{10}$, $\mathbb{Z}_{36}$ and $\mathbb{Z}_2 \oplus \mathbb{Z}_2$ are semisimple?
>>[!demostracion]- Solution
>> $\mathbb{Z}_{10}$ is semisimple, because $10=2·5$ is squarefree. $\mathbb{Z}_8$ and $\mathbb{Z}_{36}$ are not, by **when $\mathbb{Z}_n$ is semisimple**. $\mathbb{Z}_2 \oplus \mathbb{Z}_2$ is semisimple, because it is a direct sum of two simple modules, even though it is not cyclic.

>[!ejercicio] Exercise
> Consider the operator $T(a,b)=(a+b,b)$ on $\mathbb{R}^2$ and the $\mathbb{R}[x]$-module it defines. Prove that the line $\langle (1,0) \rangle$ is a submodule without a complement, so the module is not semisimple.
>>[!demostracion]- Solution
>> The submodules are the subspaces invariant under $T$. Since $T(1,0)=(1,0)$, the line $\langle (1,0) \rangle$ is one. A complement would be another invariant line, generated by some $(a,b)$ with $b \neq 0$, and $T(a,b)=(a+b,b)$ would have to be a multiple of $(a,b)$. Comparing the second coordinates, the multiple is $1$, and then $a+b=a$, that is, $b=0$, a contradiction. This is the matrix $J_2(1)$ from [[Matrices and Canonical Forms]], and in general, over $\mathbb{C}$, an operator gives a semisimple module when its Jordan form has no blocks of size greater than $1$, that is, when it is diagonalizable.

>[!ejercicio] Exercise
> Prove that if $S$ is simple, the ring of homomorphisms $S \to S$, with addition and composition, is a division ring.
>>[!demostracion]- Solution
>> By **homomorphisms between simple modules**, every homomorphism $S \to S$ other than $0$ is an isomorphism, and its inverse is another homomorphism $S \to S$. So every element other than $0$ has an inverse under composition, which is the definition of a division ring from [[Division Rings and Quaternions]].
