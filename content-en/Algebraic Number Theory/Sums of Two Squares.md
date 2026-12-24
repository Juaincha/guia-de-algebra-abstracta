---
description: "Which positive integers are sums of two squares, according to their prime factorization, and in how many ways, using unique factorization in the Gaussian integers."
---
In [[Gaussian Integers]] we saw **Fermat's theorem**: a prime $p \equiv 1 \pmod 4$ is a sum of two squares. In this article we see the answer for all integers: which numbers are sums of two squares and in how many ways. For example, $25=0^2+5^2=3^2+4^2$ and $65=1^2+8^2=4^2+7^2$, but $21$ is not a sum of two squares. The tool is the same: unique factorization in $\mathbb{Z}[i]$.

## Review

The **Gaussian integers** are the numbers $a+bi$ with $a,b \in \mathbb{Z}$, and they form the ring $\mathbb{Z}[i]$. The **norm** of $\alpha=a+bi$ is
$$
N(\alpha)=\alpha\overline{\alpha}=(a+bi)(a-bi)=a^2+b^2,
$$
and it is multiplicative: $N(\alpha\beta)=N(\alpha)N(\beta)$, because conjugation respects products. The **units** are $\pm 1$ and $\pm i$, the elements of norm $1$. By [[Euclidean Domains]] and [[Unique Factorization]], in $\mathbb{Z}[i]$ every element other than $0$ that is not a unit can be written as a product of primes, uniquely up to order and units. And by the **classification of the Gaussian primes**, from [[Gaussian Integers]], up to associates, the primes of $\mathbb{Z}[i]$ are:
1. $1+i$, of norm $2$.
2. $\pi=a+bi$ and its conjugate $\overline{\pi}=a-bi$, with $N(\pi)=a^2+b^2=p$ a prime $p \equiv 1 \pmod 4$. These two are not associates.
3. The primes $q$ of $\mathbb{Z}$ with $q \equiv 3 \pmod 4$, of norm $q^2$.

The observation that connects everything is that, for $n \geq 1$,
$$
n \text{ is a sum of two squares} \iff n=N(\alpha) \text{ for some } \alpha \in \mathbb{Z}[i].
$$
Writing $n=a^2+b^2$ is the same as finding $\alpha=a+bi$ of norm $n$.

So the multiplicativity of the norm says that **the product of two sums of two squares is a sum of two squares**. Written in coordinates, with $(a+bi)(c+di)=(ac-bd)+(ad+bc)i$, it is the identity

$$
(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2,
$$

which can be checked by expanding, but which with $\mathbb{Z}[i]$ there is no need to guess. For example, $5=1^2+2^2$ and $13=2^2+3^2$, and the identity gives $65=(2-6)^2+(3+4)^2=4^2+7^2$. Using $c-di$ instead of $c+di$, which also has norm $13$, we get another one: $65=(2+6)^2+(4-3)^2=8^2+1^2$. This is the underlying reason why a number with several prime factors has several representations, as we will see when we count them.

## Which ones are sums of two squares

>[!general] The numbers that are sums of two squares
>>[!teorema] Theorem
>> An integer $n \geq 1$ is a sum of two squares if and only if each prime $q \equiv 3 \pmod 4$ appears in the factorization of $n$ with an even exponent.
>
>>[!demostracion] Proof
>> _If the exponents are even._ Let us write
>> $$
>> n=2^a\,p_1^{e_1}\cdots p_r^{e_r}\,q_1^{2f_1}\cdots q_s^{2f_s},
>> $$
>> with $p_i \equiv 1 \pmod 4$ and $q_j \equiv 3 \pmod 4$. Each factor is a norm: $2=N(1+i)$, $p_i=N(\pi_i)$ by **Fermat's theorem**, and $q_j^2=N(q_j)$. Since the norm is multiplicative,
>> $$
>> n=N\left((1+i)^a\,\pi_1^{e_1}\cdots\pi_r^{e_r}\,q_1^{f_1}\cdots q_s^{f_s}\right).
>> $$
>>
>> _If $n$ is a sum of two squares._ Let $n=a^2+b^2$ and let $q \equiv 3 \pmod 4$ be a prime dividing $n$. In $\mathbb{Z}[i]$, $q \mid (a+bi)(a-bi)$, and since $q$ is a Gaussian prime, it divides one of the factors, say $q \mid a+bi$ (the other case is the same). Then $\frac{a}{q}+\frac{b}{q}i \in \mathbb{Z}[i]$, that is, $q \mid a$ and $q \mid b$. Hence $q^2 \mid n$, and
>> $$
>> \frac{n}{q^2}=\left(\frac{a}{q}\right)^2+\left(\frac{b}{q}\right)^2
>> $$
>> is again a sum of two squares. Repeating the argument with $n/q^2$, the factor $q$ comes out two at a time, until none is left. Hence the exponent of $q$ in $n$ is even.

The argument in the second part says something more: if $q \equiv 3 \pmod 4$ divides $a^2+b^2$, then it divides $a$ and $b$. For example, since $21=3·7$, with $3$ and $7$ having exponent $1$, $21$ is not a sum of two squares. On the other hand, $45=3^2·5$ is one: $45=36+9=6^2+3^2$, and both numbers are multiples of $3$, as the proof says.

## In how many ways

Let us count representations with signs and order: let $r_2(n)$ be the number of pairs $(a,b) \in \mathbb{Z}^2$ with $a^2+b^2=n$. For example, $5=(\pm 1)^2+(\pm 2)^2=(\pm 2)^2+(\pm 1)^2$, so $r_2(5)=8$. In the plane, $r_2(n)$ is the number of points with integer coordinates on the circle of radius $\sqrt{n}$ centered at the origin.

![[numeros-sumas-dos-cuadrados.svg|Three circles centered at the origin drawn on a grid: the one of radius root 21 passes through no integer point, the one of radius 5 passes through 12 integer points and the one of radius root 65 passes through 16, marked in colors|560]]

*The integer points on the circles $a^2+b^2=21$, $a^2+b^2=25$ and $a^2+b^2=65$. On the one for $25$, the four orange points are those of the form $(0,\pm 5)$ and $(\pm 5,0)$.*

>[!general] Number of representations
>>[!teorema] Theorem
>> Let $n=2^a\,p_1^{e_1}\cdots p_r^{e_r}\,q_1^{2f_1}\cdots q_s^{2f_s}$, with $p_i \equiv 1 \pmod 4$ and $q_j \equiv 3 \pmod 4$. Then
>> $$
>> r_2(n)=4(e_1+1)(e_2+1)\cdots(e_r+1).
>> $$
>
>>[!demostracion] Proof
>> Each pair $(a,b)$ with $a^2+b^2=n$ is an $\alpha=a+bi$ with $N(\alpha)=n$, and vice versa, so we must count the $\alpha$ of norm $n$. By unique factorization, each $\alpha \neq 0$ can be written in only one way as
>> $$
>> \alpha=u\,(1+i)^{c}\,\prod_{k=1}^r \pi_k^{x_k}\,\overline{\pi_k}^{\,y_k}\,\prod_{j=1}^s q_j^{g_j}\cdot\beta,
>> $$
>> with $u$ a unit and $\beta$ a product of the other Gaussian primes. Its norm is
>> $$
>> N(\alpha)=2^c\prod_k p_k^{x_k+y_k}\prod_j q_j^{2g_j}\cdot N(\beta),
>> $$
>> and by unique factorization in $\mathbb{Z}$, this is $n$ if and only if $\beta=1$, $c=a$, $g_j=f_j$ and $x_k+y_k=e_k$ for each $k$. For each $k$ there are $e_k+1$ ways to choose $x_k \in \{0,\dots,e_k\}$, and then $y_k=e_k-x_k$. There are $4$ ways to choose $u$. Since different choices give different elements, $r_2(n)=4(e_1+1)\cdots(e_r+1)$.

**Examples.**
- $25=5^2$, so $r_2(25)=4·3=12$: they are $(0,\pm 5)$, $(\pm 5,0)$, $(\pm 3,\pm 4)$ and $(\pm 4,\pm 3)$. The three ways of splitting the exponent are $(2+i)^2=3+4i$, $(2+i)(2-i)=5$ and $(2-i)^2=3-4i$.
- $65=5·13$, so $r_2(65)=4·2·2=16$, with $65=1^2+8^2=4^2+7^2$. In $\mathbb{Z}[i]$, $5=(2+i)(2-i)$ and $13=(3+2i)(3-2i)$, and the products $(2+i)(3+2i)=4+7i$ and $(2+i)(3-2i)=8-i$ give the two essentially different ways.
- Powers of $2$ and primes $q \equiv 3 \pmod 4$ do not change the count: $r_2(2)=r_2(9)=r_2(18)=4$, with $2=1^2+1^2$, $9=0^2+3^2$ and $18=3^2+3^2$.

If we count only the representations $a^2+b^2$ with $0 \leq a \leq b$, we have to divide, roughly, by $8$: each one appears with its signs and in both orders. For $65$ we get $16/8=2$. When $a=0$ or $a=b$ there are fewer repetitions, and that is why $25$ gives $2$ ways and not $12/8$.

## Exercises

>[!ejercicio] Exercise
> Is $2025$ a sum of two squares? If it is, compute $r_2(2025)$ and find a representation with both numbers nonzero.
>>[!demostracion]- Solution
>> $2025=3^4·5^2$, and the exponent of $3$ is even, so yes. By the **number of representations**, $r_2(2025)=4·(2+1)=12$. Since $25=3^2+4^2$, multiplying by $81=9^2$ gives $2025=27^2+36^2$. The others are $45^2+0^2$ and those obtained from these two with signs and in the other order.

>[!ejercicio] Exercise
> Prove that if $n$ is a sum of two squares of rational numbers, then it is a sum of two squares of integers.
>>[!demostracion]- Solution
>> If $n=\left(\frac{a}{d}\right)^2+\left(\frac{b}{d}\right)^2$, then $nd^2=a^2+b^2$. By **the numbers that are sums of two squares**, each prime $q \equiv 3 \pmod 4$ has an even exponent in $nd^2$. Since its exponent in $d^2$ is even, so is its exponent in $n$, and then $n$ is a sum of two squares of integers.

>[!ejercicio] Exercise
> Compute $r_2(325)$ and find the three ways of writing $325$ as $a^2+b^2$ with $0<a<b$.
>>[!demostracion]- Solution
>> $325=5^2·13$, so $r_2(325)=4·3·2=24$. Since no representation has $a=0$ or $a=b$, because $325$ is neither a square nor twice a square, each representation with $0<a<b$ appears $8$ times, and there are $24/8=3$. They are $325=1^2+18^2=6^2+17^2=10^2+15^2$. They come from $(2+i)^2(3+2i)=(3+4i)(3+2i)=1+18i$, $(2+i)(2-i)(3+2i)=15+10i$ and $(2-i)^2(3+2i)=(3-4i)(3+2i)=17-6i$.

>[!ejercicio] Exercise
> Prove that no number of the form $4k+3$ is a sum of two squares, without using the theorem.
>>[!demostracion]- Solution
>> A square is $0$ or $1$ modulo $4$: if $a=2m$, $a^2=4m^2$, and if $a=2m+1$, $a^2=4(m^2+m)+1$. Hence $a^2+b^2$ is $0$, $1$ or $2$ modulo $4$, never $3$.
