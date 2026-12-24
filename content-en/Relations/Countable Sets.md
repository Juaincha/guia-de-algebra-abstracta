---
description: "When two infinite sets have the same size, countable sets, why the integers, the pairs of natural numbers and the rationals are countable, and why the reals are not."
---
For finite sets, "having the same size" means having the same number of elements. For infinite sets, counting doesn't work, but the idea behind counting does: two sets have the same size if their elements can be paired up one to one. In this article we see which infinite sets have the size of the natural numbers, which are called countable, and why there are more real numbers than that.

## Review

A function $f:A \to B$ is **bijective** if it is injective and surjective, and that happens if and only if it has an inverse, by [[Functions]]. The composition of bijections is a bijection.

## The same size

>[!definicion] Definition
> Two sets $A$ and $B$ are **equinumerous** if there is a bijection $A \to B$. A set is **countable** if it is finite or equinumerous with $\mathbb{N}=\{0,1,2,\dots\}$.

An infinite set is countable exactly when its elements can be put in a list $a_0,a_1,a_2,\dots$ without repetitions, in which all of them appear: the bijection is $n \mapsto a_n$.

Equinumerosity is an equivalence relation, as in [[Equivalence Relations]]: the identity gives reflexivity, the inverse of a bijection gives symmetry, and composition gives transitivity.

**Examples.**
- The even natural numbers are countable, with $n \mapsto 2n$. So an infinite set can be equinumerous with a proper part of itself, something that doesn't happen with finite sets.
- The integers are countable, with the list $0,1,-1,2,-2,3,-3,\dots$. The bijection $\mathbb{N} \to \mathbb{Z}$ sends $2k$ to $-k$ and $2k-1$ to $k$.

## Pairs of natural numbers

>[!general] N × N is countable
>>[!teorema] Theorem
>> The set $\mathbb{N} \times \mathbb{N}$ of pairs of natural numbers is countable.
>
>>[!demostracion] Proof
>> We order the pairs by diagonals: first those that add up to $0$, then those that add up to $1$, then those that add up to $2$, and so on. Within each diagonal, we order them by the first coordinate:
>> $$
>> (0,0),\ (0,1),(1,0),\ (0,2),(1,1),(2,0),\ (0,3),\dots
>> $$
>> The diagonal with sum $s$ has $s+1$ pairs, so each pair appears at a finite position in the list, exactly once. That list is a bijection $\mathbb{N} \to \mathbb{N} \times \mathbb{N}$.

![[relaciones-diagonales.svg|A grid of points representing the pairs of natural numbers, with the first number horizontal and the second vertical; an orange line runs along each diagonal, and dotted gray arrows jump from one diagonal to the next; the first ten points carry their number in the list|420]]

*The list runs through the grid by diagonals. Each point lies on some diagonal, so the list reaches it.*

>[!general] Countable unions
>>[!teorema] Theorem
>> 1. A subset of a countable set is countable.
>> 2. If $A_0,A_1,A_2,\dots$ are countable, so is their union.
>
>>[!demostracion] Proof
>> 1. If $A$ is countable, with list $a_0,a_1,\dots$, and $S \subseteq A$, we go through the list and delete the elements that are not in $S$. What remains is a list of $S$, finite or infinite.
>> 2. For each $i$, let $a_{i,0},a_{i,1},\dots$ be a list of $A_i$, repeating elements if $A_i$ is finite, and writing nothing if it is empty. The function $(i,j) \mapsto a_{i,j}$ from a subset of $\mathbb{N} \times \mathbb{N}$ to the union is surjective. Going through the pairs in the order of **N × N is countable** and deleting the elements that have already appeared, we are left with a list of the union without repetitions.

## The rationals are countable

>[!general] Q is countable
>>[!teorema] Theorem
>> The set $\mathbb{Q}$ of rational numbers is countable.
>
>>[!demostracion] Proof
>> For each integer $q \geq 1$, the set $A_q=\big\{\frac{p}{q} : p \in \mathbb{Z}\big\}$ is countable, because $p \mapsto \frac{p}{q}$ is a bijection from $\mathbb{Z}$ to $A_q$. Every rational number is in some $A_q$, so $\mathbb{Q}$ is the union of the $A_q$, and by **countable unions**, it is countable. The $A_q$ overlap, for example $\frac{1}{2} \in A_2$ and $\frac{2}{4} \in A_4$ are the same number, but that doesn't matter, because the proof of **countable unions** removes the repetitions.

This is surprising: between any two rational numbers there are infinitely many rational numbers, and yet they can be put in a list. The list doesn't order them from smallest to largest, because there is no "next" rational number; instead, it goes through them in a different order.

## The reals are not countable

>[!general] R is uncountable
>>[!teorema] Theorem
>> The interval $[0,1)$, and therefore $\mathbb{R}$, is not countable.
>
>>[!demostracion] Proof
>> Suppose there is a list $x_0,x_1,x_2,\dots$ of all the numbers in $[0,1)$, and let's write each one in decimal, $x_n=0.d_{n0}d_{n1}d_{n2}\dots$, not ending in infinitely many $9$s. We build a number $y=0.e_0e_1e_2\dots$ by changing the diagonal: $e_n=5$ if $d_{nn} \neq 5$, and $e_n=4$ if $d_{nn}=5$. Then $y \in [0,1)$, it doesn't end in $9$s, and its $n$-th decimal digit is different from that of $x_n$, so $y \neq x_n$ for all $n$. That contradicts the list containing all the numbers in $[0,1)$. If $\mathbb{R}$ were countable, its subset $[0,1)$ would be too, by **countable unions**.

![[relaciones-diagonal-de-cantor.svg|A table with the decimal digits of x0 to x5, one row per number, with the first digit of x0, the second of x1, the third of x2 and so on highlighted in orange, forming a diagonal. Below, separated by a line, the number y with the digits 5, 4, 5, 5, 5, 5 in turquoise|520]]

*The beginning of an arbitrary list of numbers in $[0,1)$, with the diagonal in orange. The number $y$, in turquoise, has a $5$ in place $n$, except where the diagonal has a $5$, where it puts a $4$. So $y$ differs from $x_0$ in the first decimal digit, from $x_1$ in the second, and in general from $x_n$ in decimal digit $n+1$, and it can't be in any row.*

Two details of the proof deserve an explanation. The first is why we require decimal expansions that don't end in infinitely many $9$s: the same number can have two expansions, like $0.1999\ldots=0.2000\ldots$, and if both were allowed, $y$ could differ from $x_n$ in a digit and still be the same number. With the condition, each number in $[0,1)$ has a single expansion, and two different expansions are two different numbers. The second is why the new digits are $4$ and $5$: this way $y$ has no $9$, and no $0$ either, and its expansion is one of the allowed ones, so differing in a digit really does mean being a different number.

The proof doesn't say that the list is missing **one** number: it says that **any** list is missing some number. If we add $y$ at the start of the list, the argument applied to the new list produces another missing number.

This is **Cantor's diagonal argument**. Together with the fact that the algebraic numbers are countable, it gives the existence of transcendental numbers, as we see in [[Transcendental Numbers]].

## Exercises

>[!ejercicio] Exercise
> Prove that the set of polynomials with integer coefficients is countable.
>>[!demostracion]- Solution
>> For each degree $d$, a polynomial of degree at most $d$ is a list of $d+1$ integers. The set $\mathbb{Z}^{d+1}$ is countable, by induction on $d$ with **N × N is countable**, because $\mathbb{Z}$ is equinumerous with $\mathbb{N}$ and $\mathbb{Z}^{d+1}=\mathbb{Z}^d \times \mathbb{Z}$. The union over all degrees is countable, by **countable unions**.

>[!ejercicio] Exercise
> Prove that the set of all subsets of $\mathbb{N}$ is not countable.
>>[!demostracion]- Solution
>> Suppose that $S_0,S_1,S_2,\dots$ is a list of all the subsets of $\mathbb{N}$. Let $T=\{n \in \mathbb{N} : n \notin S_n\}$. If $T=S_m$ for some $m$, then $m \in T$ if and only if $m \notin S_m=T$, which is impossible. Hence $T$ is not in the list. It is the same diagonal idea: $T$ differs from each $S_n$ at the number $n$.

>[!ejercicio] Exercise
> Give an explicit bijection between $(0,1)$ and $(0,2)$, and another between $(0,1)$ and $(1,\infty)$.
>>[!demostracion]- Solution
>> $x \mapsto 2x$ is a bijection from $(0,1)$ to $(0,2)$, with inverse $y \mapsto y/2$. And $x \mapsto \frac{1}{x}$ is a bijection from $(0,1)$ to $(1,\infty)$, whose inverse is computed with the same formula, $y \mapsto \frac{1}{y}$. So a short interval and an infinite one have the same size in this sense.
