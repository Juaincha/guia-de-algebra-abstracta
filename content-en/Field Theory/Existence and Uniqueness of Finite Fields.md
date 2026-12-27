---
description: "Why for each prime p and each n there is a field with p^n elements, and why two fields with the same number of elements are isomorphic: the polynomial x^q - x, a field where a polynomial has all its roots, and the uniqueness of the field F_q."
---
In [[Finite Fields]] we saw that a finite field has $p^n$ elements, and we built examples with $4$, $8$ and $9$ elements using an irreducible polynomial. Two questions were left open. Is there a field with $p^n$ elements for **every** prime $p$ and every $n$, for example with $2^{10}=1024$ elements? And if we build two fields with $9$ elements using different polynomials, are they the same field? In this article we see that both answers are yes.

The tool for both is a single polynomial. Let us write $q=p^n$. By the first exercise of [[Finite Fields]], every element of a field with $q$ elements is a root of

$$
x^q-x.
$$

This polynomial has degree $q$, so, by the **number of roots** from [[Polynomials over a Field]], it has at most $q$ roots. A field with $q$ elements is then exactly the set of roots of $x^q-x$. The strategy goes the other way: find a field where $x^q-x$ has all its roots, and show that those roots form a field with $q$ elements.

## A field where a polynomial has all its roots

In $\mathbb{Z}_2$, the polynomial $x^4-x$ only has the roots $0$ and $1$. We need a larger field where the others appear. The construction in **field of an irreducible polynomial**, from [[Finite Fields]], adds a root of an irreducible polynomial $m$: the field $L$ it builds contains $K$, as the constant polynomials, and has an element $\alpha$ with $m(\alpha)=0$. By repeating, we add all the roots.

>[!general] A field where a polynomial splits
>>[!teorema] Theorem
>> Let $f \in K[x]$ have degree $d \geq 1$. There is a field $L$ containing $K$, with $[L:K]$ finite, where $f$ can be written as
>>
>> $$
>> f=c\,(x-a_1)(x-a_2)\cdots(x-a_d), \qquad c \in K,\ a_i \in L.
>> $$
>
>>[!demostracion] Proof
>> By induction on $d$. If $d=1$, $f=c\,x+b=c\,(x-(-b/c))$, and $L=K$ works.
>>
>> Let $d \geq 2$. First, $f$ has an irreducible factor: if $f$ is not irreducible, it is a product of two polynomials of smaller degree, at least $1$; if one of them is not irreducible, we factor it again, and since the degrees go down, the process ends at an irreducible factor $m$.
>>
>> By **field of an irreducible polynomial**, there is a field $L_1 \supseteq K$, with $[L_1:K]=\deg m$, that contains a root $a_1$ of $m$, and therefore of $f$. By the **factor theorem**, applied in $L_1[x]$, $f=(x-a_1)\,g$ with $g \in L_1[x]$ of degree $d-1$. By the induction hypothesis, there is a field $L \supseteq L_1$ with $[L:L_1]$ finite where $g=c\,(x-a_2)\cdots(x-a_d)$. In $L$, $f=c\,(x-a_1)\cdots(x-a_d)$, and by the **tower law** from [[Tower Law]], $[L:K]=[L:L_1]·[L_1:K]$ is finite.

For example, for $x^4-x$ over $\mathbb{Z}_2$: it factors as $x\,(x+1)\,(x^2+x+1)$, and the last factor is irreducible, by the **root criterion**. The field $\mathbb{F}_4=\{0,1,\alpha,\alpha+1\}$, with $\alpha^2=\alpha+1$, contains a root $\alpha$ of $x^2+x+1$, and the other one is $\alpha+1$, because $(\alpha+1)^2+(\alpha+1)+1=\alpha^2+\alpha+1=0$. So, in $\mathbb{F}_4$,

$$
x^4-x=x\,(x-1)\,(x-\alpha)\,(x-(\alpha+1)),
$$

and the four roots are exactly the four elements of $\mathbb{F}_4$.

## The roots of x^q − x form a field

What makes $x^q-x$ special is the **Frobenius homomorphism** from [[Characteristic and Prime Field]]: in characteristic $p$, $(a+b)^p=a^p+b^p$. Applying it $n$ times, $(a+b)^{p^n}=a^{p^n}+b^{p^n}$, that is, raising to the $q$-th power also respects sums. For example, with $n=2$,

$$
(a+b)^{p^2}=\big((a+b)^p\big)^p=\big(a^p+b^p\big)^p=(a^p)^p+(b^p)^p=a^{p^2}+b^{p^2},
$$

and each additional exponent $p$ is one more application of the same theorem. That is why the set of roots is closed under addition, and not only under multiplication.

>[!general] The roots of x^q − x form a subfield
>>[!teorema] Theorem
>> Let $L$ be a field of characteristic $p$ and let $q=p^n$. The set $F=\{a \in L \mid a^q=a\}$ is a subfield of $L$.
>
>>[!demostracion] Proof
>> We use the **subfield test** from [[Subfields and Field Homomorphisms]].
>> - $1^q=1$, so $1 \in F$.
>> - _Subtraction_: Let $a,b \in F$. If $p$ is odd, $q$ is odd and $(-b)^q=-b^q$. If $p=2$, $-b=b$ and $-b^q=b^q$. In both cases $(-b)^q=-b^q$, and by the **Frobenius homomorphism** applied $n$ times, $(a-b)^q=a^q+(-b)^q=a^q-b^q=a-b$.
>> - _Division_: Let $a,b \in F$ with $b \neq 0$. Then $(a\,b^{-1})^q=a^q\,(b^q)^{-1}=a\,b^{-1}$, because multiplication is commutative.

## The roots of x^q − x are distinct

It remains to see that $x^q-x$ has $q$ **distinct** roots: a polynomial of degree $q$ that factors into $q$ linear factors could repeat one of them, as in $(x-1)^2$. With $x^q-x$ that does not happen, and the reason is again the Frobenius homomorphism.

>[!general] x^q − x has no repeated roots
>>[!teorema] Theorem
>> Let $L$ be a field of characteristic $p$, let $q=p^n$, and let $a \in L$. The polynomial $(x-a)^2$ does not divide $x^q-x$ in $L[x]$.
>
>>[!demostracion] Proof
>> Suppose that $x^q-x=(x-a)^2\,g$ with $g \in L[x]$. Evaluating at $a$, $a^q-a=0$, so $a^q=a$. Now let us change the variable: let $h(y)=g(y+a)$, which is a polynomial in $y$. Replacing $x$ by $y+a$, and using that the **Frobenius homomorphism** also holds in the ring $L[y]$, with the same proof, because that proof only uses the binomial theorem, which holds in every commutative ring, and that $p·g=0$ for every $g$, which holds in $L[y]$ because the coefficients are in $L$,
>>
>> $$
>> y^2\,h(y)=(y+a)^q-(y+a)=y^q+a^q-y-a=y^q-y.
>> $$
>>
>> The left-hand side is a multiple of $y^2$, so its coefficient of $y$ is $0$. The right-hand side has coefficient $-1$ on $y$, because $q \geq 2$. Since $-1 \neq 0$, this is a contradiction.

## Existence

>[!general] Existence of finite fields
>>[!teorema] Theorem
>> For each prime $p$ and each $n \geq 1$ there is a field with $p^n$ elements.
>
>>[!demostracion] Proof
>> Let $q=p^n$. By **a field where a polynomial splits**, applied to $x^q-x \in \mathbb{Z}_p[x]$, there is a field $L \supseteq \mathbb{Z}_p$ where
>>
>> $$
>> x^q-x=(x-a_1)(x-a_2)\cdots(x-a_q),
>> $$
>>
>> with $c=1$ because the polynomial is monic. $L$ has characteristic $p$, because it contains $\mathbb{Z}_p$. Let $F=\{a \in L \mid a^q=a\}$, which is a subfield of $L$ by **the roots of x^q − x form a subfield**.
>>
>> An element $a \in L$ is in $F$ if and only if $(a-a_1)\cdots(a-a_q)=0$, that is, by **there are no zero divisors** from [[Definition of a Field]], if and only if $a$ is one of the $a_i$. So $F=\{a_1,\dots,a_q\}$. The $a_i$ are distinct: if $a_i=a_j$ with $i \neq j$, then $(x-a_i)^2$ would divide $x^q-x$, which contradicts **x^q − x has no repeated roots**. So $F$ is a field with exactly $q$ elements.

So there is a field with $1024$ elements, even though nobody has written it out element by element: it is the set of roots of $x^{1024}-x$ in a large enough field.

## Uniqueness

The fields with $9$ elements that come from $x^2+1$ and from $x^2+x+2$, both irreducible in $\mathbb{Z}_3[x]$, look different: in the first there is an $i$ with $i^2=-1$, and in the second a $\beta$ with $\beta^2=-\beta-2=2\beta+1$. But the first one also contains a root of $x^2+x+2$: by trial, $\beta=1+i$ satisfies $(1+i)^2+(1+i)+2=2i+1+i+2=3+3i=0$. So $a+b\beta \mapsto a+b(1+i)$ translates one field into the other. The theorem says that this always happens.

![[cuerpos-f9-polinomios-minimos.svg|A three by three grid with the nine elements a plus b i of the field with nine elements; the bottom row, 0, 1 and 2, in turquoise; the column of i and 2i in blue; that of 1 plus i and 1 plus 2i in orange; that of 2 plus i and 2 plus 2i in green; beside it, each color with its polynomial: x times x minus 1 times x minus 2, x squared plus 1, x squared plus x plus 2 and x squared plus 2x plus 2, and below, x to the 9 minus x as the product of all of them|600]]

*The nine elements of $\mathbb{F}_9=\{a+bi\}$, colored by their minimal polynomial over $\mathbb{Z}_3$: those of $\mathbb{Z}_3$ in turquoise, the roots of $x^2+1$ in blue, those of $x^2+x+2$ in orange and those of $x^2+2x+2$ in green. Each irreducible polynomial of degree $2$ has its two roots inside the field, so building $\mathbb{F}_9$ with any of them gives the same field.*

>[!general] Uniqueness of finite fields
>>[!teorema] Theorem
>> Two fields with the same number of elements are isomorphic.
>
>>[!demostracion] Proof
>> Let $K$ and $K'$ be fields with $q=p^n$ elements. Both contain $\mathbb{Z}_p$, by **the prime field in characteristic p** from [[Characteristic and Prime Field]].
>>
>> _A generator._ By **the multiplicative group of a finite field is cyclic**, from [[Finite Fields]], there is a $g \in K$ whose powers run through $K \setminus \{0\}$. So $K=\mathbb{Z}_p(g)$. Let $m$ be the minimal polynomial of $g$ over $\mathbb{Z}_p$, from [[Algebraic Elements and Minimal Polynomial]]. By the **basis of K(α)**, $K$ has $p^{\deg m}$ elements, so $\deg m=n$. Since $g^q=g$, by the **minimal polynomial** theorem, $m$ divides $x^q-x$: $x^q-x=m·h$ with $\deg h=q-n$.
>>
>> _A root of m in K'._ Every $b \in K'$ satisfies $b^q=b$, so $m(b)\,h(b)=0$. If $m$ had no roots in $K'$, then $h(b)=0$ for the $q$ elements $b \in K'$. But $h \neq 0$ has degree $q-n<q$, which contradicts the **number of roots**. So there is a $\beta \in K'$ with $m(\beta)=0$.
>>
>> _The isomorphism._ Every element of $K$ is $f(g)$ for some $f \in \mathbb{Z}_p[x]$. We define $\varphi(f(g))=f(\beta)$. It is well defined: if $f_1(g)=f_2(g)$, then $g$ is a root of $f_1-f_2$, so $m$ divides $f_1-f_2$, and since $m(\beta)=0$, $f_1(\beta)=f_2(\beta)$. It respects sums and products, because evaluating at $g$ and at $\beta$ respects them: $\varphi(f_1(g)f_2(g))=\varphi((f_1f_2)(g))=f_1(\beta)f_2(\beta)$, and the same for the sum. Moreover $\varphi(1)=1$. By **field homomorphisms are injective**, from [[Subfields and Field Homomorphisms]], $\varphi$ is injective, and since $K$ and $K'$ have $q$ elements, it is bijective.

That is why we speak of **the** field with $q$ elements, written $\mathbb{F}_q$. For $q=p$ prime, $\mathbb{F}_p=\mathbb{Z}_p$. For $q=p^n$ with $n \geq 2$, $\mathbb{F}_q$ is **not** $\mathbb{Z}_q$, which is not even a field, because $p·p^{n-1}=0$ in $\mathbb{Z}_q$.

## Exercises

>[!ejercicio] Exercise
> In $\mathbb{F}_9=\{a+bi \mid a,b \in \mathbb{Z}_3\}$, with $i^2=-1$, find the two roots of $x^2+x+2$.
>>[!demostracion]- Solution
>> We already saw that $1+i$ is a root. Since the sum of the two roots of $x^2+x+2$ is the negative of the coefficient of $x$, which is $-1$, the other root is $-1-(1+i)=-2-i=1+2i$. Check: $(1+2i)^2=1+4i+4i^2=1+4i-4=-3+4i$, which in $\mathbb{Z}_3$ is $i$. Then $(1+2i)^2+(1+2i)+2=i+1+2i+2=3+3i=0$.

>[!ejercicio] Exercise
> Prove that in a field of characteristic $p$, the polynomial $x^p-x$ has the $p$ elements of $\mathbb{Z}_p$ as its only roots.
>>[!demostracion]- Solution
>> By **Fermat's little theorem**, from the exercise of [[Characteristic and Prime Field]], every element of $\mathbb{Z}_p$ satisfies $a^p=a$, so the $p$ elements of $\mathbb{Z}_p$ are roots. By the **number of roots**, $x^p-x$ has at most $p$ roots, so there are no others.

>[!ejercicio] Exercise
> Let $K$ be a field with $q$ elements. Prove that $x^q-x=\prod_{a \in K}(x-a)$ in $K[x]$.
>>[!demostracion]- Solution
>> Let $a_1,\dots,a_q$ be the elements of $K$. By the **factor theorem**, $x^q-x=(x-a_1)\,g_1$. Since $a_2 \neq a_1$ is a root, $(a_2-a_1)\,g_1(a_2)=0$ gives $g_1(a_2)=0$, and then $g_1=(x-a_2)\,g_2$. Continuing in this way, $x^q-x=(x-a_1)\cdots(x-a_q)\,g_q$. Comparing degrees, $g_q$ is a constant, and comparing the coefficient of $x^q$, which is $1$ on both sides, $g_q=1$.
