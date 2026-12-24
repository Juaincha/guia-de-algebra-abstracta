---
description: "How to recognize irreducible polynomials, with the root criterion for degrees 2 and 3, Gauss's lemma, Eisenstein's criterion, and a field with four elements built as a quotient of Z_2[x]."
---
In [[Unique Factorization]] we saw that in $K[x]$ every polynomial factors into irreducibles in only one way. But we still need to know which polynomials are irreducible. The answer depends heavily on the field: $x^2+1$ is irreducible in $\mathbb{R}[x]$ but not in $\mathbb{C}[x]$, and $x^2-2$ is irreducible in $\mathbb{Q}[x]$ but not in $\mathbb{R}[x]$. In this article we see some tools for deciding it, and we use them to build a new field. Throughout the article, $K$ is a field.

## Small Degrees

Since the units of $K[x]$ are the constants other than $0$, a polynomial $f$ of degree at least $1$ is irreducible if it cannot be written as a product of two polynomials of degree at least $1$. In particular, every polynomial of degree $1$ is irreducible, by the **degree of a product** from [[Polynomial Rings]].

>[!general] Root criterion
>>[!teorema] Theorem
>> Let $f \in K[x]$ have degree $2$ or $3$. Then $f$ is irreducible if and only if it has no roots in $K$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: If $f$ has a root $c$, by the **factor theorem**, $f=(x-c)·q$, and by the **degree of a product**, $\deg q=\deg f-1 \geq 1$. So $f$ is a product of two polynomials of degree at least $1$, and it is not irreducible.
>> - _Direction $\Leftarrow$_: If $f$ is not irreducible, $f=g·h$ with $\deg g,\deg h \geq 1$ and $\deg g+\deg h=\deg f \leq 3$. So one of the two has degree $1$, say $g=a·x+b$ with $a \neq 0$, and $c=-a^{-1}b$ is a root of $g$, and therefore of $f$.

For example, $x^2-2$ is irreducible in $\mathbb{Q}[x]$ because $\sqrt{2}$ is irrational, and $x^3-2$ is irreducible in $\mathbb{Q}[x]$ because $\sqrt[3]{2}$ is irrational. To use the criterion in $\mathbb{Q}[x]$ we need to know when a polynomial has rational roots, and for that there is a test that only requires checking a finite list of candidates.

>[!general] Rational roots
>>[!teorema] Theorem
>> Let $f=a_nx^n+\cdots+a_1x+a_0 \in \mathbb{Z}[x]$ with $a_n \neq 0$, and let $\frac{r}{s}$ be a rational root of $f$ written in lowest terms, that is, with $r,s \in \mathbb{Z}$, $s \geq 1$ and $\gcd(r,s)=1$. Then $r \mid a_0$ and $s \mid a_n$.
>
>>[!demostracion] Proof
>> Multiplying $f\left(\frac{r}{s}\right)=0$ by $s^n$,
>> $$
>> a_nr^n+a_{n-1}r^{n-1}s+\cdots+a_1rs^{n-1}+a_0s^n=0.
>> $$
>> All the terms except the last are multiples of $r$, so $r \mid a_0s^n$. Since $\gcd(r,s)=1$, also $\gcd(r,s^n)=1$, because a prime that divides $r$ and $s^n$ divides $s$. By **Euclid's lemma** from [[Cyclic Groups]], $r \mid a_0$. Similarly, all the terms except the first are multiples of $s$, so $s \mid a_nr^n$, and since $\gcd(s,r^n)=1$, $s \mid a_n$.

So the only possible rational roots are the fractions $\frac{r}{s}$ with $r$ a divisor of $a_0$ and $s$ a positive divisor of $a_n$, and there are finitely many of them. For example:
- For $x^2-2$, the candidates are $\pm 1$ and $\pm 2$, and none satisfies $c^2=2$. This proves that $\sqrt{2}$ is irrational: if it were rational, it would be a rational root of $x^2-2$.
- For $x^3-3x+1$, the candidates are $\pm 1$, and $f(1)=-1$, $f(-1)=3$. Since it has no rational roots and has degree $3$, it is irreducible in $\mathbb{Q}[x]$.
- For $2x^3-x^2+4x-2$, the candidates are $\pm 1$, $\pm 2$ and $\pm \frac{1}{2}$. Trying them, $f\left(\frac{1}{2}\right)=\frac{2}{8}-\frac{1}{4}+2-2=0$, so it is not irreducible: $2x^3-x^2+4x-2=(2x-1)(x^2+2)$.

The roots criterion fails from degree $4$ on: the polynomial $x^4+4$ has no real roots, and yet

$$
x^4+4=(x^2+2x+2)(x^2-2x+2).
$$

What we can say in degree $4$ is that, if $f$ has no roots, the only way to factor it is as a product of two polynomials of degree $2$, because a factor of degree $1$ would give a root. Over a finite field that leaves a finite list of cases. For example, in $\mathbb{Z}_2[x]$, the polynomials of degree $2$ are $x^2$, $x^2+1$, $x^2+x$ and $x^2+x+1$, and the first three have roots, because $0$ is a root of $x^2$ and of $x^2+x$, and $1$ is a root of $x^2+1=(x+1)^2$. So the only irreducible polynomial of degree $2$ is $x^2+x+1$, and a polynomial of degree $4$ with no roots in $\mathbb{Z}_2$ is reducible only if it is $(x^2+x+1)^2=x^4+x^2+1$. For example, $x^4+x+1$ has no roots, because it equals $1$ at $0$ and at $1$, and it is not $x^4+x^2+1$, so it is irreducible in $\mathbb{Z}_2[x]$.

## Gauss's Lemma

For polynomials with integer coefficients there is a stronger tool. First, an observation: if a polynomial in $\mathbb{Z}[x]$ factors in $\mathbb{Q}[x]$, the factors may have fractional coefficients. Gauss's lemma says that they can always be chosen with integer coefficients.

>[!definicion] Definition
> A polynomial in $\mathbb{Z}[x]$ is **primitive** if the greatest common divisor of its coefficients is $1$.

Every polynomial $g \in \mathbb{Q}[x]$ other than $0$ can be written as $g=\frac{a}{b}·g_0$ with $g_0 \in \mathbb{Z}[x]$ primitive: it is enough to multiply by a common denominator and factor out the greatest common divisor of the coefficients.

>[!general] The product of primitive polynomials is primitive
>>[!teorema] Theorem
>> If $g,h \in \mathbb{Z}[x]$ are primitive, then $g·h$ is primitive.
>
>>[!demostracion] Proof
>> Suppose not, and let $p$ be a prime that divides all the coefficients of $g·h$. Let $\pi: \mathbb{Z}[x] \to \mathbb{Z}_p[x]$ be the function that reduces each coefficient modulo $p$, which is a ring homomorphism, because reduction modulo $p$ is one and the coefficients of a sum or a product are computed with sums and products. Then $\pi(g)·\pi(h)=\pi(g·h)=0$. Since $\mathbb{Z}_p$ is a field, $\mathbb{Z}_p[x]$ is a domain, so $\pi(g)=0$ or $\pi(h)=0$, that is, $p$ divides all the coefficients of $g$ or all those of $h$. This contradicts the fact that both are primitive.

>[!general] Gauss's Lemma
>>[!teorema] Theorem
>> Let $f \in \mathbb{Z}[x]$ with $f=g·h$ for some $g,h \in \mathbb{Q}[x]$. Then there exist $g_1,h_1 \in \mathbb{Z}[x]$ with $f=g_1·h_1$, $\deg g_1=\deg g$ and $\deg h_1=\deg h$.
>
>>[!demostracion] Proof
>> Write $g=\frac{a}{b}·g_0$ and $h=\frac{c}{d}·h_0$ with $g_0,h_0 \in \mathbb{Z}[x]$ primitive, and let $\frac{ac}{bd}=\frac{m}{n}$ with $\gcd(m,n)=1$ and $n \geq 1$. Then $n·f=m·g_0·h_0$. Suppose that $n>1$, and let $p$ be a prime that divides $n$. Then $p$ divides all the coefficients of $m·g_0·h_0$, and since $p \nmid m$, by **Euclid's lemma** from [[Cyclic Groups]], $p$ divides all the coefficients of $g_0·h_0$. This contradicts the fact that $g_0·h_0$ is primitive. So $n=1$, and $f=(m·g_0)·h_0$, with $g_1=m·g_0$ and $h_1=h_0$ in $\mathbb{Z}[x]$ and of the same degrees as $g$ and $h$.

## Eisenstein's Criterion

>[!general] Eisenstein's Criterion
>>[!teorema] Theorem
>> Let $f=a_nx^n+\cdots+a_1x+a_0 \in \mathbb{Z}[x]$ with $n \geq 1$, and let $p$ be a prime number such that:
>> 1. $p \nmid a_n$.
>> 2. $p \mid a_i$ for all $i<n$.
>> 3. $p^2 \nmid a_0$.
>>
>> Then $f$ is irreducible in $\mathbb{Q}[x]$.
>
>>[!demostracion] Proof
>> Suppose that $f$ is not irreducible in $\mathbb{Q}[x]$. By **Gauss's lemma**, $f=g·h$ with $g,h \in \mathbb{Z}[x]$ of degrees $r,s \geq 1$. Let $\pi: \mathbb{Z}[x] \to \mathbb{Z}_p[x]$ be reduction modulo $p$. By conditions 1 and 2, $\pi(f)=[a_n]x^n$, with $[a_n] \neq [0]$. Since the leading coefficient $a_n$ is the product of those of $g$ and $h$, $p$ divides neither of them, so $\pi(g)$ and $\pi(h)$ have degrees $r$ and $s$. Then $\pi(g)·\pi(h)=[a_n]x^n$ in $\mathbb{Z}_p[x]$, which is a UFD. Since $x$ is irreducible, by uniqueness of the factorization, $\pi(g)$ and $\pi(h)$ are, up to constants, powers of $x$: $\pi(g)=[b]x^r$ and $\pi(h)=[c]x^s$. Since $r,s \geq 1$, their constant terms are $[0]$, that is, $p$ divides the constant terms $g(0)$ and $h(0)$. So $p^2$ divides $g(0)·h(0)=a_0$, which contradicts condition 3. Therefore $f$ is irreducible.

**Examples.**
- $x^5-6x+3$ is irreducible in $\mathbb{Q}[x]$, with $p=3$: $3 \nmid 1$, $3 \mid -6$, $3 \mid 3$ and $9 \nmid 3$.
- For every $n \geq 1$, $x^n-2$ is irreducible in $\mathbb{Q}[x]$, with $p=2$. So in $\mathbb{Q}[x]$ there are irreducible polynomials of every degree, unlike $\mathbb{R}[x]$, where, by the fundamental theorem of algebra, the irreducibles have degree $1$ or $2$, as shown in [[Polynomials with Real Coefficients]].

The criterion gives a sufficient condition, not a necessary one. For example, $x^2+1$ is irreducible in $\mathbb{Q}[x]$, because it has no rational roots, but no prime divides its constant term $1$, so Eisenstein does not apply directly. That is why it is sometimes useful to change variables, as in the last exercise of this article: $(x+1)^2+1=x^2+2x+2$ does satisfy the criterion with $p=2$.

## A Field with Four Elements

In [[Principal Ideal Domains]] we saw that if $f$ is irreducible in $K[x]$, then $\langle f \rangle$ is maximal, and by **maximal ideals and fields**, $K[x]/\langle f \rangle$ is a field. With $K=\mathbb{R}$ and $f=x^2+1$ we obtained $\mathbb{C}$. With a finite field we obtain new finite fields.

Let $f=x^2+x+1 \in \mathbb{Z}_2[x]$. Since $f(0)=1$ and $f(1)=1+1+1=1$ in $\mathbb{Z}_2$, it has no roots, and by the **root criterion**, it is irreducible. So

$$
\mathbb{F}_4=\mathbb{Z}_2[x]/\langle x^2+x+1 \rangle
$$

is a field. By **division with remainder**, each class has a unique representative of degree less than $2$, that is, of the form $c_0+c_1x$ with $c_0,c_1 \in \mathbb{Z}_2$. Writing $\alpha$ for the class of $x$, the elements are $0$, $1$, $\alpha$ and $\alpha+1$. Since $\alpha^2+\alpha+1=0$ and in $\mathbb{Z}_2$ we have $-1=1$, the rule for multiplying is

$$
\alpha^2=\alpha+1.
$$

For example, $\alpha·(\alpha+1)=\alpha^2+\alpha=(\alpha+1)+\alpha=1$, so $\alpha$ and $\alpha+1$ are inverses of each other.

![[anillos-cuerpo-de-cuatro.svg|Two four-by-four tables with the elements 0, 1, alpha and alpha plus 1: on the left the addition, with zeros on the diagonal, and on the right the multiplication, with a row and a column of zeros and every other element appearing once per row|620]]

*The addition and multiplication tables of $\mathbb{F}_4$. In the multiplication table, without the row and column of $0$, each element appears once per row: every element other than $0$ has an inverse.*

$\mathbb{F}_4$ is not $\mathbb{Z}_4$: in $\mathbb{Z}_4$ we have $[2]·[2]=[0]$, so it is not even a domain. As an additive group, $\mathbb{F}_4$ is the Klein group, because each element added to itself gives $0$, and its units form a cyclic group of order $3$ generated by $\alpha$, because $\alpha^2=\alpha+1$ and $\alpha^3=\alpha·(\alpha+1)=1$.

## Exercises

>[!ejercicio] Exercise
> Prove that $x^3+x+1$ is irreducible in $\mathbb{Z}_2[x]$, and deduce that there exists a field with $8$ elements.
>>[!demostracion]- Solution
>> In $\mathbb{Z}_2$, $0^3+0+1=1$ and $1^3+1+1=1$, so it has no roots, and by the **root criterion**, it is irreducible. So $\mathbb{Z}_2[x]/\langle x^3+x+1 \rangle$ is a field, and each class has a unique representative $c_0+c_1x+c_2x^2$ with $c_i \in \mathbb{Z}_2$, of which there are $2^3=8$.

>[!ejercicio] Exercise
> Prove that $x^2+[1]$ is not irreducible in $\mathbb{Z}_5[x]$ and factor it.
>>[!demostracion]- Solution
>> Since $[2]^2+[1]=[5]=[0]$, $[2]$ is a root, and so is $[3]$, because $[9]+[1]=[10]=[0]$. By the **factor theorem**, $x^2+[1]=(x-[2])(x-[3])$. Indeed, $(x-[2])(x-[3])=x^2-[5]x+[6]=x^2+[1]$.

>[!ejercicio] Exercise
> Let $p=5$ and $\Phi=x^4+x^3+x^2+x+1$. Prove that $\Phi$ is irreducible in $\mathbb{Q}[x]$ by applying Eisenstein's criterion to $\Phi(x+1)$.
>>[!demostracion]- Solution
>> Since $\Phi=\frac{x^5-1}{x-1}$, we have $\Phi(x+1)=\frac{(x+1)^5-1}{x}=x^4+5x^3+10x^2+10x+5$. With $p=5$: $5 \nmid 1$, $5$ divides $5$, $10$, $10$ and $5$, and $25 \nmid 5$. By **Eisenstein's criterion**, $\Phi(x+1)$ is irreducible. If $\Phi=g·h$ with degrees at least $1$, then $\Phi(x+1)=g(x+1)·h(x+1)$, with the same degrees, because replacing $x$ by $x+1$ is a ring homomorphism from $\mathbb{Q}[x]$ to itself that does not change the degree. So $\Phi$ is irreducible.
