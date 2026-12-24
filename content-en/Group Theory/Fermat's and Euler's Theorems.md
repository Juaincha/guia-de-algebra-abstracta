---
description: "The group of units modulo n, made up of the classes coprime to n with multiplication, Euler's φ function, and Euler's theorem and Fermat's little theorem as consequences of Lagrange's theorem."
---
What is the last digit of $7^{222}$? And the remainder of $2^{100}$ when divided by $13$? There is a quick answer, which comes from Lagrange's theorem applied to a group of numbers modulo $n$, this time with multiplication instead of addition. In this article we look at that group and the two theorems that come out of it: Euler's theorem and **Fermat's little theorem**, one of the most widely used results in number theory, for example in cryptography.

## Review

By [[Cosets and Lagrange's Theorem]], if $G$ is a finite group and $a \in G$, then $a^{|G|}=e$: this is the theorem **the order of an element divides the order of the group**.

By [[Additive Group of Integers mod n]], $\mathbb{Z}_n=\{[0],[1],\dots,[n-1]\}$ is the set of congruence classes modulo $n$, with addition $[a]+[b]=[a+b]$. Since **congruences can be added and multiplied**, from [[Congruences]], we can also multiply classes with $[a][b]=[ab]$: if $a \equiv a'$ and $b \equiv b'$, then $ab \equiv a'b'$, so the result does not depend on the representatives. This multiplication is associative and commutative, and it has identity $[1]$, because that of $\mathbb{Z}$ does. But $\mathbb{Z}_n$ is not a group with it, because $[0]$ has no inverse.

## The group of units

By **inverses modulo $n$**, from [[Congruences]], $[a]$ has a multiplicative inverse if and only if $\gcd(a,n)=1$. This does not depend on the representative, because $\gcd(a+kn,n)=\gcd(a,n)$: the common divisors of $a$ and $n$ are the same as those of $a+kn$ and $n$.

>[!definicion] Definition
> The **group of units modulo $n$** is
> $$
> \mathbb{Z}_n^\times=\{[a] \in \mathbb{Z}_n \mid \gcd(a,n)=1\},
> $$
> with multiplication of classes. The number of its elements is **Euler's $\varphi$ function**: $\varphi(n)=|\mathbb{Z}_n^\times|$, the number of integers between $1$ and $n$ that are coprime to $n$.

>[!general] The units form a group
>>[!teorema] Theorem
>> $\mathbb{Z}_n^\times$ is an abelian group.
>
>>[!demostracion] Proof
>> It is closed: if $[a]$ and $[b]$ have inverses $[x]$ and $[y]$, then $[ab][xy]=[ax][by]=[1]$, so $[ab]$ has an inverse and lies in $\mathbb{Z}_n^\times$. Associativity and commutativity come from $\mathbb{Z}$, the identity is $[1]$, which is in the set because $\gcd(1,n)=1$, and each element has an inverse by definition. The inverse $[x]$ of $[a]$ is also in $\mathbb{Z}_n^\times$, because its inverse is $[a]$.

**Examples.**
- $\mathbb{Z}_8^\times=\{[1],[3],[5],[7]\}$ and $\mathbb{Z}_{10}^\times=\{[1],[3],[7],[9]\}$, so $\varphi(8)=\varphi(10)=4$.
- If $p$ is prime, all of $1,\dots,p-1$ are coprime to $p$, so $\varphi(p)=p-1$.
- If $p$ is prime, the numbers between $1$ and $p^k$ that are not coprime to $p^k$ are the multiples of $p$, of which there are $p^{k-1}$. So $\varphi(p^k)=p^k-p^{k-1}$. For example, $\varphi(8)=8-4=4$ and $\varphi(9)=9-3=6$.

The two groups with $4$ elements in the first example are not isomorphic, as their tables show.

![[grupos-unidades-8-y-10.svg|Two four-by-four multiplication tables. The one for the units modulo 8, with 1, 3, 5 and 7, has a 1 all along the diagonal. The one for the units modulo 10, in the order 1, 3, 9 and 7, has its colors in diagonal stripes, like the table of a cyclic group|560]]

*The tables of $\mathbb{Z}_8^\times$ and $\mathbb{Z}_{10}^\times$. In $\mathbb{Z}_8^\times$, every element squared gives $[1]$: it is like the Klein group. In $\mathbb{Z}_{10}^\times$, the powers of $[3]$ are $[3],[9],[7],[1]$, so it is cyclic, like $\mathbb{Z}_4$.*

## Euler's and Fermat's theorems

>[!general] Euler's Theorem
>>[!teorema] Theorem
>> If $\gcd(a,n)=1$, then $a^{\varphi(n)} \equiv 1 \pmod n$.
>
>>[!demostracion] Proof
>> $[a]$ lies in the group $\mathbb{Z}_n^\times$, which has $\varphi(n)$ elements. Since **the order of an element divides the order of the group**, $[a]^{\varphi(n)}=[1]$, that is, $[a^{\varphi(n)}]=[1]$.

>[!general] Fermat's Little Theorem
>>[!teorema] Theorem
>> Let $p$ be prime. If $p \nmid a$, then $a^{p-1} \equiv 1 \pmod p$. For every integer $a$, $a^p \equiv a \pmod p$.
>
>>[!demostracion] Proof
>> If $p \nmid a$, then $\gcd(a,p)=1$, and since $\varphi(p)=p-1$, this is **Euler's theorem**. Multiplying by $a$, $a^p \equiv a$. If $p \mid a$, both sides of $a^p \equiv a$ are $\equiv 0$.

**Examples.**
- **The last digit of $7^{222}$.** Since $\varphi(10)=4$, $7^4 \equiv 1 \pmod{10}$. Since $222=4·55+2$, $7^{222}=(7^4)^{55}·7^2 \equiv 49 \equiv 9$. The last digit is $9$.
- **The remainder of $2^{100}$ modulo $13$.** By Fermat, $2^{12} \equiv 1 \pmod{13}$. Since $100=12·8+4$, $2^{100} \equiv 2^4=16 \equiv 3$.
- **A primality test.** If $n$ is prime, $2^{n-1} \equiv 1 \pmod n$. So if $2^{n-1} \not\equiv 1$, $n$ is composite, without needing to find a factor. For example, $2^{14} \equiv 4 \pmod{15}$, and $15$ is composite. The converse is false: $2^{340} \equiv 1 \pmod{341}$, but $341=11·31$.

Euler's theorem is what makes the RSA encryption system work, which protects a good part of communications on the internet.

## How to compute φ

By the prime factorization from [[Prime Numbers and Factorization]], to compute $\varphi(n)$ it is enough to know $\varphi$ on prime powers, because $\varphi(mn)=\varphi(m)\varphi(n)$ when $m$ and $n$ are coprime. That follows from the Chinese remainder theorem, and it is proved in [[The Group of Units Modulo n]]. With that, if $n=p_1^{k_1}\cdots p_r^{k_r}$,
$$
\varphi(n)=\prod_{i=1}^r \left(p_i^{k_i}-p_i^{k_i-1}\right)=n\prod_{i=1}^r\left(1-\frac{1}{p_i}\right).
$$
For example, $\varphi(10)=\varphi(2)\varphi(5)=1·4=4$ and $\varphi(360)=\varphi(8)\varphi(9)\varphi(5)=4·6·4=96$.

## Exercises

>[!ejercicio] Exercise
> Write out the elements of $\mathbb{Z}_{12}^\times$ and check that they all satisfy $x^2=[1]$. Does this contradict Euler's theorem?
>>[!demostracion]- Solution
>> $\mathbb{Z}_{12}^\times=\{[1],[5],[7],[11]\}$, and $5^2=25$, $7^2=49$ and $11^2=121$ are all $\equiv 1 \pmod{12}$. There is no contradiction: Euler says that $x^4=[1]$, because $\varphi(12)=4$, and that follows from $x^2=[1]$. The order of an element divides $\varphi(n)$, but it doesn't have to equal it.

>[!ejercicio] Exercise
> Compute the remainder of $3^{1000}$ when divided by $7$, and the last two digits of $3^{40}$.
>>[!demostracion]- Solution
>> By Fermat, $3^6 \equiv 1 \pmod 7$, and $1000=6·166+4$, so $3^{1000} \equiv 3^4=81 \equiv 4$. The last two digits are the remainder modulo $100$. Since $\varphi(100)=\varphi(4)\varphi(25)=2·20=40$, by Euler $3^{40} \equiv 1 \pmod{100}$: it ends in $01$.

>[!ejercicio] Exercise
> Show that $n^5-n$ is a multiple of $30$ for every integer $n$.
>>[!demostracion]- Solution
>> By Fermat with $p=5$, $n^5 \equiv n \pmod 5$. With $p=3$, $n^3 \equiv n$, so $n^5=n^3·n^2 \equiv n·n^2=n^3 \equiv n \pmod 3$. With $p=2$, $n^2 \equiv n$, and in the same way $n^5 \equiv n \pmod 2$. So $2$, $3$ and $5$ divide $n^5-n$, and since they are distinct primes, so does their product $30$, by unique factorization.
