---
description: "Boolean algebras, which have the same axioms as propositional logic, with propositions and the subsets of a set as examples, and why all the theorems of logic also hold for sets."
---
The axioms of [[Introduction to Propositional Logic]] don't say what a proposition is: they only say how $\neg$, $\land$ and $\lor$ behave. Any other object with three operations that follow the same rules will also satisfy all of the [[Basic Theorems of Logic]], without proving them again. These objects are called Boolean algebras, in honor of George Boole, who in the 19th century was the first to treat logic as an algebra. In this article we look at two examples: propositions themselves and the subsets of a set.

## Definition

>[!definicion] Definition
> A **Boolean algebra** is a set $\mathcal{B}$ with two binary operations $\lor$ and $\land$, a unary operation $\neg$ and two elements $0,1 \in \mathcal{B}$, such that for all $a,b,c \in \mathcal{B}$:
> 1. **Commutativity:** $a \lor b=b \lor a$ and $a \land b=b \land a$.
> 2. **Associativity:** $(a \lor b) \lor c=a \lor (b \lor c)$ and $(a \land b) \land c=a \land (b \land c)$.
> 3. **Distributivity:** $a \land (b \lor c)=(a \land b) \lor (a \land c)$ and $a \lor (b \land c)=(a \lor b) \land (a \lor c)$.
> 4. **Identity elements:** $a \lor 0=a$ and $a \land 1=a$.
> 5. **Complements:** $a \land \neg a=0$ and $a \lor \neg a=1$.
>
> It is denoted $(\mathcal{B},\lor,\land,\neg)$.

These are exactly the axioms of propositional logic, with $\equiv$ changed to $=$, $\mathrm{F}$ to $0$ and $\mathrm{T}$ to $1$. The proofs in [[Basic Theorems of Logic]] only use those axioms and the fact that $\equiv$ is an equivalence relation with the substitution property, and equality $=$ satisfies both. Hence:

>[!general] The theorems of logic hold in every Boolean algebra
>>[!teorema] Theorem
>> Every Boolean algebra satisfies idempotence, the complement of the constants, domination, absorption, the uniqueness of the complement, double negation and De Morgan's laws, with $\equiv$ changed to $=$, $\mathrm{F}$ to $0$ and $\mathrm{T}$ to $1$.
>
>>[!demostracion] Proof
>> Each proof in [[Basic Theorems of Logic]] is a chain of steps, and each step is an axiom, an earlier theorem, or the transitivity and substitution of $\equiv$. Making the same changes in each step gives a valid chain in $\mathcal{B}$, because the axioms of $\mathcal{B}$ are the same and equality is transitive and allows substitution. Therefore each theorem holds in $\mathcal{B}$.

This is the same idea as in [[Definitions of a Group]]: what is proved from the axioms holds for all the objects that satisfy them.

## Propositions form a Boolean algebra

Let $\mathcal{F}$ be the set of all propositions. Equivalence $\equiv$ is an [[Equivalence Relations|equivalence relation]] on $\mathcal{F}$, so we can group propositions into classes of equivalent propositions. For each $A \in \mathcal{F}$, let $[A]=\{B \in \mathcal{F} \mid B \equiv A\}$ be its class, and let $\mathcal{F}/{\equiv}=\{[A] \mid A \in \mathcal{F}\}$ be the set of classes. As we saw in [[Partitions]], two classes are either equal or disjoint, and $[A]=[B]$ if and only if $A \equiv B$.

We define the operations on the classes by operating on representatives:

$$
[A] \lor [B] \coloneqq [A \lor B], \qquad [A] \land [B] \coloneqq [A \land B], \qquad \neg[A] \coloneqq [\neg A],
$$

and we choose $0 \coloneqq [\mathrm{F}]$ and $1 \coloneqq [\mathrm{T}]$. As in [[Additive Group of Integers mod n]], we have to check that the result does not depend on the representative.

>[!general] The operations are well defined
>>[!teorema] Theorem
>> If $[A]=[A']$ and $[B]=[B']$, then $[A \lor B]=[A' \lor B']$, $[A \land B]=[A' \land B']$ and $[\neg A]=[\neg A']$.
>
>>[!demostracion] Proof
>> Since $[A]=[A']$ and $[B]=[B']$, $A \equiv A'$ and $B \equiv B'$. By the substitution property, replacing $A$ by $A'$ and then $B$ by $B'$, $A \lor B \equiv A' \lor B \equiv A' \lor B'$. Hence $[A \lor B]=[A' \lor B']$. The same goes for $\land$ and for $\neg$.

>[!general] Algebra of propositions
>>[!teorema] Theorem
>> $(\mathcal{F}/{\equiv},\lor,\land,\neg)$ is a Boolean algebra.
>
>>[!demostracion] Proof
>> Let $P=[A]$, $Q=[B]$ and $R=[C]$. Each axiom follows from the corresponding axiom of logic. For example:
>>
>> - $P \lor (Q \lor R)=[A] \lor [B \lor C]=[A \lor (B \lor C)]=[(A \lor B) \lor C]=[A \lor B] \lor [C]=(P \lor Q) \lor R$.
>> - $P \land (Q \lor R)=[A] \land [B \lor C]=[A \land (B \lor C)]=[(A \land B) \lor (A \land C)]=[A \land B] \lor [A \land C]=(P \land Q) \lor (P \land R)$.
>> - $P \lor 0=[A] \lor [\mathrm{F}]=[A \lor \mathrm{F}]=[A]=P$, and $P \land 1=[A \land \mathrm{T}]=[A]=P$.
>> - $P \land \neg P=[A] \land [\neg A]=[A \land \neg A]=[\mathrm{F}]=0$, and $P \lor \neg P=[A \lor \neg A]=[\mathrm{T}]=1$.
>>
>> In each case, the middle step is the axiom of logic, and the others are the definition of the operations. The remaining axioms are checked in the same way. Therefore $\mathcal{F}/{\equiv}$ is a Boolean algebra.

How many elements does this algebra have? It depends on what we mean by a proposition:

- If propositions are concrete statements, such as "$7$ is prime", each one is true or false, so each one is equivalent to $\mathrm{T}$ or to $\mathrm{F}$. Since $\mathrm{T} \not\equiv \mathrm{F}$, there are exactly two classes, $[\mathrm{T}]$ and $[\mathrm{F}]$, and the algebra is $\{0,1\}$, the smallest Boolean algebra.
- If propositions are formulas in letters $A$ and $B$, whose value depends on the values of $A$ and $B$, two formulas are equivalent when they have the same truth table. Hence there is one class for each possible column of a four-row table, and the algebra has $16$ elements, one for each connective in [[The Sixteen Connectives]].

## Subsets form a Boolean algebra

Let $X$ be a set and let $\mathcal{P}(X)$ be the set of its subsets. For $A,B \in \mathcal{P}(X)$ we define:

$$
A \cup B \coloneqq \{x \in X \mid x \in A \lor x \in B\}, \quad A \cap B \coloneqq \{x \in X \mid x \in A \land x \in B\}, \quad A^c \coloneqq \{x \in X \mid \neg(x \in A)\}.
$$

That is, union, intersection and complement are defined with the connectives $\lor$, $\land$ and $\neg$ applied to the statement "$x$ belongs".

>[!general] Algebra of subsets
>>[!teorema] Theorem
>> $(\mathcal{P}(X),\cup,\cap,{}^c)$ is a Boolean algebra, with $0=\emptyset$ and $1=X$.
>
>>[!demostracion] Proof
>> Let $A,B,C \in \mathcal{P}(X)$. Two sets are equal if they have the same elements, so it is enough to compare, for each $x$, the propositions that define membership. Using the corresponding axiom of logic each time:
>>
>> - $A \cup (B \cup C)=\{x \in X \mid x \in A \lor (x \in B \lor x \in C)\}=\{x \in X \mid (x \in A \lor x \in B) \lor x \in C\}=(A \cup B) \cup C$.
>> - $A \cup B=\{x \in X \mid x \in A \lor x \in B\}=\{x \in X \mid x \in B \lor x \in A\}=B \cup A$.
>> - $A \cup (B \cap C)=\{x \in X \mid x \in A \lor (x \in B \land x \in C)\}=\{x \in X \mid (x \in A \lor x \in B) \land (x \in A \lor x \in C)\}=(A \cup B) \cap (A \cup C)$.
>> - Since $x \in \emptyset$ is always false, $A \cup \emptyset=\{x \in X \mid x \in A \lor \mathrm{F}\}=\{x \in X \mid x \in A\}=A$. Since $x \in X$ is always true, $A \cap X=\{x \in X \mid x \in A \land \mathrm{T}\}=A$.
>> - $A \cup A^c=\{x \in X \mid x \in A \lor \neg(x \in A)\}=\{x \in X \mid \mathrm{T}\}=X$, and $A \cap A^c=\{x \in X \mid x \in A \land \neg(x \in A)\}=\{x \in X \mid \mathrm{F}\}=\emptyset$.
>>
>> The versions of associativity, commutativity and distributivity with $\cap$ and $\cup$ swapped are obtained in the same way. Therefore $\mathcal{P}(X)$ is a Boolean algebra.

By **the theorems of logic hold in every Boolean algebra**, $\mathcal{P}(X)$ satisfies, without proving them again:

| Property | For sets |
| --- | --- |
| Idempotence | $A \cup A=A$ and $A \cap A=A$ |
| Domination | $A \cup X=X$ and $A \cap \emptyset=\emptyset$ |
| Complement of the constants | $X^c=\emptyset$ and $\emptyset^c=X$ |
| Absorption | $A \cup (A \cap B)=A$ and $A \cap (A \cup B)=A$ |
| Double negation | $(A^c)^c=A$ |
| De Morgan | $(A \cup B)^c=A^c \cap B^c$ and $(A \cap B)^c=A^c \cup B^c$ |

![[logica-venn-de-morgan.svg|Three Venn diagrams with two circles A and B inside a rectangle X; in the first everything except A is shaded, in the second everything except B, and in the third everything except the union of A and B|660]]

*One of De Morgan's laws with Venn diagrams. What lies outside $A$ and at the same time outside $B$, which is the intersection of the first two shaded regions, is what lies outside $A \cup B$.*

## Inclusion and implication

In $\mathcal{P}(X)$ we can also translate implication. We say that $A \subseteq B$ if $\forall x \in X,\ (x \in A \Rightarrow x \in B)$. The **monotonicity** theorem in [[Basic Theorems of Logic]] says that $A \Rightarrow B$ is the same as $A \land B \equiv A$ and as $A \lor B \equiv B$. The same thing happens with sets.

>[!general] Forms of inclusion
>>[!teorema] Theorem
>> Let $A,B \in \mathcal{P}(X)$. The following statements are equivalent:
>> 1. $A \subseteq B$.
>> 2. $A^c \cup B=X$.
>> 3. $A \cap B=A$.
>> 4. $A \cup B=B$.
>
>>[!demostracion] Proof
>> Since $x \in A \Rightarrow x \in B$ is by definition $\neg(x \in A) \lor x \in B$, which is the condition for $x \in A^c \cup B$, we have that $A \subseteq B$ if and only if every $x \in X$ is in $A^c \cup B$, that is, if and only if $A^c \cup B=X$. Hence $1 \Leftrightarrow 2$.
>>
>> For $1 \Leftrightarrow 3$, by **monotonicity**, for each $x$, $(x \in A \Rightarrow x \in B) \equiv (x \in A \land x \in B \equiv x \in A)$. The statement on the left holds for all $x$ if and only if $A \subseteq B$, and the one on the right holds for all $x$ if and only if $A \cap B$ and $A$ have the same elements, that is, $A \cap B=A$. In the same way, using the other form of **monotonicity**, we get $1 \Leftrightarrow 4$.

So set theory and propositional logic are, deep down, the same algebra: $\cup$ is $\lor$, $\cap$ is $\land$, the complement is $\neg$ and inclusion is implication.

## Exercises

>[!ejercicio] Exercise
> Let $\mathcal{B}$ be a Boolean algebra and let $a,b \in \mathcal{B}$. Prove that $a \land b=a$ if and only if $a \lor b=b$.
>>[!demostracion]- Solution
>> If $a \land b=a$, then, by commutativity and **absorption**, $a \lor b=(a \land b) \lor b=b \lor (b \land a)=b$. Conversely, if $a \lor b=b$, then $a \land b=a \land (a \lor b)=a$ by **absorption**. Therefore both conditions are equivalent.

>[!ejercicio] Exercise
> Let $D_{30}=\{1,2,3,5,6,10,15,30\}$, the set of divisors of $30$. For $a,b \in D_{30}$, let $a \lor b=\operatorname{lcm}(a,b)$, $a \land b=\gcd(a,b)$ and $\neg a=\frac{30}{a}$. Check the identity-element and complement axioms, with $0=1$ and $1=30$.
>>[!demostracion]- Solution
>> For the identity elements, $\operatorname{lcm}(a,1)=a$ and $\gcd(a,30)=a$, because $a$ divides $30$. For the complements, since $30=2·3·5$ has no repeated factors, $a$ and $\frac{30}{a}$ share no prime, so $\gcd(a,\frac{30}{a})=1$, and together they contain all three primes, so $\operatorname{lcm}(a,\frac{30}{a})=30$. Hence $a \land \neg a=1$, which is the $0$ of the algebra, and $a \lor \neg a=30$, which is the $1$. With more work one also checks the other axioms, and $D_{30}$ turns out to be a Boolean algebra with $8$ elements, which behaves just like $\mathcal{P}(\{2,3,5\})$.

>[!ejercicio] Exercise
> Using De Morgan's laws and double negation in $\mathcal{P}(X)$, prove that $(A^c \cup B)^c=A \cap B^c$, and interpret the result in terms of inclusion.
>>[!demostracion]- Solution
>> By **De Morgan** and **double negation**, $(A^c \cup B)^c=(A^c)^c \cap B^c=A \cap B^c$. By **forms of inclusion**, $A \subseteq B$ if and only if $A^c \cup B=X$, and, taking complements, if and only if $A \cap B^c=\emptyset$. That is, $A \subseteq B$ if and only if there is no element of $A$ outside $B$, which is the translation of $\neg(A \Rightarrow B) \equiv A \land \neg B$.

>[!ejercicio] Exercise
> Let $D_{12}=\{1,2,3,4,6,12\}$, with $a \lor b=\operatorname{lcm}(a,b)$ and $a \land b=\gcd(a,b)$, and with $0=1$ and $1=12$ as in the previous exercise. Prove that there is no operation $\neg$ that makes $D_{12}$ a Boolean algebra. What does $30$ have that $12$ doesn't?
>>[!demostracion]- Solution
>> A complement of $2$ would have to be some $b \in D_{12}$ with $\gcd(2,b)=1$ and $\operatorname{lcm}(2,b)=12$. The first condition forces $b$ to be odd, so $b=1$ or $b=3$. But $\operatorname{lcm}(2,1)=2$ and $\operatorname{lcm}(2,3)=6$, and neither is $12$. Hence $2$ has no complement, and the complement axiom fails, whatever $\neg$ is. The problem is the repeated factor: $12=2^2·3$, and to reach $12$ with the least common multiple we need $4$, which shares the factor $2$ with $2$. In $30=2·3·5$ no prime is repeated, and that is why every divisor has a complement.
