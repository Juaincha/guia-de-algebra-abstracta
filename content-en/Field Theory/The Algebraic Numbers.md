---
description: "Why the sum, product and quotient of algebraic numbers are algebraic, even when finding their polynomial is not easy: the algebraic numbers form a field, of infinite degree over Q, and every polynomial with algebraic coefficients has its roots there."
---
The numbers $\sqrt{2}$ and $\sqrt{3}$ are algebraic over $\mathbb{Q}$, as roots of $x^2-2$ and $x^2-3$. Is $\sqrt{2}+\sqrt{3}$? Yes: if $\gamma=\sqrt{2}+\sqrt{3}$, then $\gamma^2=5+2\sqrt{6}$, so $(\gamma^2-5)^2=24$, and $\gamma$ is a root of $x^4-10x^2+1$. For $\sqrt{2}+\sqrt[3]{5}$ or $\sqrt[3]{2}·\sqrt[5]{7}$ the computation gets long, and it is not clear that it can always be done. In this article we see that it can, with an argument that computes no polynomial at all: it only uses degrees and the [[Tower Law]].

Throughout the article, $K \subseteq L$ are fields, and algebraic means algebraic over $K$, as in [[Algebraic Elements and Minimal Polynomial]].

## The algebraic numbers form a field

>[!general] Sums and products of algebraic numbers
>>[!teorema] Theorem
>> If $\alpha,\beta \in L$ are algebraic over $K$, then $\alpha+\beta$, $\alpha-\beta$, $\alpha\beta$ and, if $\beta \neq 0$, $\alpha/\beta$ are too.
>
>>[!demostracion] Proof
>> Let $m$ be the degree of $\alpha$ over $K$ and $n$ that of $\beta$. By the **basis of K(α)**, $[K(\alpha):K]=m$. Since $\beta$ is algebraic over $K$, it is also algebraic over $K(\alpha)$, with the same polynomial, because $K \subseteq K(\alpha)$. Its minimal polynomial over $K(\alpha)$ divides that polynomial, by the **minimal polynomial**, so its degree over $K(\alpha)$ is at most $n$. Moreover, $K(\alpha,\beta)=K(\alpha)(\beta)$, because both are the smallest subfield of $L$ containing $K$, $\alpha$ and $\beta$. By the **basis of K(α)** applied over $K(\alpha)$, $[K(\alpha,\beta):K(\alpha)] \leq n$, and by the **tower law**,
>>
>> $$
>> [K(\alpha,\beta):K]=[K(\alpha,\beta):K(\alpha)]·[K(\alpha):K] \leq nm.
>> $$
>>
>> The field $K(\alpha,\beta)$ contains $\alpha+\beta$, $\alpha-\beta$, $\alpha\beta$ and $\alpha/\beta$, and it is a finite extension of $K$. By **finite extensions are algebraic**, all its elements are algebraic.

The proof also gives a bound: the degree of $\alpha+\beta$ is at most $mn$, because it divides $[K(\alpha,\beta):K]$. For $\sqrt{2}+\sqrt{3}$ the bound is $4$, and the polynomial $x^4-10x^2+1$ we found has that degree. The bound is not always attained: $\sqrt{2}$ and $\sqrt{8}$ have degree $2$, and their sum $3\sqrt{2}$ also has degree $2$, not $4$, because $\sqrt{8}=2\sqrt{2}$ is already in $\mathbb{Q}(\sqrt{2})$; and $\sqrt{2}+(-\sqrt{2})=0$ has degree $1$.

What makes the proof valuable is that it does not construct any polynomial. Knowing that $\sqrt{2}+\sqrt[3]{5}$ is algebraic, and of degree at most $6$, requires no computation at all: it is enough that $K(\alpha,\beta)$ is a finite-dimensional vector space, because then the powers $1,\gamma,\gamma^2,\dots$ of any of its elements $\gamma$ end up being linearly dependent, and a linear dependence among powers is a polynomial that vanishes at $\gamma$.

>[!definicion] Definition
> The set of complex numbers that are algebraic over $\mathbb{Q}$ is written $\overline{\mathbb{Q}}$, and its elements are called **algebraic numbers**.

By the theorem, $\overline{\mathbb{Q}}$ is a subfield of $\mathbb{C}$, by the **subfield test** from [[Subfields and Field Homomorphisms]]. It contains all the fields we have seen in the field and Galois sections, such as $\mathbb{Q}(\sqrt{2})$, $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt[3]{2},\omega)$, but not $\mathbb{R}$ or $\mathbb{C}$, because there are real numbers that are not algebraic, as we see in [[Transcendental Numbers]].

![[cuerpos-numeros-algebraicos.svg|A diagram of fields from bottom to top: Q at the bottom; above it, Q of root 2 and Q of i; above them, the real algebraic numbers and Q bar; at the very top, R and C; lines join each field to the ones that contain it|480]]

*Some subfields of $\mathbb{C}$. The algebraic numbers $\overline{\mathbb{Q}}$ lie between the fields of finite degree over $\mathbb{Q}$ and the complex numbers.*

## Infinite degree

$\overline{\mathbb{Q}}$ is not a finite extension of $\mathbb{Q}$: for each $n$, the number $\sqrt[n]{2}$ is algebraic of degree $n$, because $x^n-2$ is irreducible by **Eisenstein's criterion** with $p=2$, from [[Irreducible Polynomials]]. If $[\overline{\mathbb{Q}}:\mathbb{Q}]=N$, by **the degree of an element divides that of the extension** from [[Tower Law]], every $n$ would divide $N$, which is impossible.

## Algebraic over algebraic

A number that is a root of a polynomial whose coefficients are algebraic, such as $\sqrt{1+\sqrt{2}}$, which is a root of $x^2-(1+\sqrt{2})$: is it algebraic over $\mathbb{Q}$?

>[!general] Algebraic over algebraic is algebraic
>>[!teorema] Theorem
>> If $\gamma$ is a root of a polynomial $c_0+c_1x+\cdots+c_nx^n$ other than $0$ whose coefficients $c_i$ are algebraic over $K$, then $\gamma$ is algebraic over $K$.
>
>>[!demostracion] Proof
>> Let $F=K(c_0,\dots,c_n)$. Let us adjoin the coefficients one at a time: $F_0=K$ and $F_{i+1}=F_i(c_i)$, so that $F_{n+1}=F$. Each $c_i$ is algebraic over $K$, hence also over $F_i \supseteq K$, and by the **basis of K(α)**, $[F_{i+1}:F_i]$ is finite. By the **tower law**, applied step by step, $[F:K]=[F_{n+1}:F_n]\cdots[F_1:F_0]$ is finite. Since $\gamma$ is a root of a polynomial with coefficients in $F$, it is algebraic over $F$, and $[F(\gamma):F]$ is finite. By the **tower law**, $[F(\gamma):K]$ is finite, and by **finite extensions are algebraic**, $\gamma$ is algebraic over $K$.

With this, $\overline{\mathbb{Q}}$ has a property that $\mathbb{Q}$ and $\mathbb{R}$ lack: every polynomial with coefficients in $\overline{\mathbb{Q}}$ has all its roots in $\overline{\mathbb{Q}}$. Indeed, by the [[Fundamental Theorem of Algebra]], its roots are in $\mathbb{C}$, and by the theorem they are algebraic. A field with this property is called **algebraically closed**: $\mathbb{C}$ is, and $\overline{\mathbb{Q}}$ is the smallest one that contains $\mathbb{Q}$.

## Exercises

>[!ejercicio] Exercise
> Find a polynomial with integer coefficients that has $\sqrt{2}+i$ as a root.
>>[!demostracion]- Solution
>> If $\gamma=\sqrt{2}+i$, then $\gamma-\sqrt{2}=i$, and squaring, $\gamma^2-2\sqrt{2}\gamma+2=-1$, that is, $\gamma^2+3=2\sqrt{2}\gamma$. Squaring again, $(\gamma^2+3)^2=8\gamma^2$, and $\gamma$ is a root of $x^4-2x^2+9$.

>[!ejercicio] Exercise
> Prove that if $\alpha$ is algebraic and $\tau$ is transcendental over $K$, then $\alpha+\tau$ is transcendental.
>>[!demostracion]- Solution
>> If $\alpha+\tau$ were algebraic, then $\tau=(\alpha+\tau)-\alpha$ would be a difference of algebraic elements, and by **sums and products of algebraic numbers**, it would be algebraic.

>[!ejercicio] Exercise
> Prove that the degree of $\sqrt{2}+\sqrt[3]{2}$ over $\mathbb{Q}$ is $6$.
>>[!demostracion]- Solution
>> Let $F=\mathbb{Q}(\sqrt{2},\sqrt[3]{2})$. Its subfields $\mathbb{Q}(\sqrt{2})$ and $\mathbb{Q}(\sqrt[3]{2})$ have degrees $2$ and $3$, which divide $[F:\mathbb{Q}]$, so $6 \mid [F:\mathbb{Q}] \leq 6$ and the degree is $6$. Let $\gamma=\sqrt{2}+\sqrt[3]{2} \in F$. Then $(\gamma-\sqrt{2})^3=2$ says that $\sqrt[3]{2}=\gamma-\sqrt{2} \in \mathbb{Q}(\gamma,\sqrt{2})$, so $F=\mathbb{Q}(\gamma,\sqrt{2})$ and $[F:\mathbb{Q}(\gamma)] \leq 2$. Moreover, expanding $(\gamma-\sqrt{2})^3=2$ and solving, $\sqrt{2}=\frac{\gamma^3+6\gamma-2}{3\gamma^2+2} \in \mathbb{Q}(\gamma)$, so $F=\mathbb{Q}(\gamma)$ and the degree of $\gamma$ is $6$.
