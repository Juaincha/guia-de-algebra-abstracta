---
description: "Sets and their basic operations: membership, subsets, equality by double inclusion, union, intersection, difference and complement, De Morgan's laws for sets, the Cartesian product and the power set."
---
The whole guide talks about sets: a group is a set with an operation, a relation is a subset of a product, an ideal is a subset of a ring. In this article we gather the basic vocabulary of sets and the operations between them, and we see that their rules are the same as those of the logic in [[Basic Theorems of Logic]].

## Sets and membership

A **set** is a collection of objects, called its **elements**. If $a$ is an element of $A$, we write $a \in A$, and if not, $a \notin A$. A set is determined by its elements: order and repetitions don't matter, so $\{1,2,3\}=\{3,1,2\}=\{1,1,2,3\}$.

There are two ways of describing a set: by listing its elements, as in $\{1,2,3\}$, or by giving a property, as in $\{n \in \mathbb{Z} : n \text{ is even}\}$, which is read "the integers $n$ such that $n$ is even". The **empty set** $\emptyset$ has no elements.

>[!definicion] Definition
> $A$ is a **subset** of $B$, written $A \subseteq B$, if every element of $A$ is an element of $B$: for all $x$, $x \in A \Rightarrow x \in B$.

The empty set is a subset of every set, because the implication $x \in \emptyset \Rightarrow x \in B$ is true for all $x$, since its hypothesis is false. And every set is a subset of itself.

>[!general] Double inclusion
>>[!teorema] Theorem
>> $A=B$ if and only if $A \subseteq B$ and $B \subseteq A$.
>
>>[!demostracion] Proof
>> Two sets are equal if they have the same elements, that is, if for all $x$, $x \in A \Leftrightarrow x \in B$. By **equivalence is double implication** from [[Basic Theorems of Logic]], that is the same as $x \in A \Rightarrow x \in B$ and $x \in B \Rightarrow x \in A$ for all $x$, which are the two inclusions.

Almost every equality of sets in the guide is proved this way: we prove each inclusion separately, taking an element of one side and seeing that it is in the other.

## Operations

>[!definicion] Definition
> Let $A$ and $B$ be subsets of a set $X$.
> 1. The **union** is $A \cup B=\{x : x \in A \text{ or } x \in B\}$.
> 2. The **intersection** is $A \cap B=\{x : x \in A \text{ and } x \in B\}$.
> 3. The **difference** is $A \setminus B=\{x : x \in A \text{ and } x \notin B\}$.
> 4. The **complement** of $A$ in $X$ is $A^c=X \setminus A$.
>
> If $A \cap B=\emptyset$, we say that $A$ and $B$ are **disjoint**.

![[relaciones-conjuntos-venn.svg|Four Venn diagrams with two circles A and B inside a rectangle X. In the first the union is shaded, in the second the intersection, in the third the part of A outside B, and in the fourth everything outside A|640]]

*The union, the intersection, the difference and the complement, shaded in orange.*

Each operation corresponds to a connective: union to "or", intersection to "and", and complement to "not". That is why the rules of logic translate into rules for sets.

>[!general] De Morgan's Laws for sets
>>[!teorema] Theorem
>> For $A,B \subseteq X$,
>> $$
>> (A \cup B)^c=A^c \cap B^c, \qquad (A \cap B)^c=A^c \cup B^c.
>> $$
>
>>[!demostracion] Proof
>> For $x \in X$, $x \in (A \cup B)^c$ means $\neg(x \in A \lor x \in B)$, which by **De Morgan's laws** from [[Basic Theorems of Logic]] is the same as $\neg(x \in A) \land \neg(x \in B)$, that is, $x \in A^c \cap B^c$. The second one is the same, with the other De Morgan law.

In the same way, union and intersection are commutative and associative, each one distributes over the other, and $(A^c)^c=A$. In [[Boolean Algebra]] we see that this is no coincidence: the subsets of $X$ form a Boolean algebra, with the same laws as propositions.

## Cartesian product

>[!definicion] Definition
> The **Cartesian product** of $A$ and $B$ is the set of ordered pairs
> $$
> A \times B=\{(a,b) : a \in A,\ b \in B\}.
> $$

In an ordered pair the order does matter: $(1,2) \neq (2,1)$. If $A$ has $m$ elements and $B$ has $n$, the product has $mn$, because there are $m$ choices for the first coordinate and $n$ for the second. The plane $\mathbb{R}^2=\mathbb{R} \times \mathbb{R}$ is the best-known example. A relation on $A$, as in [[Relations/index|Relations]], is a subset of $A \times A$.

## The power set

>[!definicion] Definition
> The **power set** of $X$ is the set of all its subsets, $\mathcal{P}(X)=\{A : A \subseteq X\}$.

For example, $\mathcal{P}(\{a,b\})=\{\emptyset,\{a\},\{b\},\{a,b\}\}$.

Here it is important not to confuse $\in$ with $\subseteq$. The symbol $\in$ relates an element to a set, and $\subseteq$ relates two sets. With $X=\{a,b\}$:

- $a \in X$, but $a \not\subseteq X$, because $a$ is not a set of elements of $X$.
- $\{a\} \subseteq X$, but $\{a\} \notin X$, because the elements of $X$ are $a$ and $b$, not $\{a\}$.
- $\{a\} \in \mathcal{P}(X)$, because the elements of $\mathcal{P}(X)$ are precisely the subsets of $X$. In general, $A \in \mathcal{P}(X)$ is another way of writing $A \subseteq X$.
- $\emptyset \subseteq X$, as we saw, but $\emptyset \notin X$. And $\emptyset$ is not the same as $\{\emptyset\}$: the first has no elements, and the second has one, which is the empty set. An empty box is not the same as a box that contains an empty box.

>[!general] Number of subsets
>>[!teorema] Theorem
>> If $X$ has $n$ elements, $\mathcal{P}(X)$ has $2^n$ elements.
>
>>[!demostracion] Proof
>> To build a subset, we decide for each of the $n$ elements whether or not it is in. These are $n$ decisions with two options each, so there are $2^n$ ways, and each one gives a different subset.

For an infinite set such as $\mathbb{N}$, the power set is "larger" than $\mathbb{N}$, as we see in [[Countable Sets]].

## Exercises

>[!ejercicio] Exercise
> Prove that $A \cap (B \cup C)=(A \cap B) \cup (A \cap C)$ by double inclusion.
>>[!demostracion]- Solution
>> If $x \in A \cap (B \cup C)$, then $x \in A$ and $x$ is in $B$ or in $C$. In the first case $x \in A \cap B$, and in the second $x \in A \cap C$, so $x$ is in the union. Conversely, if $x \in A \cap B$, then $x \in A$ and $x \in B \subseteq B \cup C$, and the same if $x \in A \cap C$. In both cases $x \in A \cap (B \cup C)$.

>[!ejercicio] Exercise
> Prove that $A \subseteq B$ if and only if $A \cap B=A$, and if and only if $A \cup B=B$.
>>[!demostracion]- Solution
>> If $A \subseteq B$, every element of $A$ is in $B$, so $A \cap B=A$. If $A \cap B=A$, every element of $A$ is in $A \cap B \subseteq B$. In the same way, if $A \subseteq B$, adding $A$ to $B$ adds nothing, so $A \cup B=B$, and if $A \cup B=B$, then $A \subseteq A \cup B=B$.

>[!ejercicio] Exercise
> How many elements does $\{1,2\} \times \{a,b,c\}$ have? Write them out. Is it equal to $\{a,b,c\} \times \{1,2\}$?
>>[!demostracion]- Solution
>> It has $2·3=6$ elements: $(1,a),(1,b),(1,c),(2,a),(2,b),(2,c)$. It is not equal to $\{a,b,c\} \times \{1,2\}$, whose elements are pairs such as $(a,1)$, with the letter first, even though both have $6$ elements.
