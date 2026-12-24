---
description: "The basic equivalences of propositional logic proved from the axioms, without truth tables, including De Morgan's laws, double negation, the contrapositive and the transitivity of implication."
---
In [[Introduction to Propositional Logic]] we chose ten axioms and defined $\Rightarrow$, $\Leftarrow$, $\Leftrightarrow$ and $\equiv$ from $\neg$, $\land$ and $\lor$. In this article we deduce from them the equivalences that are used in every proof in the guide. Each proof is a chain of equivalences, where each step uses an axiom, a definition or an earlier theorem, and the **substitution property** lets us apply it inside a larger proposition. Throughout the article, $A$, $B$, $C$ and $D$ are propositions.

## Duality

Before we start, let's notice a symmetry of the axioms: if in any of them we swap $\land$ with $\lor$ and $\mathrm{T}$ with $\mathrm{F}$, we get the other axiom of the same pair. For example, $A \lor \mathrm{F} \equiv A$ becomes $A \land \mathrm{T} \equiv A$. Hence, if a theorem is proved with a chain of axioms, making the same swap in each step gives a proof of its **dual**. That is why theorems come in pairs, and often it is enough to prove one of them.

## Parentheses in long chains

By associativity, $(A \lor B) \lor C$ and $A \lor (B \lor C)$ are equivalent, so it doesn't matter where the parentheses go and we simply write $A \lor B \lor C$. The same holds with more terms: by applying associativity several times, any way of placing parentheses in $A \lor B \lor C \lor D$ leads to any other. For example,

$$
((A \lor B) \lor C) \lor D \equiv (A \lor B) \lor (C \lor D) \equiv A \lor (B \lor (C \lor D)),
$$

using associativity at each step, with $A \lor B$ as a single block in the first and with $C \lor D$ as a single block in the second. Moreover, by commutativity, two neighboring terms can be swapped, and by making several swaps we can reorder the terms however we like, just as the summands of $a+b+c+d$ are reordered. The same holds for $\land$.

From now on, in a long disjunction or conjunction we omit the parentheses and reorder the terms without mentioning associativity and commutativity each time. For example, $\neg A \lor \neg B \lor A \equiv (A \lor \neg A) \lor \neg B$ is just a reordering.

## First properties

>[!general] Idempotence
>>[!teorema] Theorem
>> $A \land A \equiv A$ and $A \lor A \equiv A$.
>
>>[!demostracion] Proof
>> Using the identity element, the complement, distributivity, the complement again and the identity element again:
>>
>> $$
>> A \equiv A \land \mathrm{T} \equiv A \land (A \lor \neg A) \equiv (A \land A) \lor (A \land \neg A) \equiv (A \land A) \lor \mathrm{F} \equiv A \land A.
>> $$
>>
>> The second one is the dual: $A \equiv A \lor \mathrm{F} \equiv A \lor (A \land \neg A) \equiv (A \lor A) \land (A \lor \neg A) \equiv (A \lor A) \land \mathrm{T} \equiv A \lor A$.

>[!general] Complement of the constants
>>[!teorema] Theorem
>> $\neg \mathrm{T} \equiv \mathrm{F}$ and $\neg \mathrm{F} \equiv \mathrm{T}$.
>
>>[!demostracion] Proof
>> By the complement axiom with $A=\mathrm{T}$, $\mathrm{T} \land \neg \mathrm{T} \equiv \mathrm{F}$. By commutativity and the identity element, $\mathrm{T} \land \neg \mathrm{T} \equiv \neg \mathrm{T} \land \mathrm{T} \equiv \neg \mathrm{T}$. Hence $\neg \mathrm{T} \equiv \mathrm{F}$. In the same way, by the complement axiom with $A=\mathrm{F}$, $\mathrm{T} \equiv \mathrm{F} \lor \neg \mathrm{F} \equiv \neg \mathrm{F} \lor \mathrm{F} \equiv \neg \mathrm{F}$.

>[!general] Domination
>>[!teorema] Theorem
>> $A \lor \mathrm{T} \equiv \mathrm{T}$ and $A \land \mathrm{F} \equiv \mathrm{F}$.
>
>>[!demostracion] Proof
>> Using the complement, associativity, **idempotence** and the complement again:
>>
>> $$
>> A \lor \mathrm{T} \equiv A \lor (A \lor \neg A) \equiv (A \lor A) \lor \neg A \equiv A \lor \neg A \equiv \mathrm{T}.
>> $$
>>
>> The second one is the dual: $A \land \mathrm{F} \equiv A \land (A \land \neg A) \equiv (A \land A) \land \neg A \equiv A \land \neg A \equiv \mathrm{F}$.

>[!general] Absorption
>>[!teorema] Theorem
>> $A \lor (A \land B) \equiv A$ and $A \land (A \lor B) \equiv A$.
>
>>[!demostracion] Proof
>> Using the identity element, distributivity, commutativity and **domination**:
>>
>> $$
>> A \lor (A \land B) \equiv (A \land \mathrm{T}) \lor (A \land B) \equiv A \land (\mathrm{T} \lor B) \equiv A \land \mathrm{T} \equiv A.
>> $$
>>
>> For the second one, by distributivity and **idempotence**, $A \land (A \lor B) \equiv (A \land A) \lor (A \land B) \equiv A \lor (A \land B)$, which by the first one is $A$.

## Negations

>[!general] Uniqueness of the complement
>>[!teorema] Theorem
>> If $A \land B \equiv \mathrm{F}$, $A \lor B \equiv \mathrm{T}$, $A \land C \equiv \mathrm{F}$ and $A \lor C \equiv \mathrm{T}$, then $B \equiv C$. In particular, if $A \land B \equiv \mathrm{F}$ and $A \lor B \equiv \mathrm{T}$, then $B \equiv \neg A$.
>
>>[!demostracion] Proof
>> Let $B$ and $C$ be as in the statement. Using the identity element, the hypothesis $A \lor C \equiv \mathrm{T}$, distributivity, the hypothesis $B \land A \equiv \mathrm{F}$ and the identity element again:
>>
>> $$
>> B \equiv B \land \mathrm{T} \equiv B \land (A \lor C) \equiv (B \land A) \lor (B \land C) \equiv \mathrm{F} \lor (B \land C) \equiv B \land C.
>> $$
>>
>> In the same way, swapping the roles of $B$ and $C$, $C \equiv C \land B$. By commutativity, $B \equiv B \land C \equiv C \land B \equiv C$. Since $\neg A$ satisfies $A \land \neg A \equiv \mathrm{F}$ and $A \lor \neg A \equiv \mathrm{T}$, applying the above with $C=\neg A$ we get $B \equiv \neg A$.

This theorem is the tool for proving that something is the negation of something else: it is enough to see that their conjunction is $\mathrm{F}$ and their disjunction is $\mathrm{T}$.

>[!general] Double negation
>>[!teorema] Theorem
>> $\neg(\neg A) \equiv A$.
>
>>[!demostracion] Proof
>> By the complement axiom and commutativity, $\neg A \land A \equiv \mathrm{F}$ and $\neg A \lor A \equiv \mathrm{T}$. By the **uniqueness of the complement**, applied to $\neg A$, its negation is $A$, that is, $\neg(\neg A) \equiv A$.

>[!general] De Morgan's Laws
>>[!teorema] Theorem
>> $\neg(A \lor B) \equiv \neg A \land \neg B$ and $\neg(A \land B) \equiv \neg A \lor \neg B$.
>
>>[!demostracion] Proof
>> By the **uniqueness of the complement**, it is enough to see that the conjunction of $A \lor B$ with $\neg A \land \neg B$ is $\mathrm{F}$ and that their disjunction is $\mathrm{T}$. For the conjunction, using distributivity, commutativity and associativity, the complement and **domination**:
>>
>> $$
>> (\neg A \land \neg B) \land (A \lor B) \equiv ((\neg A \land \neg B) \land A) \lor ((\neg A \land \neg B) \land B) \equiv ((A \land \neg A) \land \neg B) \lor (\neg A \land (B \land \neg B)) \equiv \mathrm{F} \lor \mathrm{F} \equiv \mathrm{F}.
>> $$
>>
>> For the disjunction, using distributivity, the complement and **domination**:
>>
>> $$
>> (\neg A \land \neg B) \lor (A \lor B) \equiv ((\neg A \lor A) \lor B) \land ((\neg B \lor B) \lor A) \equiv (\mathrm{T} \lor B) \land (\mathrm{T} \lor A) \equiv \mathrm{T} \land \mathrm{T} \equiv \mathrm{T}.
>> $$
>>
>> Hence $\neg(A \lor B) \equiv \neg A \land \neg B$. The second law is the dual of the first.

In words: "not ($A$ or $B$)" is "neither $A$ nor $B$", and "not ($A$ and $B$)" is "not $A$, or not $B$". De Morgan's laws are what we use every time we negate a compound statement.

## Implications and equivalences

>[!general] Contrapositive
>>[!teorema] Theorem
>> $A \Rightarrow B \equiv \neg B \Rightarrow \neg A$.
>
>>[!demostracion] Proof
>> By the definition of $\Rightarrow$, commutativity and **double negation**:
>>
>> $$
>> A \Rightarrow B \equiv \neg A \lor B \equiv B \lor \neg A \equiv \neg(\neg B) \lor \neg A \equiv \neg B \Rightarrow \neg A.
>> $$

That is, "if it rains, I take an umbrella" says the same thing as "if I don't take an umbrella, it doesn't rain". On the other hand, $B \Rightarrow A$, which is called the **converse** of $A \Rightarrow B$, is not equivalent: "if I take an umbrella, it rains" is a different statement.

>[!general] Equivalence is double implication
>>[!teorema] Theorem
>> $(A \equiv B) \equiv (A \Leftrightarrow B)$.
>
>>[!demostracion] Proof
>> By the definition of $\equiv$, distributivity twice, the complement and the identity element:
>>
>> $$
>> \begin{aligned}
>> (A \land B) \lor (\neg A \land \neg B) &\equiv ((A \land B) \lor \neg A) \land ((A \land B) \lor \neg B) \\
>> &\equiv ((A \lor \neg A) \land (B \lor \neg A)) \land ((A \lor \neg B) \land (B \lor \neg B)) \\
>> &\equiv (\mathrm{T} \land (\neg A \lor B)) \land ((A \lor \neg B) \land \mathrm{T}) \equiv (\neg A \lor B) \land (A \lor \neg B),
>> \end{aligned}
>> $$
>>
>> which by definition is $A \Leftrightarrow B$.

By this theorem, in a proof we can prove $A \Leftrightarrow B$ by proving $A \Rightarrow B$ and $B \Rightarrow A$ separately, as is done with the directions $\Rightarrow$ and $\Leftarrow$ throughout the guide.

>[!general] Negation of an equivalence
>>[!teorema] Theorem
>> $\neg(A \equiv B) \equiv (\neg A \equiv B)$.
>
>>[!demostracion] Proof
>> By the definition of $\equiv$, **De Morgan** twice and **double negation**:
>>
>> $$
>> \neg((A \land B) \lor (\neg A \land \neg B)) \equiv \neg(A \land B) \land \neg(\neg A \land \neg B) \equiv (\neg A \lor \neg B) \land (A \lor B).
>> $$
>>
>> Reordering with commutativity, this is $(\neg(\neg A) \lor B) \land (\neg A \lor \neg B)$, which by definition is $(\neg A \Rightarrow B) \land (\neg A \Leftarrow B)$, that is, $\neg A \Leftrightarrow B$. By the previous theorem, it is $\neg A \equiv B$.

>[!general] Monotonicity
>>[!teorema] Theorem
>> $(A \land B \equiv A) \equiv (A \Rightarrow B)$ and $(A \lor B \equiv B) \equiv (A \Rightarrow B)$.
>
>>[!demostracion] Proof
>> By the definition of $\equiv$, **De Morgan**, **absorption** and distributivity:
>>
>> $$
>> \begin{aligned}
>> (A \land B \equiv A) &\equiv ((A \land B) \land A) \lor (\neg(A \land B) \land \neg A) \equiv (A \land B) \lor ((\neg A \lor \neg B) \land \neg A) \\
>> &\equiv (A \land B) \lor \neg A \equiv (A \lor \neg A) \land (B \lor \neg A) \equiv \neg A \lor B,
>> \end{aligned}
>> $$
>>
>> using in the first step that $(A \land B) \land A \equiv A \land B$ by **idempotence**. In the same way:
>>
>> $$
>> \begin{aligned}
>> (A \lor B \equiv B) &\equiv ((A \lor B) \land B) \lor (\neg(A \lor B) \land \neg B) \equiv B \lor (\neg A \land \neg B \land \neg B) \\
>> &\equiv B \lor (\neg A \land \neg B) \equiv (B \lor \neg A) \land (B \lor \neg B) \equiv \neg A \lor B.
>> \end{aligned}
>> $$
>>
>> Since $\neg A \lor B$ is by definition $A \Rightarrow B$, by the transitivity of $\equiv$ we get both equivalences.

In words: $A$ implies $B$ exactly when adding $B$ to $A$ changes nothing, because whenever $A$ is true, $B$ already is. For example, with $A$: "$n$ is a multiple of $4$" and $B$: "$n$ is even", saying "$n$ is a multiple of $4$ and is even" is the same as saying "$n$ is a multiple of $4$". The version with sets is easier to picture: $X \subseteq Y$ exactly when $X \cap Y=X$, as we see in [[Boolean Algebra]].

>[!general] Simplification and addition
>>[!teorema] Theorem
>> $(A \land B) \Rightarrow A$ and $A \Rightarrow (A \lor B)$ are tautologies.
>
>>[!demostracion] Proof
>> By the definition of $\Rightarrow$, **De Morgan**, commutativity, the complement and **domination**:
>>
>> $$
>> (A \land B) \Rightarrow A \equiv \neg(A \land B) \lor A \equiv \neg A \lor \neg B \lor A \equiv (A \lor \neg A) \lor \neg B \equiv \mathrm{T} \lor \neg B \equiv \mathrm{T}.
>> $$
>>
>> In the same way, $A \Rightarrow (A \lor B) \equiv \neg A \lor A \lor B \equiv \mathrm{T} \lor B \equiv \mathrm{T}$.

## Implication as an order

>[!general] Transitivity of implication
>>[!teorema] Theorem
>> $((A \Rightarrow B) \land (B \Rightarrow C)) \Rightarrow (A \Rightarrow C)$ is a tautology.
>
>>[!demostracion] Proof
>> By the definition of $\Rightarrow$, the proposition is
>>
>> $$
>> \neg\big((\neg A \lor B) \land (\neg B \lor C)\big) \lor (\neg A \lor C).
>> $$
>>
>> By **De Morgan**, the negation of the conjunction is $\neg(\neg A \lor B) \lor \neg(\neg B \lor C)$, and again by **De Morgan** and **double negation**, $\neg(\neg A \lor B) \equiv A \land \neg B$ and $\neg(\neg B \lor C) \equiv B \land \neg C$. Hence the proposition is equivalent to
>>
>> $$
>> (A \land \neg B) \lor (B \land \neg C) \lor \neg A \lor C.
>> $$
>>
>> By distributivity, the complement and the identity element, $(A \land \neg B) \lor \neg A \equiv (A \lor \neg A) \land (\neg B \lor \neg A) \equiv \neg A \lor \neg B$, and in the same way $(B \land \neg C) \lor C \equiv B \lor C$. Hence the proposition is equivalent to $\neg A \lor \neg B \lor B \lor C$, which by the complement and **domination** is $\mathrm{T}$.

Together with two facts we already have, this says that $\Rightarrow$ behaves like an order:

- **Reflexivity:** $A \Rightarrow A \equiv \neg A \lor A \equiv \mathrm{T}$.
- **Antisymmetry:** $(A \Rightarrow B) \land (B \Rightarrow A) \equiv (A \Leftrightarrow B) \equiv (A \equiv B)$, by **equivalence is double implication**.
- **Transitivity:** the previous theorem.

So, if we identify equivalent propositions, "$A$ implies $B$" is an [[Order Relations|order relation]], in which $\mathrm{F}$ is the least element and $\mathrm{T}$ the greatest, because $\mathrm{F} \Rightarrow A$ and $A \Rightarrow \mathrm{T}$ are tautologies.

>[!general] Generalized distributivity
>>[!teorema] Theorem
>> $(A \lor B) \land (C \lor D) \equiv (A \land C) \lor (B \land C) \lor (A \land D) \lor (B \land D)$, and dually, $(A \land B) \lor (C \land D) \equiv (A \lor C) \land (B \lor C) \land (A \lor D) \land (B \lor D)$.
>
>>[!demostracion] Proof
>> Applying distributivity first with $A \lor B$ as a block and then inside each term:
>>
>> $$
>> (A \lor B) \land (C \lor D) \equiv ((A \lor B) \land C) \lor ((A \lor B) \land D) \equiv (A \land C) \lor (B \land C) \lor (A \land D) \lor (B \land D),
>> $$
>>
>> using commutativity to write $(A \lor B) \land C$ as $C \land (A \lor B)$ when needed. The second one is the dual.

It is the same rule as $(a+b)(c+d)=ac+bc+ad+bd$ with numbers, but in logic it also holds with the roles of $\land$ and $\lor$ swapped.

## Exercises

>[!ejercicio] Exercise
> Prove that $\neg(A \Rightarrow B) \equiv A \land \neg B$. That is, the only way for an implication to be false is for the hypothesis to be true and the conclusion false.
>>[!demostracion]- Solution
>> By the definition of $\Rightarrow$, **De Morgan** and **double negation**, $\neg(A \Rightarrow B) \equiv \neg(\neg A \lor B) \equiv \neg(\neg A) \land \neg B \equiv A \land \neg B$.

>[!ejercicio] Exercise
> Prove **exportation**: $(A \land B) \Rightarrow C \equiv A \Rightarrow (B \Rightarrow C)$.
>>[!demostracion]- Solution
>> By the definition of $\Rightarrow$, **De Morgan** and associativity:
>>
>> $$
>> (A \land B) \Rightarrow C \equiv \neg(A \land B) \lor C \equiv (\neg A \lor \neg B) \lor C \equiv \neg A \lor (\neg B \lor C) \equiv \neg A \lor (B \Rightarrow C) \equiv A \Rightarrow (B \Rightarrow C).
>> $$

>[!ejercicio] Exercise
> Prove that $A \Rightarrow (B \land C) \equiv (A \Rightarrow B) \land (A \Rightarrow C)$.
>>[!demostracion]- Solution
>> By the definition of $\Rightarrow$ and distributivity, $A \Rightarrow (B \land C) \equiv \neg A \lor (B \land C) \equiv (\neg A \lor B) \land (\neg A \lor C) \equiv (A \Rightarrow B) \land (A \Rightarrow C)$.
