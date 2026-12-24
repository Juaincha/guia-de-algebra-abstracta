---
description: "How propositional logic is built, from the language that translates sentences into symbols, through truth tables, to the axioms from which everything else is proved."
---
Every proof in this guide is made of sentences such as "if $a \in H$, then $a^{-1} \in H$" or "$H$ is normal if and only if $gH=Hg$ for all $g$". Propositional logic studies how those sentences are combined and when a combination is true. In this article we build it in three steps: first the language, which translates sentences into symbols; then truth tables, which tell us when a compound sentence is true; and finally the axioms, which let us prove properties without making tables.

## The language

A **proposition** is a statement that is either true or false, but not both. For example, "$7$ is prime" is a true proposition and "$4$ is odd" is a false proposition. On the other hand, "what time is it?" or "$x+1=3$", without saying what $x$ is, are not propositions.

To talk about arbitrary propositions we use letters such as $A$, $B$ and $C$. We write $A \equiv \mathrm{T}$ when $A$ is true and $A \equiv \mathrm{F}$ when it is false. Every proposition satisfies exactly one of the two.

From simple propositions we build more complex ones with the words of the language, which are translated into symbols called **connectives**:

| Phrase | Symbol | Name |
| --- | :---: | --- |
| "not $A$" | $\neg A$ | negation |
| "$A$ and $B$" | $A \land B$ | conjunction |
| "$A$ or $B$" | $A \lor B$ | disjunction |
| "$A$ implies $B$" | $A \Rightarrow B$ | implication |
| "$A$ if $B$" | $A \Leftarrow B$ | converse implication |
| "$A$ if and only if $B$" | $A \Leftrightarrow B$ | double implication |
| "$A$ is equivalent to $B$" | $A \equiv B$ | equivalence |

Connectives can be nested, using parentheses to indicate the order. For example, "it is not true that $A$ and $B$, or $C$" is written $\neg(A \land B) \lor C$. To save parentheses, we agree that $\neg$ affects only what is immediately to its right, so $\neg A \land B$ means $(\neg A) \land B$ and not $\neg(A \land B)$.

![[logica-arbol-de-una-formula.svg|A tree with the disjunction at the root; on its left a negation hanging from a conjunction of A and B, and on its right the letter C|420]]

*The proposition $\neg(A \land B) \lor C$ as a tree. Each connective combines the propositions hanging from it, and to find out whether the whole proposition is true we evaluate it from the bottom up.*

## Truth tables

To know whether a compound proposition is true, it is enough to know whether its parts are. For example, for $A \land B$, the sentence "if $A$ is $\underline{\ (1)\ }$ and $B$ is $\underline{\ (2)\ }$, then $A$ and $B$ is $\underline{\ (3)\ }$" is completed according to the common-sense meaning of the word "and":

- If $A$ is T and $B$ is T, then "$A$ and $B$" is T.
- If $A$ is T and $B$ is F, then "$A$ and $B$" is F.
- If $A$ is F and $B$ is T, then "$A$ and $B$" is F.
- If $A$ is F and $B$ is F, then "$A$ and $B$" is F.

This is arranged in a **truth table**, where the first columns run through all the cases of $(1)$ and $(2)$, and the last one gives $(3)$. Doing the same with "not" and with "or" we get the tables of the three basic connectives:

| $A$ | $B$ | $\neg A$ | $A \land B$ | $A \lor B$ |
| :---: | :---: | :---: | :---: | :---: |
| T | T | F | T | T |
| T | F | F | F | T |
| F | T | T | F | T |
| F | F | T | F | F |

Note that $A \lor B$ is also true when both are true. In mathematics, "or" means "one of the two, or both". The exclusive "or", "one of the two, but not both", is another connective that we will see in [[The Sixteen Connectives]].

With $n$ simple propositions, the table has $2^n$ rows, because each one can be T or F. For a compound proposition, we add one column for each part, from the inside out, as in the tree of the figure.

>[!definicion] Definition
> Two propositions are **equivalent**, and we write $P \equiv Q$, if they have the same column in a truth table, that is, if they are true in exactly the same cases. A proposition is a **tautology** if it is equivalent to $\mathrm{T}$, that is, if it is true in every case, and it is a **contradiction** if it is equivalent to $\mathrm{F}$.

For example, the table

| $A$ | $A \land A$ |
| :---: | :---: |
| T | T |
| F | F |

shows that $A \land A \equiv A$.

## Implication

The table of $A \Rightarrow B$ is the least intuitive one. Let's think of $A \Rightarrow B$ as a promise: "if it rains, I take an umbrella". The promise is broken only if it rains and I don't take an umbrella. If it doesn't rain, the promise says nothing, so it isn't broken, whether or not I take an umbrella. Hence $A \Rightarrow B$ is false only when $A$ is T and $B$ is F:

| $A$ | $B$ | $A \Rightarrow B$ | $\neg A \lor B$ | $A \Leftarrow B$ | $A \lor \neg B$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| T | T | T | T | T | T |
| T | F | F | F | T | T |
| F | T | T | T | F | F |
| F | F | T | T | T | T |

The two rows where $A$ is false are the hardest to accept, but they are the ones that make mathematical statements work. Let's think about "if $n$ is a multiple of $4$, then $n$ is even", which we want to be true **for every** integer $n$. Let's try three values:

- With $n=8$, the hypothesis is T and the conclusion is T. This is the first row.
- With $n=6$, the hypothesis is F and the conclusion is T. This is the third row.
- With $n=3$, the hypothesis is F and the conclusion is F. This is the fourth row.

If the third and fourth rows gave F, the statement would be false for $n=6$ and for $n=3$, and we couldn't say that "every multiple of $4$ is even". The only thing that never happens is the second row: a multiple of $4$ that is not even. That is exactly what the implication states.

Notice also that $A \Rightarrow B$ does not say that $A$ is the cause of $B$, or that they have anything to do with each other: "if $2+2=4$, then $7$ is prime" is true, because both parts are. The implication only talks about truth values.

The table shows that $A \Rightarrow B \equiv \neg A \lor B$ and that $A \Leftarrow B \equiv A \lor \neg B$. The converse implication $A \Leftarrow B$ is simply $B \Rightarrow A$. Finally, "$A$ if and only if $B$" means that $A$ implies $B$ and that $A$ follows from $B$, so $A \Leftrightarrow B$ is $(A \Rightarrow B) \land (A \Leftarrow B)$.

## The axioms

Truth tables are enough to decide any equivalence, but with many propositions they grow quickly: with $5$ letters there are already $32$ rows. That is why it is convenient to choose a few basic equivalences, check them with tables just once, and deduce all the others from them, just as in [[Definitions of a Group]] the properties of a group are deduced from four axioms.

There are many possible axiomatizations of propositional logic. We will use one based on $\neg$, $\land$, $\lor$ and $\equiv$, which consists of five pairs of equivalences:

>[!definicion] Axioms of propositional logic
> For all propositions $A$, $B$ and $C$:
> 1. **Commutativity:** $A \lor B \equiv B \lor A$ and $A \land B \equiv B \land A$.
> 2. **Associativity:** $(A \lor B) \lor C \equiv A \lor (B \lor C)$ and $(A \land B) \land C \equiv A \land (B \land C)$.
> 3. **Distributivity:** $A \land (B \lor C) \equiv (A \land B) \lor (A \land C)$ and $A \lor (B \land C) \equiv (A \lor B) \land (A \lor C)$.
> 4. **Identity elements:** $A \lor \mathrm{F} \equiv A$ and $A \land \mathrm{T} \equiv A$.
> 5. **Complements:** $A \land \neg A \equiv \mathrm{F}$ and $A \lor \neg A \equiv \mathrm{T}$.
>
> In addition, $\equiv$ is an equivalence relation, that is, it is reflexive, symmetric and transitive, and it has the **substitution property**: if $A \equiv B$, then in any proposition we can replace $A$ by $B$ and we get an equivalent proposition.

Each of the ten axioms is checked with a table. For example, for the first distributive law:

| $A$ | $B$ | $C$ | $B \lor C$ | $A \land (B \lor C)$ | $A \land B$ | $A \land C$ | $(A \land B) \lor (A \land C)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| T | T | T | T | T | T | T | T |
| T | T | F | T | T | T | F | T |
| T | F | T | T | T | F | T | T |
| T | F | F | F | F | F | F | F |
| F | T | T | T | F | F | F | F |
| F | T | F | T | F | F | F | F |
| F | F | T | T | F | F | F | F |
| F | F | F | F | F | F | F | F |

The fifth and eighth columns are equal, so $A \land (B \lor C) \equiv (A \land B) \lor (A \land C)$.

The other connectives are defined from $\neg$, $\land$ and $\lor$, using the equivalences that the tables showed:

>[!definicion] Definition
> - $A \Rightarrow B \coloneqq \neg A \lor B$.
> - $A \Leftarrow B \coloneqq A \lor \neg B$.
> - $A \Leftrightarrow B \coloneqq (A \Rightarrow B) \land (A \Leftarrow B)$, that is, $(\neg A \lor B) \land (A \lor \neg B)$.

## Equivalence as a proposition

The symbol $\equiv$ is used in two ways. On the one hand, $A \equiv B$ is a statement **about** $A$ and $B$: it says that they have the same table. On the other hand, for each concrete case, $A \equiv B$ is itself a proposition, true when $A$ and $B$ have the same value and false when they don't. With this second reading we can operate with equivalences like any other proposition, and its table is:

| $A$ | $B$ | $A \land B$ | $\neg A \land \neg B$ | $A \equiv B$ | $(A \land B) \lor (\neg A \land \neg B)$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| T | T | T | F | T | T |
| T | F | F | F | F | F |
| F | T | F | F | F | F |
| F | F | F | T | T | T |

The fifth and sixth columns are equal, so we can define equivalence with the basic connectives:

>[!definicion] Definition
> $A \equiv B \coloneqq (A \land B) \lor (\neg A \land \neg B)$.

Comparing with the table of the implication, the column of $A \equiv B$ is T in the rows $(\mathrm{T},\mathrm{T})$ and $(\mathrm{F},\mathrm{F})$, just like the column of $A \Leftrightarrow B$: both are true when $A$ and $B$ "go together". In [[Basic Theorems of Logic]] we prove, without tables, that $(A \equiv B) \equiv (A \Leftrightarrow B)$. That is why in practice they are used almost as synonyms.

With the axioms and these definitions, every property of propositional logic can be proved with chains of equivalences, without making tables again. That is what we do in [[Basic Theorems of Logic]].

## Exercises

>[!ejercicio] Exercise
> Make the truth table of $\neg(A \land B) \lor C$, the proposition in the figure.
>>[!demostracion]- Solution
>> We add one column for each node of the tree, from the bottom up:
>>
>> | $A$ | $B$ | $C$ | $A \land B$ | $\neg(A \land B)$ | $\neg(A \land B) \lor C$ |
>> | :---: | :---: | :---: | :---: | :---: | :---: |
>> | T | T | T | T | F | T |
>> | T | T | F | T | F | F |
>> | T | F | T | F | T | T |
>> | T | F | F | F | T | T |
>> | F | T | T | F | T | T |
>> | F | T | F | F | T | T |
>> | F | F | T | F | T | T |
>> | F | F | F | F | T | T |
>>
>> The proposition is false only when $A$ and $B$ are true and $C$ is false.

>[!ejercicio] Exercise
> Show with a table that $(A \land (A \Rightarrow B)) \Rightarrow B$ is a tautology. This tautology is called **modus ponens**, and it is the rule we use every time we conclude something from an implication.
>>[!demostracion]- Solution
>>
>> | $A$ | $B$ | $A \Rightarrow B$ | $A \land (A \Rightarrow B)$ | $(A \land (A \Rightarrow B)) \Rightarrow B$ |
>> | :---: | :---: | :---: | :---: | :---: |
>> | T | T | T | T | T |
>> | T | F | F | F | T |
>> | F | T | T | F | T |
>> | F | F | T | F | T |
>>
>> The last column is always T. Therefore it is a tautology.

>[!ejercicio] Exercise
> Check the associativity axiom $(A \lor B) \lor C \equiv A \lor (B \lor C)$ with a table.
>>[!demostracion]- Solution
>>
>> | $A$ | $B$ | $C$ | $A \lor B$ | $(A \lor B) \lor C$ | $B \lor C$ | $A \lor (B \lor C)$ |
>> | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
>> | T | T | T | T | T | T | T |
>> | T | T | F | T | T | T | T |
>> | T | F | T | T | T | T | T |
>> | T | F | F | T | T | F | T |
>> | F | T | T | T | T | T | T |
>> | F | T | F | T | T | T | T |
>> | F | F | T | F | T | T | T |
>> | F | F | F | F | F | F | F |
>>
>> The fifth and seventh columns are equal. In both, the proposition is false only when $A$, $B$ and $C$ are false.
