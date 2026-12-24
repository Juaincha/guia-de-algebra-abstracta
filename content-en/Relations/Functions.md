---
description: "Functions seen as special relations, injective, surjective and bijective functions, composition, and why a function has an inverse if and only if it is bijective."
---
Functions show up throughout the guide: group homomorphisms, isomorphisms, permutations, actions. It almost always matters whether they are injective, surjective or bijective. In this article we see what a function is in the language of relations, those three properties, how functions are composed, and when a function can be undone.

## Functions as relations

In [[Relations/index|Relations]] we saw that a relation on $A$ is a subset of $A \times A$. With two different sets, a **relation from $A$ to $B$** is a subset of $A \times B$. A function is a relation from $A$ to $B$ in which each element of $A$ is related to exactly one element of $B$.

>[!definicion] Definition
> A **function** $f:A \to B$ is a relation from $A$ to $B$ such that, for every $a \in A$, there is a unique $b \in B$ with $(a,b)$ in the relation. That $b$ is written $f(a)$. The set $A$ is the **domain** of $f$, and $B$ is the **codomain**.

![[relaciones-funciones.svg|Four arrow diagrams between two ovals. The first is a function: exactly one arrow leaves each point on the left. The second is not a function because two arrows leave one point. The third is not a function because no arrow leaves one point. The fourth is a function even though two arrows arrive at the same point|640]]

*Only the first and the last, marked with $\checkmark$, are functions. What is required is that exactly one arrow leaves each point on the left. On the right, several arrows may arrive at a point, or none.*

Two functions $f,g:A \to B$ are equal if $f(a)=g(a)$ for all $a \in A$, because then they are the same subset of $A \times B$.

The **image** of $f$ is the set of values it takes, $\mathrm{Im}\,f=\{f(a) : a \in A\} \subseteq B$. It need not be all of $B$.

## Injective, surjective and bijective

>[!definicion] Definition
> Let $f:A \to B$.
> 1. $f$ is **injective** if distinct elements go to distinct values: for all $a_1,a_2 \in A$, $f(a_1)=f(a_2)$ implies $a_1=a_2$.
> 2. $f$ is **surjective** if it takes every value: for every $b \in B$ there is an $a \in A$ with $f(a)=b$. That is, $\mathrm{Im}\,f=B$.
> 3. $f$ is **bijective** if it is injective and surjective.

In arrow diagrams: $f$ is injective if **at most** one arrow arrives at each point on the right, surjective if **at least** one arrives, and bijective if **exactly** one arrives. A bijective function pairs up the elements of $A$ with those of $B$, one to one.

**Examples.**
- $f:\mathbb{Z} \to \mathbb{Z}$, $f(n)=2n$, is injective, because $2n_1=2n_2$ implies $n_1=n_2$, but not surjective, because $1$ is not even.
- $g:\mathbb{Z} \to \{0,1\}$, which sends each integer to its remainder on division by $2$, is surjective but not injective: $g(0)=g(2)$.
- $h:\mathbb{R} \to \mathbb{R}$, $h(x)=x^3$, is bijective: each real number has a unique real cube root.
- $x \mapsto x^2$ is neither injective nor surjective from $\mathbb{R}$ to $\mathbb{R}$, but it is bijective from $[0,\infty)$ to $[0,\infty)$. Whether a function has a property depends on its domain and codomain, not just on the formula.

>[!general] Functions between finite sets of the same size
>>[!teorema] Theorem
>> Let $A$ and $B$ be finite sets with the same number of elements, and let $f:A \to B$. Then $f$ is injective if and only if it is surjective.
>
>>[!demostracion] Proof
>> Let $n$ be the number of elements of $A$ and of $B$. If $f$ is injective, the $n$ values $f(a)$ are distinct, so $\mathrm{Im}\,f$ has $n$ elements inside $B$, which has $n$, and it is all of $B$. If $f$ is not injective, two elements of $A$ go to the same value, so $\mathrm{Im}\,f$ has at most $n-1$ elements, and it is not all of $B$.

With this theorem, in a finite group it is enough to see that a function from the group to itself is injective to know that it is bijective. For example, multiplication by a fixed element, which we saw is bijective in [[Bijectivity of the Product and Order]], is injective by the cancellation laws, and that alone would be enough. For infinite sets this is false: $n \mapsto 2n$ from $\mathbb{Z}$ to $\mathbb{Z}$ is injective and not surjective.

**A practical way to decide.** To see whether $f$ is injective or surjective, it helps to set up the equation $f(a)=b$ with $b$ fixed and ask how many solutions $a$ it has. The function is injective if for each $b$ there is **at most** one solution, surjective if there is **at least** one, and bijective if there is **exactly** one. For example, for $f:\mathbb{R} \to \mathbb{R}$, $f(x)=3x-2$, the equation $3x-2=b$ has the unique solution $x=\frac{b+2}{3}$ for each $b$, so $f$ is bijective. With $f:\mathbb{Z} \to \mathbb{Z}$ and the same formula, the solution $\frac{b+2}{3}$ is an integer only when $3 \mid b+2$, so $f$ is still injective but no longer surjective: $b=0$ has no solution.

## Composition

>[!definicion] Definition
> If $f:A \to B$ and $g:B \to C$, the **composition** $g \circ f:A \to C$ is the function $(g \circ f)(a)=g(f(a))$.

It is read from right to left: first $f$, then $g$. Composition is associative, $h \circ (g \circ f)=(h \circ g) \circ f$, because both send $a$ to $h(g(f(a)))$. The **identity** $\mathrm{id}_A:A \to A$, $\mathrm{id}_A(a)=a$, is neutral: $f \circ \mathrm{id}_A=f$ and $\mathrm{id}_B \circ f=f$.

>[!general] Composition of injective and surjective functions
>>[!teorema] Theorem
>> Let $f:A \to B$ and $g:B \to C$.
>> 1. If $f$ and $g$ are injective, $g \circ f$ is injective.
>> 2. If $f$ and $g$ are surjective, $g \circ f$ is surjective.
>> 3. If $f$ and $g$ are bijective, $g \circ f$ is bijective.
>
>>[!demostracion] Proof
>> 1. If $g(f(a_1))=g(f(a_2))$, since $g$ is injective, $f(a_1)=f(a_2)$, and since $f$ is injective, $a_1=a_2$.
>> 2. Given $c \in C$, since $g$ is surjective there is a $b$ with $g(b)=c$, and since $f$ is surjective there is an $a$ with $f(a)=b$. Then $g(f(a))=c$.
>> 3. It follows from the two previous points.

## Inverse functions

>[!definicion] Definition
> A function $g:B \to A$ is an **inverse** of $f:A \to B$ if $g \circ f=\mathrm{id}_A$ and $f \circ g=\mathrm{id}_B$.

>[!general] Inverse and bijectivity
>>[!teorema] Theorem
>> A function $f:A \to B$ has an inverse if and only if it is bijective. In that case, the inverse is unique, and it is written $f^{-1}$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: Let $g$ be an inverse. If $f(a_1)=f(a_2)$, applying $g$ gives $a_1=a_2$, so $f$ is injective. Given $b \in B$, the element $a=g(b)$ satisfies $f(a)=f(g(b))=b$, so $f$ is surjective.
>> - _Direction $\Leftarrow$_: If $f$ is bijective, for each $b \in B$ there is a unique $a$ with $f(a)=b$: it exists because $f$ is surjective, and it is unique because it is injective. Let $g(b)$ be that $a$. By construction, $f(g(b))=b$, and for $a \in A$, $g(f(a))$ is the unique element that $f$ sends to $f(a)$, which is $a$.
>> - _Uniqueness_: if $g$ and $g'$ are inverses, $g=g \circ \mathrm{id}_B=g \circ (f \circ g')=(g \circ f) \circ g'=\mathrm{id}_A \circ g'=g'$.

In particular, the bijections from a set $A$ to itself, with composition, form a group: composition is associative, the identity is neutral, and each bijection has an inverse, which is also bijective. That is the group of permutations of $A$, which in [[Symmetric Group]] is called $S_n$ when $A=\{1,\dots,n\}$.

## Exercises

>[!ejercicio] Exercise
> Decide whether $f:\mathbb{Z} \to \mathbb{Z}$, $f(n)=n+5$, and $g:\mathbb{N} \to \mathbb{N}$, $g(n)=n+5$, are injective, surjective or bijective.
>>[!demostracion]- Solution
>> Both are injective, because $n_1+5=n_2+5$ implies $n_1=n_2$. $f$ is surjective, because $m=f(m-5)$, so it is bijective. $g$ is not surjective, because the natural numbers less than $6$ are not of the form $n+5$ with $n \in \mathbb{N}=\{1,2,3,\dots\}$. If $0$ is counted as a natural number, the smallest value of $g$ is $5$, and the missing ones are $0,1,2,3,4$. In both cases $g$ is not bijective.

>[!ejercicio] Exercise
> Prove that if $g \circ f$ is injective, then $f$ is injective, and that if $g \circ f$ is surjective, then $g$ is surjective.
>>[!demostracion]- Solution
>> If $f(a_1)=f(a_2)$, applying $g$ gives $g(f(a_1))=g(f(a_2))$, and since $g \circ f$ is injective, $a_1=a_2$. If $c \in C$, there is an $a$ with $g(f(a))=c$, so $b=f(a)$ satisfies $g(b)=c$.

>[!ejercicio] Exercise
> How many functions are there from a set of $3$ elements to one of $2$? How many are surjective? How many injective?
>>[!demostracion]- Solution
>> Each of the $3$ elements can go to either of the $2$, so there are $2^3=8$ functions. The ones that are not surjective are the $2$ constant functions, so $6$ are surjective. None is injective: with $3$ elements and only $2$ values, two of them go to the same value.
