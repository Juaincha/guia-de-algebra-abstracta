---
description: "Tolerance relations, which are reflexive and symmetric but not necessarily transitive, their blocks, which cover the set but may overlap, and how to obtain an equivalence relation from them."
---
An [[Equivalence Relations|equivalence relation]] is reflexive, symmetric and transitive. Many everyday relations satisfy the first two properties but not the third. For example, "being less than a meter apart": $x$ is less than a meter from itself, and if $x$ is less than a meter from $y$, then $y$ is also less than a meter from $x$. But if $x$ is $0.8$ meters from $y$ and $y$ is $0.8$ meters from $z$, $x$ and $z$ may be $1.6$ meters apart. The same happens with two colors so similar that the eye can't tell them apart: comparing each one with the next on a gray scale, every step looks the same, but the first and the last are very different. These relations are called tolerance relations. Throughout the article, $A$ is a nonempty set.

## Definition

>[!definicion] Definition
> A **tolerance relation** on $A$ is a binary relation $\sim$ that satisfies:
> 1. For all $a \in A$, $a \sim a$. That is, it is **reflexive**.
> 2. For all $a,b \in A$, $a \sim b \implies b \sim a$. That is, it is **symmetric**.

Every equivalence relation is a tolerance relation, but not the other way around, because transitivity is not required.

## Examples

**Nearby numbers.** On $\mathbb{R}$, let $x \sim y$ if $|x-y| \leq 1$. It is reflexive, because $|x-x|=0 \leq 1$, and symmetric, because $|x-y|=|y-x|$. It is not transitive: $0 \sim 1$ and $1 \sim 2$, but $|0-2|=2>1$, so $0 \not\sim 2$.

**Words with a letter in common.** On a set of words, let $p \sim q$ if $p$ and $q$ have at least one letter in common. Every word shares letters with itself, and sharing a letter is symmetric. But "sun" and "moon" share the "n", "moon" and "map" share the "m", and "sun" and "map" share none.

**Sets that intersect.** On the collection of nonempty subsets of a set $X$, let $S \sim T$ if $S \cap T \neq \emptyset$. It is reflexive, because $S \cap S=S \neq \emptyset$, and symmetric, because $S \cap T=T \cap S$. It is not transitive in general: if $X=\{1,2,3\}$, then $\{1\} \sim \{1,2\}$ and $\{1,2\} \sim \{2\}$, but $\{1\} \cap \{2\}=\emptyset$.

## Representation with graphs

Since a tolerance is symmetric, there is no need to draw arrows as in [[Relations/index|Relations]]: it is enough to join related elements with a line. Since it is reflexive, every element is related to itself, and those loops are omitted. The drawing that remains is a **graph**: points joined by lines.

![[relaciones-de-tolerancia-bloques.svg|Five points a, b, c, d and e joined by lines: a, b and c form a triangle inside a blue circle, c and d are joined inside a green ellipse, and d and e inside an orange ellipse|560]]

*A tolerance on $\{a,b,c,d,e\}$, where two elements are related if there is a line between them. Its blocks are $\{a,b,c\}$, $\{c,d\}$ and $\{d,e\}$. Unlike equivalence classes, they overlap: $c$ is in two blocks and so is $d$.*

In the figure, $a \sim c$ and $c \sim d$, but $a \not\sim d$, so the relation is not transitive.

## Blocks

In an equivalence relation, the classes group together elements that are all related to one another. For a tolerance, the analogue is blocks.

>[!definicion] Definition
> Let $\sim$ be a tolerance relation on $A$. A **block** of $\sim$ is a nonempty subset $B \subseteq A$ such that:
> 1. For all $x,y \in B$, $x \sim y$.
> 2. No set that strictly contains $B$ satisfies the previous condition.
>
> That is, a block is a set of elements that are all related to one another, to which no other element can be added without losing that property.

In the figure, $\{a,b\}$ satisfies the first condition but is not a block, because $c$ can be added to it. On the other hand, $\{a,b,c\}$ is a block, because $d$ and $e$ are not related to $a$.

>[!general] Every element is in some block
>>[!teorema] Theorem
>> Let $\sim$ be a tolerance relation on a finite set $A$, and let $C \subseteq A$ be nonempty such that $x \sim y$ for all $x,y \in C$. Then there exists a block $B$ with $C \subseteq B$. In particular, every $a \in A$ is in some block.
>
>>[!demostracion] Proof
>> Consider the family of all subsets $S \subseteq A$ that contain $C$ and whose elements are all related to one another. It is not empty, because $C$ is in it, and since $A$ is finite, it has a member $B$ with the largest possible number of elements. Let's see that $B$ is a block. It satisfies the first condition because it is in the family. If a set $B'$ strictly contained $B$ and satisfied the first condition, since $C \subseteq B \subseteq B'$, $B'$ would be in the family and would have more elements than $B$, which is a contradiction. Hence $B$ is a block that contains $C$. For the second part, let $a \in A$. By reflexivity, $C=\{a\}$ satisfies the hypothesis, so $a$ is in some block.

So the blocks cover all of $A$, just like equivalence classes. The difference is that they can overlap. The next theorem says that the overlap is exactly what is lost by not requiring transitivity.

>[!general] Tolerances that are equivalences
>>[!teorema] Theorem
>> Let $\sim$ be a tolerance relation on a finite set $A$. Then $\sim$ is an equivalence relation if and only if its blocks are pairwise disjoint. In that case, the blocks are the equivalence classes.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: Suppose that $\sim$ is an equivalence relation. Let $a \in A$ and let $[a]$ be its class. Two elements $x,y \in [a]$ satisfy $x \sim a$ and $a \sim y$, so, by transitivity, $x \sim y$. Hence the elements of $[a]$ are all related to one another. Moreover, if $z$ is related to all the elements of $[a]$, in particular $z \sim a$, so $z \in [a]$. Hence no element can be added to $[a]$, and $[a]$ is a block. Conversely, if $B$ is a block that contains $a$, all its elements are related to $a$, so $B \subseteq [a]$, and since $B$ is a block and $[a]$ satisfies the first condition, $B=[a]$. Hence the blocks are the equivalence classes, which by what we saw in [[Partitions]] are pairwise disjoint.
>> - _Direction $\Leftarrow$_: Suppose that the blocks are pairwise disjoint. Let $a,b,c \in A$ with $a \sim b$ and $b \sim c$. By symmetry and reflexivity, all the elements of $\{a,b\}$ are related to one another, so, by the previous theorem, it is contained in a block $B_1$. In the same way, $\{b,c\}$ is contained in a block $B_2$. Since $b \in B_1 \cap B_2$ and the blocks are disjoint, $B_1=B_2$. Hence $a$ and $c$ are in the same block, so $a \sim c$. Therefore $\sim$ is transitive, and it is an equivalence relation.

## From a tolerance to an equivalence

Even if a tolerance is not transitive, we can obtain an equivalence relation from it by adding everything that transitivity requires.

>[!definicion] Definition
> Let $\sim$ be a tolerance relation on $A$. We say that $a \approx b$ if there exists a chain of elements $a=x_0,x_1,\dots,x_k=b$, with $k \geq 0$, such that $x_{i-1} \sim x_i$ for all $i$ between $1$ and $k$. The relation $\approx$ is called the **transitive closure** of $\sim$.

>[!general] The transitive closure is an equivalence
>>[!teorema] Theorem
>> Let $\sim$ be a tolerance relation on $A$. Then $\approx$ is an equivalence relation, and if $a \sim b$ then $a \approx b$. Moreover, if $\sim'$ is any equivalence relation on $A$ such that $a \sim b$ implies $a \sim' b$, then $a \approx b$ implies $a \sim' b$.
>
>>[!demostracion] Proof
>> Let $a,b,c \in A$.
>> 1. **Reflexivity:** the chain $a=x_0$, with $k=0$, shows that $a \approx a$.
>> 2. **Symmetry:** if $a=x_0 \sim x_1 \sim \dots \sim x_k=b$, by the symmetry of $\sim$, the chain traversed backwards, $b=x_k \sim \dots \sim x_0=a$, shows that $b \approx a$.
>> 3. **Transitivity:** if there is a chain from $a$ to $b$ and another from $b$ to $c$, putting them together gives a chain from $a$ to $c$, so $a \approx c$.
>>
>> If $a \sim b$, the chain $a=x_0 \sim x_1=b$ shows that $a \approx b$. Finally, let $\sim'$ be as in the statement and let $a=x_0 \sim x_1 \sim \dots \sim x_k=b$. Each step satisfies $x_{i-1} \sim' x_i$, and by the transitivity of $\sim'$, applied $k-1$ times, $a \sim' b$.

That is, $\approx$ is the smallest equivalence relation that contains $\sim$. In the graph, its classes are the pieces of the drawing that are not joined to each other, which are called **connected components**. In the figure, all the points are joined by some path of lines, so $\approx$ has a single class: $\{a,b,c,d,e\}$.

## Exercises

>[!ejercicio] Exercise
> On $A=\{0,1,2,3\}$, let $x \sim y$ if $|x-y| \leq 1$. Find the blocks of $\sim$ and the classes of its transitive closure.
>>[!demostracion]- Solution
>> The related pairs of distinct elements are $0 \sim 1$, $1 \sim 2$ and $2 \sim 3$. No set of three elements has all its elements related, because among three distinct integers of $A$ there are two that differ by at least $2$. Hence the blocks are $\{0,1\}$, $\{1,2\}$ and $\{2,3\}$. Since the chain $0 \sim 1 \sim 2 \sim 3$ joins all the elements, the transitive closure has a single class, $A$.

>[!ejercicio] Exercise
> How many tolerance relations are there on a set of $n$ elements?
>>[!demostracion]- Solution
>> A relation on $A$ is a set of pairs $(a,b)$. By reflexivity, all the pairs $(a,a)$ are required. By symmetry, for two distinct elements $a$ and $b$, either both pairs $(a,b)$ and $(b,a)$ are there, or neither is. Hence a tolerance is determined by choosing, for each pair $\{a,b\}$ of distinct elements, whether or not they are related. There are $\binom{n}{2}=\frac{n(n-1)}{2}$ pairs, so there are $2^{n(n-1)/2}$ tolerance relations. For example, on a set of $3$ elements there are $2^3=8$, of which only $5$ are equivalence relations, one for each partition of a set of $3$ elements.

>[!ejercicio] Exercise
> Let $\sim$ be a tolerance relation on $A$ that is also transitive. Prove, without using blocks, that it is an equivalence relation and that it coincides with its transitive closure.
>>[!demostracion]- Solution
>> By definition, a reflexive, symmetric and transitive relation is an equivalence relation. By **the transitive closure is an equivalence**, $a \sim b$ implies $a \approx b$, and since $\sim$ is an equivalence relation that contains $\sim$, $a \approx b$ implies $a \sim b$. Hence $\sim$ and $\approx$ coincide.
