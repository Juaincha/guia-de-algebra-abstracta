---
description: "Algebraic and transcendental elements, the minimal polynomial of an algebraic element, and the central theorem that K(α) has basis 1, α, ..., α^(n-1), where n is the degree of the minimal polynomial, with Q(∛2) as an example."
---
In [[Extensions and Degree]] we saw that $[\mathbb{Q}(\sqrt{2}):\mathbb{Q}]=2$. The number $2$ is no accident: $\sqrt{2}$ is a root of $x^2-2$, of degree $2$, and of no rational polynomial of degree $1$. In this article we prove that this always happens: the degree of $K(\alpha)$ is the degree of the smallest polynomial that vanishes at $\alpha$. Throughout the article, $L/K$ is a field extension and $\alpha \in L$.

## Algebraic elements

>[!definicion] Definition
> We say that $\alpha$ is **algebraic** over $K$ if there exists a polynomial $f \in K[x]$ other than $0$ with $f(\alpha)=0$. If not, we say that it is **transcendental** over $K$.

For example, $\sqrt{2}$, $i$ and $\sqrt[3]{2}$ are algebraic over $\mathbb{Q}$, as roots of $x^2-2$, $x^2+1$ and $x^3-2$. Every $c \in K$ is algebraic over $K$, as a root of $x-c$. The numbers $\pi$ and $e$ are transcendental over $\mathbb{Q}$, although proving it is hard; in [[Transcendental Numbers]] we see a simpler example. And every complex number $z=a+bi$ is algebraic over $\mathbb{R}$, as a root of $(x-z)(x-\overline{z})=x^2-2ax+(a^2+b^2)$, which has real coefficients.

>[!general] Finite extensions are algebraic
>>[!teorema] Theorem
>> If $[L:K]=n$ is finite, every $\alpha \in L$ is algebraic over $K$, and it is a root of a polynomial of degree at most $n$.
>
>>[!demostracion] Proof
>> The $n+1$ elements $1,\alpha,\alpha^2,\dots,\alpha^n$ of $L$ cannot be linearly independent over $K$, by the **exchange lemma** from [[Vector Spaces over a Field]]. So there exist $c_0,\dots,c_n \in K$, not all $0$, with $c_0+c_1\alpha+\cdots+c_n\alpha^n=0$. The polynomial $f=c_0+c_1x+\cdots+c_nx^n$ is not $0$ and has degree at most $n$, and $f(\alpha)=0$.

## The minimal polynomial

>[!general] Minimal polynomial
>>[!teorema] Theorem
>> Let $\alpha$ be algebraic over $K$. There is a unique monic polynomial $m \in K[x]$ of minimal degree among the nonzero polynomials that have $\alpha$ as a root. Moreover:
>> 1. $m$ is irreducible in $K[x]$.
>> 2. If $f \in K[x]$ and $f(\alpha)=0$, then $m$ divides $f$.
>
>>[!demostracion] Proof
>> Among the nonzero polynomials with root $\alpha$, let $m$ be one of minimal degree; dividing it by its leading coefficient, we may assume it is monic.
>> - _It divides the others_: Let $f$ satisfy $f(\alpha)=0$. By **division with remainder** from [[Polynomials over a Field]], $f=q·m+r$ with $r=0$ or $\deg r<\deg m$. Evaluating at $\alpha$, $r(\alpha)=f(\alpha)-q(\alpha)m(\alpha)=0$. By the minimality of $\deg m$, we cannot have $\deg r<\deg m$, so $r=0$ and $m \mid f$.
>> - _Uniqueness_: If $m'$ is another monic polynomial of the same minimal degree with root $\alpha$, by the above $m \mid m'$, and since they have the same degree, $m'=c·m$ with $c \in K$. Since both are monic, $c=1$.
>> - _Irreducible_: If $m=g·h$ with $\deg g,\deg h \geq 1$, then $0=m(\alpha)=g(\alpha)h(\alpha)$, so, by **there are no zero divisors**, $g(\alpha)=0$ or $h(\alpha)=0$. But $g$ and $h$ have degree less than that of $m$, which contradicts minimality.

>[!definicion] Definition
> The polynomial $m$ of the theorem is the **minimal polynomial** of $\alpha$ over $K$, and its degree is the **degree** of $\alpha$ over $K$.

In practice, to find the minimal polynomial it is enough to find a monic irreducible polynomial with root $\alpha$: by the theorem, the minimal polynomial divides it, and since it is irreducible, they are equal. For example, the minimal polynomial of $i$ over $\mathbb{R}$ is $x^2+1$, which is irreducible by the **root criterion**, and that of $\sqrt{2}$ over $\mathbb{Q}$ is $x^2-2$. Over $\mathbb{R}$, on the other hand, the minimal polynomial of $\sqrt{2}$ is $x-\sqrt{2}$: it depends on the field $K$.

## The central theorem

>[!general] Basis of K(α)
>>[!teorema] Theorem
>> Let $\alpha$ be algebraic over $K$, with minimal polynomial $m$ of degree $n$. Then
>>
>> $$
>> K(\alpha)=\{c_0+c_1\alpha+\cdots+c_{n-1}\alpha^{n-1} \mid c_i \in K\},
>> $$
>>
>> the elements $1,\alpha,\dots,\alpha^{n-1}$ form a basis of $K(\alpha)$ over $K$, and $[K(\alpha):K]=n$.
>
>>[!demostracion] Proof
>> Let $E=\{f(\alpha) \mid f \in K[x]\}$. Since $f(\alpha)-g(\alpha)=(f-g)(\alpha)$ and $f(\alpha)g(\alpha)=(fg)(\alpha)$, $E$ is closed under differences and products, and it contains $K$ and $\alpha$.
>>
>> _$E$ is a field._ Let $f(\alpha) \neq 0$. Then $m \nmid f$, because if $f=q·m$, we would have $f(\alpha)=0$. Since $m$ is irreducible, by **the combination that gives one** from [[Polynomials over a Field]], there exist $u,v$ with $u·f+v·m=1$. Evaluating at $\alpha$, $u(\alpha)f(\alpha)=1$, so $f(\alpha)^{-1}=u(\alpha) \in E$. By the **subfield test**, $E$ is a subfield of $L$ that contains $K$ and $\alpha$. Since every subfield containing $K$ and $\alpha$ contains all the $f(\alpha)$, $E=K(\alpha)$.
>>
>> _They span._ Let $f(\alpha) \in K(\alpha)$. By **division with remainder**, $f=q·m+r$ with $r=0$ or $\deg r<n$, and $f(\alpha)=r(\alpha)$, which is a combination of $1,\alpha,\dots,\alpha^{n-1}$.
>>
>> _They are independent._ If $c_0+c_1\alpha+\cdots+c_{n-1}\alpha^{n-1}=0$ with some $c_i \neq 0$, the polynomial $c_0+c_1x+\cdots+c_{n-1}x^{n-1}$ would be nonzero, of degree less than $n$ and with root $\alpha$, which contradicts the minimality of $m$.
>>
>> Therefore $1,\alpha,\dots,\alpha^{n-1}$ is a basis and $[K(\alpha):K]=n$.

The surprising thing about the theorem is that $K(\alpha)$ needs no fractions. The definition of $K(\alpha)$ allows division, so one would expect to find expressions like $\frac{1}{1+\alpha}$; but when $\alpha$ is algebraic, each of them equals a polynomial in $\alpha$ of degree less than $n$, as the example below shows. This fails for a transcendental $\alpha$: $\frac{1}{\pi}$ is not a polynomial in $\pi$ with rational coefficients.

The proof also gives a recipe for computing in $K(\alpha)$: we operate with polynomials in $\alpha$ and reduce with the rule $m(\alpha)=0$. In [[Polynomial Rings]] and in [[Prime and Maximal Ideals]], this is expressed by saying that $K(\alpha)$ is isomorphic to the quotient $K[x]/\langle m \rangle$.

## The example of Q(∛2)

Let $\alpha=\sqrt[3]{2} \in \mathbb{R}$. It is a root of $x^3-2$, which is irreducible in $\mathbb{Q}[x]$ by the **root criterion**: if $\frac{p}{q}$ with $\gcd(p,q)=1$ were a root, then $p^3=2q^3$, so $p$ is even, $p=2k$, and $8k^3=2q^3$, that is, $q^3=4k^3$, so $q$ is even too, a contradiction. So $x^3-2$ is the minimal polynomial of $\alpha$, and by the theorem,

$$
\mathbb{Q}(\sqrt[3]{2})=\{a+b\sqrt[3]{2}+c\sqrt[3]{4} \mid a,b,c \in \mathbb{Q}\}, \qquad [\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3.
$$

To multiply we use $\alpha^3=2$. For example, $(1+\alpha)(1-\alpha+\alpha^2)=1+\alpha^3=3$, so $(1+\sqrt[3]{2})^{-1}=\frac{1}{3}-\frac{1}{3}\sqrt[3]{2}+\frac{1}{3}\sqrt[3]{4}$.

**An inverse without tricks.** In the previous example we guessed the factor $1-\alpha+\alpha^2$ thanks to the formula $1+a^3=(1+a)(1-a+a^2)$. When no such trick is in sight, the proof of the theorem gives a method that always works: find $u,v$ with $u·f+v·m=1$ by dividing as in the Euclidean algorithm, and then $f(\alpha)^{-1}=u(\alpha)$. Let us do it for $f=x^2+1$, that is, to invert $1+\sqrt[3]{4}$, with $m=x^3-2$:

$$
x^3-2=x\,(x^2+1)+(-x-2), \qquad x^2+1=(-x+2)(-x-2)+5.
$$

The last remainder is the constant $5$. Working backward,

$$
5=(x^2+1)-(-x+2)(-x-2)=(x^2+1)-(-x+2)\big((x^3-2)-x(x^2+1)\big)=(-x^2+2x+1)(x^2+1)+(x-2)(x^3-2).
$$

Evaluating at $\alpha$, the last term vanishes because $\alpha^3-2=0$, and we are left with $5=(-\alpha^2+2\alpha+1)(\alpha^2+1)$. Hence

$$
(1+\sqrt[3]{4})^{-1}=\frac{1}{5}+\frac{2}{5}\sqrt[3]{2}-\frac{1}{5}\sqrt[3]{4}.
$$

We can check it by multiplying and using $\alpha^3=2$ and $\alpha^4=2\alpha$: $(\alpha^2+1)(-\alpha^2+2\alpha+1)=-\alpha^4+2\alpha^3+2\alpha+1=-2\alpha+4+2\alpha+1=5$.

## Exercises

>[!ejercicio] Exercise
> Find the minimal polynomial of $1+\sqrt{2}$ over $\mathbb{Q}$.
>>[!demostracion]- Solution
>> Let $\beta=1+\sqrt{2}$. Then $\beta-1=\sqrt{2}$, and squaring, $\beta^2-2\beta+1=2$, that is, $\beta^2-2\beta-1=0$. The polynomial $x^2-2x-1$ is monic, and it has no rational roots, because its roots are $1 \pm \sqrt{2}$, which are irrational. By the **root criterion** it is irreducible, so it is the minimal polynomial.

>[!ejercicio] Exercise
> Prove that if $\alpha$ has degree $n$ over $K$, then $\alpha^n$ is a linear combination of $1,\alpha,\dots,\alpha^{n-1}$, and write it out for $\alpha=\sqrt[3]{2}$ and for $\alpha^4$.
>>[!demostracion]- Solution
>> If $m=x^n+c_{n-1}x^{n-1}+\cdots+c_0$, then $m(\alpha)=0$ gives $\alpha^n=-c_{n-1}\alpha^{n-1}-\cdots-c_0$. For $\alpha=\sqrt[3]{2}$, $m=x^3-2$, so $\alpha^3=2$, and $\alpha^4=\alpha·\alpha^3=2\alpha$.

>[!ejercicio] Exercise
> Compute $(\sqrt[3]{4})^{-1}$ in the basis $1,\sqrt[3]{2},\sqrt[3]{4}$.
>>[!demostracion]- Solution
>> With $\alpha=\sqrt[3]{2}$, we are looking for the inverse of $\alpha^2$. Since $\alpha^2·\alpha=\alpha^3=2$, we have $(\alpha^2)^{-1}=\frac{\alpha}{2}$, that is, $(\sqrt[3]{4})^{-1}=\frac{1}{2}\sqrt[3]{2}$.
