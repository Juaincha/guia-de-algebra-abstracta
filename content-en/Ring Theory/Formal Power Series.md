---
description: "Formal power series, polynomials that never end, with the addition and product of polynomials: which ones have inverses, why 1/(1-x) and the Fibonacci series are genuine series, and why with coefficients in a field the ideals are just the powers of x."
---
A polynomial is a finite sum $a_0+a_1x+\cdots+a_nx^n$. If we let the sum go on forever, we get a power series. In calculus, a series like $1+x+x^2+\cdots$ only makes sense when it converges, but in algebra we can work with it without asking about convergence, as an infinite list of coefficients. In this article we look at that ring, which of its elements have inverses, and what its ideals look like when the coefficients are in a field.

Throughout the article, $R$ is a commutative ring and $K$ is a field.

## Review

- In [[Polynomial Rings]], a polynomial is a formal expression $a_0+a_1x+\cdots+a_nx^n$, and the coefficient of $x^k$ in a product is $\sum_{i+j=k}a_ib_j$.
- An element $u$ of a ring is a **unit** if it has a multiplicative inverse.
- A ring is **local** if it has a unique maximal ideal, as in [[Local Rings and Nakayama's Lemma]].

## The Definition

>[!definicion] Definition
> A **formal power series** with coefficients in $R$ is an expression
> $$
> f=\sum_{n=0}^{\infty}a_nx^n=a_0+a_1x+a_2x^2+\cdots
> $$
> with $a_n \in R$. Two series are equal if they have the same coefficients. The set of these series is written $R[\![x]\!]$. Addition is done coefficient by coefficient, and the product follows the same rule as for polynomials:
> $$
> \Big(\sum a_nx^n\Big)\Big(\sum b_nx^n\Big)=\sum_{n=0}^{\infty}c_nx^n, \qquad c_n=\sum_{i+j=n}a_ib_j.
> $$

Each $c_n$ is a finite sum, of $n+1$ terms, so the product makes sense without any talk of convergence. With these operations $R[\![x]\!]$ is a commutative ring, and checking the axioms is the same as for $R[x]$ in [[Polynomial Rings]]: each axiom is an equality between coefficients, and the coefficient of $x^k$ depends only on the coefficients of degree at most $k$, so the computations are finite even though the series are not. Polynomials are the series with only finitely many coefficients other than $0$, so $R[x] \subseteq R[\![x]\!]$.

## The Units

In $K[x]$, the only units are the constants other than $0$, because the degree of a product is the sum of the degrees. For series, something very different happens.

>[!general] Units of formal power series
>>[!teorema] Theorem
>> A series $f=\sum a_nx^n \in R[\![x]\!]$ is a unit if and only if $a_0$ is a unit of $R$.
>
>>[!demostracion] Proof
>> If $fg=1$ with $g=\sum b_nx^n$, the constant term of the product is $a_0b_0=1$, so $a_0$ is a unit.
>>
>> Conversely, if $a_0$ is a unit, we look for $g=\sum b_nx^n$ with $fg=1$, that is, with $a_0b_0=1$ and $\sum_{i=0}^{n}a_ib_{n-i}=0$ for $n \geq 1$. We solve for one coefficient at a time:
>> $$
>> b_0=a_0^{-1}, \qquad b_n=-a_0^{-1}\big(a_1b_{n-1}+a_2b_{n-2}+\cdots+a_nb_0\big).
>> $$
>> Each $b_n$ depends only on the previous ones, so the formula defines all the $b_n$, and by construction $fg=1$.

**Examples.**
- $1-x$ is a unit of $R[\![x]\!]$, with inverse $1+x+x^2+x^3+\cdots$. Indeed, the product is $1+(x-x)+(x^2-x^2)+\cdots=1$: all the terms cancel except the first. This is the geometric series, which here is an exact equality, without requiring $|x|<1$.
- $1-x-x^2$ is a unit. Its coefficients are $a_0=1$, $a_1=-1$, $a_2=-1$ and $a_n=0$ for $n \geq 3$. If its inverse is $\sum F_nx^n$, the formula gives $F_0=a_0^{-1}=1$, $F_1=-(a_1F_0)=1$, and for $n \geq 2$, since only $a_1$ and $a_2$ contribute,
$$
F_n=-\big(a_1F_{n-1}+a_2F_{n-2}\big)=F_{n-1}+F_{n-2}.
$$
This is the Fibonacci recurrence, so
$$
\frac{1}{1-x-x^2}=1+x+2x^2+3x^3+5x^4+8x^5+\cdots,
$$
with the Fibonacci numbers as coefficients. Writing a sequence as the coefficients of a series, which is called its **generating function**, turns a recurrence into an equality between series.
- In $\mathbb{Z}[\![x]\!]$, $2+x$ is not a unit, because $2$ is not a unit of $\mathbb{Z}$. In $\mathbb{Q}[\![x]\!]$ it is.

## Series with Coefficients in a Field

When the coefficients are in a field, every series with constant term other than $0$ is a unit. This makes $K[\![x]\!]$ have very few ideals.

>[!definicion] Definition
> The **order** of a series $f \neq 0$ is the smallest $m$ with $a_m \neq 0$. It is written $\mathrm{ord}(f)=m$.

>[!general] Form of a series
>>[!teorema] Theorem
>> Every series $f \neq 0$ of $K[\![x]\!]$ can be written in a unique way as $f=x^mu$, with $m=\mathrm{ord}(f)$ and $u$ a unit.
>
>>[!demostracion] Proof
>> If $f=a_mx^m+a_{m+1}x^{m+1}+\cdots$ with $a_m \neq 0$, then $f=x^m(a_m+a_{m+1}x+\cdots)$, and the series in parentheses has constant term $a_m \neq 0$, which is a unit of $K$. By **units of formal power series**, it is a unit. Uniqueness follows from the fact that $x^mu$ has order $m$ when $u$ is a unit, and that $x^m$ can be canceled.

>[!general] Ideals of power series over a field
>>[!teorema] Theorem
>> The ideals of $K[\![x]\!]$ are $\{0\}$ and the $\langle x^m \rangle$ with $m \geq 0$, which form the chain
>> $$
>> K[\![x]\!]=\langle 1 \rangle \supsetneq \langle x \rangle \supsetneq \langle x^2 \rangle \supsetneq \cdots \supsetneq \{0\}.
>> $$
>> In particular, $K[\![x]\!]$ is a principal ideal domain and is local, with unique maximal ideal $\langle x \rangle$.
>
>>[!demostracion] Proof
>> Let $I \neq \{0\}$ be an ideal, and let $m$ be the smallest order of its elements other than $0$. If $f \in I$ has order $m$, by **form of a series** $f=x^mu$, and $x^m=fu^{-1} \in I$, so $\langle x^m \rangle \subseteq I$. Conversely, every $g \in I$ other than $0$ has order at least $m$, so $g=x^{\mathrm{ord}(g)}v=x^m\big(x^{\mathrm{ord}(g)-m}v\big) \in \langle x^m \rangle$. So $I=\langle x^m \rangle$.
>>
>> They are all principal, and $K[\![x]\!]$ is a domain, because the product of two series of orders $m$ and $m'$ has order $m+m'$, since the coefficient of $x^{m+m'}$ is $a_mb_{m'} \neq 0$. The only maximal ideal is $\langle x \rangle$, because it sits just below the whole ring in the chain.

![[anillos-series-formales.svg|A horizontal strip divided into bands, from left to right: the series of order 0, which are the units, those of order 1, those of order 2, and so on; below, braces showing that the ideal generated by x is everything except the first band, the one generated by x squared is everything except the first two, and so on|560]]

*The series of $K[\![x]\!]$ arranged by their order, $\mathrm{ord}$. Those of order $0$ are the units, and the ideal $\langle x^m \rangle$ consists of those of order at least $m$, together with $0$.*

So $K[\![x]\!]$ is a very simple ring: the only thing that matters about a series, up to multiplication by a unit, is its order. That is why it appears as the model of a local ring, and in [[Localization]] we see that $K[x]$ localized at the ideal $\langle x \rangle$ looks a lot like it: there too, every polynomial with constant term other than $0$ becomes invertible.

## Exercises

>[!ejercicio] Exercise
> Compute the inverse of $1+x$ in $\mathbb{Z}[\![x]\!]$ and the first four coefficients of the inverse of $1-2x+x^2$.
>>[!demostracion]- Solution
>> $(1+x)^{-1}=1-x+x^2-x^3+\cdots$, because $(1+x)\sum(-1)^nx^n$ cancels term by term. Since $1-2x+x^2=(1-x)^2$, its inverse is $(1+x+x^2+\cdots)^2$, whose coefficient of $x^n$ is the number of pairs $(i,j)$ with $i+j=n$, which is $n+1$: $1+2x+3x^2+4x^3+\cdots$.

>[!ejercicio] Exercise
> Prove that $x$ is not a unit of $R[\![x]\!]$, even though $R[\![x]\!]$ has many more units than $R[x]$.
>>[!demostracion]- Solution
>> The constant term of $x$ is $0$, which is not a unit of $R$ if $1 \neq 0$. By **units of formal power series**, $x$ is not a unit. So $\langle x \rangle \neq R[\![x]\!]$.

>[!ejercicio] Exercise
> Use the generating function of the Fibonacci numbers to prove that $F_0+F_1+\cdots+F_n=F_{n+2}-1$, with $F_0=F_1=1$.
>>[!demostracion]- Solution
>> Let $F=\sum F_nx^n=\frac{1}{1-x-x^2}$. The partial sums $S_n=F_0+\cdots+F_n$ are the coefficients of $S=\frac{F}{1-x}=F·(1+x+x^2+\cdots)$, because the coefficient of $x^n$ in that product is $\sum_{i+j=n}F_i·1=F_0+\cdots+F_n$.
>>
>> On the other hand, since $F_0=F_1=1$, the series $F-1-x=F_2x^2+F_3x^3+\cdots$ is $x^2·G$, with $G=\sum_{n \geq 0}F_{n+2}x^n$. Let $T=G-\frac{1}{1-x}$, whose coefficient of $x^n$ is $F_{n+2}-1$. We want to see that $S=T$. We multiply both by the series $x^2(1-x)(1-x-x^2)$. On one hand, $S·x^2(1-x)(1-x-x^2)=x^2·F(1-x-x^2)=x^2$. On the other,
>> $$
>> T·x^2(1-x)(1-x-x^2)=(F-1-x)(1-x)(1-x-x^2)-x^2(1-x-x^2)=(1-x)-(1+x)(1-x)(1-x-x^2)-x^2(1-x-x^2),
>> $$
>> using $F(1-x-x^2)=1$. Since $(1+x)(1-x)=1-x^2$, the last two terms add up to $-(1-x^2+x^2)(1-x-x^2)=-(1-x-x^2)$, and the total is $(1-x)-(1-x-x^2)=x^2$. So $S·h=T·h$ with $h=x^2(1-x)(1-x-x^2) \neq 0$, and since $\mathbb{Z}[\![x]\!]$ is a domain, by the same argument with the order as for $K[\![x]\!]$, we can cancel $h$. Therefore $S=T$, that is, $S_n=F_{n+2}-1$. For example, $1+1+2+3+5=12=13-1=F_6-1$.
