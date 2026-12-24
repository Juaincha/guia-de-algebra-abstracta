---
description: "What a partition of a set is, how it is characterized by three conditions, and why each equivalence relation corresponds to a partition."
---
## Definition

A very important concept for equivalence relations is that of a partition. It is defined as follows:

>[!definicion] Definition
>A **partition** $P$ of a set $A$ is a collection of nonempty subsets of $A$ where each element of $A$ belongs to exactly one member of $P$.

In this way, a partition subdivides $A$ into disjoint sets. For example, one partition of $A= \{a,b,c,d\}$ is $P_1=\{\{a,b\},\{c,d\} \}$. Another possible partition of $A$ is $P_2=\{\{a\},\{b\},\{c\},\{d\} \}$. One last example is $P_3 = \{\{a,b,c\},\{d\}\}$.

![[particiones-tres-ejemplos.svg|The set A with its elements a, b, c and d, and three ways of dividing it into parts, each one enclosed in a colored ellipse|520]]

*The set $A$ and three of its partitions.*

## The three conditions

We can reduce this definition, written in words, to three conditions:

>[!teorema] Theorem
>A set $P$ is a partition of a set $A$ if and only if:
>1. $\emptyset \notin P$
>2. $\bigcup\limits_{S \in P} S = A$
>3. For all $M,N \in P$, $M \neq N \implies M \cap N = \emptyset$

Point 2 means that the union of all the sets inside $P$ is equal to $A$.

![[particiones-no-ejemplos.svg|Three collections of subsets of A that are not partitions: one includes an empty set, another leaves d out, and in another two parts overlap at b|640]]

*Collections of subsets of $A=\{a,b,c,d\}$ that are **not** partitions: the first contains $\emptyset$, the second leaves $d$ out of all its members, and in the third $b$ is in two members.*

>[!demostracion] Proof
>- _Direction $\Rightarrow$_: Let $P$ be a partition of $A$. Then, since the definition says that $P$ is a collection of nonempty subsets of $A$, we get point 1. Since each element of $A$ belongs to some member of $P$, the union of all the members of $P$ includes all the elements of $A$. That is, $A \subseteq \bigcup\limits_{S \in P} S$. Since the definition requires each member $S$ of $P$ to be a subset of $A$, we get $\bigcup\limits_{S \in P} S \subseteq A$. From both relations, we get $\bigcup\limits_{S \in P} S = A$.
>
>Finally, since each element of $A$ belongs to exactly one member of $P$, there is no $a \in A$ for which there exist distinct $M,N \in P$ with $a \in M$ and $a \in N$. By the [[Quantifiers#Negating a quantifier|negation laws]], this is the same as saying that for all $a \in A$ and for all distinct $M,N \in P$ it is not the case that $a \in M$ and $a \in N$. That is, for all $a \in A$ and for all distinct $M,N \in P$ we have $a \notin M \cap N$. Since $M$ and $N$ are subsets of $A$, saying that for all $a \in A$, $a \notin M \cap N$ is equivalent to $M \cap N = \emptyset$. Hence for all $M,N \in P$, $M \neq N \implies M \cap N = \emptyset$. Therefore, if $P$ is a partition of $A$, the three properties hold.
>
>- _Direction $\Leftarrow$_: Suppose that the three properties hold. By property 2, $\bigcup\limits_{S \in P} S = A$. Let $S \in P$ and let $a \in S$. Then $a$ belongs to the union of all the members of $P$, which is equal to $A$. That is, $a \in A$. Since this applies to every $a \in S$, we have $a \in S \implies a \in A$, and by the definition of subset, $S \subseteq A$. Since $S$ was an arbitrary member of $P$, for all $S \in P$, $S \subseteq A$. Together with the first property, $\emptyset \notin P$, we recover the first part of the definition: "a collection of nonempty subsets of $A$".
>
>To recover the part "each element of $A$ belongs to exactly one member of $P$", we use property 3. It says that for all $M,N \in P$, $M \neq N \implies M \cap N = \emptyset$. In plain language, this means that two distinct members of $P$ have empty intersection, that is, they have no elements in common. Since the union of all the members of $P$ is equal to $A$, each element of $A$ is in some member of $P$. Since no two members of $P$ share elements, each element of $A$ is in exactly one member of $P$. This recovers the full definition.
>
>Having checked both directions, the definition of a partition holds if and only if the three properties hold.

## The correspondence theorem

Now comes the connection between partitions and equivalence relations. This is the correspondence theorem:

>[!teorema] Theorem
>Let $A$ be a nonempty set. Then:
>1. Every equivalence relation $\sim$ on $A$ determines a unique partition $P_{\sim}$ of $A$.
>2. Every partition $P$ of $A$ determines a unique equivalence relation $\sim_P$ on $A$.

![[particiones-correspondencia.svg|The numbers from 1 to 9 grouped according to their remainder on division by 3, first joined by lines and then enclosed in colored ellipses|620]]

*The correspondence theorem on $A=\{1,2,\dots,9\}$.*

This theorem has many layers, since we have to prove that an equivalence relation determines a partition of the same set and also prove that it is unique, and then do the same in the opposite direction. But, ingeniously, a way was found to check the uniqueness in both points at once.

>[!demostracion] Proof
> 1. Let $A$ be a nonempty set and $\sim$ an equivalence relation on it. We define the **equivalence class** of $x$ as $[x]\coloneqq \{y\in A \mid x \sim y \}$. Let $P_\sim=\{[x] \mid x \in A \}$.
>
> 1.1. For all $x \in A$, $[x] \neq \emptyset$, since, because $\sim$ is reflexive, $x \sim x$. By the definition of $[x]$, this means that $x \in [x]$, and therefore $[x]$ is not empty.
>
> 1.2. Let $x \in A$. By 1.1, $x \in [x]$, and $[x] \in P_\sim$, so $x$ belongs to the union of the members of $P_\sim$. Since this holds for all $x \in A$, $A \subseteq \bigcup\limits_{[x] \in P_\sim} [x]$. Moreover, for each $[x] \in P_\sim$, since the first condition of the set-builder notation requires $y \in A$, we have $[x] \subseteq A$. Since this applies to each $[x]$, $\bigcup\limits_{[x] \in P_\sim} [x] \subseteq A$. From both inclusions, $\bigcup\limits_{[x] \in P_\sim} [x] = A$.
>
> 1.3. Let $M,N \in P_\sim$. Then they can be written as $M=[m]$, $N=[n]$ for some $m,n \in A$. Suppose $a \in [m]$ and $a \in [n]$. Then by definition, $m \sim a$ and $n \sim a$. By symmetry and transitivity, $m \sim n$ and $n \sim m$. Now, let $k \in [n]$, that is, $n \sim k$. Since $m \sim n$, by transitivity $m \sim k$, so $k \in [m]$. Hence $[n] \subseteq [m]$ and, swapping the roles of $m$ and $n$, $[m] \subseteq [n]$. Hence $[m]=[n]$. That is, if there exists an $a \in A$ such that $a \in [m]$ and $a \in [n]$, then $[m]=[n]$. By the contrapositive, if $[m] \neq [n]$, then there is no $a \in A$ such that $a \in [m]$ and $a \in [n]$. That is, $[m] \cap [n] = \emptyset$. Substituting $M$ and $N$: for all $M,N \in P_\sim$, $M \neq N \implies M \cap N = \emptyset$.
>
> With the three conditions checked, $P_\sim$ is a partition.
>
> 2. Let $A$ be a nonempty set and $P$ a partition of it. We define: for all $x,y \in A$, $x\sim_P y \iff$ there exists an $A_i \in P$ such that $x \in A_i, y \in A_i$.
>
> 2.1. Since $P$ is a partition, for all $x \in A$ there exists an $A_i \in P$ such that $x \in A_i$. By idempotence, $x \in A_i$ and $x \in A_i$. By the definition of the relation, $x\sim_P x$.
>
> 2.2. Let $x,y \in A$. Suppose that $x\sim_P y$. Then there exists an $A_i \in P$ such that $x \in A_i$, $y \in A_i$. By commutativity, $y \in A_i$, $x \in A_i$. By the definition of the relation, $y\sim_P x$. Hence $x\sim_P y \implies  y\sim_P x$.
>
> 2.3. Let $x,y,z \in A$. Suppose that $x\sim_P y$ and $y\sim_P z$. Then there exist $A_i,A_j \in P$ such that $(x\in A_i, y\in A_i)$ and $(y\in A_j, z\in A_j)$. Since $P$ is a partition, each $k\in A$ belongs to exactly one $A_l \in P$. Since $y\in A_i, y\in A_j$, we have $A_i = A_j$. Let's call $A_i=A_j=N$. Then $(x\in N, y\in N)$ and $(y\in N, z\in N)$, which is equivalent to $x,y,z \in N$. This implies $x \in N$, $z\in N$. By the definition of the relation, $x\sim_P z$. Hence $(x\sim_P y, y\sim_P z) \implies x\sim_P z$.
>
> With the three conditions checked, $\sim_P$ is an equivalence relation.
>
>> Now comes the ingenious part.
>
>3. Let $\mathcal{R}$ be the set of all equivalence relations on a nonempty set $A$, and $\mathcal{P}$ the set of all possible partitions of $A$. Let $f: \mathcal{R} \to \mathcal{P}$ be defined so that it assigns to each equivalence relation $\sim$ the partition $P_\sim = \{ [x] \mid x \in A\}$, so that $f(\sim)=P_\sim$. Let $g: \mathcal{P} \to \mathcal{R}$ be defined so that it assigns to each partition $P$ the relation $\sim_P$, where $x \sim_P y \iff$ there exists an $A_i \in P$ such that $x \in A_i, y \in A_i$, so that $g(P)=\sim_P$. In point 1 we proved that $f(\sim)$ is indeed a partition, and in point 2, that $g(P)$ is indeed an equivalence relation. That is, $f$ and $g$ are well defined. Now:
>
> Let's consider $g \circ f(\sim)$. First, $f(\sim) = \{[x] \mid x \in A\} = P_\sim$. Now, $g \circ f(\sim) = g(P_\sim)$, which establishes that $x \sim_{P_\sim} y \iff$ there exists an $A_i \in P_\sim$ such that $x \in A_i, y \in A_i$. Suppose that $x \sim_{P_\sim} y$, that is, that there exists an $A_i \in P_\sim$ such that $x \in A_i, y \in A_i$. We know that for all $x \in A$, $x \in [x]$. Since $P_\sim$ is a partition, $x$ belongs to exactly one set in $P_\sim$. Given that $x \in A_i$ and $x \in [x]$, we have $A_i = [x]$. Hence $y \in [x]$. By the definition of equivalence class, $y \in [x] \iff x \sim y$. Therefore, $x \sim_{P_\sim} y \implies x \sim y$. Conversely, if $x \sim y$, then $y \in [x]$. Since also $x \in [x]$ and $[x] \in P_\sim$, by definition $x \sim_{P_\sim} y$. Hence $x \sim y \implies x \sim_{P_\sim} y$. By double implication, $x \sim_{P_\sim} y \iff x \sim y$. That is, $g \circ f(\sim) = \, \sim$.
>
> Now let's consider $f \circ g(P)$. We have $g(P)= \: \sim_P$, where $x \sim_P y \iff$ there exists an $A_i \in P$ such that $x \in A_i, y \in A_i$. Then $f(\sim_P)=\{[x]_{\sim_P} \mid x \in A\}$, where $[x]_{\sim_P} = \{y \in A \mid x \sim_P y \}$. Since $P$ is a partition, $x$ belongs to exactly one member of $P$, which we will call $A_x$. Then $x \sim_P y \iff y \in A_x$ (by the uniqueness of $A_x$), so $[x]_{\sim_P} = \{y \in A \mid y \in A_x\} = A_x$. Hence $f(\sim_P)=\{A_x \mid x \in A\}$. This set is exactly $P$: each $A_x$ is a member of $P$ and, since each member of $P$ is nonempty, it contains some $x$ and is equal to $A_x$. Therefore, $f \circ g(P)=P$.
>
> Since $g \circ f(\sim) = \, \sim$ for every $\sim \in \mathcal{R}$ and $f \circ g(P)=P$ for every $P \in \mathcal{P}$, $f$ is a bijection between $\mathcal{R}$ and $\mathcal{P}$, with inverse $g$. That is, there is a one-to-one correspondence between equivalence relations and partitions. Therefore, each equivalence relation determines a unique partition and each partition determines a unique equivalence relation.

## Equivalence classes

With this intuition, we can talk about the equivalence relation determined by a partition, or the partition determined by an equivalence relation. In the previous proof, we defined the concept of an **equivalence class**. Since we proved that the set of all equivalence classes of $A$ defines the partition of $A$ determined by a given equivalence relation, we can now state:

>[!definicion] Definition
>Let $A$ be a nonempty set, $\sim$ an equivalence relation on $A$ and $x \in A$. The equivalence class $[x]$ of $x$ is the member of the partition $P_\sim$ determined by $\sim$ that contains $x$. That is:
>
> $[x]\coloneqq \{y\in A \mid x \sim y \}$, so that $P_\sim=\{[x] \mid x \in A \}$.

To make this concrete, we can think about the equivalence relation $\equiv \pmod{5}$. Since $0 \equiv 5 \pmod{5}$, $0 \equiv 10 \pmod{5}$, $0 \equiv 15 \pmod{5}$, etc., we can establish: $[0]= \{\dots,-10,-5,0,5,10,15,\dots\}$. Moreover, $0 \equiv 5k \pmod{5}$, $1 \equiv 5k+1 \pmod{5}$, $2 \equiv 5k+2 \pmod{5}$, $3 \equiv 5k+3 \pmod{5}$ and $4 \equiv 5k+4 \pmod{5}$ for all $k\in \mathbb{Z}$, and every integer can be written in one of these five forms. Hence every integer belongs to $[0],[1],[2],[3]$ or $[4]$. From this we conclude that the partition determined by $\equiv \pmod{5}$ is $\{ [0],[1],[2],[3],[4] \}$.

## Quotient set

>[!definicion] Definition
> Let $A$ be a nonempty set and $\sim$ an equivalence relation on it. The quotient set $A/\sim$ is given by: $A/\sim \ \coloneqq \{ [x] \mid x \in A \}$

That is, $A/\sim$ is the partition of $A$ given by $\sim$. In the previous example, $\mathbb{Z} /\equiv_5 \ = \{ [0],[1],[2],[3],[4] \}$, where $\equiv_n$ means $\equiv \pmod{n}$.

![[particiones-modulo-5.svg|The integers separated into five colored classes according to their remainder on division by 5, all inside an ellipse that represents the integers|420]]

*The quotient set $\mathbb{Z}/\equiv_5\ = \{[0],[1],[2],[3],[4]\}$.*
