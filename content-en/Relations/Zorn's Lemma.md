---
description: "Zorn's lemma, which gives maximal elements in infinite orders when every chain has an upper bound, how it is used, and its two classic applications: every proper ideal is contained in a maximal ideal, and every vector space has a basis."
---
In [[Maximal Elements and Chains]] we saw that every finite order has maximal elements, and that an infinite one, such as $\mathbb{N}$, may have none, because a chain goes up forever with no upper bound. Zorn's lemma says that this is the only thing that can go wrong. In this article we see what it says, how it is used, and two results of algebra that depend on it: the existence of maximal ideals and the existence of bases in any vector space.

## Review

Let $(A,\preceq)$ be a partial order.
- $m \in A$ is **maximal** if there is no $b \in A$ with $m \prec b$.
- A **chain** is a $C \subseteq A$ in which every pair of elements is comparable.
- An **upper bound** of $C$ is a $c \in A$ with $x \preceq c$ for all $x \in C$.

## The statement

>[!general] Zorn's Lemma
>>[!teorema] Theorem
>> Let $(A,\preceq)$ be a nonempty partial order in which every chain has an upper bound in $A$. Then $A$ has a maximal element.

Unlike almost everything else in this guide, Zorn's lemma is not proved from simpler results. It is equivalent to the **axiom of choice**, which says that from a family of nonempty sets we can choose one element from each, even if the family is infinite and there is no rule for choosing. Standard mathematics takes that axiom as part of its rules, and so do we. That the two are equivalent is proved in a course on set theory.

The idea behind it is that of the finite case: start at an element and go up as long as possible. If after infinitely many steps we have not reached a maximal element, the chain that has been formed has an upper bound, and from there we keep going up. The axiom of choice is what lets us choose at each step where to go up, and the lemma guarantees that the process ends.

## How it is used

Almost all applications follow the same recipe:
1. Choose a set $A$ of "good objects", whose maximal elements are what we are looking for.
2. Order $A$ by inclusion $\subseteq$.
3. Check that $A$ is not empty.
4. Given a chain $C$ in $A$, take its union as an upper bound, and check that the union is still a good object.

Step 4 is the one with content. For the empty chain, the union is $\emptyset$, which may not be in $A$, but in that case any element of $A$ works as an upper bound, and that is why step 3 is required.

## Every proper ideal is in a maximal ideal

Recall from [[Prime and Maximal Ideals]] that an ideal $M$ of a ring $R$ is **maximal** if $M \neq R$ and there is no ideal strictly between $M$ and $R$. In $\mathbb{Z}$ they are easy to find: the maximal ideals that contain $12\mathbb{Z}$ are $2\mathbb{Z}$ and $3\mathbb{Z}$, as in the figure. In an arbitrary ring there is no way to compute them, but Zorn's lemma says that they exist.

![[relaciones-zorn-ideales.svg|Hasse diagram of the proper ideals of Z that contain 12Z: 12Z at the bottom, 4Z and 6Z above it, and 2Z and 3Z at the top, highlighted as maximal; 4Z is joined to 2Z, and 6Z is joined to 2Z and to 3Z|420]]

*The proper ideals of $\mathbb{Z}$ that contain $12\mathbb{Z}$, ordered by $\subseteq$. The maximal elements of the picture, in orange, $2\mathbb{Z}$ and $3\mathbb{Z}$, are maximal ideals of $\mathbb{Z}$.*

>[!general] Existence of maximal ideals
>>[!teorema] Theorem
>> Let $R$ be a ring and $I$ an ideal of $R$ with $I \neq R$. Then there is a maximal ideal $M$ with $I \subseteq M$. In particular, every ring with $1 \neq 0$ has at least one maximal ideal.
>
>>[!demostracion] Proof
>> Let $A$ be the set of ideals $J$ of $R$ with $I \subseteq J$ and $J \neq R$, ordered by $\subseteq$. It is not empty, because $I \in A$.
>>
>> Let $C$ be a nonempty chain in $A$, and let $U$ be the union of the ideals in $C$. Let's see that $U \in A$.
>> - $U$ is an ideal. If $a,b \in U$, there are $J_1,J_2 \in C$ with $a \in J_1$ and $b \in J_2$. Since $C$ is a chain, one contains the other, say $J_1 \subseteq J_2$. Then $a,b \in J_2$, and since $J_2$ is an ideal, $a-b \in J_2 \subseteq U$. If moreover $r \in R$, $ra$ and $ar$ are in $J_1 \subseteq U$.
>> - $I \subseteq U$, because $U$ contains every element of $C$, and all of them contain $I$.
>> - $U \neq R$. An ideal is all of $R$ exactly when it contains $1$. If $1 \in U$, then $1 \in J$ for some $J \in C$, and $J=R$, which can't be. Hence $1 \notin U$.
>>
>> So $U$ is an upper bound of $C$ in $A$. By Zorn's lemma, $A$ has a maximal element $M$. If $J$ is an ideal with $M \subseteq J \neq R$, then $I \subseteq J$, so $J \in A$, and since $M$ is maximal in $A$, $J=M$. Hence $M$ is a maximal ideal of $R$. The last sentence follows by taking $I=\{0\}$, which is different from $R$ because $1 \neq 0$.

The step that uses $1$ is essential: if we required $U$ not to contain some arbitrary element, the union could contain it without any ideal in the chain containing it. For $1$ that doesn't happen, because being the whole ring depends on a single element.

## Every vector space has a basis

In [[Vector Spaces over a Field]] we saw that from a finite spanning set we get a basis. But a space such as $\mathbb{R}$ over $\mathbb{Q}$ has no finite spanning set, not even a countable one: the linear combinations with rational coefficients of countably many vectors form a countable set, and $\mathbb{R}$ is not countable, as we saw in [[Transcendental Numbers]]. Zorn's lemma gives a basis anyway.

>[!general] Existence of bases
>>[!teorema] Theorem
>> Every vector space $V$ over a field $K$ has a basis. Moreover, every linearly independent set $S \subseteq V$ is contained in a basis.
>
>>[!demostracion] Proof
>> Let $A$ be the set of linearly independent subsets of $V$ that contain $S$, ordered by $\subseteq$. It is not empty, because $S \in A$.
>>
>> Let $C$ be a nonempty chain in $A$ and let $U$ be its union. It contains $S$. To see that it is linearly independent, take a combination $a_1v_1+\cdots+a_nv_n=0$ with $v_1,\dots,v_n \in U$ distinct. Each $v_i$ is in some $L_i \in C$, and since $C$ is a chain, among $L_1,\dots,L_n$ there is one that contains all the others, by the last exercise in [[Maximal Elements and Chains]]. That set is linearly independent, so all the $a_i$ are $0$. Hence $U \in A$ is an upper bound of $C$.
>>
>> By Zorn's lemma, $A$ has a maximal element $B$. Let's see that $B$ spans $V$. If there were a $v \in V$ that is not a linear combination of elements of $B$, the set $B \cup \{v\}$ would be linearly independent: in a combination $a\,v+\sum a_i b_i=0$, if $a \neq 0$, solving gives $v=-a^{-1}\sum a_i b_i$, which can't be, so $a=0$, and then all the $a_i$ are $0$ because $B$ is linearly independent. That contradicts $B$ being maximal. Hence $B$ is a basis that contains $S$. For the first sentence, just take $S=\emptyset$.

This theorem says that $\mathbb{R}$ has a basis as a vector space over $\mathbb{Q}$, which is called a **Hamel basis**. But nobody can write one down: Zorn's lemma says that it exists without giving any way of constructing it. This is typical of the results that depend on the axiom of choice.

## Exercises

>[!ejercicio] Exercise
> In the proof of the **existence of maximal ideals**, what goes wrong if we take the set of all ideals that contain $I$, including $R$?
>>[!demostracion]- Solution
>> That set has $R$ as its maximum, so Zorn's lemma gives a maximal element, but it may be $R$ itself, which is not a maximal ideal. The condition $J \neq R$ is what makes the maximal element we find useful, and it is exactly the one that has to be checked for the union.

>[!ejercicio] Exercise
> Prove that in a commutative ring $R$, an element $a$ is not a unit if and only if it is in some maximal ideal.
>>[!demostracion]- Solution
>> If $a$ is a unit and were in an ideal $M$, then $1=a^{-1}a \in M$, so $M=R$, and $M$ is not maximal. If $a$ is not a unit, the ideal $\langle a \rangle=\{ra : r \in R\}$ does not contain $1$, because $ra=1$ would make $a$ a unit. By the **existence of maximal ideals**, it is contained in a maximal ideal, which contains $a$.

>[!ejercicio] Exercise
> Prove that every spanning set $G$ of a vector space $V$ contains a basis.
>>[!demostracion]- Solution
>> Let $A$ be the set of linearly independent subsets of $G$, ordered by $\subseteq$. It contains $\emptyset$, and the union of a chain is in $A$ by the same argument as in the **existence of bases**. By Zorn's lemma, there is a maximal $B \subseteq G$. Every $g \in G$ is a linear combination of $B$, because otherwise $B \cup \{g\}$ would be linearly independent, as in the proof. So the elements of $B$ span those of $G$, and since $G$ spans $V$, so does $B$. Hence $B$ is a basis.

>[!ejercicio] Exercise
> Let $A$ be the set of finite subsets of $\mathbb{N}$, ordered by $\subseteq$. Does it have maximal elements? Which hypothesis of Zorn's lemma fails?
>>[!demostracion]- Solution
>> It has no maximal elements: we can add to a finite subset $F$ a natural number that is not in $F$, and it is still finite. What fails is that every chain has an upper bound: the chain $\{0\} \subseteq \{0,1\} \subseteq \{0,1,2\} \subseteq \cdots$ would have as an upper bound a finite set containing all the natural numbers, which does not exist.
