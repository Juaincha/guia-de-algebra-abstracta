---
description: "The maximal, minimal, maximum and minimum elements of a partial order, why a maximal element need not be a maximum, upper bounds and chains, and the proof that every nonempty finite order has a maximal element."
---
In [[Order Relations]] we saw that in a partial order there can be elements that are not comparable. That changes what "being on top of everything" means. In the real numbers, the largest element of a set is greater than all the others. In a partial order, an element can have nothing above it and still not be greater than everything, because there are elements it is not comparable with. In this article we look at those two ideas, maximal and maximum, and at chains, which are the parts of an order where everything is comparable.

Throughout the article, $(A,\preceq)$ is a set with a partial order, and $a \prec b$ means $a \preceq b$ and $a \neq b$.

## Maximal and maximum

>[!definicion] Definition
> Let $a \in A$.
> 1. $a$ is **maximal** if there is no $b \in A$ with $a \prec b$. That is, nothing is strictly above $a$.
> 2. $a$ is a **maximum** if $b \preceq a$ for all $b \in A$. That is, $a$ is above everything.
>
> **Minimal** and **minimum** are defined in the same way, turning the order upside down.

A maximum is always maximal: if $a$ is a maximum and $a \preceq b$, then also $b \preceq a$, and by antisymmetry $b=a$. But a maximal element need not be a maximum. The simplest example is in the figure.

![[relaciones-maximales.svg|Two Hasse diagrams. On the left, the numbers 1, 2, 3, 4 and 6 ordered by divides, with 1 at the bottom, 2 and 3 in the middle, and 4 and 6 at the top, highlighted as maximal. On the right, the same diagram with the path 1, 2, 4 highlighted as a chain|560]]

*On the left, $\{1,2,3,4,6\}$ ordered by $\mid$. $4$ and $6$ are maximal, because no other number in the set is a multiple of them, but neither is a maximum, because $4 \nmid 6$ and $6 \nmid 4$. On the right, the chain $1 \mid 2 \mid 4$.*

In that example, $1$ is a minimum, because it divides all of them, and therefore it is the only minimal element. On the other hand, there are two maximal elements and no maximum.

>[!general] The maximum is unique
>>[!teorema] Theorem
>> If $A$ has a maximum, it is unique, and it is the only maximal element.
>
>>[!demostracion] Proof
>> Let $a$ be a maximum and let $c$ be maximal. Since $a$ is a maximum, $c \preceq a$. Since $c$ is maximal, we can't have $c \prec a$, so $c=a$. Since every maximum is maximal, any other maximum is equal to $a$.

**More examples.**
- In $(\mathbb{N},\leq)$, $0$ is a minimum and there are no maximal elements: above each $n$ there is $n+1$.
- In the subsets of $X$ ordered by $\subseteq$, $X$ is a maximum and $\emptyset$ is a minimum. But if we keep only the **proper** subsets, that is, those different from $X$, the maximal elements are the sets $X \setminus \{x\}$, one for each $x \in X$, and if $X$ has at least two elements, there is no maximum.
- In $\{2,3,4,5,\dots\}$ ordered by $\mid$, the minimal elements are the prime numbers: a number is minimal exactly when it has no divisors in the set other than itself.

## A finite set always has maximal elements

>[!general] Finite orders have maximal elements
>>[!teorema] Theorem
>> If $A$ is finite and nonempty, it has at least one maximal element. Moreover, for every $a \in A$ there is a maximal $m$ with $a \preceq m$.
>
>>[!demostracion] Proof
>> Let $a_0=a$. If $a_0$ is maximal, we are done. If not, there is an $a_1$ with $a_0 \prec a_1$. If $a_1$ is maximal, we are done, and if not, there is an $a_2$ with $a_1 \prec a_2$, and so on.
>>
>> Since $\prec$ is transitive, by **partial order and strict order** in [[Order Relations]], from $a_0 \prec a_1 \prec a_2 \prec \cdots$ we get $a_i \prec a_j$ for all $i<j$. In particular, the $a_i$ are all distinct: if $a_i=a_j$ with $i<j$, we would have $a_i \prec a_j=a_i$, that is, $a_i \prec a_i$, which contradicts the irreflexivity of $\prec$. If $A$ has $n$ elements, among $a_0,a_1,\dots,a_n$ there would be $n+1$ distinct elements of $A$, which is impossible. Hence the process ends earlier, at some maximal $a_k$ with $k<n$, and $a=a_0 \preceq a_k$.

In $\mathbb{N}$ the same process never ends: $0 < 1 < 2 < \cdots$ goes up forever. When the set is infinite, finding a maximal element requires another tool, which is [[Zorn's Lemma]].

## Upper bounds

>[!definicion] Definition
> Let $S \subseteq A$. An element $c \in A$ is an **upper bound** of $S$ if $s \preceq c$ for all $s \in S$.

The upper bound need not be in $S$. For example:
- In $(\mathbb{R},\leq)$, the interval $(0,1)$ has as upper bounds $1$, $2$, and every number greater than or equal to $1$. None of them is in the interval.
- In $\{1,2,3,4,6\}$ ordered by $\mid$, the set $\{2,3\}$ has $6$ as an upper bound, and $\{4,6\}$ has none, because the set contains no common multiple of $4$ and $6$.
- In $(\mathbb{N},\leq)$, $\mathbb{N}$ itself has no upper bound.
- In the subsets of $X$ ordered by $\subseteq$, any family of subsets has its union as an upper bound.

## Chains

>[!definicion] Definition
> A **chain** in $A$ is a subset $C \subseteq A$ in which all elements are comparable: for all $a,b \in C$, $a \preceq b$ or $b \preceq a$.

In other words, a chain is a subset on which the order is total, as in [[Order Relations]]. In a Hasse diagram, a chain is a path that always goes upward, although it may skip elements.

**Examples.**
- In the figure, $\{1,2,4\}$, $\{1,6\}$ and $\{3\}$ are chains, and $\{2,3\}$ is not.
- The empty set is a chain, because it has no pairs to compare.
- In the subsets of $\mathbb{N}$ ordered by $\subseteq$, the family $\{0\} \subseteq \{0,1\} \subseteq \{0,1,2\} \subseteq \cdots$ is an infinite chain. Its union, $\mathbb{N}$, is an upper bound.
- In the ideals of $\mathbb{Z}$ ordered by $\subseteq$, the family $16\mathbb{Z} \subseteq 8\mathbb{Z} \subseteq 4\mathbb{Z} \subseteq 2\mathbb{Z}$ is a chain.

Chains let us describe what goes wrong in $\mathbb{N}$: the chain $0<1<2<\cdots$ has no upper bound. Zorn's lemma says that this is the only thing that can go wrong.

## Exercises

>[!ejercicio] Exercise
> Draw the Hasse diagram of $\{2,3,4,5,6,8,9,10\}$ ordered by $\mid$ and find its maximal and minimal elements. Does it have a maximum or a minimum?
>>[!demostracion]- Solution
>> The minimal elements are $2$, $3$ and $5$, which have no divisors in the set apart from themselves. The maximal elements are $6$, $8$, $9$ and $10$, which don't divide any other number in the set. Since there is more than one maximal element and more than one minimal element, there is no maximum and no minimum.

>[!ejercicio] Exercise
> Prove that in a total order, a maximal element is a maximum.
>>[!demostracion]- Solution
>> Let $a$ be maximal and let $b \in A$. Since the order is total, $a \preceq b$ or $b \preceq a$. If $a \preceq b$, since $a$ is maximal, we can't have $a \prec b$, so $a=b$ and in particular $b \preceq a$. In both cases, $b \preceq a$, so $a$ is a maximum.

>[!ejercicio] Exercise
> Give an infinite partial order with exactly one maximal element that is not a maximum.
>>[!demostracion]- Solution
>> Take $A=\mathbb{N} \cup \{\star\}$, where $\star$ is a new element, with the order $\leq$ between natural numbers and $\star$ not comparable with anything except itself. No natural number is maximal, because above $n$ there is $n+1$. The element $\star$ is maximal, because nothing is above it, but it is not a maximum, because $0 \not\preceq \star$. In a finite order this can't happen: by **finite orders have maximal elements**, each element is below some maximal element, and if there is only one, everything is below it.

>[!ejercicio] Exercise
> Prove that every finite nonempty subset of a chain has a maximum.
>>[!demostracion]- Solution
>> A subset of a chain is also a chain, so its order is total. By **finite orders have maximal elements**, it has a maximal element, and by the previous exercise on total orders, that maximal element is a maximum.
