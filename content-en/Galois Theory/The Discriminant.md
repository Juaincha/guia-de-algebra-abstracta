---
description: "The discriminant of a polynomial, the product of the squares of the differences of its roots: why it lies in the field of the coefficients, how to compute it for the quadratic and the cubic, and how it tells whether the Galois group lies inside the alternating group. With this we decide whether the group of a cubic is A_3 or S_3."
---
In [[Galois Extensions]] we saw that the Galois group of a polynomial with $n$ distinct roots is a subgroup of $S_n$, because it permutes the roots. Knowing which subgroup it is tends to be hard. There is an easier question that is answered by a single number: is the Galois group inside the alternating group $A_n$ from [[Sign of a Permutation and the Alternating Group]], that is, does it use only even permutations? The number that answers it is the **discriminant**, the generalization of the $b^2-4c$ of the quadratic equation.

Throughout the article, $K \subseteq \mathbb{C}$ is a field, $f \in K[x]$ is monic of degree $n \geq 2$ with distinct roots $\alpha_1,\dots,\alpha_n$, and $L=K(\alpha_1,\dots,\alpha_n)$ is its splitting field, from [[Splitting Field]], with group $G=\mathrm{Gal}(L/K)$.

## Definition

>[!definicion] Definition
> Let $\delta=\prod_{i<j}(\alpha_j-\alpha_i)$. The **discriminant** of $f$ is $\Delta=\delta^2=\prod_{i<j}(\alpha_j-\alpha_i)^2$.

Since the roots are distinct, $\delta \neq 0$ and $\Delta \neq 0$. The number $\delta$ depends on the order in which the roots are numbered, but only up to sign, and $\Delta$ does not depend on it. In fact:

>[!general] The discriminant lies in K
>>[!teorema] Theorem
>> $\Delta \in K$.
>
>>[!demostracion] Proof
>> The polynomial $\prod_{i<j}(x_j-x_i)^2 \in K[x_1,\dots,x_n]$ is symmetric: a permutation of the variables changes each factor $x_j-x_i$ into another one of the form $\pm(x_l-x_k)$, going through every pair once, and the square erases the signs. By the consequence of the **fundamental theorem of symmetric polynomials**, from [[Symmetric Polynomials]], its value at the roots of $f$ lies in $K$.

**The quadratic.** For $f=x^2+bx+c$, by an exercise of [[Symmetric Polynomials]], $\Delta=(\alpha_2-\alpha_1)^2=b^2-4c$.

## How the group acts on δ

A permutation of the roots changes each factor of $\delta$ into another one, with a minus sign for each pair that ends up in reversed order. It is the same computation as in the **product formula** for the sign, in [[Sign of a Permutation and the Alternating Group]].

>[!general] The group multiplies δ by the sign
>>[!teorema] Theorem
>> If $\sigma \in G$ permutes the roots according to $\pi \in S_n$, that is, $\sigma(\alpha_i)=\alpha_{\pi(i)}$, then $\sigma(\delta)=\mathrm{sgn}(\pi)\,\delta$.
>
>>[!demostracion] Proof
>> $\sigma(\delta)=\prod_{i<j}(\alpha_{\pi(j)}-\alpha_{\pi(i)})$. Since $\pi$ is bijective, as $\{i,j\}$ runs through all pairs, so does $\{\pi(i),\pi(j)\}$, so each factor is $\pm(\alpha_l-\alpha_k)$ with $k<l$, and each pair appears once. The sign is $-$ exactly when $\pi(i)>\pi(j)$, that is, at each inversion of $\pi$. Hence $\sigma(\delta)=(-1)^{N(\pi)}\delta=\mathrm{sgn}(\pi)\,\delta$.

With three roots, $\delta=(\alpha_2-\alpha_1)(\alpha_3-\alpha_1)(\alpha_3-\alpha_2)$. If $\sigma$ swaps $\alpha_1$ and $\alpha_2$ and fixes $\alpha_3$,
$$
\sigma(\delta)=(\alpha_1-\alpha_2)(\alpha_3-\alpha_2)(\alpha_3-\alpha_1)=-\delta,
$$
because the first factor changed sign and the other two only changed places. If instead $\sigma$ rotates the roots, $\alpha_1 \mapsto \alpha_2 \mapsto \alpha_3 \mapsto \alpha_1$,
$$
\sigma(\delta)=(\alpha_3-\alpha_2)(\alpha_1-\alpha_2)(\alpha_1-\alpha_3)=\delta,
$$
because two factors changed sign. So $\delta$ works as an "orientation" of the roots: even permutations preserve it and odd ones reverse it.

>[!general] The discriminant and the alternating group
>>[!teorema] Theorem
>> The Galois group $G$, seen as a subgroup of $S_n$, is contained in $A_n$ if and only if $\delta \in K$, that is, if and only if $\Delta$ is the square of an element of $K$.
>
>>[!demostracion] Proof
>> By **the fixed field of the Galois group**, from [[Galois Extensions]], an element of $L$ lies in $K$ if and only if every $\sigma \in G$ fixes it. By the previous theorem, $\sigma(\delta)=\delta$ if and only if $\mathrm{sgn}(\pi)=1$, because $\delta \neq 0$. Hence $\delta \in K$ if and only if all the permutations in $G$ are even. Finally, if $\Delta=c^2$ with $c \in K$, then $\delta=\pm c \in K$, and conversely, if $\delta \in K$, $\Delta=\delta^2$ is a square in $K$.

## The cubic

First, a simplification. If $f=x^3+ax^2+bx+c$, the polynomial $g(x)=f\left(x-\frac{a}{3}\right)$ has no $x^2$ term: when we expand, the $x^2$ term of $\left(x-\frac{a}{3}\right)^3$ is $-ax^2$, and it cancels with the $ax^2$ of $a\left(x-\frac{a}{3}\right)^2$. The roots of $g$ are the $\alpha_i+\frac{a}{3}$, so none of the differences $\alpha_j-\alpha_i$ change, and $g$ has the same discriminant as $f$. Neither the splitting field changes, because $\frac{a}{3} \in K$, nor the Galois group. That is why it is enough to study cubics with no $x^2$ term, and for them there is a formula.

>[!general] Discriminant of the cubic
>>[!teorema] Theorem
>> The discriminant of $x^3+px+q$ is $\Delta=-4p^3-27q^2$.
>
>>[!demostracion] Proof
>> _A formula with the derivative._ Since $f=(x-\alpha_1)(x-\alpha_2)(x-\alpha_3)$, by the product rule, $f'(\alpha_1)$ is the sum of three terms, but only the one without the factor $x-\alpha_1$ survives: $f'(\alpha_1)=(\alpha_1-\alpha_2)(\alpha_1-\alpha_3)$. The same holds for the other roots, and when we multiply, each pair $\{i,j\}$ appears twice, as $\alpha_i-\alpha_j$ and as $\alpha_j-\alpha_i$. Thus $f'(\alpha_1)f'(\alpha_2)f'(\alpha_3)=(-1)^3\Delta=-\Delta$.
>>
>> _The computation._ Suppose $q \neq 0$, so no root is $0$. From $\alpha^3=-p\alpha-q$ we get $f'(\alpha)=3\alpha^2+p=\frac{3\alpha^3+p\alpha}{\alpha}=\frac{-2p\alpha-3q}{\alpha}$. The product of the denominators is $\alpha_1\alpha_2\alpha_3=-q$, by **Vieta's formulas**. For the numerator, with $c=-3q$ and $d=2p$,
>>
>> $$
>> \prod_i(c-d\alpha_i)=c^3-c^2d\,e_1+c\,d^2e_2-d^3e_3=-27q^3+(-3q)(4p^2)p-8p^3(-q)=-27q^3-4p^3q,
>> $$
>>
>> using $e_1=0$, $e_2=p$ and $e_3=-q$. Dividing, $-\Delta=\frac{-27q^3-4p^3q}{-q}=27q^2+4p^3$. If $q=0$, the roots are $0$ and $\pm\sqrt{-p}$, and directly $\Delta=(-p)(-p)(4·(-p))=-4p^3$.

If $f$ is irreducible, $[K(\alpha_1):K]=3$ divides the order of $G$ by the **tower law**, so $G$ is a subgroup of $S_3$ with $3$ or $6$ elements: $A_3$ or $S_3$. The discriminant decides which.

**$x^3-2$ over $\mathbb{Q}$.** With $p=0$ and $q=-2$, $\Delta=-27·4=-108$, which is not a square in $\mathbb{Q}$, because it is negative. The group is $S_3$, as we saw in [[The Galois Group of x³-2]].

**$x^3-3x+1$ over $\mathbb{Q}$.** It is irreducible, because its possible rational roots $\pm 1$ give $-1$ and $3$. With $p=-3$ and $q=1$, $\Delta=-4(-27)-27=81=9^2$. The group is $A_3 \cong \mathbb{Z}_3$: rotating the three roots is an automorphism, but swapping only two of them is not. In particular, the splitting field is $\mathbb{Q}(\alpha_1)$, of degree $3$: from one root we get the other two.

## The sign of the discriminant

For a polynomial with real coefficients, the sign of $\Delta$ tells how many real roots it has. If all the roots are real, $\delta$ is real and $\Delta=\delta^2>0$. For the cubic, if only one root $\alpha_1$ is real, the other two are conjugate, $\alpha_3=\bar{\alpha}_2$, and

$$
\Delta=\big((\alpha_2-\alpha_1)(\bar{\alpha}_2-\alpha_1)\big)^2(\bar{\alpha}_2-\alpha_2)^2=|\alpha_2-\alpha_1|^4\,(-2i\,\mathrm{Im}\,\alpha_2)^2<0,
$$

because $(-2i\,\mathrm{Im}\,\alpha_2)^2=-4(\mathrm{Im}\,\alpha_2)^2$. So a real cubic has three real roots if $\Delta>0$ and only one if $\Delta<0$.

![[galois-discriminante-cubicas.svg|Two graphs side by side. On the left, the curve y equals x cubed minus 3x plus 1, which crosses the axis three times, labeled discriminant equals 81. On the right, the curve y equals x cubed minus 2, which crosses the axis once, labeled discriminant equals minus 108|560]]

*$x^3-3x+1$ has $\Delta=81>0$ and three real roots; $x^3-2$ has $\Delta=-108<0$ and only one.*

## Exercises

>[!ejercicio] Exercise
> Compute the discriminant of $x^3-7x+6$ and explain the result.
>>[!demostracion]- Solution
>> $\Delta=-4(-343)-27·36=1372-972=400=20^2$. But the polynomial is not irreducible: $x^3-7x+6=(x-1)(x-2)(x+3)$, and $\delta=\pm(2-1)(-3-1)(-3-2)=\pm 20$. Its roots are rational, the Galois group is trivial, and it is contained in $A_3$.

>[!ejercicio] Exercise
> Prove that the Galois group of $x^3-4x+2$ over $\mathbb{Q}$ is $S_3$.
>>[!demostracion]- Solution
>> It is irreducible by **Eisenstein's criterion** with $p=2$, from [[Irreducible Polynomials]]. With $p=-4$ and $q=2$, $\Delta=-4(-64)-27·4=256-108=148$, which is not a square, because $12^2=144<148<169=13^2$. Hence the group is not contained in $A_3$, and it is $S_3$.

>[!ejercicio] Exercise
> Prove that if the Galois group of an irreducible cubic with coefficients in a field $K \subseteq \mathbb{R}$ is $A_3$, then its three roots are real.
>>[!demostracion]- Solution
>> If the group is $A_3$, $\Delta$ is a square in $K \subseteq \mathbb{R}$, so $\Delta>0$, and by **the sign of the discriminant**, the three roots are real. Another way: complex conjugation, restricted to $L$, is an element of $G$, and if there were exactly two non-real roots, it would be the transposition that swaps them, which is not in $A_3$.
