---
description: "Primitive roots modulo a prime p, the numbers whose powers run through all the nonzero remainders: how many there are, how to recognize them without computing all the powers, and how indices, or discrete logarithms, turn the equations x^k ≡ a into linear equations."
---
In [[Finite Fields]] we saw that the multiplicative group of a finite field is cyclic. For $\mathbb{Z}_p$, this says that there is a number whose powers run through all the remainders other than $0$ modulo $p$. These numbers are called primitive roots, and with them multiplication modulo $p$ becomes addition of exponents. In this article we see how many there are, how to recognize them, and what they are good for.

Throughout the article, $p$ is a prime number.

## Review

- $\mathbb{Z}_p^\times=\{1,2,\dots,p-1\}$, with multiplication modulo $p$, is a group of order $p-1$.
- The **order** of $a$ in a group is the smallest $m \geq 1$ with $a^m=1$. By **Lagrange's theorem**, it divides the order of the group, and $a^n=1$ if and only if the order divides $n$.
- Since **the multiplicative group of a finite field is cyclic**, from [[Finite Fields]], $\mathbb{Z}_p^\times$ is cyclic.
- A cyclic group of order $n$ has exactly $\varphi(n)$ generators, where $\varphi(n)$ is the number of integers between $1$ and $n$ that are coprime to $n$, by [[Cyclic Groups]].

## The definition

>[!definicion] Definition
> An integer $g$ is a **primitive root** modulo $p$ if its class generates $\mathbb{Z}_p^\times$, that is, if its order modulo $p$ is $p-1$.

So $g$ is a primitive root if and only if $g,g^2,\dots,g^{p-1}$ are, in some order, $1,2,\dots,p-1$ modulo $p$. For example, modulo $7$, the powers of $3$ are $3,2,6,4,5,1$, which are all the remainders other than $0$, so $3$ is a primitive root. On the other hand, the powers of $2$ are $2,4,1$, and they repeat, so $2$ is not one.

![[numeros-raiz-primitiva-7.svg|Six nodes on a circle with the remainders 3, 2, 6, 4, 5 and 1, in that order, joined by arrows that multiply by 3 modulo 7; on the right, three nodes 2, 4 and 1 in a shorter cycle, with arrows that multiply by 2|540]]

*Multiplying by $3$ modulo $7$ runs through the six remainders other than $0$. Multiplying by $2$ returns to $1$ after three steps. That is why $3$ is a primitive root modulo $7$ and $2$ is not.*

>[!general] Existence of primitive roots
>>[!teorema] Theorem
>> Modulo $p$ there are exactly $\varphi(p-1)$ primitive roots, counting distinct remainders.
>
>>[!demostracion] Proof
>> $\mathbb{Z}_p^\times$ is cyclic of order $p-1$, and the primitive roots are its generators, of which there are $\varphi(p-1)$.

For example, modulo $7$ there are $\varphi(6)=2$, namely $3$ and $5$, and modulo $13$ there are $\varphi(12)=4$. The theorem says how many there are, but it does not say which is the smallest: no formula is known, and in practice we try $2,3,5,\dots$ until we find one.

## Recognizing a primitive root

To see whether $g$ is a primitive root, we do not need to compute all $p-1$ powers.

>[!general] Primitive root criterion
>>[!teorema] Theorem
>> Let $g$ be an integer that is not a multiple of $p$. Then $g$ is a primitive root modulo $p$ if and only if
>> $$
>> g^{(p-1)/q} \not\equiv 1 \pmod p
>> $$
>> for every prime $q$ dividing $p-1$.
>
>>[!demostracion] Proof
>> Let $m$ be the order of $g$, which divides $p-1$. If $m=p-1$, no exponent smaller than $p-1$ gives $1$, in particular none of the $\frac{p-1}{q}$. If $m<p-1$, the quotient $\frac{p-1}{m}>1$ has some prime factor $q$, and then $m$ divides $\frac{p-1}{q}$, so $g^{(p-1)/q} \equiv 1$.

**Example.** For $p=23$, $p-1=22=2·11$. It is enough to check $g^{11}$ and $g^2$. With $g=5$: $5^2=25 \equiv 2$, and for $5^{11}$ there is no need to compute eleven products. Squaring over and over, $5^2 \equiv 2$, $5^4 \equiv 4$ and $5^8 \equiv 16$, and since $11=8+2+1$,

$$
5^{11}=5^8·5^2·5 \equiv 16·2·5=160=6·23+22 \equiv -1 \pmod{23}.
$$

This method of **repeated squaring** computes $g^k$ with about $2\log_2 k$ multiplications, instead of $k$. Neither is $1$, so $5$ is a primitive root modulo $23$. With $g=2$, on the other hand, $2^{11}=2048=89·23+1 \equiv 1$, so $2$ is not one.

## Indices

If $g$ is a primitive root, every $a$ that is not a multiple of $p$ satisfies $a \equiv g^k$ for a unique $k$ between $0$ and $p-2$.

>[!definicion] Definition
> That $k$ is the **index** of $a$ to the base $g$, and it is written $\mathrm{ind}_g(a)$. It is also called the **discrete logarithm** of $a$.

Since $g^{k+l}=g^k g^l$, the index turns products into sums, like a logarithm:
$$
\mathrm{ind}_g(ab) \equiv \mathrm{ind}_g(a)+\mathrm{ind}_g(b) \pmod{p-1}, \qquad \mathrm{ind}_g(a^n) \equiv n\,\mathrm{ind}_g(a) \pmod{p-1}.
$$
In other words, $a \mapsto \mathrm{ind}_g(a)$ is an isomorphism from $\mathbb{Z}_p^\times$ to $\mathbb{Z}_{p-1}$, the one that exists by the **classification of cyclic groups**.

**Example.** Modulo $7$, with $g=3$, the powers $3^0,3^1,\dots,3^5$ are $1,3,2,6,4,5$, and that gives the table of indices:

| $a$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\mathrm{ind}_3(a)$ | $0$ | $2$ | $1$ | $4$ | $5$ | $3$ |

For example, $\mathrm{ind}_3(2·5)=\mathrm{ind}_3(3)=1$, and $\mathrm{ind}_3(2)+\mathrm{ind}_3(5)=2+5=7 \equiv 1 \pmod 6$. It is like multiplying with a table of logarithms: we add the indices and read the result in the table.

With indices, a power equation becomes linear. For example, to solve $x^3 \equiv 6 \pmod 7$, we write $x \equiv 3^y$. Since $\mathrm{ind}_3(6)=3$, the equation is $3y \equiv 3 \pmod 6$, that is, $y$ odd: $y=1,3,5$, which give $x=3$, $x=6$ and $x=5$. Check: $3^3=27 \equiv 6$, $6^3=216 \equiv 6$ and $5^3=125 \equiv 6 \pmod 7$. The next theorem does this in general.

>[!general] Power equations modulo p
>>[!teorema] Theorem
>> Let $a$ not be a multiple of $p$, $k \geq 1$ and $d=\gcd(k,p-1)$. The equation $x^k \equiv a \pmod p$ has a solution if and only if $a^{(p-1)/d} \equiv 1 \pmod p$, and in that case it has exactly $d$ solutions modulo $p$.
>
>>[!demostracion] Proof
>> Let $g$ be a primitive root and $t=\mathrm{ind}_g(a)$. Writing $x \equiv g^y$, the equation is $g^{ky} \equiv g^t$, that is, $ky \equiv t \pmod{p-1}$. If it has a solution, $d$ divides $ky$ and $p-1$, so it divides $t$. Conversely, if $t=dt'$, let us write $k=dk'$ and $p-1=dn'$. The congruence is equivalent to $k'y \equiv t' \pmod{n'}$, and since $\gcd(k',n')=1$, $k'$ has an inverse modulo $n'$, so $y$ is determined modulo $n'$. Modulo $p-1=dn'$, that gives $d$ values of $y$. Each $y$ gives a different $x$.
>>
>> It remains to see that $d \mid t$ is equivalent to $a^{(p-1)/d} \equiv 1$. Since $a^{(p-1)/d}=g^{t(p-1)/d}$, it equals $1$ if and only if $p-1$ divides $\frac{t(p-1)}{d}$, that is, if and only if $d$ divides $t$.

With $k=2$, $d=2$ and the theorem says that $a$ is a square if and only if $a^{(p-1)/2} \equiv 1$, which is **Euler's criterion** from [[Quadratic Residues]].

**Examples.**
- $x^3 \equiv 6 \pmod 7$: $d=\gcd(3,6)=3$ and $6^2=36 \equiv 1$, so there are $3$ solutions, which are $3$, $5$ and $6$.
- $x^3 \equiv 5 \pmod 7$: $5^2=25 \equiv 4 \neq 1$, so there is no solution.
- $x^3 \equiv 5 \pmod{11}$: $d=\gcd(3,10)=1$, so there is exactly one solution. When $k$ is coprime to $p-1$, raising to the $k$-th power is a bijection of $\mathbb{Z}_p^\times$.

## Cryptography

Computing $g^k$ modulo $p$ is fast, by repeated squaring. The inverse problem, finding $k$ from $g^k$, is the discrete logarithm, and for primes with hundreds of digits no fast method is known. That difference is the basis of the Diffie–Hellman key exchange: two people secretly choose exponents $x$ and $y$, send each other $g^x$ and $g^y$ over a public channel, and each computes $g^{xy}$ with their own exponent, while someone listening cannot do so.

With small numbers, to see the mechanism: let $p=23$ and $g=5$, the primitive root from before. One person chooses $x=6$ and sends $5^6 \equiv 8$; the other chooses $y=15$ and sends $5^{15} \equiv 19$. The first computes $19^6 \equiv 2$ and the second $8^{15} \equiv 2$: both obtain $g^{xy}=5^{90} \equiv 2 \pmod{23}$, because $(g^y)^x=(g^x)^y$. Someone listening knows $8$ and $19$, but to get the $2$ they need $x$ or $y$, that is, a discrete logarithm. With $p=23$ this can be done by trial; with a prime of hundreds of digits, it cannot.

## Exercises

>[!ejercicio] Exercise
> Find all the primitive roots modulo $11$.
>>[!demostracion]- Solution
>> $10=2·5$, so $g$ is a primitive root if $g^2 \not\equiv 1$ and $g^5 \not\equiv 1$. With $g=2$: $2^2=4$ and $2^5=32 \equiv -1$, so $2$ is a primitive root. The others are $2^k$ with $\gcd(k,10)=1$, that is, $k=1,3,7,9$: $2$, $8$, $2^7=128 \equiv 7$ and $2^9=512 \equiv 6$. There are $\varphi(10)=4$: $2$, $6$, $7$ and $8$.

>[!ejercicio] Exercise
> Prove that if $g$ is a primitive root modulo a prime $p>2$, then $g^{(p-1)/2} \equiv -1 \pmod p$, and that $g$ is not a square modulo $p$.
>>[!demostracion]- Solution
>> $h=g^{(p-1)/2}$ satisfies $h^2=g^{p-1} \equiv 1$ and $h \not\equiv 1$, because the order of $g$ is $p-1$. In $\mathbb{Z}_p$, which is a field, $h^2=1$ implies $h=\pm 1$, so $h \equiv -1$. By **Euler's criterion**, $g$ is not a square.

>[!ejercicio] Exercise
> Prove that if $p=2^m+1$ is prime, with $m \geq 1$, then every quadratic nonresidue is a primitive root. Use it to see that $3$ is a primitive root modulo $17$.
>>[!demostracion]- Solution
>> $p-1=2^m$ has a single prime factor, $2$. By the **primitive root criterion**, $g$ is a primitive root if and only if $g^{(p-1)/2} \not\equiv 1$, and by **Euler's criterion**, that happens exactly when $g$ is not a square. Modulo $17$: the squares of $1,\dots,8$ are $1,4,9,16,8,2,15,13$, and $3$ is not among them, so $3$ is a primitive root.
