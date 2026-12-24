---
description: "The quantifiers for all and there exists, how they are negated, why their order matters, and how the definitions of the guide are translated with them."
---
The propositions of [[Introduction to Propositional Logic]] are fixed statements, such as "$7$ is prime". But almost every statement in the guide talks about many objects at once: "for all $a \in G$, $a·e=a$" or "there exists a $b$ such that $a·b=e$". To write them we need quantifiers. Throughout the article, $X$ and $Y$ are nonempty sets, unless stated otherwise.

## Predicates

>[!definicion] Definition
> A **predicate** on $X$ is a statement $P(x)$ that depends on an element $x \in X$ and that, for each concrete $x$, is a proposition.

For example, if $X=\mathbb{N}$, "$P(x)$: $x$ is prime" is a predicate. $P(7)$ is a true proposition and $P(4)$ is a false proposition, but $P(x)$ on its own is neither true nor false until we say what $x$ is. Connectives apply to predicates just as they do to propositions: $P(x) \land Q(x)$, $\neg P(x)$, $P(x) \Rightarrow Q(x)$, etc.

## For all and there exists

There are two basic ways of turning a predicate into a proposition without choosing a concrete $x$.

>[!definicion] Definition
> 1. $\forall x \in X,\ P(x)$, read "for all $x$ in $X$, $P(x)$", is true if $P(x)$ is true for every $x \in X$, and false if there is some $x$ for which it is false. The symbol $\forall$ is the **universal quantifier**.
> 2. $\exists x \in X,\ P(x)$, read "there exists an $x$ in $X$ such that $P(x)$", is true if $P(x)$ is true for at least one $x \in X$, and false if it is false for all of them. The symbol $\exists$ is the **existential quantifier**.
> 3. $\exists!\, x \in X,\ P(x)$, read "there exists a unique $x$ in $X$ such that $P(x)$", is true if there is exactly one $x$ that satisfies $P(x)$.

When $X$ is finite, say $X=\{x_1,\dots,x_n\}$, the quantifiers are long conjunctions and disjunctions:

$$
\forall x \in X,\ P(x) \equiv P(x_1) \land \cdots \land P(x_n), \qquad \exists x \in X,\ P(x) \equiv P(x_1) \lor \cdots \lor P(x_n).
$$

In infinite sets we can't write it like this, but the idea is the same: $\forall$ is an "and" over all the elements, and $\exists$ is an "or".

Two notational details are used throughout the guide without being said:

- **The letter doesn't matter.** In $\forall x \in X,\ P(x)$, the letter $x$ is just a name for "any element", and it can be replaced by another one that is not in use: $\forall x \in \mathbb{Z},\ x^2 \geq 0$ and $\forall t \in \mathbb{Z},\ t^2 \geq 0$ say exactly the same thing. That is why $x$ is called a **dummy variable**, like the index of a sum, $\sum_{i=1}^n i=\sum_{j=1}^n j$. By contrast, in "$x^2 \geq 4$" with no quantifier, the letter $x$ does matter: it is an unknown, and the statement depends on what it is.
- **The domain is part of the quantifier.** $\forall x \in X,\ P(x)$ is shorthand for $\forall x,\ (x \in X \Rightarrow P(x))$, and $\exists x \in X,\ P(x)$ is shorthand for $\exists x,\ (x \in X \land P(x))$. The domain matters: $\exists x \in \mathbb{Z},\ 2x=1$ is false, but $\exists x \in \mathbb{Q},\ 2x=1$ is true, with $x=\frac{1}{2}$.

Uniqueness can be written with the other two quantifiers. "There exists a unique $x$ with $P(x)$" says that one exists, and that any two that satisfy $P$ are equal:

$$
\exists!\, x \in X,\ P(x) \equiv \big(\exists x \in X,\ P(x)\big) \land \big(\forall x,y \in X,\ (P(x) \land P(y)) \Rightarrow x=y\big).
$$

This is how, for example, the **uniqueness of the identity** was proved in [[Basic Properties]]: we take two identities and prove that they are equal.

## Negating a quantifier

>[!general] Negation of quantifiers
>>[!teorema] Theorem
>> $\neg(\forall x \in X,\ P(x)) \equiv \exists x \in X,\ \neg P(x)$ and $\neg(\exists x \in X,\ P(x)) \equiv \forall x \in X,\ \neg P(x)$.
>
>>[!demostracion] Proof
>> $\forall x \in X,\ P(x)$ is false if and only if there is some $x$ for which $P(x)$ is false, that is, for which $\neg P(x)$ is true. That is what $\exists x \in X,\ \neg P(x)$ says. In the same way, $\exists x \in X,\ P(x)$ is false if and only if $P(x)$ is false for all $x$, that is, if $\neg P(x)$ is true for all $x$. When $X$ is finite, these are exactly **De Morgan's laws** from [[Basic Theorems of Logic]] applied to the long conjunction and disjunction.

Combining this theorem with the basic theorems we can negate any statement, from the outside in: each $\forall$ is changed to $\exists$, each $\exists$ to $\forall$, and the negation moves in all the way to the predicate. For example, a group $G$ is abelian if $\forall a,b \in G,\ a·b=b·a$. Hence $G$ is **not** abelian if

$$
\neg(\forall a,b \in G,\ a·b=b·a) \equiv \exists a,b \in G,\ a·b \neq b·a.
$$

That is why, to prove that a "for all" statement is false, a **counterexample** is enough: a single element for which it fails. This is how we proved in [[Definitions of a Group]] that the Rubik's cube is not abelian, by showing two moves that don't commute.

When there are several quantifiers, we negate them one at a time, from the outside in. For example, the identity axiom says that $\exists e \in G\ \forall a \in G,\ (a·e=a \land e·a=a)$. Its negation is computed like this:

$$
\begin{aligned}
\neg\big(\exists e \in G\ \forall a \in G,\ (a·e=a \land e·a=a)\big) &\equiv \forall e \in G\ \neg\big(\forall a \in G,\ (a·e=a \land e·a=a)\big) \\
&\equiv \forall e \in G\ \exists a \in G,\ \neg(a·e=a \land e·a=a) \\
&\equiv \forall e \in G\ \exists a \in G,\ (a·e \neq a \lor e·a \neq a).
\end{aligned}
$$

In the first step we negate the outer $\exists$, in the second the remaining $\forall$, and in the third we use **De Morgan's laws**. In words: $G$ has no identity if, for each candidate $e$, there is some $a$ that gives it away, because $a·e \neq a$ or $e·a \neq a$. The $a$ that gives away each candidate can be different.

To negate an implication inside a quantifier we use that $\neg(A \Rightarrow B) \equiv A \land \neg B$, which is an exercise in [[Basic Theorems of Logic]]. For example, $A \subseteq B$ means $\forall x,\ (x \in A \Rightarrow x \in B)$, so $A \not\subseteq B$ means $\exists x,\ (x \in A \land x \notin B)$: there is an element of $A$ that is not in $B$.

## Order matters

Two quantifiers of the same kind can be swapped: $\forall x\, \forall y$ is the same as $\forall y\, \forall x$, and $\exists x\, \exists y$ is the same as $\exists y\, \exists x$. But a $\forall$ and an $\exists$ cannot be swapped. Let's compare, in $\mathbb{Z}$:

- $\forall x\ \exists y,\ x<y$: "for each integer there is a larger one". It is true, because given $x$ we can just take $y=x+1$.
- $\exists y\ \forall x,\ x<y$: "there is an integer larger than all of them". It is false, because no $y$ is larger than $y+1$.

In the first one, $y$ can depend on $x$. In the second one, the same $y$ has to work for all of them.

When $X$ and $Y$ are finite, the difference can be seen in a table with one row for each $x$ and one column for each $y$, where the cell $(x,y)$ is colored if $P(x,y)$ is true. Reading $\forall x\ \exists y$ as "for every $x$, one of the $y$'s", it says that **each row** has at least one colored cell. By contrast, $\exists y\ \forall x$ says that **some column** is colored all the way.

![[logica-orden-de-cuantificadores.svg|Two five-by-five tables with rows x1 to x5 and columns y1 to y5. In the left one each row has exactly one green cell, each in a different column. In the right one the column y3 is entirely green and marked with an orange border. Below each table it says which of the two quantified statements is true|640]]

*The green cells are the pairs with $P(x,y)$ true. On the left, each row has a green cell, so $\forall x\ \exists y,\ P(x,y)$ is true, but no column is complete, so $\exists y\ \forall x,\ P(x,y)$ is false. On the right, the column of $y_3$, with an orange border, is complete, and both statements are true. A complete column always gives a cell in each row, which is why $\exists y\ \forall x$ implies $\forall x\ \exists y$, but not the other way around.* This difference shows up in the group axioms of [[Definitions of a Group]]:

- **Identity:** $\exists e \in G\ \forall a \in G,\ a·e=e·a=a$. There is one and the same $e$ that works for all elements.
- **Inverse:** $\forall a \in G\ \exists b \in G,\ a·b=b·a=e$. Each element has its own inverse, which depends on $a$.

## The empty set

If $X=\emptyset$, the statement $\forall x \in X,\ P(x)$ is true, whatever $P$ is, because there is no $x$ for which it fails. We say that it is **vacuously true**. For the same reason, $\exists x \in \emptyset,\ P(x)$ is always false. It is the same idea that makes $\mathrm{F} \Rightarrow B$ true: a promise about something that doesn't happen is not broken. For example, the empty set is a subset of any set $A$, because $\forall x,\ (x \in \emptyset \Rightarrow x \in A)$ is true: the hypothesis $x \in \emptyset$ is always false.

## Exercises

>[!ejercicio] Exercise
> A function $f: X \to Y$ is injective if $\forall a,b \in X,\ f(a)=f(b) \Rightarrow a=b$. Write what it means for $f$ **not** to be injective.
>>[!demostracion]- Solution
>> By the **negation of quantifiers** and because $\neg(A \Rightarrow B) \equiv A \land \neg B$:
>>
>> $$
>> \neg(\forall a,b \in X,\ f(a)=f(b) \Rightarrow a=b) \equiv \exists a,b \in X,\ f(a)=f(b) \land a \neq b.
>> $$
>>
>> That is, $f$ is not injective if there are two different elements with the same image.

>[!ejercicio] Exercise
> Let $H \subseteq G$. Negate the statement "$\forall a,b \in H,\ a·b^{-1} \in H$", which is the condition of the **one-step test** in [[Subgroups]].
>>[!demostracion]- Solution
>> By the **negation of quantifiers**, the negation is $\exists a,b \in H,\ a·b^{-1} \notin H$. That is, to show that a nonempty $H$ is not a subgroup, it is enough to find two elements $a,b \in H$ with $a·b^{-1} \notin H$.

>[!ejercicio] Exercise
> Decide whether each statement is true in $\mathbb{R}$, and justify your answer:
> 1. $\forall x\ \exists y,\ x+y=0$.
> 2. $\exists y\ \forall x,\ x+y=0$.
> 3. $\exists y\ \forall x,\ x·y=0$.
>>[!demostracion]- Solution
>> 1. True: given $x$, $y=-x$ satisfies $x+y=0$.
>> 2. False: if there were such a $y$, with $x=0$ we would get $y=0$, and with $x=1$ we would get $1+0=0$, which is false.
>> 3. True: $y=0$ satisfies $x·0=0$ for all $x$. Note that in this one the same $y$ works for all of them, while in the first one $y$ depends on $x$.
