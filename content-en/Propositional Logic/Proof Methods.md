---
description: "The proof methods used in the guide, direct proof, proof by contrapositive, by contradiction, by cases, of a double implication, of existence and uniqueness, and by induction, each one justified with propositional logic."
---
A proof is a chain of steps that leads from the hypotheses to the conclusion, where each step is justified. There are a few typical ways of organizing that chain, and each one rests on an equivalence or a tautology of propositional logic. In this article we gather them, with an example of each one and with the places in the guide where they are used.

## Direct proof

To prove $A \Rightarrow B$, we assume that $A$ is true and, with valid steps, arrive at $B$ being true. This is enough because $A \Rightarrow B$ is false only when $A$ is T and $B$ is F, and the proof rules out exactly that case. The intermediate steps are chained together by the **transitivity of implication** from [[Basic Theorems of Logic]]: if $A \Rightarrow C_1$, $C_1 \Rightarrow C_2$ and $C_2 \Rightarrow B$, then $A \Rightarrow B$.

**Example.** If $n$ is even, then $n^2$ is even. Indeed, suppose that $n$ is even, that is, $n=2k$ with $k \in \mathbb{Z}$. Then $n^2=4k^2=2(2k^2)$, which is even.

## By contrapositive

By the **contrapositive**, $A \Rightarrow B \equiv \neg B \Rightarrow \neg A$. Sometimes it is easier to assume that the conclusion is false and deduce that the hypothesis is false too.

**Example.** If $n^2$ is even, then $n$ is even. Proving it directly is awkward, because from $n^2=2k$ we can't see what $n$ is. By contrapositive, it is enough to see that if $n$ is odd, then $n^2$ is odd. If $n=2k+1$, then $n^2=4k^2+4k+1=2(2k^2+2k)+1$, which is odd.

In the guide, the **characterization of p-groups** in [[Cauchy's Theorem]] is proved this way.

## By contradiction

To prove $A$, we assume $\neg A$ and deduce something false. This works because $\neg A \Rightarrow \mathrm{F} \equiv \neg(\neg A) \lor \mathrm{F} \equiv A$, by the definition of $\Rightarrow$, **double negation** and the identity element. That is, if $\neg A$ implies something false, then $A$ is true. This method is also called **reductio ad absurdum**.

**Example.** $\sqrt{2}$ is not rational. Suppose that it is, and let's write it as a fraction in lowest terms, $\sqrt{2}=\frac{p}{q}$ with $p,q$ integers with no common factors. Then $p^2=2q^2$, so $p^2$ is even, and by the previous example, $p$ is even. Writing $p=2r$, we get $4r^2=2q^2$, that is, $q^2=2r^2$, so $q$ is even too. Hence $p$ and $q$ have the common factor $2$, which is a contradiction. Therefore $\sqrt{2}$ is not rational.

In the guide, the proof that $A_4$ has no subgroups of order $6$, in [[Sign of a Permutation and the Alternating Group]], and the proof that there are no simple groups of order $30$, in [[Simple Groups]], are by contradiction.

## By cases

If the hypothesis can be split into cases that cover all the possibilities, it is enough to prove the conclusion in each case. This rests on the equivalence $(A \lor B) \Rightarrow C \equiv (A \Rightarrow C) \land (B \Rightarrow C)$.

>[!general] Proof by cases
>>[!teorema] Theorem
>> $(A \lor B) \Rightarrow C \equiv (A \Rightarrow C) \land (B \Rightarrow C)$.
>
>>[!demostracion] Proof
>> By the definition of $\Rightarrow$, **De Morgan** and distributivity:
>>
>> $$
>> (A \lor B) \Rightarrow C \equiv \neg(A \lor B) \lor C \equiv (\neg A \land \neg B) \lor C \equiv (\neg A \lor C) \land (\neg B \lor C) \equiv (A \Rightarrow C) \land (B \Rightarrow C).
>> $$

**Example.** For all $n \in \mathbb{Z}$, $n^2+n$ is even. Every integer is even or odd. If $n=2k$, then $n^2+n=2k(2k+1)$, which is even. If $n=2k+1$, then $n^2+n=(2k+1)(2k+2)=2(2k+1)(k+1)$, which is even. In both cases $n^2+n$ is even.

In the guide, the closure of $D_n$ in [[Dihedral Group]] is proved by splitting the products into four cases, according to whether each factor is a rotation or a reflection.

## Double implication

By **equivalence is double implication**, to prove $A \Leftrightarrow B$ it is enough to prove $A \Rightarrow B$ and $B \Rightarrow A$ separately. In the guide, these two parts are labeled _Direction $\Rightarrow$_ and _Direction $\Leftarrow$_, as in the **subgroup test** in [[Subgroups]].

When there are several equivalent statements, $A_1$, $A_2$ and $A_3$, there is no need to prove all six implications between them. By the **transitivity of implication**, a cycle is enough: $A_1 \Rightarrow A_2$, $A_2 \Rightarrow A_3$ and $A_3 \Rightarrow A_1$.

## Existence and uniqueness

To prove $\exists x \in X,\ P(x)$, the most direct way is to build a concrete $x$ and check that it satisfies $P(x)$. To prove that it is unique, as we saw in [[Quantifiers]], we take two elements $x$ and $y$ that satisfy $P$ and prove that $x=y$. This is how we proved the **uniqueness of the identity** and the **uniqueness of the inverse** in [[Basic Properties]], and the **uniqueness of the complement** in [[Basic Theorems of Logic]].

To prove that a "for all" statement is false, a counterexample is enough, because by the **negation of quantifiers**, $\neg(\forall x,\ P(x)) \equiv \exists x,\ \neg P(x)$.

## Induction

Induction is used to prove that a predicate $P(n)$ holds for all $n \in \mathbb{N}$. It rests on the following property of the natural numbers, which is taken as an axiom.

>[!definicion] Principle of Induction
> Let $P(n)$ be a predicate on $\mathbb{N}$. If $P(1)$ is true and, for all $k \in \mathbb{N}$, $P(k) \Rightarrow P(k+1)$, then $P(n)$ is true for all $n \in \mathbb{N}$.

The idea is that of a row of dominoes: the first one falls, and each domino that falls knocks over the next one, so they all fall. The proof has two parts: the **base case**, which is proving $P(1)$, and the **inductive step**, which is assuming $P(k)$, called the **induction hypothesis**, and deducing $P(k+1)$.

**Example.** For all $n \in \mathbb{N}$, $1+2+\cdots+n=\frac{n(n+1)}{2}$. Let $P(n)$ be that equality. $P(1)$ says $1=\frac{1·2}{2}$, which is true. Suppose $P(k)$. Then:

$$
1+2+\cdots+k+(k+1)=\frac{k(k+1)}{2}+(k+1)=\frac{k(k+1)+2(k+1)}{2}=\frac{(k+1)(k+2)}{2},
$$

which is $P(k+1)$. By the principle of induction, $P(n)$ is true for all $n \in \mathbb{N}$.

**Starting at another number.** If a statement holds only from some $n_0$ on, we prove $P(n_0)$ as the base case and $P(k) \Rightarrow P(k+1)$ for all $k \geq n_0$. It is the same idea as with the dominoes: if domino $n_0$ falls, all the ones after it fall. For example, $2^n>n^2$ is false for $n=2,3,4$ (with $n=4$ it gives $16>16$), but it holds for all $n \geq 5$: the base case is $32>25$, and if $2^k>k^2$ with $k \geq 5$, then $2^{k+1}=2·2^k>2k^2=k^2+k·k \geq k^2+5k>k^2+2k+1=(k+1)^2$, using that $5k>2k+1$.

**Why both parts are needed.** An inductive step without a base case proves nothing: "if $k+1=k$, then $(k+1)+1=k+1$" is a true implication for every $k$, but $n+1=n$ is false for every $n$, because no domino falls first. And the inductive step has to hold for **every** $k$. A classic example of a mistake is "all horses have the same color", by induction on the number $n$ of horses in a group: the case $n=1$ is true, and to go from $k$ to $k+1$ we split the $k+1$ horses into the first $k$ and the last $k$, each of which has a single color by the induction hypothesis, and since the two groups share horses, all of them have the same color. The mistake is in the step from $k=1$ to $k+1=2$: the "first $k$" is the first horse and the "last $k$" is the second, and they share none. The chain of dominoes breaks between the first and the second.

![[logica-induccion-caballos.svg|At the top, five circles numbered 1 to 5, with a blue bracket under the first four and an orange one over the last four, and circles 2, 3 and 4 in green; at the bottom, two circles, 1 and 2, with a blue bracket under the first and an orange one over the second|560]]

*The inductive step for the horses. The blue bracket marks the first $k$ horses and the orange one the last $k$. With $k+1=5$ they share the green horses, which carry the color from one group to the other, but with $k+1=2$ they share none, and the argument does not connect the two groups.*

There is a variant, **strong induction**, in which to deduce $P(k+1)$ we may assume not only $P(k)$ but $P(1),\dots,P(k)$ all at once. It is useful when the case $k+1$ relies on any earlier case, not necessarily the one immediately before.

>[!general] Strong induction
>>[!teorema] Theorem
>> Let $P(n)$ be a predicate on $\mathbb{N}$. If $P(1)$ is true and, for all $k \in \mathbb{N}$, $(P(1) \land \cdots \land P(k)) \Rightarrow P(k+1)$, then $P(n)$ is true for all $n \in \mathbb{N}$.
>
>>[!demostracion] Proof
>> Let $Q(n)$ be the predicate "$P(1) \land \cdots \land P(n)$", that is, "$P$ holds for all the numbers from $1$ to $n$". We apply ordinary induction to $Q$. The base case $Q(1)$ is $P(1)$, which is true. For the inductive step, suppose $Q(k)$. By the hypothesis of the theorem, $Q(k)$ implies $P(k+1)$, so $P(1),\dots,P(k),P(k+1)$ are all true, which is $Q(k+1)$. By the principle of induction, $Q(n)$ is true for all $n$, and in particular so is $P(n)$.

**Example.** Every integer $n \geq 2$ is prime or a product of primes. If $n=2$, it is prime. Suppose the statement holds for all integers from $2$ to $k$, and let's look at $k+1$. If $k+1$ is prime, we are done. If not, $k+1=ab$ with $2 \leq a,b \leq k$. By the induction hypothesis, $a$ and $b$ are primes or products of primes, so $ab$ is also a product of primes. Here ordinary induction is not enough: for $k+1=12=3·4$ we need to know the statement for $3$ and for $4$, not for $11$. This is the first step of the **fundamental theorem of arithmetic** in [[Prime Numbers and Factorization]].

In the guide, induction is used in [[Basic Properties]] for the laws of exponents and in [[Dihedral Group]] for the powers of a rotation, and strong induction is used in [[Sylow Theorems]] for the first Sylow theorem and in [[Finite Abelian Groups]].

## Exercises

>[!ejercicio] Exercise
> Prove by contrapositive that if $a·b$ is odd, then $a$ and $b$ are odd.
>>[!demostracion]- Solution
>> The negation of "$a$ and $b$ are odd" is, by **De Morgan**, "$a$ is even or $b$ is even". Hence it is enough to see that if $a$ is even or $b$ is even, then $a·b$ is even. By cases: if $a=2k$, then $a·b=2(kb)$, which is even, and if $b=2k$, then $a·b=2(ak)$, which is even. By the **contrapositive**, if $a·b$ is odd, $a$ and $b$ are odd.

>[!ejercicio] Exercise
> Prove by induction that $2^n>n$ for all $n \in \mathbb{N}$.
>>[!demostracion]- Solution
>> Let $P(n)$: $2^n>n$. $P(1)$ says $2>1$, which is true. Suppose $P(k)$, that is, $2^k>k$. Then $2^{k+1}=2·2^k>2k=k+k \geq k+1$, because $k \geq 1$. Hence $2^{k+1}>k+1$, which is $P(k+1)$. By the principle of induction, $2^n>n$ for all $n \in \mathbb{N}$.

>[!ejercicio] Exercise
> Prove by contradiction that there are infinitely many prime numbers.
>>[!demostracion]- Solution
>> Suppose that there are finitely many primes, $p_1,\dots,p_k$. Let $N=p_1 \cdots p_k+1$. Since $N>1$, it has some prime factor, by the strong induction example in this article, and that factor is some $p_i$. Hence $p_i$ divides $N$ and $p_1 \cdots p_k$, so it divides their difference, which is $1$, which is a contradiction. Therefore there are infinitely many prime numbers.
