---
description: "The polynomial ring R[x], the degree of a product, division with remainder over a field, the factor theorem, why a polynomial of degree n has at most n roots in a domain, and how C is obtained as a quotient of R[x]."
---
Polynomials are the second most important example of a ring, after the integers, and they closely resemble them: they can be divided with remainder, and their ideals are all principal. In this article we build the polynomial ring over an arbitrary ring and study what remains of what we know about real polynomials. Throughout the article, $R$ is a commutative ring with $1 \neq 0$ and $K$ is a field.

## Definition

>[!definicion] Definition
> A **polynomial** with coefficients in $R$ is an expression $f=a_0+a_1x+a_2x^2+\cdots+a_nx^n$ with $a_i \in R$. Two polynomials are equal if they have the same coefficients. The set of polynomials is denoted $R[x]$. If $a_n \neq 0$, we say that $f$ has **degree** $n$, written $\deg f=n$, and that $a_n$ is its **leading coefficient**. The polynomial $0$ has no degree.

Addition is done coefficient by coefficient, and the product is obtained by distributing and using $x^i·x^j=x^{i+j}$: the coefficient of $x^k$ in $f·g$ is $\sum_{i+j=k} a_i b_j$. With these operations, $R[x]$ is a commutative ring, with the constant polynomials $0$ and $1$ as its zero and one. Checking the axioms is a long but direct computation with coefficients, which we omit. The elements of $R$ are seen inside $R[x]$ as the constant polynomials.

Notice that a polynomial is a formal expression, not a function. For example, in $\mathbb{Z}_2[x]$, the polynomials $x$ and $x^2$ are different, even though they take the same values at $[0]$ and at $[1]$.

## The Degree of a Product

>[!general] Degree of a product
>>[!teorema] Theorem
>> If $R$ is an integral domain and $f,g \in R[x]$ are different from $0$, then $\deg(f·g)=\deg f+\deg g$. In particular, $R[x]$ is an integral domain.
>
>>[!demostracion] Proof
>> Let $\deg f=n$ and $\deg g=m$, with leading coefficients $a_n$ and $b_m$. In $f·g$, no term has degree greater than $n+m$, and the coefficient of $x^{n+m}$ is $a_n·b_m$, because $i+j=n+m$ with $i \leq n$ and $j \leq m$ forces $i=n$ and $j=m$. Since $R$ is a domain and $a_n,b_m \neq 0$, $a_n·b_m \neq 0$. So $\deg(f·g)=n+m$. In particular, $f·g \neq 0$, so $R[x]$ has no zero divisors.

In a ring with zero divisors this fails: in $\mathbb{Z}_4[x]$, $([2]x+[1])^2=[4]x^2+[4]x+[1]=[1]$, so a polynomial of degree $1$ squared gives one of degree $0$. In particular, $[2]x+[1]$ is a unit of $\mathbb{Z}_4[x]$, something that does not happen in $\mathbb{R}[x]$ for any polynomial of positive degree.

## Division with Remainder

Just as with the integers, over a field we can divide one polynomial by another with a smaller remainder, where "smaller" is measured by the degree.

>[!general] Division with remainder
>>[!teorema] Theorem
>> Let $f,g \in K[x]$ with $g \neq 0$. Then there exist $q,r \in K[x]$ such that $f=q·g+r$, with $r=0$ or $\deg r<\deg g$.
>
>>[!demostracion] Proof
>> Let $m=\deg g$, with leading coefficient $b_m$, which has an inverse because $K$ is a field. If $f=0$ or $\deg f<m$, it is enough to take $q=0$ and $r=f$. Otherwise, we prove it by strong induction on $n=\deg f \geq m$. Let $a_n$ be the leading coefficient of $f$, and let $f_1=f-a_n b_m^{-1}x^{n-m}·g$. The term of degree $n$ of $a_n b_m^{-1}x^{n-m}·g$ is $a_n b_m^{-1}b_m x^n=a_n x^n$, so it cancels with that of $f$, and $f_1=0$ or $\deg f_1<n$. By the induction hypothesis, or by the previous case, $f_1=q_1·g+r$ with $r=0$ or $\deg r<m$. Then $f=(a_n b_m^{-1}x^{n-m}+q_1)·g+r$, which has the desired form.

The proof is the long division algorithm for polynomials: at each step the term of highest degree is eliminated. One can also prove that $q$ and $r$ are unique.

## Roots

>[!definicion] Definition
> An element $c \in R$ is a **root** of $f \in R[x]$ if $f(c)=0$, where $f(c)$ is the result of replacing $x$ by $c$.

As we saw in [[Ring Homomorphisms]], evaluating at $c$ is a homomorphism, so $(f·g)(c)=f(c)·g(c)$ and $(f+g)(c)=f(c)+g(c)$.

>[!general] Factor Theorem
>>[!teorema] Theorem
>> Let $f \in K[x]$ and $c \in K$. Then $c$ is a root of $f$ if and only if $f=(x-c)·q$ for some $q \in K[x]$.
>
>>[!demostracion] Proof
>> By **division with remainder**, $f=(x-c)·q+r$ with $r=0$ or $\deg r<1$; that is, $r$ is a constant. Evaluating at $c$, $f(c)=(c-c)·q(c)+r=r$. So $f=(x-c)·q+f(c)$. If $f(c)=0$, then $f=(x-c)·q$. Conversely, if $f=(x-c)·q$, then $f(c)=0·q(c)=0$.

>[!general] Number of roots
>>[!teorema] Theorem
>> A polynomial $f \in K[x]$ of degree $n \geq 0$ has at most $n$ roots in $K$.
>
>>[!demostracion] Proof
>> By induction on $n$. If $n=0$, $f$ is a constant other than $0$ and has no roots. Let $n \geq 1$ and suppose the statement holds for degree $n-1$. If $f$ has no roots, there is nothing to prove. If it has a root $c$, by the **factor theorem**, $f=(x-c)·q$, and by the **degree of a product**, $\deg q=n-1$. Let $d$ be a root of $f$. Then $0=f(d)=(d-c)·q(d)$, and since $K$ has no zero divisors, $d=c$ or $d$ is a root of $q$. By the induction hypothesis, $q$ has at most $n-1$ roots. Therefore $f$ has at most $n$ roots.

The hypothesis that there are no zero divisors is essential. In $\mathbb{Z}_8$, the polynomial $x^2-[1]$, of degree $2$, has four roots: $[1]$, $[3]$, $[5]$ and $[7]$, because $1$, $9$, $25$ and $49$ leave remainder $1$ when divided by $8$.

## The Ideals of K[x]

>[!general] The ideals of K[x] are principal
>>[!teorema] Theorem
>> Every ideal of $K[x]$ has the form $\langle g \rangle$ for some $g \in K[x]$.
>
>>[!demostracion] Proof
>> Let $I \trianglelefteq K[x]$. If $I=\{0\}$, then $I=\langle 0 \rangle$. Otherwise, let $g \in I$, other than $0$, be of the smallest possible degree. By absorption, $\langle g \rangle \subseteq I$. Let $f \in I$. By **division with remainder**, $f=q·g+r$ with $r=0$ or $\deg r<\deg g$. Since $f \in I$ and $q·g \in I$, $r=f-q·g \in I$. Since $g$ has the smallest degree among the nonzero elements of $I$, it cannot be that $\deg r<\deg g$, so $r=0$ and $f=q·g \in \langle g \rangle$. Therefore $I=\langle g \rangle$.

It is the same proof as for the subgroups of $\mathbb{Z}$ in [[Cyclic Groups]], replacing the absolute value by the degree. In [[Euclidean Domains]] we will see that this proof works in any ring where we can divide with remainder.

## The Complex Numbers as a Quotient

In $\mathbb{R}$, the polynomial $x^2+1$ has no roots. The complex numbers can be built by forcibly adding a root, using a quotient ring.

>[!general] C as a quotient of R[x]
>>[!teorema] Theorem
>> $\mathbb{R}[x]/\langle x^2+1 \rangle \cong \mathbb{C}$.
>
>>[!demostracion] Proof
>> Let $\mathrm{ev}_i: \mathbb{R}[x] \to \mathbb{C}$ be evaluation at $i$, which is a ring homomorphism by the same argument as evaluation at a real number. It is surjective, because $a+bi=\mathrm{ev}_i(a+bx)$. Its kernel contains $x^2+1$, because $i^2+1=0$, and by absorption, it contains $\langle x^2+1 \rangle$. Conversely, let $f$ be such that $f(i)=0$. By **division with remainder**, $f=q·(x^2+1)+r$ with $r=a+bx$ for some $a,b \in \mathbb{R}$. Evaluating at $i$, $0=q(i)·0+a+bi$, so $a=b=0$ and $f=q·(x^2+1)$. So $\ker \mathrm{ev}_i=\langle x^2+1 \rangle$, and by the **first isomorphism theorem for rings**, $\mathbb{R}[x]/\langle x^2+1 \rangle \cong \mathbb{C}$.

To see why the result is not magic, let us look at the quotient from the inside. By division with remainder, each class has a unique representative of the form $a+bx$, and the class of $x^2$ is that of $-1$, because $x^2-(-1)=x^2+1$ is in the ideal. When we multiply two classes,

$$
(a+bx)(c+dx)=ac+(ad+bc)x+bd\,x^2,
$$

and replacing $x^2$ by $-1$ we get $(ac-bd)+(ad+bc)x$. This is exactly the formula $(a+bi)(c+di)=(ac-bd)+(ad+bc)i$ for complex numbers, with $x$ playing the role of $i$. The quotient is a way of defining $\mathbb{C}$ without assuming in advance that there is a number with $i^2=-1$.

Since $\mathbb{C}$ is a field, by **maximal ideals and fields** from [[Prime and Maximal Ideals]], $\langle x^2+1 \rangle$ is a maximal ideal of $\mathbb{R}[x]$.

## Exercises

>[!ejercicio] Exercise
> Divide $f=x^3+2x^2-x+3$ by $g=x-1$ in $\mathbb{R}[x]$, and check that the remainder is $f(1)$.
>>[!demostracion]- Solution
>> Subtracting $x^2·g=x^3-x^2$, we are left with $3x^2-x+3$. Subtracting $3x·g=3x^2-3x$, we are left with $2x+3$. Subtracting $2·g=2x-2$, we are left with $5$. So $f=(x^2+3x+2)·(x-1)+5$. Indeed, $f(1)=1+2-1+3=5$, as the proof of the **factor theorem** says.

>[!ejercicio] Exercise
> Find the roots of $x^2+[1]$ in $\mathbb{Z}_2$, $\mathbb{Z}_3$ and $\mathbb{Z}_5$.
>>[!demostracion]- Solution
>> In $\mathbb{Z}_2$: $0^2+1=1$ and $1^2+1=2 \equiv 0$, so the only root is $[1]$. In $\mathbb{Z}_3$: $0+1=1$, $1+1=2$ and $4+1=5 \equiv 2$, so it has no roots. In $\mathbb{Z}_5$: the squares are $0,1,4,4,1$, so $x^2+1$ takes the values $1,2,0,0,2$, and the roots are $[2]$ and $[3]$. In all three cases there are at most $2$ roots, as the **number of roots** theorem says.

>[!ejercicio] Exercise
> Prove that the units of $K[x]$ are exactly the constant polynomials other than $0$.
>>[!demostracion]- Solution
>> A constant $c \neq 0$ is a unit, with inverse the constant $c^{-1}$. Conversely, if $f·g=1$, by the **degree of a product**, $\deg f+\deg g=\deg 1=0$, so $\deg f=0$, and $f$ is a constant other than $0$.
