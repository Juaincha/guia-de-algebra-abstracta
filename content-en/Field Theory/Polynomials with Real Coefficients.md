---
description: "What the fundamental theorem of algebra says about polynomials with real coefficients: their nonreal roots come in conjugate pairs, the irreducibles of R[x] have degree 1 or 2, every real polynomial factors into factors of degree 1 and 2, and those of odd degree have a real root."
---
In [[Fundamental Theorem of Algebra]] we saw that every complex polynomial factors into factors of degree $1$. A polynomial with real coefficients is also complex, so it factors this way in $\mathbb{C}[x]$, but its roots may not be real, like those of $x^2+1$. In this article we see what is left of that factorization if we want to stay in $\mathbb{R}[x]$: the nonreal roots come in pairs, and each pair gives a real factor of degree $2$.

## Review

- The **conjugate** of $z=a+bi$ is $\bar{z}=a-bi$. It satisfies $\overline{z+w}=\bar{z}+\bar{w}$, $\overline{zw}=\bar{z}\,\bar{w}$, and $\bar{z}=z$ if and only if $z$ is real.
- $z+\bar{z}=2a$ and $z\bar{z}=a^2+b^2=|z|^2$ are real.
- By the **fundamental theorem of algebra**, every $f \in \mathbb{C}[x]$ of degree $n \geq 1$ is $c\,(x-\alpha_1)\cdots(x-\alpha_n)$ with $c,\alpha_i \in \mathbb{C}$.

## The roots come in pairs

>[!general] Conjugate roots
>>[!teorema] Theorem
>> Let $f \in \mathbb{R}[x]$. If $\alpha \in \mathbb{C}$ is a root of $f$, so is $\bar{\alpha}$.
>
>>[!demostracion] Proof
>> Let $f=a_nx^n+\cdots+a_0$ with $a_i \in \mathbb{R}$. Since conjugation respects sums and products, and $\bar{a}_i=a_i$,
>> $$
>> f(\bar{\alpha})=a_n\bar{\alpha}^n+\cdots+a_0=\overline{a_n\alpha^n+\cdots+a_0}=\overline{f(\alpha)}=\bar{0}=0.
>> $$

In the language of [[Subfields and Field Homomorphisms]], conjugation is a homomorphism from $\mathbb{C}$ to itself that fixes the reals, and that is why it sends roots of real polynomials to roots of the same polynomial. It is the same idea that gives rise to [[Galois Theory/index|Galois Theory]].

![[cuerpos-raices-conjugadas.svg|The complex plane with the five roots of x to the fifth minus x minus 1: one on the real axis, near 1.17, and two pairs of points symmetric with respect to the real axis, joined by vertical dotted lines|440]]

*The roots of $x^5-x-1$. One is real, and the other four form two pairs of conjugates, symmetric with respect to the real axis.*

The roots of a real polynomial are reflected in the real axis: the ones above have their mirror image below. In particular, the number of nonreal roots is even.

## The irreducibles of R[x]

A pair of conjugate roots gives a real factor. If $\alpha=a+bi$ with $b \neq 0$,
$$
(x-\alpha)(x-\bar{\alpha})=x^2-(\alpha+\bar{\alpha})\,x+\alpha\bar{\alpha}=x^2-2a\,x+(a^2+b^2),
$$
which has real coefficients and discriminant $4a^2-4(a^2+b^2)=-4b^2<0$.

>[!general] Real irreducibles
>>[!teorema] Theorem
>> The irreducible polynomials of $\mathbb{R}[x]$ are those of degree $1$ and those of degree $2$ with negative discriminant, that is, the polynomials $ax^2+bx+c$ with $b^2-4ac<0$.
>
>>[!demostracion] Proof
>> Those of degree $1$ are always irreducible. One of degree $2$ without real roots is irreducible, because a factorization in $\mathbb{R}[x]$ would have a factor of degree $1$, which gives a real root, and by the quadratic formula, it has no real roots exactly when the discriminant is negative.
>>
>> It remains to see that an $f \in \mathbb{R}[x]$ of degree $n \geq 3$ is not irreducible. By the fundamental theorem of algebra, it has a root $\alpha \in \mathbb{C}$. If $\alpha$ is real, $x-\alpha$ divides $f$ in $\mathbb{R}[x]$, by the **factor theorem**. If not, $\bar{\alpha} \neq \alpha$ is also a root, by **conjugate roots**, and $p=(x-\alpha)(x-\bar{\alpha})$ is real of degree $2$. Dividing $f$ by $p$ in $\mathbb{R}[x]$, by **division with remainder** from [[Polynomials over a Field]], $f=p\,g+r$ with $\deg r \leq 1$. Evaluating at $\alpha$ and $\bar{\alpha}$, $r(\alpha)=r(\bar{\alpha})=0$, and a polynomial of degree at most $1$ with two distinct roots is $0$. So $p$ divides $f$ with a quotient of degree $n-2 \geq 1$, and $f$ is not irreducible.

>[!general] Real factorization
>>[!teorema] Theorem
>> Every nonconstant polynomial of $\mathbb{R}[x]$ is a product of a real number and monic polynomials of degree $1$ and of degree $2$ with negative discriminant.
>
>>[!demostracion] Proof
>> By induction on the degree: if $f$ is not irreducible, by **real irreducibles** it splits into factors of smaller degree, and we continue with each of them.

**Examples.**
- $x^3-1=(x-1)(x^2+x+1)$. The second factor has discriminant $-3$, and its roots are the nonreal cube roots of unity.
- $x^3-2$ has the real root $a=\sqrt[3]{2}$, and dividing by $x-a$, or using $x^3-a^3=(x-a)(x^2+ax+a^2)$,
$$
x^3-2=\big(x-\sqrt[3]{2}\big)\big(x^2+\sqrt[3]{2}\,x+\sqrt[3]{4}\big).
$$
The second factor has discriminant $a^2-4a^2=-3a^2<0$, so it is irreducible in $\mathbb{R}[x]$; its roots are the two complex numbers $\sqrt[3]{2}\,e^{\pm 2\pi i/3}$, conjugate to each other. In $\mathbb{Q}[x]$, on the other hand, $x^3-2$ does not factor, as we saw in [[Algebraic Elements and Minimal Polynomial]]: the factorization depends on the field.
- $x^4+1$ has no real roots, but it is not irreducible in $\mathbb{R}[x]$: its roots are $\frac{\pm 1 \pm i}{\sqrt{2}}$, and grouping the conjugate pairs,
$$
x^4+1=\big(x^2+\sqrt{2}\,x+1\big)\big(x^2-\sqrt{2}\,x+1\big).
$$
In $\mathbb{Q}[x]$, on the other hand, $x^4+1$ is irreducible: the real factors have the coefficient $\sqrt{2}$, which is not rational.

## Odd degree

>[!general] Odd degree
>>[!teorema] Theorem
>> Every polynomial of $\mathbb{R}[x]$ of odd degree has at least one real root.
>
>>[!demostracion] Proof
>> By **real factorization**, the degree of $f$ is the sum of the degrees of its factors, which are $1$ or $2$. If they were all of degree $2$, the degree would be even. So there is a factor $x-a$ of degree $1$, and $a$ is a real root.

This theorem can also be seen with the intermediate value theorem from calculus: if $f$ has odd degree and positive leading coefficient, $f(x)$ is very negative for very negative $x$ and very positive for very positive $x$, so at some point it is $0$. The two proofs are different: one uses the fundamental theorem of algebra, and the other, continuity.

## Exercises

>[!ejercicio] Exercise
> Factor $x^4-1$ and $x^6-1$ in $\mathbb{R}[x]$.
>>[!demostracion]- Solution
>> $x^4-1=(x-1)(x+1)(x^2+1)$. For $x^6-1$, the roots are the sixth roots of unity: $\pm 1$, $\frac{1 \pm \sqrt{3}\,i}{2}$ and $\frac{-1 \pm \sqrt{3}\,i}{2}$. Grouping the pairs,
>> $$
>> x^6-1=(x-1)(x+1)(x^2-x+1)(x^2+x+1).
>> $$

>[!ejercicio] Exercise
> Prove that if $f \in \mathbb{R}[x]$ and $\alpha$ is a nonreal root of multiplicity $m$, then $\bar{\alpha}$ also has multiplicity $m$.
>>[!demostracion]- Solution
>> Let $p=(x-\alpha)(x-\bar{\alpha}) \in \mathbb{R}[x]$. By **real irreducibles**, if $\alpha$ is a root, $p$ divides $f$, so $f=p\,g$ with $g \in \mathbb{R}[x]$, and the multiplicities of $\alpha$ and $\bar{\alpha}$ in $g$ are one less than in $f$. Repeating while $\alpha$ is a root, we get $f=p^m h$ with $h(\alpha) \neq 0$, and by **conjugate roots** applied to $h$, $h(\bar{\alpha}) \neq 0$. So the two roots have multiplicity $m$.

>[!ejercicio] Exercise
> A real polynomial of degree $5$ has the roots $2$, $i$ and $1+i$. What are the other two? Write the monic polynomial.
>>[!demostracion]- Solution
>> By **conjugate roots**, $-i$ and $1-i$ are also roots, and that makes five. The monic polynomial is
>> $$
>> (x-2)(x^2+1)(x^2-2x+2).
>> $$
