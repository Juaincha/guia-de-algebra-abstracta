---
description: "Prime ideals, whose quotient is an integral domain, and maximal ideals, whose quotient is a field, with their classification in Z and in Z_n."
---
In [[Quotient Rings]] we saw that each ideal $I$ of a ring $R$ gives a new ring $R/I$. It is natural to ask what property of $I$ makes the quotient an integral domain, or a field, like $\mathbb{Z}/p\mathbb{Z}$ with $p$ prime. The answer is prime ideals and maximal ideals. Throughout the article, $R$ is a commutative ring with $1 \neq 0$.

## Definitions

>[!definicion] Definition
> Let $I \trianglelefteq R$ be a proper ideal, that is, $I \neq R$.
> 1. $I$ is **prime** if, for all $a,b \in R$, $a·b \in I$ implies $a \in I$ or $b \in I$.
> 2. $I$ is **maximal** if there is no ideal strictly between $I$ and $R$. That is, if $J \trianglelefteq R$ and $I \subseteq J$, then $J=I$ or $J=R$.

To get a picture of inclusion of ideals, in $\mathbb{Z}$ we have $m\mathbb{Z} \subseteq k\mathbb{Z}$ if and only if $k$ divides $m$: for example, $12\mathbb{Z} \subsetneq 6\mathbb{Z} \subsetneq 2\mathbb{Z} \subsetneq \mathbb{Z}$. A larger ideal corresponds to a generator with fewer factors, and a maximal ideal is one from which no factor can be removed without reaching all of $\mathbb{Z}$, like $2\mathbb{Z}$.

The name "prime" comes from the integers: an integer $p>1$ is prime if and only if, whenever $p$ divides a product $a·b$, it divides $a$ or $b$. In the language of ideals, this says that $a·b \in p\mathbb{Z}$ implies $a \in p\mathbb{Z}$ or $b \in p\mathbb{Z}$.

## The Quotients

>[!general] Prime ideals and domains
>>[!teorema] Theorem
>> Let $I \trianglelefteq R$ be proper. Then $I$ is prime if and only if $R/I$ is an integral domain.
>
>>[!demostracion] Proof
>> Since $I$ is proper, $1 \notin I$, so $1+I \neq 0+I$, and $R/I$ is a commutative ring with $1 \neq 0$. By the definition of the product in the quotient, and because $a+I=0+I$ if and only if $a \in I$:
>>
>> $$
>> (a+I)·(b+I)=0+I \iff a·b \in I, \qquad a+I=0+I \iff a \in I.
>> $$
>>
>> So "$R/I$ has no zero divisors", which says that $(a+I)(b+I)=0+I$ implies $a+I=0+I$ or $b+I=0+I$, is exactly the same as "$a·b \in I$ implies $a \in I$ or $b \in I$". Therefore $I$ is prime if and only if $R/I$ is an integral domain.

>[!general] Maximal ideals and fields
>>[!teorema] Theorem
>> Let $M \trianglelefteq R$ be proper. Then $M$ is maximal if and only if $R/M$ is a field.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: Let $a+M \neq 0+M$, that is, $a \notin M$. By the exercise in [[Subrings and Ideals]] on sums of ideals, $J=M+\langle a \rangle=\{m+r·a \mid m \in M,\ r \in R\}$ is an ideal, and it contains $M$ and $a=0+1·a$. Since $a \notin M$, $J \neq M$, and since $M$ is maximal, $J=R$. So $1 \in J$, that is, $1=m+r·a$ for some $m \in M$ and $r \in R$. Then $1-r·a \in M$, so $(r+M)·(a+M)=r·a+M=1+M$. So $a+M$ is a unit, and $R/M$ is a field.
>> - _Direction $\Leftarrow$_: Let $J \trianglelefteq R$ with $M \subseteq J$ and $J \neq M$. Let $a \in J$ with $a \notin M$. Since $a+M \neq 0+M$ and $R/M$ is a field, there exists $b$ with $(a+M)·(b+M)=1+M$, that is, $a·b-1 \in M \subseteq J$. Since $a \in J$, by absorption, $a·b \in J$, and then $1=a·b-(a·b-1) \in J$. Since **an ideal that contains a unit is the whole ring**, $J=R$. So $M$ is maximal.

Since **every field is a domain**, from [[Integral Domains and Fields]], we immediately get:

>[!general] Every maximal ideal is prime
>>[!teorema] Theorem
>> If $M \trianglelefteq R$ is maximal, then it is prime.
>
>>[!demostracion] Proof
>> By **maximal ideals and fields**, $R/M$ is a field, so it is an integral domain. By **prime ideals and domains**, $M$ is prime.

Before looking at the converse, here is an example of an ideal that is not prime outside the integers. In $\mathbb{R}[x]$, the ideal $\langle x^2 \rangle$ of multiples of $x^2$ is not prime: $x·x=x^2$ is in the ideal, but $x$ is not, because a multiple $q·x^2$ other than $0$ has degree at least $2$. The quotient shows the same phenomenon: the class of $x$ is not $0$, but its square is, so it is a zero divisor of $\mathbb{R}[x]/\langle x^2 \rangle$.

The converse is false. In $\mathbb{Z}$, the ideal $\{0\}$ is prime, because $a·b=0$ implies $a=0$ or $b=0$, but it is not maximal, because $\{0\} \subsetneq 2\mathbb{Z} \subsetneq \mathbb{Z}$. In terms of quotients, $\mathbb{Z}/\{0\}$ is a copy of $\mathbb{Z}$, which is a domain but not a field.

## The Prime and Maximal Ideals of Z

>[!general] Prime and maximal ideals of Z
>>[!teorema] Theorem
>> Let $n \in \mathbb{N}_0$. The ideal $n\mathbb{Z}$ is maximal if and only if $n$ is prime, and it is prime if and only if $n$ is prime or $n=0$.
>
>>[!demostracion] Proof
>> If $n=1$, $n\mathbb{Z}=\mathbb{Z}$ is not proper, so it is neither prime nor maximal. If $n \geq 2$, by **maximal ideals and fields**, $n\mathbb{Z}$ is maximal if and only if $\mathbb{Z}/n\mathbb{Z}=\mathbb{Z}_n$ is a field, and by **prime ideals and domains**, it is prime if and only if $\mathbb{Z}_n$ is a domain. By **$\mathbb{Z}_n$ is a field if and only if $n$ is prime**, both happen if and only if $n$ is prime. Finally, if $n=0$, we saw that $\{0\}$ is prime but not maximal.

## The Maximal Ideals of Z_n

In $\mathbb{Z}_n$, since **every finite domain is a field**, every quotient that is a domain is a field, so the prime ideals and the maximal ideals coincide. Let us go back to the ideals of $\mathbb{Z}_{12}$:

![[anillos-ideales-z12.svg|Diagram of the six ideals of Z12 ordered by inclusion: at the top Z12, below it the ideals generated by 2 and by 3 in orange, then those generated by 4 and by 6 in blue, and at the bottom the zero ideal|440]]

*The maximal ideals of $\mathbb{Z}_{12}$ are the ones just below $\mathbb{Z}_{12}$: $\langle [2] \rangle$ and $\langle [3] \rangle$, in orange, one for each prime that divides $12$.*

Their quotients are $\mathbb{Z}_{12}/\langle [2] \rangle \cong \mathbb{Z}_2$ and $\mathbb{Z}_{12}/\langle [3] \rangle \cong \mathbb{Z}_3$, which are fields. On the other hand, $\langle [4] \rangle$ is not prime, because $[2]·[2]=[4] \in \langle [4] \rangle$ and $[2] \notin \langle [4] \rangle$, and its quotient is $\mathbb{Z}_4$, which has the zero divisor $[2]$. In general, the maximal ideals of $\mathbb{Z}_n$ are the $\langle [p] \rangle$ with $p$ a prime that divides $n$. To see this, recall from [[Subrings and Ideals]] that every ideal of $\mathbb{Z}_n$ is $\langle [d] \rangle$ with $d$ a positive divisor of $n$. For such a $d$, the function $\psi: \mathbb{Z}_n \to \mathbb{Z}_d$, $\psi([k]_n)=[k]_d$, is well defined, because if $[k]_n=[k']_n$, then $n \mid k-k'$, and since $d \mid n$, also $d \mid k-k'$. It respects addition, multiplication and the one, because on both sides we operate with representatives, and it is surjective. Its kernel consists of the $[k]_n$ with $d \mid k$, that is, $\langle [d] \rangle$. By the **first isomorphism theorem for rings** from [[Ring Homomorphisms]], $\mathbb{Z}_n/\langle [d] \rangle \cong \mathbb{Z}_d$. This quotient is a field if and only if $d$ is prime, so, by **maximal ideals and fields**, $\langle [d] \rangle$ is maximal if and only if $d$ is a prime that divides $n$. With $d=1$ we get the ideal $\mathbb{Z}_n$, which is not proper, and with $d=n$, the ideal $\{[0]\}$, which is maximal only if $n$ is prime.

## Exercises

>[!ejercicio] Exercise
> Prove that the ideal $\langle x \rangle$ of $\mathbb{R}[x]$ is maximal.
>>[!demostracion]- Solution
>> In [[Ring Homomorphisms]] we saw that $\mathbb{R}[x]/\langle x \rangle \cong \mathbb{R}$, using evaluation at $0$. Since $\mathbb{R}$ is a field, by **maximal ideals and fields**, $\langle x \rangle$ is maximal.

>[!ejercicio] Exercise
> In $\mathbb{Z} \times \mathbb{Z}$, prove that $I=\{(a,0) \mid a \in \mathbb{Z}\}$ is a prime ideal but not a maximal one.
>>[!demostracion]- Solution
>> $I$ is an additive subgroup and it absorbs, because $(r,s)·(a,0)=(ra,0) \in I$. It is proper, because $(1,1) \notin I$. It is prime: if $(a,b)·(c,d)=(ac,bd) \in I$, then $bd=0$, so $b=0$ or $d=0$, that is, $(a,b) \in I$ or $(c,d) \in I$. It is not maximal: $J=\{(a,2k) \mid a,k \in \mathbb{Z}\}$ is an ideal that strictly contains $I$, because $(0,2) \in J \setminus I$, and it is proper, because $(1,1) \notin J$.

>[!ejercicio] Exercise
> Let $\varphi: R \to S$ be a surjective ring homomorphism, with $S$ a field. Prove that $\ker \varphi$ is a maximal ideal.
>>[!demostracion]- Solution
>> By the **first isomorphism theorem for rings**, $R/\ker \varphi \cong S$, which is a field. Moreover, $\ker \varphi$ is proper, because $\varphi(1)=1 \neq 0$. By **maximal ideals and fields**, $\ker \varphi$ is maximal.
