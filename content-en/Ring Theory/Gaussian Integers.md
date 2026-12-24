---
description: "The Gaussian integers, their norm and their units, which primes of Z remain prime in Z[i], Fermat's theorem on the primes that are sums of two squares, and the complete list of Gaussian primes."
---
The **Gaussian integers** are the complex numbers $a+bi$ with $a,b \in \mathbb{Z}$. In [[Euclidean Domains]] we saw that $\mathbb{Z}[i]$ is Euclidean, so, by [[Unique Factorization]], every Gaussian integer factors into irreducibles in a unique way. In this article we find those irreducibles. The answer settles a question about the integers: which prime numbers can be written as a sum of two squares.

## Norm and Units

The **norm** of $z=a+bi$ is $N(z)=a^2+b^2=z·\overline{z}$, where $\overline{z}=a-bi$ is the conjugate. Since $N(z)=|z|^2$, it is multiplicative: $N(z·w)=N(z)·N(w)$.

>[!general] Units of Z[i]
>>[!teorema] Theorem
>> A Gaussian integer $u$ is a unit if and only if $N(u)=1$. The units are $1,-1,i,-i$.
>
>>[!demostracion] Proof
>> If $u·v=1$, then $N(u)·N(v)=N(1)=1$, and since norms are nonnegative integers, $N(u)=1$. Conversely, if $N(u)=u·\overline{u}=1$, then $\overline{u}$ is the inverse of $u$, and it is in $\mathbb{Z}[i]$. Finally, $a^2+b^2=1$ with $a,b$ integers only if one of them is $\pm 1$ and the other is $0$.

So every Gaussian integer other than $0$ has exactly four associates: $z$, $-z$, $iz$ and $-iz$, which in the plane are $z$ rotated by $0°$, $180°$, $90°$ and $270°$.

>[!general] Prime norm
>>[!teorema] Theorem
>> If $N(z)$ is a prime number, then $z$ is irreducible in $\mathbb{Z}[i]$.
>
>>[!demostracion] Proof
>> Since $N(z) \neq 0,1$, $z$ is neither $0$ nor a unit. If $z=v·w$, then $N(z)=N(v)·N(w)$, and since $N(z)$ is prime, $N(v)=1$ or $N(w)=1$, that is, $v$ or $w$ is a unit.

For example, $1+i$ has norm $2$, and $2+i$ and $2-i$ have norm $5$, so they are irreducible. Since $\mathbb{Z}[i]$ is a PID, by **in a PID, irreducible and prime are the same**, from [[Principal Ideal Domains]], the irreducibles of $\mathbb{Z}[i]$ are its primes, and we call them **Gaussian primes**.

## What Happens to the Primes of Z

A prime of $\mathbb{Z}$ need not remain prime in $\mathbb{Z}[i]$. For example,

$$
2=(1+i)(1-i)=-i(1+i)^2, \qquad 5=(2+i)(2-i).
$$

On the other hand, $3$ does not split. Everything depends on the remainder of the prime when divided by $4$.

>[!general] Primes congruent to 3 modulo 4
>>[!teorema] Theorem
>> Let $p$ be a prime number with $p \equiv 3 \pmod 4$. Then $p$ is a Gaussian prime.
>
>>[!demostracion] Proof
>> Suppose that $p=v·w$ with $v,w$ not units. Then $N(v)·N(w)=N(p)=p^2$, with $N(v),N(w) \neq 1$, so $N(v)=p$. If $v=a+bi$, then $a^2+b^2=p$. But every square leaves remainder $0$ or $1$ when divided by $4$, because $(2k)^2=4k^2$ and $(2k+1)^2=4(k^2+k)+1$. So $a^2+b^2$ leaves remainder $0$, $1$ or $2$, never $3$, which contradicts $p \equiv 3 \pmod 4$. Therefore $p$ is irreducible, that is, a Gaussian prime.

For the primes $p \equiv 1 \pmod 4$ we need a fact about $\mathbb{Z}_p$.

>[!general] A square root of minus one
>>[!teorema] Theorem
>> Let $p$ be a prime number with $p \equiv 1 \pmod 4$, and let $n=\left(\frac{p-1}{2}\right)!$. Then $n^2 \equiv -1 \pmod p$.
>
>>[!demostracion] Proof
>> First let us see that $(p-1)! \equiv -1 \pmod p$, which is known as **Wilson's theorem**. In the field $\mathbb{Z}_p$, each $[a] \neq [0]$ has an inverse. The only classes that are their own inverse are the roots of $x^2-[1]$, which by the **number of roots** theorem from [[Polynomial Rings]] are at most two, and they are $[1]$ and $[-1]=[p-1]$. So, in the product $[1]·[2] \cdots [p-1]$, the other classes group into pairs of inverses that give $[1]$, and we are left with $[1]·[p-1]=[-1]$.
>>
>> Now, pairing $k$ with $p-k$ for $k=1,\dots,\frac{p-1}{2}$, and since $p-k \equiv -k$:
>>
>> $$
>> -1 \equiv (p-1)!=\prod_{k=1}^{(p-1)/2} k·(p-k) \equiv \prod_{k=1}^{(p-1)/2} (-k^2)=(-1)^{\frac{p-1}{2}}·n^2 \pmod p.
>> $$
>>
>> Since $p \equiv 1 \pmod 4$, $\frac{p-1}{2}$ is even, so $(-1)^{\frac{p-1}{2}}=1$. Therefore $n^2 \equiv -1 \pmod p$.

The idea of Wilson's theorem is easy to see with $p=7$. In $\mathbb{Z}_7$, the inverses come in pairs: $2·4=8 \equiv 1$ and $3·5=15 \equiv 1$. So, in $6!=1·2·3·4·5·6$, the pairs $(2,4)$ and $(3,5)$ give $1$ each, and we are left with $1·6=6 \equiv -1 \pmod 7$. Indeed, $6!=720=103·7-1$. The second step of the proof splits the factors into two halves, $1,\dots,\frac{p-1}{2}$ and their negatives, to turn the product into a square.

For example, with $p=13$, $n=6!=720=55·13+5$, and $5^2=25=2·13-1 \equiv -1 \pmod{13}$.

>[!general] Fermat's Theorem on Sums of Two Squares
>>[!teorema] Theorem
>> Let $p$ be a prime number with $p \equiv 1 \pmod 4$. Then there exist $a,b \in \mathbb{Z}$ with $p=a^2+b^2$, and $p=(a+bi)(a-bi)$ is not a Gaussian prime.
>
>>[!demostracion] Proof
>> By the previous theorem, there exists $n \in \mathbb{Z}$ with $p \mid n^2+1$. In $\mathbb{Z}[i]$, $n^2+1=(n+i)(n-i)$, so $p \mid (n+i)(n-i)$. But $p$ does not divide $n+i$ or $n-i$, because $\frac{n \pm i}{p}=\frac{n}{p} \pm \frac{1}{p}i$ does not have an integer imaginary part. So $p$ is not prime in $\mathbb{Z}[i]$, and since irreducible and prime are the same, $p$ is not irreducible: $p=v·w$ with $v,w$ not units. As in the previous proof, $N(v)·N(w)=p^2$ forces $N(v)=p$, and if $v=a+bi$, then $p=a^2+b^2=(a+bi)(a-bi)$.

Fermat stated this theorem in 1640, and the first published proof is due to Euler, more than a hundred years later. With the Gaussian integers it fits in a few lines. For example, $13=9+4=(3+2i)(3-2i)$ and $29=25+4=(5+2i)(5-2i)$. In [[Sums of Two Squares]] we use the same idea to see which arbitrary integers are sums of two squares, and in how many ways.

## How to Find the Two Squares

The proof of Fermat's theorem says that $a+bi$ exists, but not how to find it. The Euclidean algorithm from [[Euclidean Domains]] computes it: $a+bi$ is a greatest common divisor of $p$ and $n+i$, where $n$ is the number from **a square root of minus one**.

Let us see why. Let $d$ be a greatest common divisor of $p$ and $n+i$, which exists and is a combination of both by **Bézout's identity in a PID** from [[Principal Ideal Domains]]. Since $d \mid p$, $N(d)$ divides $N(p)=p^2$, so $N(d)$ is $1$, $p$ or $p^2$. If it were $p^2$, $d$ would be an associate of $p$, and $p$ would divide $n+i$, which we saw is false. If it were $1$, $d$ would be a unit, and there would exist $r,s$ with $1=r·p+s·(n+i)$. Multiplying by $n-i$, $n-i=r·p·(n-i)+s·(n^2+1)$, and since $p$ divides $n^2+1$, $p$ would divide $n-i$, which is also false. Hence $N(d)=p$, and if $d=a+bi$, then $p=a^2+b^2$.

**Example.** With $p=13$ we saw that $n=5$ satisfies $5^2 \equiv -1 \pmod{13}$. We divide $13$ by $5+i$: $\frac{13}{5+i}=\frac{13(5-i)}{26}=2.5-0.5i$, and rounding, $q=2$, with remainder $13-2(5+i)=3-2i$. Then $\frac{5+i}{3-2i}=\frac{(5+i)(3+2i)}{13}=\frac{13+13i}{13}=1+i$, exactly. The last remainder other than $0$ is $3-2i$, and indeed $13=3^2+2^2$.

## All the Gaussian Primes

>[!general] Classification of the Gaussian primes
>>[!teorema] Theorem
>> Up to associates, the Gaussian primes are:
>> 1. $1+i$.
>> 2. $a+bi$ and $a-bi$, where $a^2+b^2=p$ is a prime with $p \equiv 1 \pmod 4$.
>> 3. The primes $p$ of $\mathbb{Z}$ with $p \equiv 3 \pmod 4$.
>
>>[!demostracion] Proof
>> The three types are Gaussian primes: the first two by **prime norm**, and the third by **primes congruent to 3 modulo 4**. Conversely, let $\pi$ be a Gaussian prime. Since $\pi \mid \pi·\overline{\pi}=N(\pi)$, and $N(\pi)>1$ is a product of primes of $\mathbb{Z}$, since $\pi$ is prime, $\pi$ divides one of them, say $p$. Then $p=\pi·w$, and $N(\pi)·N(w)=p^2$, so $N(\pi)=p$ or $N(\pi)=p^2$.
>> - If $N(\pi)=p$, then $p=a^2+b^2$ with $\pi=a+bi$, so $p \not\equiv 3 \pmod 4$. If $p=2$, $\pi$ is an associate of $1+i$, because $a^2+b^2=2$ forces $a,b=\pm 1$. If $p \equiv 1 \pmod 4$, $\pi$ is of the second type.
>> - If $N(\pi)=p^2$, then $N(w)=1$, so $\pi \approx p$, and $p$ is irreducible in $\mathbb{Z}[i]$. Since $2=(1+i)(1-i)$ and the $p \equiv 1 \pmod 4$ split by **Fermat's theorem**, $p \equiv 3 \pmod 4$, and $\pi$ is of the third type.

In the plane, the Gaussian primes form a picture with the symmetry of a square: each prime has its four associates, rotated by right angles, and also its conjugate, reflected across the real axis.

![[anillos-primos-de-gauss.svg|A grid of points between minus 9 and 9 on each axis, with the Gaussian primes marked as colored squares: four purple ones around the origin, many blue ones forming a symmetric pattern, and orange ones on the axes at 3 and 7|560]]

*The Gaussian primes $a+bi$ with $|a|,|b| \leq 9$. In purple, the four associates of $1+i$. In blue, those of norm $p \equiv 1 \pmod 4$. In orange, on the axes, the associates of $3$ and $7$, the primes of $\mathbb{Z}$ that remain prime.*

## Exercises

>[!ejercicio] Exercise
> Factor $10$ into Gaussian primes.
>>[!demostracion]- Solution
>> In $\mathbb{Z}$, $10=2·5$. Since $2=-i(1+i)^2$ and $5=(2+i)(2-i)$, we have $10=-i(1+i)^2(2+i)(2-i)$. The factors are Gaussian primes by **prime norm**, and $2+i$ and $2-i$ are not associates, because the associates of $2+i$ are $2+i$, $-2-i$, $-1+2i$ and $1-2i$.

>[!ejercicio] Exercise
> Write $37$ and $41$ as sums of two squares, and explain why $43$ cannot be written that way.
>>[!demostracion]- Solution
>> $37=36+1=6^2+1^2$ and $41=25+16=5^2+4^2$, as **Fermat's theorem** says, because $37 \equiv 41 \equiv 1 \pmod 4$. On the other hand, $43=4·10+3 \equiv 3 \pmod 4$, and in the proof of **primes congruent to 3 modulo 4** we saw that a sum of two squares never leaves remainder $3$ when divided by $4$.

>[!ejercicio] Exercise
> Using unique factorization in $\mathbb{Z}[i]$, prove that $65$ can be written as a sum of two squares in two essentially different ways.
>>[!demostracion]- Solution
>> Since $65=5·13=(2+i)(2-i)(3+2i)(3-2i)$, grouping one factor from each pair we get $(2+i)(3+2i)=4+7i$ and $(2+i)(3-2i)=8-i$. So $65=N(4+7i)=4^2+7^2$ and $65=N(8-i)=8^2+1^2$. They are essentially different because $4+7i$ and $8-i$ are neither associates nor conjugates of associates.
