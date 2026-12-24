---
description: "Principal ideal domains, why every Euclidean domain is one, the greatest common divisor with Bézout's identity in general, and why in them every irreducible is prime."
---
In [[Polynomial Rings]] we proved that all ideals of $K[x]$ are principal, and in [[Subrings and Ideals]] that the same happens in $\mathbb{Z}$. This property is what makes the arithmetic of those rings resemble that of the integers: there is a greatest common divisor, Bézout's identity holds, and irreducibles are prime. Throughout the article, $R$ is an integral domain.

## Definition

For a finite set of elements we use the notation $\langle a_1,\dots,a_n \rangle=\{r_1·a_1+\cdots+r_n·a_n \mid r_i \in R\}$, which is the smallest ideal that contains all the $a_i$. In particular, $\langle a,b \rangle=\langle a \rangle+\langle b \rangle$.

>[!definicion] Definition
> A **principal ideal domain**, or **PID**, is an integral domain in which every ideal is principal, that is, of the form $\langle a \rangle$.

>[!general] Every Euclidean domain is a PID
>>[!teorema] Theorem
>> Let $R$ be a Euclidean domain. Then $R$ is a principal ideal domain.
>
>>[!demostracion] Proof
>> Let $I \trianglelefteq R$. If $I=\{0\}$, then $I=\langle 0 \rangle$. Otherwise, let $b \in I$, other than $0$, with $\delta(b)$ as small as possible, which exists because every nonempty subset of $\mathbb{N}_0$ has a minimum. By absorption, $\langle b \rangle \subseteq I$. Let $a \in I$. Since $R$ is Euclidean, $a=q·b+r$ with $r=0$ or $\delta(r)<\delta(b)$. Since $a,b \in I$, $r=a-q·b \in I$, and since $\delta(b)$ is minimal among the nonzero elements of $I$, it cannot be that $\delta(r)<\delta(b)$. So $r=0$ and $a=q·b \in \langle b \rangle$. Therefore $I=\langle b \rangle$.

It is the same proof we saw for $\mathbb{Z}$ and for $K[x]$, now done once for all Euclidean domains. So, by [[Euclidean Domains]], $\mathbb{Z}$, $K[x]$ and $\mathbb{Z}[i]$ are PIDs.

## A Domain That Is Not a PID

In $\mathbb{Z}[x]$, the polynomials with integer coefficients, the ideal $\langle 2,x \rangle$ is not principal. This ideal consists of the polynomials $2·g+x·h$, which are exactly the polynomials with even constant term.

Suppose that $\langle 2,x \rangle=\langle f \rangle$. Since $2 \in \langle f \rangle$, $f \mid 2$, and by the **degree of a product**, $f$ has degree $0$, that is, it is an integer that divides $2$: $f \in \{\pm 1,\pm 2\}$. If $f=\pm 1$, then $1 \in \langle 2,x \rangle$, but $1$ has odd constant term. If $f=\pm 2$, then $x \in \langle 2 \rangle$, that is, $x=2·g$ with $g \in \mathbb{Z}[x]$, but the coefficient of $x$ in $2·g$ is even. In both cases we reach a contradiction, so $\langle 2,x \rangle$ is not principal.

## Greatest Common Divisor

>[!definicion] Definition
> Let $a,b \in R$. A **greatest common divisor** of $a$ and $b$ is a $d \in R$ such that:
> 1. $d \mid a$ and $d \mid b$.
> 2. If $c \mid a$ and $c \mid b$, then $c \mid d$.

"Greatest" refers to divisibility, not to size: $d$ is a common divisor that is a multiple of all the others. In $\mathbb{Z}$, both $6$ and $-6$ are greatest common divisors of $12$ and $18$. In general, if $d$ and $d'$ are greatest common divisors, each divides the other, so, by the **characterization of associates** from [[Divisibility in a Domain]], they are associates.

>[!general] Bézout's Identity in a PID
>>[!teorema] Theorem
>> Let $R$ be a PID and let $a,b \in R$. If $\langle a,b \rangle=\langle d \rangle$, then $d$ is a greatest common divisor of $a$ and $b$, and there exist $r,s \in R$ with $d=r·a+s·b$.
>
>>[!demostracion] Proof
>> The ideal $\langle a,b \rangle$ is principal, so there exists $d$ with $\langle a,b \rangle=\langle d \rangle$. Since $d \in \langle a,b \rangle$, there exist $r,s$ with $d=r·a+s·b$. Since $a,b \in \langle d \rangle$, $d \mid a$ and $d \mid b$. If $c \mid a$ and $c \mid b$, then $c$ divides $r·a+s·b=d$. Therefore $d$ is a greatest common divisor.

In $\mathbb{Z}$, this is **Bézout's identity** from [[Greatest Common Divisor]], and now it holds in every principal ideal domain. In a Euclidean domain, the Euclidean algorithm from [[Euclidean Domains]] computes $d$ and the combination $r·a+s·b$.

## Irreducibles and Primes in a PID

>[!general] In a PID, every irreducible generates a maximal ideal
>>[!teorema] Theorem
>> Let $R$ be a PID and let $p \in R$ be irreducible. Then $\langle p \rangle$ is a maximal ideal.
>
>>[!demostracion] Proof
>> Since $p$ is not a unit, $1 \notin \langle p \rangle$, so $\langle p \rangle$ is proper. Let $J \trianglelefteq R$ with $\langle p \rangle \subseteq J$. Since $R$ is a PID, $J=\langle d \rangle$ for some $d$. Since $p \in \langle d \rangle$, $p=d·c$ for some $c$. Since $p$ is irreducible, $d$ or $c$ is a unit. If $d$ is a unit, then $J=R$, since **an ideal that contains a unit is the whole ring**. If $c$ is a unit, then $d \approx p$, and by the **characterization of associates**, $J=\langle d \rangle=\langle p \rangle$. Therefore $\langle p \rangle$ is maximal.

>[!general] In a PID, irreducible and prime are the same
>>[!teorema] Theorem
>> Let $R$ be a PID. An element of $R$ is irreducible if and only if it is prime.
>
>>[!demostracion] Proof
>> Since **every prime is irreducible**, from [[Divisibility in a Domain]], it is enough to see that every irreducible $p$ is prime. By the previous theorem, $\langle p \rangle$ is maximal, and since **every maximal ideal is prime**, from [[Prime and Maximal Ideals]], it is a prime ideal. As we saw in [[Divisibility in a Domain]], this means that $p$ is prime.

As a consequence, if $p$ is irreducible in a PID, the quotient $R/\langle p \rangle$ is a field, by **maximal ideals and fields**. In $\mathbb{Z}$, this says once again that $\mathbb{Z}_p$ is a field. In $\mathbb{R}[x]$, since $x^2+1$ has no real roots, it is irreducible, and we get again that $\mathbb{R}[x]/\langle x^2+1 \rangle$ is a field, which in [[Polynomial Rings]] we identified with $\mathbb{C}$. The same idea, in a finite ring, gives new fields, as we will see in [[Irreducible Polynomials]].

## Exercises

>[!ejercicio] Exercise
> Prove that in a PID, every prime ideal other than $\{0\}$ is maximal. Conclude, using that $\mathbb{Z}[x]/\langle x \rangle \cong \mathbb{Z}$, that $\mathbb{Z}[x]$ is not a PID.
>>[!demostracion]- Solution
>> Let $P \neq \{0\}$ be a prime ideal of a PID. Then $P=\langle p \rangle$ with $p \neq 0$, and $p$ is not a unit because $P$ is proper. Since $P$ is prime, $p$ is a prime element, and since **every prime is irreducible**, $p$ is irreducible. By the theorem in this article, $\langle p \rangle$ is maximal. For $\mathbb{Z}[x]$, evaluation at $0$ is a surjective homomorphism $\mathbb{Z}[x] \to \mathbb{Z}$ with kernel $\langle x \rangle$, so $\mathbb{Z}[x]/\langle x \rangle \cong \mathbb{Z}$, which is a domain but not a field. So $\langle x \rangle$ is a nonzero prime ideal that is not maximal, and $\mathbb{Z}[x]$ is not a PID.

>[!ejercicio] Exercise
> In $\mathbb{Z}$, find a greatest common divisor $d$ of $84$ and $30$ and write it as $r·84+s·30$.
>>[!demostracion]- Solution
>> By the Euclidean algorithm: $84=2·30+24$, $30=1·24+6$ and $24=4·6$. So $d=6$, and going backward, $6=30-24=30-(84-2·30)=3·30-84$, that is, $r=-1$ and $s=3$.

>[!ejercicio] Exercise
> Prove that in $\mathbb{Z}[\sqrt{-5}]$ the ideal $\langle 2,1+\sqrt{-5} \rangle$ is not principal.
>>[!demostracion]- Solution
>> Suppose that $\langle 2,1+\sqrt{-5} \rangle=\langle d \rangle$. Then $d$ divides $2$ and $1+\sqrt{-5}$, which are non-associate irreducibles, by [[Divisibility in a Domain]]. Since $d \mid 2$ and $2$ is irreducible, $d$ is a unit or an associate of $2$, and since $d \mid 1+\sqrt{-5}$ and $2$ does not divide $1+\sqrt{-5}$, $d$ is not an associate of $2$. So $d$ is a unit, $d=\pm 1$, and $1 \in \langle 2,1+\sqrt{-5} \rangle$. But every element $2·(a+b\sqrt{-5})+(1+\sqrt{-5})(c+e\sqrt{-5})=(2a+c-5e)+(2b+c+e)\sqrt{-5}$ has both coefficients of the same parity, because their difference is $2a-2b-6e$, which is even. Since $1=1+0\sqrt{-5}$ has coefficients of different parity, $1 \notin \langle 2,1+\sqrt{-5} \rangle$, a contradiction.
