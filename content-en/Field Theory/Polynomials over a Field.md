---
description: "A self-contained summary of what field theory uses about polynomials: degree, division with remainder, roots, irreducible polynomials with the test for degrees 2 and 3, and the combination that gives 1 when an irreducible does not divide another polynomial."
---
Polynomials with coefficients in a field behave like the integers: they can be divided with remainder, and that says a lot about their roots and their factors. There are more details in [[Polynomial Rings]] and in [[Irreducible Polynomials]]. Throughout the article, $K$ is a field, as in [[Definition of a Field]].

## Polynomials and degree

>[!definicion] Definition
> A **polynomial** with coefficients in $K$ is an expression $f=a_0+a_1x+\cdots+a_nx^n$ with $a_i \in K$. The set of polynomials is denoted $K[x]$. If $a_n \neq 0$, $f$ has **degree** $\deg f=n$ and **leading coefficient** $a_n$. If $a_n=1$, $f$ is **monic**. The polynomial $0$ has no degree.

Polynomials are added coefficient by coefficient and multiplied by distributing, with $x^i·x^j=x^{i+j}$. For $c \in K$, $f(c)$ is the element of $K$ obtained by replacing $x$ with $c$, and we have $(f+g)(c)=f(c)+g(c)$ and $(f·g)(c)=f(c)·g(c)$.

>[!general] Degree of a product
>>[!teorema] Theorem
>> If $f,g \neq 0$, then $\deg(f·g)=\deg f+\deg g$. In particular, $f·g \neq 0$.
>
>>[!demostracion] Proof
>> If $a_n$ and $b_m$ are the leading coefficients, the highest-degree term of $f·g$ is $a_nb_mx^{n+m}$, and $a_nb_m \neq 0$ by **there are no zero divisors**.

## Division with remainder

>[!general] Division with remainder
>>[!teorema] Theorem
>> Let $f,g \in K[x]$ with $g \neq 0$. Then there exist $q,r \in K[x]$ with $f=q·g+r$, where $r=0$ or $\deg r<\deg g$.
>
>>[!demostracion] Proof
>> If $f=0$ or $\deg f<\deg g$, take $q=0$ and $r=f$. Otherwise, by strong induction on $\deg f=n \geq m=\deg g$: with $a_n$ and $b_m$ the leading coefficients, the polynomial $f_1=f-a_nb_m^{-1}x^{n-m}g$ is $0$ or has degree less than $n$, because the term $a_nx^n$ cancels. By the induction hypothesis, $f_1=q_1g+r$ with $r=0$ or $\deg r<m$, and then $f=(a_nb_m^{-1}x^{n-m}+q_1)g+r$.

Here we use that $b_m$ has an inverse, which is exactly what a field provides. This is the long division algorithm for polynomials. For example, to divide $f=x^2+1$ by $g=2x+1$ in $\mathbb{Q}[x]$, the first step subtracts $\frac{1}{2}x·g=x^2+\frac{1}{2}x$ and leaves $-\frac{1}{2}x+1$; the second subtracts $-\frac{1}{4}·g=-\frac{1}{2}x-\frac{1}{4}$ and leaves $\frac{5}{4}$, of degree $0<1$. Hence

$$
x^2+1=\left(\tfrac{1}{2}x-\tfrac{1}{4}\right)(2x+1)+\tfrac{5}{4}.
$$

In $\mathbb{Z}[x]$ this division cannot be done: to cancel the $x^2$ we need to multiply $2x+1$ by $\frac{1}{2}x$, and $\frac{1}{2}$ is not an integer. That is why the theory in this section works with coefficients in a field.

>[!general] Uniqueness of the quotient and remainder
>>[!teorema] Theorem
>> In **division with remainder**, the quotient $q$ and the remainder $r$ are unique.
>
>>[!demostracion] Proof
>> Let $f=q·g+r=q'·g+r'$, with $r$ and $r'$ equal to $0$ or of degree less than $\deg g$. Subtracting, $(q-q')·g=r'-r$. If $q \neq q'$, by the **degree of a product**, the left side would be different from $0$ and of degree $\deg(q-q')+\deg g \geq \deg g$, while the right side is $0$ or has degree less than $\deg g$. So $q=q'$, and then $r'-r=0$.

Thanks to uniqueness we can speak of **the** remainder of dividing $f$ by $g$, which we will use in [[Finite Fields]] to build new fields.

## Roots

>[!general] Factor Theorem
>>[!teorema] Theorem
>> Let $f \in K[x]$ and $c \in K$. Then $f(c)=0$ if and only if $f=(x-c)·q$ for some $q \in K[x]$.
>
>>[!demostracion] Proof
>> By **division with remainder**, $f=(x-c)q+r$ with $r$ constant. Evaluating at $c$, $r=f(c)$. So $f(c)=0$ if and only if $f=(x-c)q$.

>[!general] Number of roots
>>[!teorema] Theorem
>> A polynomial of degree $n$ has at most $n$ roots in $K$.
>
>>[!demostracion] Proof
>> By induction on $n$. A polynomial of degree $0$ is a nonzero constant and has no roots. If $f$ has degree $n \geq 1$ and a root $c$, by the **factor theorem**, $f=(x-c)q$ with $\deg q=n-1$. If $f(d)=0$, then $(d-c)q(d)=0$, so $d=c$ or $d$ is a root of $q$, which by induction has at most $n-1$ roots.

The hypothesis that $K$ is a field is necessary. In $\mathbb{Z}_8$, which is not a field, the polynomial $x^2-1$, of degree $2$, has four roots: $[1]$, $[3]$, $[5]$ and $[7]$, because $1$, $9$, $25$ and $49$ leave remainder $1$ when divided by $8$. The proof breaks down at the step $(d-c)\,q(d)=0$: for example, $(3-1)·(3+1)=8 \equiv 0$ with neither factor equal to $[0]$, so in $\mathbb{Z}_8$ we cannot conclude that one of the factors is $0$.

## Irreducible polynomials

>[!definicion] Definition
> A polynomial $f \in K[x]$ of degree at least $1$ is **irreducible** if it cannot be written as $f=g·h$ with $\deg g \geq 1$ and $\deg h \geq 1$.

Whether a polynomial is irreducible depends on the field: $x^2-2$ is irreducible in $\mathbb{Q}[x]$, but in $\mathbb{R}[x]$ it factors as $(x-\sqrt{2})(x+\sqrt{2})$.

>[!general] Root criterion
>>[!teorema] Theorem
>> A polynomial of degree $2$ or $3$ is irreducible if and only if it has no roots in $K$.
>
>>[!demostracion] Proof
>> If it has a root $c$, by the **factor theorem** it has the factor $x-c$, of degree $1$, and the other factor has degree at least $1$. If it factors as $g·h$ with degrees at least $1$, since the degrees add up to $2$ or $3$, one of the factors has degree $1$, that is, it is $ax+b$ with $a \neq 0$, and $-a^{-1}b$ is a root.

From degree $4$ on the criterion fails, as shown by $x^4+4=(x^2+2x+2)(x^2-2x+2)$, which has no real roots. In [[Irreducible Polynomials]] there are stronger criteria, such as Eisenstein's.

## The combination that gives one

In $\mathbb{Z}$, if a prime $p$ does not divide $a$, there are integers with $u·a+v·p=1$: this is **Bézout's identity**. The same happens with irreducible polynomials.

>[!general] The combination that gives one
>>[!teorema] Theorem
>> Let $m \in K[x]$ be irreducible and let $g \in K[x]$ be a polynomial that $m$ does not divide. Then there exist $u,v \in K[x]$ with $u·g+v·m=1$.
>
>>[!demostracion] Proof
>> Let $S=\{u·g+v·m \mid u,v \in K[x]\}$. It contains $m \neq 0$, so we can take a $d \in S$ other than $0$ of the smallest possible degree. By **division with remainder**, $m=q·d+r$ with $r=0$ or $\deg r<\deg d$. Since $d \in S$, $r=m-q·d$ is also of the form $u·g+v·m$, so it is in $S$, and by the minimality of $\deg d$, $r=0$. So $d$ divides $m$. In the same way, dividing $g=q'·d+r'$, the remainder $r'=g-q'·d$ is in $S$ and has degree less than $\deg d$ if it is not $0$, so $r'=0$ and $d$ divides $g$. Since $m$ is irreducible and $m=q·d$, either $d$ has degree $0$ or $q$ has degree $0$. If $q$ were a constant, $d=q^{-1}m$, and since $d \mid g$, also $m \mid g$, which contradicts the hypothesis. So $d$ is a constant $c \neq 0$, and multiplying the combination that gives $d$ by $c^{-1}$, we get $u·g+v·m=1$.

For example, in $\mathbb{Q}[x]$, with $m=x^2-2$ and $g=x+1$, which $m$ does not divide: dividing, $x^2-2=(x-1)(x+1)-1$, so $(x-1)·g-1·m=1$.

## Exercises

>[!ejercicio] Exercise
> Divide $x^3+2x+1$ by $x^2+1$ in $\mathbb{Q}[x]$.
>>[!demostracion]- Solution
>> Subtracting $x·(x^2+1)=x^3+x$ leaves $x+1$, which has degree less than $2$. So $x^3+2x+1=x·(x^2+1)+(x+1)$.

>[!ejercicio] Exercise
> Decide whether $x^3+x+1$ is irreducible in $\mathbb{Z}_2[x]$ and in $\mathbb{Z}_3[x]$.
>>[!demostracion]- Solution
>> In $\mathbb{Z}_2$: $0+0+1=1$ and $1+1+1=1$, so it has no roots, and by the **root criterion** it is irreducible. In $\mathbb{Z}_3$: with $x=1$, $1+1+1=3 \equiv 0$, so $[1]$ is a root and it is not irreducible: $x^3+x+1=(x-[1])(x^2+x+[2])$.

>[!ejercicio] Exercise
> In $\mathbb{Q}[x]$, find $u,v$ with $u·(x^2+x)+v·(x^2+1)=1$, given that $x^2+1$ is irreducible in $\mathbb{Q}[x]$.
>>[!demostracion]- Solution
>> Dividing, $x^2+x=1·(x^2+1)+(x-1)$, and then $x^2+1=(x+1)(x-1)+2$. Working backwards, $2=(x^2+1)-(x+1)(x-1)=(x^2+1)-(x+1)\big((x^2+x)-(x^2+1)\big)=(x+2)(x^2+1)-(x+1)(x^2+x)$. Dividing by $2$, $u=-\frac{x+1}{2}$ and $v=\frac{x+2}{2}$.
