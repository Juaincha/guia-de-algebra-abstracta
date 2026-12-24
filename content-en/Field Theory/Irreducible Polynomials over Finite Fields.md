---
description: "How x^(p^n) - x factors over Z_p: it is the product of all the monic irreducible polynomials whose degree divides n. From this we get how many irreducibles there are of each degree, and that there is always at least one."
---
To build $\mathbb{F}_{p^n}$ as in [[Finite Fields]] we need an irreducible polynomial of degree $n$ in $\mathbb{Z}_p[x]$. For small degrees one can be found by trial, but does one always exist? How many are there? In this article we see that the answer is hidden in the factorization of a single polynomial, $x^{p^n}-x$, the same one from [[Existence and Uniqueness of Finite Fields]].

## An example

In $\mathbb{Z}_2[x]$, the polynomial $x^8-x$ factors as

$$
x^8-x=x\,(x+1)\,(x^3+x+1)\,(x^3+x^2+1).
$$

The first two factors have degree $1$, and the other two are irreducible of degree $3$, by the **root criterion** from [[Polynomials over a Field]], because they have no roots in $\mathbb{Z}_2$. And they are not just any two irreducibles of degree $3$: they are **all** the monic irreducibles of degree $3$ in $\mathbb{Z}_2[x]$. The polynomials of degree $3$ without the root $0$ have constant term $1$, and those without the root $1$ have an odd number of coefficients equal to $1$; the only ones satisfying both conditions are those two. The factorization can be checked by multiplying, with coefficients in $\mathbb{Z}_2$, where $1+1=0$. First,

$$
(x^3+x+1)(x^3+x^2+1)=x^6+x^5+x^3+x^4+x^3+x+x^3+x^2+1=x^6+x^5+x^4+x^3+x^2+x+1,
$$

because $x^3$ appears three times and $3 \equiv 1$. Next, $(x+1)(x^6+x^5+\cdots+x+1)=x^7+1$, because when we distribute, each intermediate power appears twice and cancels, and finally $x\,(x^7+1)=x^8+x$, which in $\mathbb{Z}_2[x]$ is $x^8-x$.

Something similar happens with $x^{16}-x$:

$$
x^{16}-x=x\,(x+1)\,(x^2+x+1)\,(x^4+x+1)\,(x^4+x^3+1)\,(x^4+x^3+x^2+x+1).
$$

The two of degree $1$ appear, the only irreducible of degree $2$, and three irreducibles of degree $4$. None of degree $3$ appears. The rule is that every irreducible whose degree divides the exponent appears: $1$, $2$ and $4$ divide $4$, but $3$ does not.

## The theorem

Recall from [[Euclidean Domains]] that $\mathbb{Z}_p[x]$ is a Euclidean domain, so, by **every PID is a UFD** from [[Unique Factorization]], every monic polynomial can be written in a unique way as a product of monic irreducible polynomials, up to order.

>[!general] The factorization of x^(p^n) − x
>>[!teorema] Theorem
>> In $\mathbb{Z}_p[x]$, the polynomial $x^{p^n}-x$ is the product of all the monic irreducible polynomials whose degree divides $n$, each one exactly once.
>
>>[!demostracion] Proof
>> Let $f=x^{p^n}-x$, and let $L=\mathbb{F}_{p^n}$, which exists by the **existence of finite fields**. Every element of $L$ is a root of $f$.
>>
>> _If $\deg m$ divides $n$, then $m$ divides $f$._ Let $m$ be monic irreducible of degree $d$, with $d \mid n$. By **field of an irreducible polynomial**, from [[Finite Fields]], there is a field $E$ with $p^d$ elements and an $\alpha \in E$ with $m(\alpha)=0$. Since $E$ has $p^d$ elements, $\alpha^{p^d}=\alpha$. Raising to the $p^d$-th power again, $\alpha^{p^{2d}}=(\alpha^{p^d})^{p^d}=\alpha^{p^d}=\alpha$, and continuing in this way, $\alpha^{p^{kd}}=\alpha$ for all $k \geq 1$. With $k=n/d$, $\alpha^{p^n}=\alpha$, that is, $f(\alpha)=0$. Since $m$ is monic, irreducible and has $\alpha$ as a root, it is the minimal polynomial of $\alpha$, and by the **minimal polynomial** theorem, from [[Algebraic Elements and Minimal Polynomial]], $m$ divides $f$.
>>
>> _If $m$ divides $f$, then $\deg m$ divides $n$._ Let $m$ be monic irreducible of degree $d$ with $f=m·h$. As in the **uniqueness of finite fields**, $m$ has a root $\beta \in L$: otherwise, $h$ would vanish at the $p^n$ elements of $L$, with degree less than $p^n$. The field $\mathbb{Z}_p(\beta) \subseteq L$ has $p^d$ elements, by the **basis of K(α)**, and by the third exercise of [[Finite Fields]], $d \mid n$.
>>
>> _No factor is repeated._ If $m^2$ divided $f$, with $\beta \in L$ a root of $m$ as before, by the **factor theorem** $(x-\beta)^2$ would divide $f$ in $L[x]$, which contradicts **x^q − x has no repeated roots**, from [[Existence and Uniqueness of Finite Fields]].
>>
>> So, in the factorization of $f$ into monic irreducibles, exactly those whose degree divides $n$ appear, each one once.

## How many irreducibles there are

Let $N_d$ be the number of monic irreducible polynomials of degree $d$ in $\mathbb{Z}_p[x]$. Comparing the degrees of the two sides of the theorem, $p^n$ is the sum of the degrees of the factors:

>[!general] Counting irreducibles
>>[!teorema] Theorem
>> For all $n \geq 1$,
>>
>> $$
>> p^n=\sum_{d \mid n} d·N_d.
>> $$
>
>>[!demostracion] Proof
>> By **the factorization of x^(p^n) − x**, the polynomial $x^{p^n}-x$, of degree $p^n$, is the product of the $N_d$ monic irreducibles of degree $d$, for each divisor $d$ of $n$, each one once. By the **degree of a product** from [[Polynomials over a Field]], the degrees of the factors add up to $p^n$, and the factors of degree $d$ contribute $d·N_d$.

With $n=1$, $N_1=p$: they are the polynomials $x-c$ with $c \in \mathbb{Z}_p$. After that, each $N_n$ is solved for once the previous ones are known. For $p=2$:

| $n$ | $2^n$ | count | $N_n$ |
| --- | --- | --- | --- |
| $1$ | $2$ | $1·N_1=2$ | $2$ |
| $2$ | $4$ | $1·2+2·N_2=4$ | $1$ |
| $3$ | $8$ | $1·2+3·N_3=8$ | $2$ |
| $4$ | $16$ | $1·2+2·1+4·N_4=16$ | $3$ |
| $5$ | $32$ | $1·2+5·N_5=32$ | $6$ |
| $6$ | $64$ | $1·2+2·1+3·2+6·N_6=64$ | $9$ |

The values for $n=3$ and $n=4$ agree with the examples above. The formula also shows that $N_n$ is never $0$, so there is always an irreducible with which to build $\mathbb{F}_{p^n}$ as in [[Finite Fields]].

>[!general] There are irreducibles of every degree
>>[!teorema] Theorem
>> For every prime $p$ and every $n \geq 1$, there is an irreducible polynomial of degree $n$ in $\mathbb{Z}_p[x]$.
>
>>[!demostracion] Proof
>> For $n=1$, $x$ works. Let $n \geq 2$. By **counting irreducibles** applied to each $d$, $d·N_d \leq p^d$. The divisors $d$ of $n$ other than $n$ satisfy $d \leq n/2$, so
>>
>> $$
>> \sum_{d \mid n,\ d<n} d·N_d \leq \sum_{d=1}^{\lfloor n/2 \rfloor} p^d<p^{\lfloor n/2 \rfloor+1} \leq p^n,
>> $$
>>
>> where the middle inequality is the sum of a geometric progression: $p+p^2+\cdots+p^k=\frac{p^{k+1}-p}{p-1}<p^{k+1}$. By **counting irreducibles**, $n·N_n=p^n-\sum_{d \mid n,\ d<n} d·N_d>0$.

## The roots of each irreducible

Inside $\mathbb{F}_{p^n}$, the theorem sorts the $p^n$ elements according to the irreducible they are a root of, that is, according to their minimal polynomial over $\mathbb{Z}_p$. For $\mathbb{F}_{16}$, let $\gamma$ be a root of $x^4+x+1$. The powers of $\gamma$ run through the $15$ elements other than $0$. To see this it is enough to know that the order of $\gamma$ in the multiplicative group, which has $15$ elements, is $15$. By **the order of an element divides the order of the group**, from [[Cosets and Lagrange's Theorem]], that order is $1$, $3$, $5$ or $15$. Since $1,\gamma,\gamma^2,\gamma^3$ form a basis of $\mathbb{F}_{16}$ over $\mathbb{Z}_2$, $\gamma \neq 1$ and $\gamma^3 \neq 1$; and using $\gamma^4=\gamma+1$, $\gamma^5=\gamma^2+\gamma \neq 1$. So the order is $15$. The figure groups these elements by their minimal polynomial.

![[cuerpos-f16-polinomios.svg|Six boxes with the sixteen elements of the field with sixteen elements: 0 in the box of x, 1 in that of x plus 1, gamma to the 5 and gamma to the 10 in that of x squared plus x plus 1, and three boxes of four elements for the three irreducibles of degree four; inside each box, arrows that square form a cycle|560]]

*The elements of $\mathbb{F}_{16}$, grouped by their minimal polynomial over $\mathbb{Z}_2$. Squaring runs through the roots of each polynomial.*

The arrows show something more. If $m$ has coefficients in $\mathbb{Z}_p$ and $m(a)=0$, then $m(a^p)=m(a)^p=0$, by the **Frobenius homomorphism** from [[Characteristic and Prime Field]] and because each coefficient $c \in \mathbb{Z}_p$ satisfies $c^p=c$. So raising to the $p$-th power sends each root of $m$ to another root of $m$. In [[The Frobenius Automorphism]] we see that this movement is the Galois group of $\mathbb{F}_{p^n}$.

## Exercises

>[!ejercicio] Exercise
> Find the three monic irreducible polynomials of degree $2$ in $\mathbb{Z}_3[x]$, and check that $N_2=3$ with the formula.
>>[!demostracion]- Solution
>> A monic polynomial of degree $2$ is irreducible if it has no roots in $\mathbb{Z}_3$. Testing the nine polynomials $x^2+bx+c$ at $0$, $1$ and $2$, we are left with $x^2+1$, $x^2+x+2$ and $x^2+2x+2$. With the formula, $9=1·N_1+2·N_2=3+2N_2$, so $N_2=3$.

>[!ejercicio] Exercise
> Compute $N_4$ for $p=3$.
>>[!demostracion]- Solution
>> The divisors of $4$ are $1$, $2$ and $4$. With $N_1=3$ and $N_2=3$, from the previous exercise, $81=1·3+2·3+4·N_4$, so $N_4=\frac{81-9}{4}=18$.

>[!ejercicio] Exercise
> Prove that a polynomial of degree $4$ in $\mathbb{Z}_2[x]$ is irreducible if and only if it has no roots in $\mathbb{Z}_2$ and is not $x^4+x^2+1$.
>>[!demostracion]- Solution
>> If a polynomial $f$ of degree $4$ factors, it has a factor of degree $1$, and then a root, or it is a product of two irreducibles of degree $2$. The only irreducible of degree $2$ is $x^2+x+1$, so the second case is $f=(x^2+x+1)^2=x^4+2x^3+3x^2+2x+1=x^4+x^2+1$ in $\mathbb{Z}_2$. Conversely, if $f$ has a root or is $x^4+x^2+1$, it is not irreducible.
