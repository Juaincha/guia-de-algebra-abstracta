---
description: "The sixteen possible binary connectives, among them NAND, NOR and exclusive or, the disjunctive normal form, and the proof that all of them can be written with negation, conjunction and disjunction, or even with NAND alone."
---
In [[Introduction to Propositional Logic]] we used $\neg$, $\land$ and $\lor$ as basic connectives and defined the others from them. It is natural to ask how many different connectives there are and whether those three are really enough to write all of them. In this article we answer both questions. Throughout the article, $A$ and $B$ are propositions.

## How many connectives there are

A **binary connective** is determined by its truth table, that is, by the value it gives in each of the four cases $(A,B)=(\mathrm{T},\mathrm{T})$, $(\mathrm{T},\mathrm{F})$, $(\mathrm{F},\mathrm{T})$ and $(\mathrm{F},\mathrm{F})$. Since in each case the value can be T or F, there are $2^4=16$ different binary connectives, up to equivalence.

![[logica-dieciseis-conectivos.svg|A table with four rows, one for each combination of values of A and B, and sixteen columns of green and red cells, one for each binary connective, with an equivalent proposition written below each column|720]]

*The sixteen possible columns of a truth table in two propositions. Each one is a connective, and below it is written an equivalent proposition in terms of $\neg$, $\land$, $\lor$, $\Rightarrow$ and $\equiv$. The green cells are T and the red ones are F, also in the columns of $A$ and $B$. The constants are written $\top$ (always T) and $\bot$ (always F).*

Some of them have names of their own, which are used mostly in computing, where they are called **logic gates**:

| Name | Read as | Equivalent proposition | It is T when |
| --- | --- | :---: | --- |
| AND | "$A$ and $B$" | $A \land B$ | both are T |
| OR | "$A$ or $B$" | $A \lor B$ | at least one is T |
| NAND | "not both" | $\neg(A \land B)$ | at least one is F |
| NOR | "neither $A$ nor $B$" | $\neg(A \lor B)$ | both are F |
| XOR | "either $A$ or $B$" | $\neg(A \equiv B)$ | exactly one is T |
| XNOR | "$A$ is equivalent to $B$" | $A \equiv B$ | both have the same value |

XOR is the exclusive "or", "one of the two, but not both". The other ten connectives are the two constants $\mathrm{T}$ and $\mathrm{F}$, the projections $A$ and $B$, which ignore one of the two propositions, their negations $\neg A$ and $\neg B$, the two implications $A \Rightarrow B$ and $A \Leftarrow B$, and their negations $A \land \neg B$ and $\neg A \land B$. Negation $\neg$, on the other hand, is not binary, because it depends on a single proposition.

## Disjunctive normal form

To write any table with $\neg$, $\land$ and $\lor$, it is enough to read it row by row. Let's look at the case of XOR, which is T in the rows $(\mathrm{T},\mathrm{F})$ and $(\mathrm{F},\mathrm{T})$. The proposition $A \land \neg B$ is T exactly in the row $(\mathrm{T},\mathrm{F})$, and $\neg A \land B$ exactly in the row $(\mathrm{F},\mathrm{T})$. Their disjunction is T exactly in those two rows, so:

$$
\neg(A \equiv B) \equiv (A \land \neg B) \lor (\neg A \land B).
$$

This procedure works for any table, with any number of propositions.

>[!general] Disjunctive normal form
>>[!teorema] Theorem
>> Every truth table in the propositions $A_1,\dots,A_n$ is the table of some proposition written only with $\neg$, $\land$ and $\lor$.
>
>>[!demostracion] Proof
>> If the table has F in every row, it is the table of $A_1 \land \neg A_1$. Otherwise, for each row $f$ in which the table is T, let $P_f$ be the conjunction of $n$ terms whose $i$-th term is $A_i$ if in row $f$ the proposition $A_i$ is T, and $\neg A_i$ if it is F. A conjunction is T only if all its terms are, so $P_f$ is T in row $f$ and F in all the others, because in any other row some $A_i$ has the opposite value and its term is F. Let $P$ be the disjunction of all the $P_f$. A disjunction is T if and only if one of its terms is, so $P$ is T exactly in the rows in which the table is T. Therefore $P$ has the given table.

The proposition that the proof builds is called the **disjunctive normal form** of the table. This theorem justifies the choice made in the [[Introduction to Propositional Logic|introduction]]: any connective can be written with $\neg$, $\land$ and $\lor$, so nothing is lost by taking them as basic.

**Example with three letters.** Three judges vote, and $A$, $B$ and $C$ say whether each one votes in favor. The proposal passes if at least two vote in favor. The table of "it passes" has $8$ rows, and it is T in four of them:

| $A$ | $B$ | $C$ | It passes | $P_f$ |
| :---: | :---: | :---: | :---: | :---: |
| T | T | T | T | $A \land B \land C$ |
| T | T | F | T | $A \land B \land \neg C$ |
| T | F | T | T | $A \land \neg B \land C$ |
| T | F | F | F | |
| F | T | T | T | $\neg A \land B \land C$ |
| F | T | F | F | |
| F | F | T | F | |
| F | F | F | F | |

The disjunctive normal form is the disjunction of the four $P_f$:

$$
(A \land B \land C) \lor (A \land B \land \neg C) \lor (A \land \neg B \land C) \lor (\neg A \land B \land C).
$$

It is long, but we got it without thinking, just by reading the table. With the basic theorems it can be simplified. By **idempotence**, we can write the first term, $A \land B \land C$, three times, and group one copy with each of the other three. By distributivity, the complement and the identity element:

- $(A \land B \land C) \lor (A \land B \land \neg C) \equiv (A \land B) \land (C \lor \neg C) \equiv A \land B$.
- $(A \land B \land C) \lor (A \land \neg B \land C) \equiv (A \land C) \land (B \lor \neg B) \equiv A \land C$.
- $(A \land B \land C) \lor (\neg A \land B \land C) \equiv (B \land C) \land (A \lor \neg A) \equiv B \land C$.

So the whole proposition is equivalent to $(A \land B) \lor (A \land C) \lor (B \land C)$, which says precisely "some pair of judges votes in favor".

## Complete sets of connectives

>[!definicion] Definition
> A set of connectives is **complete** if every truth table is the table of some proposition written only with them.

By the **disjunctive normal form**, $\{\neg,\land,\lor\}$ is complete. But we can save even more.

>[!general] Two connectives suffice
>>[!teorema] Theorem
>> The sets $\{\neg,\land\}$ and $\{\neg,\lor\}$ are complete.
>
>>[!demostracion] Proof
>> By **De Morgan's laws** and **double negation** from [[Basic Theorems of Logic]], $A \lor B \equiv \neg(\neg A \land \neg B)$. Hence, in any proposition written with $\neg$, $\land$ and $\lor$, we can replace each $\lor$ using only $\neg$ and $\land$, and by the substitution property we get an equivalent proposition. Since $\{\neg,\land,\lor\}$ is complete, so is $\{\neg,\land\}$. In the same way, since $A \land B \equiv \neg(\neg A \lor \neg B)$, $\{\neg,\lor\}$ is complete.

The surprising thing is that a single connective is enough. Let's write $A \uparrow B$ for NAND, that is, $A \uparrow B \coloneqq \neg(A \land B)$.

>[!general] NAND suffices
>>[!teorema] Theorem
>> The set $\{\uparrow\}$ is complete.
>
>>[!demostracion] Proof
>> By **idempotence**, $A \uparrow A \equiv \neg(A \land A) \equiv \neg A$. Hence negation can be written with $\uparrow$. By **double negation**, $A \land B \equiv \neg(\neg(A \land B)) \equiv \neg(A \uparrow B) \equiv (A \uparrow B) \uparrow (A \uparrow B)$. Hence conjunction can also be written with $\uparrow$. Since $\{\neg,\land\}$ is complete, it follows that $\{\uparrow\}$ is too.

That is why, in electronics, every digital circuit can be built by combining NAND gates of a single type.

On the other hand, not every set is complete. For example, $\{\land,\lor\}$ is not: if all the simple propositions are T, any proposition built with $\land$ and $\lor$ is also T, because $\mathrm{T} \land \mathrm{T}$ and $\mathrm{T} \lor \mathrm{T}$ are T. Hence none of them has the table of $\neg A$, which is F when $A$ is T.

## Exercises

>[!ejercicio] Exercise
> How many different connectives are there that depend on three propositions $A$, $B$ and $C$? And on $n$ propositions?
>>[!demostracion]- Solution
>> A table with three propositions has $2^3=8$ rows, and in each one the value can be T or F, so there are $2^8=256$ connectives. With $n$ propositions, the table has $2^n$ rows, so there are $2^{2^n}$ connectives. For $n=2$ this gives the $2^4=16$ in the figure.

>[!ejercicio] Exercise
> Write the disjunctive normal form of $A \Rightarrow B$, and simplify it with the basic theorems until you reach $\neg A \lor B$.
>>[!demostracion]- Solution
>> $A \Rightarrow B$ is T in the rows $(\mathrm{T},\mathrm{T})$, $(\mathrm{F},\mathrm{T})$ and $(\mathrm{F},\mathrm{F})$, so its disjunctive normal form is $(A \land B) \lor (\neg A \land B) \lor (\neg A \land \neg B)$. By **idempotence**, we can write the middle term twice and group:
>>
>> $$
>> ((A \land B) \lor (\neg A \land B)) \lor ((\neg A \land B) \lor (\neg A \land \neg B)).
>> $$
>>
>> By distributivity, the complement and the identity element, the first group is $(A \lor \neg A) \land B \equiv \mathrm{T} \land B \equiv B$, and the second is $\neg A \land (B \lor \neg B) \equiv \neg A \land \mathrm{T} \equiv \neg A$. Therefore the proposition is equivalent to $B \lor \neg A$, that is, to $\neg A \lor B$.

>[!ejercicio] Exercise
> Write $A \downarrow B \coloneqq \neg(A \lor B)$ for NOR. Prove that $\{\downarrow\}$ is complete.
>>[!demostracion]- Solution
>> By **idempotence**, $A \downarrow A \equiv \neg(A \lor A) \equiv \neg A$. By **double negation**, $A \lor B \equiv \neg(\neg(A \lor B)) \equiv \neg(A \downarrow B) \equiv (A \downarrow B) \downarrow (A \downarrow B)$. Hence $\neg$ and $\lor$ can be written with $\downarrow$, and since $\{\neg,\lor\}$ is complete, so is $\{\downarrow\}$.
