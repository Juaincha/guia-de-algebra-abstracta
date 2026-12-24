---
description: "What a partial order (reflexive, antisymmetric and transitive) and a strict order are, with less than or equal, set inclusion and divisibility as examples, and how they are drawn in Hasse diagrams."
---
Order relations let us define a sense of order on a structure. Before the order relation, we don't really know what comes before what. In general, an order relation $\preceq$ is understood to relate two elements $a$ and $b$ in such a way that $a \preceq b$ means that $a$ precedes $b$, and that $b$ succeeds $a$. For example, if in a family we establish that Max was born first, Martina next and Nicolás last, and the three are siblings, then we can establish that Max precedes Martina, Martina precedes Nicolás, and Max precedes Nicolás. Symbolically, Max $\preceq$ Martina, Martina $\preceq$ Nicolás and Max $\preceq$ Nicolás. Formalizing this idea:

>[!definicion] Definition
> A **partial order** on a set $A$ is a relation $\preceq$ that satisfies:
> 1. For all $a \in A$, $a\preceq a$. This property is known as **reflexivity**.
> 2. For all $a,b \in A$, $(a \preceq b$ and $b \preceq a) \implies a=b$. This property is called **antisymmetry**.
> 3. For all $a,b,c \in A$, $(a \preceq b$ and $b \preceq c) \implies a \preceq c$. This is **transitivity**.

Compared with [[Equivalence Relations]], the only difference is in the second point: instead of symmetry, we ask for antisymmetry. Antisymmetry says that two **distinct** elements are never related in both directions: if $a \neq b$, at most one of $a \preceq b$ and $b \preceq a$ is true. This is what gives an order a direction, from bottom to top.

Careful: "antisymmetric" does not mean "not symmetric". A relation can be both at once: equality is symmetric and also antisymmetric, because $a=b$ and $b=a$ imply $a=b$. And it can be neither: on $\{1,2,3\}$, the relation with the pairs $1 \sim 2$, $2 \sim 1$ and $2 \sim 3$ is not symmetric, because $3 \sim 2$ is missing, nor antisymmetric, because $1 \sim 2$ and $2 \sim 1$ with $1 \neq 2$. The idea that the order is partial means that not all elements are necessarily comparable. Sticking with the family example, if we introduce Otto, who is not a sibling of the others because he is a dog, we cannot establish Otto $\preceq$ Max or Max $\preceq$ Otto. Even so, Otto and Max live in the same family.

## Examples

Partial orders live in many branches of mathematics. Some of the most common are the relations "less than or equal" $\leq$, "greater than or equal" $\geq$, "subset" $\subseteq$ and "divides" $\mid$. I invite you to prove that they are indeed partial order relations; the proof is below.

>[!general] Less than or equal $\leq$
>
>>[!teorema] Theorem
>>The relation less than or equal $\leq$ on $\mathbb{Z}$ is a partial order relation.
>
>>[!demostracion] Proof
>>We define $a \leq b \iff$ there exists a $k \in \mathbb{N}_0$ such that $a+k=b$.
>>
>> 1. Let $a\in \mathbb{Z}$. Then, with $k=0$, there exists a $k \in \mathbb{N}_0$ such that $a+k=a$. By definition, $a\leq a$. Therefore for all $a\in \mathbb{Z}$, $a\leq a$.
>>
>> 2. Let $a,b\in \mathbb{Z}$. Suppose that $a\leq b$ and $b\leq a$. Then there exist $k_1,k_2 \in \mathbb{N}_0$ such that $a+k_1=b$ and $b+k_2=a$. Substituting $a$ from the second equation into the first, we get $b+k_2+k_1=b$, that is, $k_1+k_2=0$. Since $k_1,k_2 \in \mathbb{N}_0$, the only way for their sum to be 0 is for $k_1=k_2=0$. Substituting $k_1=0$ in the first equation, we get $a=b$. Therefore for all $a,b\in \mathbb{Z}$, $(a\leq b$ and $b\leq a) \implies a=b$.
>>
>> 3. Let $a,b,c\in \mathbb{Z}$. Suppose that $a\leq b$ and $b\leq c$. Then there exist $k_1,k_2 \in \mathbb{N}_0$ such that $a+k_1=b$ and $b+k_2=c$. Substituting $b$ from the first equation into the second, we get $a+k_1+k_2=c$. Since $k_1,k_2 \in \mathbb{N}_0$, $k_3=k_1+k_2 \in \mathbb{N}_0$. Hence we have $a+k_3=c$ with $k_3 \in \mathbb{N}_0$. By definition, $a \leq c$. Therefore for all $a,b,c\in \mathbb{Z}$, $(a\leq b$ and $b\leq c) \implies a \leq c$.
>>
>> Since it satisfies the three defining properties, $\leq$ is a partial order relation on $\mathbb{Z}$.

>[!general] Greater than or equal $\geq$
>
>>[!ejercicio] Exercise
>>Prove that the relation greater than or equal $\geq$ on $\mathbb{Z}$ is a partial order relation.
>
>>[!demostracion]- Solution
>> We define $a \geq b \iff$ there exists a $k \in \mathbb{N}_0$ such that $b+k=a$.
>>
>> 1. Let $a\in \mathbb{Z}$. Then, with $k=0$, there exists a $k \in \mathbb{N}_0$ such that $a+k=a$. By definition, $a\geq a$. Therefore for all $a\in \mathbb{Z}$, $a\geq a$.
>>
>> 2. Let $a,b\in \mathbb{Z}$. Suppose that $a\geq b$ and $b\geq a$. Then there exist $k_1,k_2 \in \mathbb{N}_0$ such that $b+k_1=a$ and $a+k_2=b$. Substituting $b$ from the second equation into the first, we get $a+k_2+k_1=a$, that is, $k_1+k_2=0$. Since $k_1,k_2 \in \mathbb{N}_0$, the only way for their sum to be 0 is for $k_1=k_2=0$. Substituting $k_1=0$ in the first equation, we get $a=b$. Therefore for all $a,b\in \mathbb{Z}$, $(a\geq b$ and $b\geq a) \implies a=b$.
>>
>> 3. Let $a,b,c\in \mathbb{Z}$. Suppose that $a\geq b$ and $b\geq c$. Then there exist $k_1,k_2 \in \mathbb{N}_0$ such that $b+k_1=a$ and $c+k_2=b$. Substituting $b$ from the second equation into the first, we get $c+k_1+k_2=a$. Since $k_1,k_2 \in \mathbb{N}_0$, $k_3=k_1+k_2 \in \mathbb{N}_0$. Hence we have $c+k_3=a$ with $k_3 \in \mathbb{N}_0$. By definition, $a \geq c$. Therefore for all $a,b,c\in \mathbb{Z}$, $(a\geq b$ and $b\geq c) \implies a \geq c$.
>>
>> Since it satisfies the three conditions, $\geq$ is a partial order relation on $\mathbb{Z}$.

>[!general] Subset $\subseteq$
>
>>[!teorema] Theorem
>>Let $X$ be a set. The subset relation $\subseteq$ on the set $\mathcal{P}(X)$ of subsets of $X$ is a partial order relation.
>
>>[!demostracion] Proof
>> We define $P \subseteq Q \iff$ for all $x \in X$ we have $x \in P \implies x \in Q$.
>>
>>1. Let $P \in \mathcal{P}(X)$. Since for all $x \in X$ we have $x \in P \implies x \in P$, we get $P \subseteq P$. Therefore for all $P \in \mathcal{P}(X)$, $P \subseteq P$.
>>
>>2. Let $P,Q \in \mathcal{P}(X)$. Suppose that $P \subseteq Q$ and $Q \subseteq P$. Then, for all $x \in X$, $x \in P \implies x \in Q$ and $x \in Q \implies x \in P$. That is, for all $x \in X$ we have $x \in P \iff x \in Q$. Hence $P=Q$. Therefore for all $P,Q \in \mathcal{P}(X)$, $(P \subseteq Q$ and $Q \subseteq P) \implies P=Q$.
>>
>> 3. Let $P,Q,R \in \mathcal{P}(X)$. Suppose that $P \subseteq Q$ and $Q \subseteq R$. Then, for all $x \in X$, $x \in P \implies x \in Q$ and $x \in Q \implies x \in R$. By the transitivity of logical implication, for all $x \in X$, $x \in P \implies x \in R$. By definition, $P \subseteq R$. Therefore for all $P,Q,R \in \mathcal{P}(X)$, $(P \subseteq Q$ and $Q \subseteq R) \implies P \subseteq R$.
>>
>> With all three conditions in place, $\subseteq$ is a partial order relation on $\mathcal{P}(X)$.

>[!general] Divides $\mid$
>
>>[!teorema] Theorem
>>The relation divides $\mid$ on $\mathbb{N}$ is a partial order relation.
>
>>[!demostracion] Proof
>> We define $a \mid b \iff$ there exists a $k\in \mathbb{N}$ such that $b=ak$.
>>
>>1. Let $a \in \mathbb{N}$. Since $a=a·1$ and $1\in \mathbb{N}$, there exists a $k\in \mathbb{N}$ such that $a=ak$, namely $k=1$. Hence for all $a\in \mathbb{N}$, $a \mid a$.
>>
>> 2. Let $a,b \in \mathbb{N}$. Suppose that $a \mid b$ and $b \mid a$. Then by definition, there exist $k_1,k_2 \in \mathbb{N}$ such that $b=ak_1$ and $a=bk_2$. Substituting the second into the first, we get $b=bk_1k_2$. Since $b \in \mathbb{N}$, $b$ is not zero, and therefore we can divide both sides by it, getting $k_1k_2=1$, that is, $k_1=\frac{1}{k_2}$. Since $k_1 \in \mathbb{N}$, necessarily $\frac{1}{k_2} \in \mathbb{N}$. Since $k_2 \in \mathbb{N}$, the only value of $k_2$ for which the fraction is a natural number is $k_2=1$, from which we get $k_1=1$. Going back to the original equation, we get $a=b$. Thus, for all $a,b \in \mathbb{N}$, ($a \mid b$ and $b \mid a$) $\implies a=b$.
>>
>> 3. Let $a,b,c \in \mathbb{N}$. Suppose that $a \mid b$ and $b \mid c$. By definition, there exist $k_1,k_2 \in \mathbb{N}$ such that $b=ak_1$ and $c=bk_2$. Substituting the first into the second, we get $c=ak_1k_2$. Since $k_1,k_2 \in \mathbb{N}$ and the product of two natural numbers is natural, we can set $k_3=k_1k_2$ with $k_3 \in \mathbb{N}$. Thus, $c=ak_3$. By definition, $a \mid c$. Therefore for all $a,b,c \in \mathbb{N}$, ($a \mid b$ and $b \mid c$) $\implies a \mid c$.
>>
>> With all three conditions in place, $\mid$ is a partial order relation on $\mathbb{N}$.

It is important that divisibility is defined on $\mathbb{N}$ and not on $\mathbb{Z}$. On $\mathbb{Z}$, with the same definition but with $k \in \mathbb{Z}$, we have $2 \mid -2$ and $-2 \mid 2$, but $2 \neq -2$, so antisymmetry fails.

## Strict orders

On the other hand, we have strict partial order relations $\prec$. The most important difference is that $a\prec a$ does not hold. In general, all the relations mentioned above have a strict version. In the family, Max $\prec$ Martina, Martina $\prec$ Nicolás and Max $\prec$ Nicolás. But before, we could say Max $\preceq$ Max, which is false when we talk about the birth order of siblings. To solve this problem we define the strict partial order.

>[!definicion] Definition
> A **strict partial order** on a set $A$ is a relation $\prec$ that satisfies:
> 1. For all $a \in A$, $a\prec a$ is false. This property is known as **irreflexivity**.
> 2. For all $a,b,c \in A$, $(a \prec b$ and $b \prec c) \implies a \prec c$. This is **transitivity**.

>[!ejercicio] Exercise
> Prove that for all $a,b \in A$, $a \prec b \implies$ not $b \prec a$. This property is called **asymmetry**, which should not be confused with **antisymmetry**.
>>[!demostracion]- Solution
>> Let $a,b \in A$ with $a \prec b$. Now, suppose $b \prec a$. By transitivity, $a \prec a$, but by irreflexivity this is false. Since we have reached a contradiction, the second hypothesis is false assuming that the first is true. That is, for all $a,b \in A$, $a \prec b \implies$ not $b \prec a$.

We can think of $\prec$ as the same kind of relation as $<$, just as $\preceq$ is like $\leq$. This is indeed true, and the same holds for $\subset$, which here means proper subset: $P \subset Q$ if $P \subseteq Q$ and $P \neq Q$. All of these are strict partial order relations, along with $>$ and $\supset$. In fact, every partial order has an associated strict order, and vice versa:

>[!general] Partial order and strict order
>>[!teorema] Theorem
>> Let $A$ be a set. Then:
>> 1. If $\preceq$ is a partial order on $A$, the relation $\prec$ defined by $a \prec b \iff (a \preceq b$ and $a \neq b)$ is a strict partial order.
>> 2. If $\prec$ is a strict partial order on $A$, the relation $\preceq$ defined by $a \preceq b \iff (a \prec b$ or $a = b)$ is a partial order.
>
>>[!demostracion] Proof
>> 1. Let $\preceq$ be a partial order on $A$ and $\prec$ defined as in the statement.
>>
>> 1.1. Let $a \in A$. Since $a=a$, $a \neq a$ does not hold, so $a \prec a$ is false. Hence we have **irreflexivity**.
>>
>> 1.2. Let $a,b,c \in A$ with $a \prec b$ and $b \prec c$. By definition, $a \preceq b$, $a \neq b$, $b \preceq c$ and $b \neq c$. By **transitivity** of $\preceq$, $a \preceq c$. It remains to see that $a \neq c$. Suppose that $a=c$. Substituting in $b \preceq c$, we get $b \preceq a$. Since also $a \preceq b$, by **antisymmetry**, $a=b$, which contradicts $a \neq b$. Hence $a \neq c$, and by definition, $a \prec c$. Hence we have **transitivity**.
>>
>> With the two conditions checked, $\prec$ is a strict partial order.
>>
>> 2. Let $\prec$ be a strict partial order on $A$ and $\preceq$ defined as in the statement.
>>
>> 2.1. Let $a \in A$. Since $a=a$, by definition $a \preceq a$. Hence we have **reflexivity**.
>>
>> 2.2. Let $a,b \in A$ with $a \preceq b$ and $b \preceq a$. Suppose that $a \neq b$. Then, by definition, $a \prec b$ and $b \prec a$. By **transitivity** of $\prec$, $a \prec a$, which contradicts **irreflexivity**. Hence $a=b$, and we have **antisymmetry**.
>>
>> 2.3. Let $a,b,c \in A$ with $a \preceq b$ and $b \preceq c$. If $a=b$, substituting in $b \preceq c$ we get $a \preceq c$. If $b=c$, substituting in $a \preceq b$ we get $a \preceq c$. Otherwise, $a \prec b$ and $b \prec c$, and by **transitivity** of $\prec$, $a \prec c$, so $a \preceq c$. In every case, $a \preceq c$. Hence we have **transitivity**.
>>
>> With the three conditions checked, $\preceq$ is a partial order.

With this theorem, to prove that $<$ is a strict partial order, it is enough to note that $a<b \iff (a \leq b$ and $a \neq b)$ and apply point 1 to $\leq$.

## Total orders

In the family example, Otto cannot be compared with his siblings. On the other hand, two integers can always be compared. This property has a name:

>[!definicion] Definition
> A partial order $\preceq$ on a set $A$ is a **total order** if, for all $a,b \in A$, we have $a \preceq b$ or $b \preceq a$.

>[!general] Less than or equal is total
>>[!teorema] Theorem
>> The relation $\leq$ on $\mathbb{Z}$ is a total order.
>
>>[!demostracion] Proof
>> We already know that $\leq$ is a partial order. Let $a,b \in \mathbb{Z}$. Since $b-a \in \mathbb{Z}$, we have $b-a \geq 0$ or $b-a<0$. If $b-a\geq 0$, let $k=b-a \in \mathbb{N}_0$. Then $a+k=b$, and by definition, $a \leq b$. If $b-a<0$, let $k=a-b$, which is a natural number. Then $b+k=a$, and by definition, $b \leq a$. In both cases, $a \leq b$ or $b \leq a$, so $\leq$ is a total order.

On the other hand, $\subseteq$ and $\mid$ are not total orders. In $\mathcal{P}(\{a,b\})$, neither $\{a\} \subseteq \{b\}$ nor $\{b\} \subseteq \{a\}$. In $\mathbb{N}$, neither $2 \mid 3$ nor $3 \mid 2$. That is why these orders are called *partial*: some pairs of elements are simply not comparable.

## Hasse diagrams

When the set is finite, a partial order can be drawn. Just as the relations in [[Relations/index|Relations]] are represented with arrows, for orders we use **Hasse diagrams**, which take advantage of the properties of the order to draw much less:

1. Reflexivity is not drawn, because every element is related to itself.
2. Instead of arrows, we draw lines, and if $a \prec b$, $b$ is drawn higher than $a$.
3. We only join $a$ to $b$ if $a \prec b$ and there is no $c$ such that $a \prec c \prec b$. The other relations are deduced by transitivity, following the lines upward.

![[relaciones-de-orden-diagramas-de-hasse.svg|Two diagrams of nodes joined by lines: on the left the divisors of 12, from 1 at the bottom to 12 at the top, and on the right the subsets of a, b and c, from the empty set at the bottom to the whole set at the top|620]]

*On the left, the divisors of $12$ ordered by $\mid$. On the right, the subsets of $\{a,b,c\}$ ordered by $\subseteq$. For example, $2 \mid 12$ is read by going up from $2$ to $4$ or to $6$, and then to $12$.*

In the diagram of the divisors of $12$, there is no line between $2$ and $12$, even though $2 \mid 12$, because we can get there by going up through $4$ or through $6$. Moreover, $4$ and $6$ are at the same height with no line between them, which shows that they are not comparable. If an order is total, its Hasse diagram is a single vertical line, because all the elements are comparable.

## Exercises

>[!ejercicio] Exercise
> Prove that the relation less than $<$ on $\mathbb{Z}$ is a strict partial order relation.
>>[!demostracion]- Solution
>> By definition, $a<b$ means $a \leq b$ and $a \neq b$. Since $\leq$ is a partial order, by point 1 of **partial order and strict order**, $<$ is a strict partial order.

>[!ejercicio] Exercise
> Prove that the relation greater than $>$ on $\mathbb{Z}$ is a strict partial order relation.
>>[!demostracion]- Solution
>> $a>b$ means $a \geq b$ and $a \neq b$. Since $\geq$ is a partial order, by the **greater than or equal** exercise, point 1 of **partial order and strict order** says that $>$ is a strict partial order.

>[!ejercicio] Exercise
> Prove that the proper subset relation $\subset$ on $\mathcal{P}(X)$ is a strict partial order relation.
>>[!demostracion]- Solution
>> By definition, $P \subset Q$ means $P \subseteq Q$ and $P \neq Q$. Since $\subseteq$ is a partial order on $\mathcal{P}(X)$, by point 1 of **partial order and strict order**, $\subset$ is a strict partial order. Directly: never $P \subset P$, because $P=P$; and if $P \subset Q \subset R$, then $P \subseteq R$ by transitivity, and $P \neq R$, because if $P=R$, from $R \subseteq Q \subseteq R$ we would get $Q=R=P$, contradicting $P \neq Q$.

>[!ejercicio] Exercise
> Prove that the relation $\supset$ on $\mathcal{P}(X)$, where $P \supset Q$ means that $Q \subset P$, is a strict partial order relation.
>>[!demostracion]- Solution
>> Irreflexivity: $P \supset P$ would mean $P \subset P$, which is false by the previous exercise. Transitivity: if $P \supset Q$ and $Q \supset R$, then $R \subset Q$ and $Q \subset P$, and by the transitivity of $\subset$, $R \subset P$, that is, $P \supset R$. In general, reversing a strict order, reading $a \succ b$ as $b \prec a$, gives another strict order, by the same argument.

>[!ejercicio] Exercise
> Draw the Hasse diagram of the divisors of $30$ ordered by $\mid$. Does it look like any of the previous diagrams?
>>[!demostracion]- Solution
>> The divisors of $30$ are $1,2,3,5,6,10,15$ and $30$. At the bottom goes $1$. On the second level go $2$, $3$ and $5$, each one joined to $1$. On the third level go $6$, $10$ and $15$: $6$ joined to $2$ and $3$, $10$ to $2$ and $5$, and $15$ to $3$ and $5$. At the top goes $30$, joined to $6$, $10$ and $15$.
>>
>> The diagram has exactly the same shape as that of the subsets of $\{a,b,c\}$: just replace $2$ by $\{a\}$, $3$ by $\{b\}$ and $5$ by $\{c\}$, and each divisor by the set of primes that make it up. For example, $10=2·5$ corresponds to $\{a,c\}$ and $30$ corresponds to $\{a,b,c\}$. Dividing another number becomes being included in another set.
