---
description: "Divisibility in an integral domain, associate elements, irreducible and prime elements, and a ring where 6 factors in two different ways."
---
In the integers, every number greater than $1$ can be written as a product of primes in only one way, up to order. This part studies which rings have that property. The first thing is to define what dividing means, and what plays the role of prime numbers, in an arbitrary ring. Here a surprise appears: the idea of "prime" splits into two different concepts. Throughout the article, $R$ is an integral domain, as in [[Integral Domains and Fields]].

## Divisibility

>[!definicion] Definition
> Let $a,b \in R$. We say that $a$ **divides** $b$, and write $a \mid b$, if there exists $c \in R$ such that $b=a·c$.

For example, in $\mathbb{Z}$, $3 \mid 12$ and $-3 \mid 12$, and in $\mathbb{R}[x]$, $x-1 \mid x^2-1$, because $x^2-1=(x-1)(x+1)$. Every unit $u$ divides every $b$, because $b=u·(u^{-1}b)$. Divisibility can be read in terms of ideals: $a \mid b$ if and only if $b \in \langle a \rangle$, that is, if and only if $\langle b \rangle \subseteq \langle a \rangle$. The divisor has the larger ideal.

## Associates

In $\mathbb{Z}$, $3$ and $-3$ divide each other, and for factorization they are "the same prime". In general, two elements that differ by a unit behave the same way with respect to divisibility.

>[!definicion] Definition
> Let $a,b \in R$. We say that $a$ and $b$ are **associates**, and write $a \approx b$, if there exists a unit $u \in R^{\times}$ such that $a=u·b$.

>[!general] Characterization of associates
>>[!teorema] Theorem
>> Let $a,b \in R$. The following are equivalent:
>> 1. $a \approx b$.
>> 2. $a \mid b$ and $b \mid a$.
>> 3. $\langle a \rangle=\langle b \rangle$.
>
>>[!demostracion] Proof
>> - _$1 \Rightarrow 2$_: If $a=u·b$ with $u$ a unit, then $b \mid a$, and since $b=u^{-1}·a$, also $a \mid b$.
>> - _$2 \Rightarrow 3$_: By what we saw above, $a \mid b$ gives $\langle b \rangle \subseteq \langle a \rangle$ and $b \mid a$ gives $\langle a \rangle \subseteq \langle b \rangle$.
>> - _$3 \Rightarrow 1$_: Since $\langle a \rangle=\langle b \rangle$, there exist $c,d \in R$ with $a=c·b$ and $b=d·a$. Then $a=c·d·a$, that is, $a·(1-c·d)=0$. If $a=0$, then $b=d·0=0$ and $a=1·b$. If $a \neq 0$, since $R$ is a domain, $c·d=1$, so $c$ is a unit and $a=c·b$. Therefore $a \approx b$.

In the last implication we used that $R$ has no zero divisors. By the third condition, being associates is an [[Equivalence Relations|equivalence relation]]. In $\mathbb{Z}$, since $\mathbb{Z}^{\times}=\{1,-1\}$, the associates of $a$ are $a$ and $-a$. In $K[x]$, since the units are the nonzero constants, the associates of $f$ are its multiples by constants, and each class has exactly one **monic** polynomial, that is, one with leading coefficient $1$.

## Irreducibles and Primes

In $\mathbb{Z}$, a prime number $p$ has two properties. The first is that it cannot be broken down: if $p=a·b$, then $a$ or $b$ is $\pm 1$. The second is **Euclid's lemma** from [[Cyclic Groups]]: if $p \mid a·b$, then $p \mid a$ or $p \mid b$. In an arbitrary ring, these two properties give two different definitions.

>[!definicion] Definition
> Let $p \in R$, with $p \neq 0$ and $p$ not a unit.
> 1. $p$ is **irreducible** if, whenever $p=a·b$, $a$ or $b$ is a unit.
> 2. $p$ is **prime** if, whenever $p \mid a·b$, we have $p \mid a$ or $p \mid b$.

Since $0$ and the units are left out of both definitions, $1$ is neither prime nor irreducible, just as in $\mathbb{Z}$. The definition of prime is that of a prime ideal from [[Prime and Maximal Ideals]] written with elements: $p \mid a·b$ means $a·b \in \langle p \rangle$. So a $p \neq 0$ is prime if and only if $\langle p \rangle$ is a prime ideal.

>[!general] Every prime is irreducible
>>[!teorema] Theorem
>> In an integral domain, every prime element is irreducible.
>
>>[!demostracion] Proof
>> Let $p$ be prime and suppose that $p=a·b$. Then $p \mid a·b$, so $p \mid a$ or $p \mid b$. Suppose that $p \mid a$, that is, $a=p·c$ for some $c$. Then $p=p·c·b$, that is, $p·(1-c·b)=0$. Since $p \neq 0$ and $R$ is a domain, $c·b=1$, so $b$ is a unit. The case $p \mid b$ is symmetric and gives that $a$ is a unit. Therefore $p$ is irreducible.

In $\mathbb{Z}$ the converse also holds: by Euclid's lemma, irreducibles are prime, and both are the $\pm p$ with $p$ a prime number. In [[Principal Ideal Domains]] we will see that the converse holds in a large family of rings. But it does not always hold.

## A Ring Where Factorization Fails

Let $\mathbb{Z}[\sqrt{-5}]=\{a+b\sqrt{-5} \mid a,b \in \mathbb{Z}\}$, where $\sqrt{-5}=\sqrt{5}\,i$. It is a subring of $\mathbb{C}$, by the **subring test** from [[Subrings and Ideals]], because it contains $1$ and

$$
(a+b\sqrt{-5})(c+d\sqrt{-5})=(ac-5bd)+(ad+bc)\sqrt{-5},
$$

and since it is a subring of a field, it is a domain. To study it we use the **norm** $N(a+b\sqrt{-5})=a^2+5b^2$, which is the square of the modulus $|a+b\sqrt{5}\,i|^2$. Since $|zw|^2=|z|^2|w|^2$ for complex numbers, the norm is multiplicative: $N(z·w)=N(z)·N(w)$.

The norm turns questions about $\mathbb{Z}[\sqrt{-5}]$ into questions about integers, which we know how to answer. The reason is that if $z \mid w$ in $\mathbb{Z}[\sqrt{-5}]$, that is, $w=z·c$, then $N(w)=N(z)·N(c)$, so $N(z) \mid N(w)$ in $\mathbb{Z}$. Read backwards, if $N(z)$ does not divide $N(w)$, then $z$ does not divide $w$. For example, $2$ does not divide $1+\sqrt{-5}$, because $N(2)=4$ does not divide $N(1+\sqrt{-5})=1+5=6$. Careful: the converse does not hold. That $N(z)$ divides $N(w)$ does not guarantee that $z$ divides $w$; for example, $N(1+\sqrt{-5})=N(1-\sqrt{-5})=6$, and yet neither divides the other, because $\frac{1+\sqrt{-5}}{1-\sqrt{-5}}=\frac{(1+\sqrt{-5})^2}{6}=\frac{-4+2\sqrt{-5}}{6}$ does not have integer coefficients, and the quotient in the other order is its conjugate, $\frac{-4-2\sqrt{-5}}{6}$, which does not either.

**The units are $\pm 1$.** If $u·v=1$, then $N(u)·N(v)=N(1)=1$, and since norms are nonnegative integers, $N(u)=1$. But $a^2+5b^2=1$ only if $b=0$ and $a=\pm 1$.

**$2$, $3$ and $1 \pm \sqrt{-5}$ are irreducible.** Their norms are $4$, $9$ and $6$. If one of them were $z·w$ with neither $z$ nor $w$ a unit, then $N(z)$ would be a divisor of the norm other than $1$ and the norm itself, that is, $N(z)=2$ or $N(z)=3$. But $a^2+5b^2=2$ and $a^2+5b^2=3$ have no integer solutions: if $b \neq 0$, the sum is at least $5$, and if $b=0$, $a^2$ cannot be $2$ or $3$.

The figure shows why. The elements of $\mathbb{Z}[\sqrt{-5}]$ form a lattice of points in the complex plane, with rows separated by $\sqrt{5}$, and the norm of a point is the square of its distance to the origin. The circles of norm $2$ and $3$, dotted, do not pass through any point of the lattice.

![[anillos-normas-z-raiz-menos-5.svg|The points a plus b root 5 i of the complex plane form a lattice of rows separated by root 5; there are circles centered at the origin of norm 2 and 3, dotted in red, that pass through no point, and circles of norm 4, 6 and 9 that pass through 2, through 1 plus and minus root of minus 5, and through 3|460]]

*The circles of norm $4$, in blue, $6$, in green, and $9$, in orange, pass through $2$, through $1 \pm \sqrt{-5}$ and through $3$. Those of norm $2$ and $3$, dotted, do not pass through any element of the ring.*

Now:

$$
6=2·3=(1+\sqrt{-5})(1-\sqrt{-5}).
$$

These are two factorizations of $6$ into irreducibles, and they are genuinely different: since the only units are $\pm 1$, $2$ is not an associate of $1+\sqrt{-5}$ or of $1-\sqrt{-5}$. In particular, **$2$ is irreducible but not prime**: it divides the product $(1+\sqrt{-5})(1-\sqrt{-5})=6$, but it does not divide either of the factors, because $\frac{1 \pm \sqrt{-5}}{2}$ does not have integer coefficients, or also because $N(2)=4$ does not divide $N(1 \pm \sqrt{-5})=6$.

In [[Unique Factorization]] we will see that this is exactly what goes wrong: when all irreducibles are prime, factorization is unique.

## Exercises

>[!ejercicio] Exercise
> Prove that if $a \approx a'$ and $b \approx b'$, then $a \mid b$ if and only if $a' \mid b'$.
>>[!demostracion]- Solution
>> Let $a=u·a'$ and $b=v·b'$ with $u,v$ units. If $a \mid b$, that is, $b=a·c$, then $b'=v^{-1}·b=v^{-1}·u·a'·c=a'·(v^{-1}uc)$, so $a' \mid b'$. The converse is the same, swapping roles, because $a'=u^{-1}·a$ and $b'=v^{-1}·b$.

>[!ejercicio] Exercise
> Prove that an associate of an irreducible is irreducible.
>>[!demostracion]- Solution
>> Let $p$ be irreducible and $q=u·p$ with $u$ a unit. Then $q \neq 0$, and $q$ is not a unit, because if it were, $p=u^{-1}·q$ would be one too. If $q=a·b$, then $p=(u^{-1}a)·b$, and since $p$ is irreducible, $u^{-1}a$ or $b$ is a unit. If $u^{-1}a$ is a unit, so is $a=u·(u^{-1}a)$. Therefore $q$ is irreducible.

>[!ejercicio] Exercise
> Prove that $3$ is not prime in $\mathbb{Z}[\sqrt{-5}]$.
>>[!demostracion]- Solution
>> Since $3·2=6=(1+\sqrt{-5})(1-\sqrt{-5})$, $3$ divides the product $(1+\sqrt{-5})(1-\sqrt{-5})$. But it does not divide either of the factors, because $\frac{1 \pm \sqrt{-5}}{3}$ does not have integer coefficients. So $3$ is not prime, even though, as we saw, it is irreducible.
