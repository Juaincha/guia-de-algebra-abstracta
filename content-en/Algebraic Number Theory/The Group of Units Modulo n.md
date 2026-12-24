---
description: "The structure of the group of units modulo n: by the Chinese remainder theorem it is enough to handle prime powers, for an odd prime the group is cyclic, for powers of 2 from 8 on it is not, and that is why there are primitive roots modulo n exactly when n is 1, 2, 4, p^k or 2p^k."
---
In [[Primitive Roots]] we saw that $\mathbb{Z}_p^\times$ is cyclic when $p$ is prime. For an arbitrary $n$, the group $\mathbb{Z}_n^\times$ of units modulo $n$ is sometimes cyclic and sometimes not: $\mathbb{Z}_9^\times$ is, but in $\mathbb{Z}_8^\times=\{1,3,5,7\}$ every element squared gives $1$. In this article we see exactly what $\mathbb{Z}_n^\times$ looks like, and for which $n$ there are primitive roots.

## Review

- $\mathbb{Z}_n^\times$ is the group of remainders modulo $n$ that are coprime to $n$, under multiplication. Its order is $\varphi(n)$, the number of integers between $1$ and $n$ that are coprime to $n$.
- By the [[Chinese Remainder Theorem]], if $\gcd(m,n)=1$, there is a ring isomorphism $\mathbb{Z}_{mn} \cong \mathbb{Z}_m \times \mathbb{Z}_n$.
- By [[Primitive Roots]], $\mathbb{Z}_p^\times$ is cyclic of order $p-1$ for $p$ prime.

## Prime powers are enough

>[!general] Units and the Chinese Remainder Theorem
>>[!teorema] Theorem
>> If $\gcd(m,n)=1$, then $\mathbb{Z}_{mn}^\times \cong \mathbb{Z}_m^\times \times \mathbb{Z}_n^\times$, and $\varphi(mn)=\varphi(m)\varphi(n)$. Consequently, if $n=p_1^{k_1}\cdots p_r^{k_r}$ with distinct primes,
>> $$
>> \mathbb{Z}_n^\times \cong \mathbb{Z}_{p_1^{k_1}}^\times \times \cdots \times \mathbb{Z}_{p_r^{k_r}}^\times.
>> $$
>
>>[!demostracion] Proof
>> A ring isomorphism sends units to units, and the units of a product $\mathbb{Z}_m \times \mathbb{Z}_n$ are the pairs $(a,b)$ with $a$ and $b$ units, because $(a,b)(c,d)=(1,1)$ if and only if $ac=1$ and $bd=1$. So the isomorphism of the Chinese remainder theorem restricts to a group isomorphism $\mathbb{Z}_{mn}^\times \cong \mathbb{Z}_m^\times \times \mathbb{Z}_n^\times$, and counting elements, $\varphi(mn)=\varphi(m)\varphi(n)$. The last sentence follows by applying this several times.

With $\varphi(p^k)=p^k-p^{k-1}$, because there are $p^{k-1}$ multiples of $p$ between $1$ and $p^k$, we get the formula for $\varphi$ for any $n$. For example, $\varphi(360)=\varphi(8)\varphi(9)\varphi(5)=4·6·4=96$.

## Powers of an odd prime

The tool is a lemma that says how numbers close to $1$ behave when raised to the $p$-th power.

>[!general] Raising an exponent
>>[!teorema] Theorem
>> Let $p$ be an odd prime, $j \geq 1$, and $x \equiv 1+a\,p^j \pmod{p^{j+1}}$ with $p \nmid a$. Then
>> $$
>> x^p \equiv 1+a\,p^{j+1} \pmod{p^{j+2}}.
>> $$
>
>>[!demostracion] Proof
>> Let us write $x=1+c\,p^j$ with $c \equiv a \pmod p$. By the binomial theorem,
>> $$
>> x^p=1+p·c\,p^j+\binom{p}{2}c^2p^{2j}+\sum_{i=3}^{p}\binom{p}{i}c^ip^{ij}.
>> $$
>> Since $p$ is odd, $p$ divides $\binom{p}{2}=\frac{p(p-1)}{2}$, so the third term is a multiple of $p^{2j+1}$, and $2j+1 \geq j+2$. In the remaining ones, $ij \geq 3j \geq j+2$. Hence $x^p \equiv 1+c\,p^{j+1} \pmod{p^{j+2}}$, and since $c \equiv a \pmod p$, $c\,p^{j+1} \equiv a\,p^{j+1} \pmod{p^{j+2}}$.

Applying the lemma several times to $x=1+p$, with $a=1$ and $j=1$, we get $(1+p)^{p^i} \equiv 1+p^{i+1} \pmod{p^{i+2}}$. In particular, modulo $p^k$ with $k \geq 2$, $(1+p)^{p^{k-2}} \not\equiv 1$ and $(1+p)^{p^{k-1}} \equiv 1$. Since the order of $1+p$ divides $p^{k-1}$ and does not divide $p^{k-2}$, it is exactly $p^{k-1}$.

>[!general] Primitive roots modulo a power of an odd prime
>>[!teorema] Theorem
>> If $p$ is an odd prime and $k \geq 1$, the group $\mathbb{Z}_{p^k}^\times$ is cyclic.
>
>>[!demostracion] Proof
>> For $k=1$ it is the **existence of primitive roots**. Let $k \geq 2$, and let $g$ be a primitive root modulo $p$. If $g^m \equiv 1 \pmod{p^k}$, then also $g^m \equiv 1 \pmod p$, so $p-1$ divides $m$. Hence the order $m$ of $g$ modulo $p^k$ is a multiple of $p-1$, and $h=g^{m/(p-1)}$ has order $p-1$ modulo $p^k$: in general, if $g$ has order $m$ and $e$ divides $m$, then $g^{m/e}$ has order $e$, because $(g^{m/e})^j=1$ if and only if $m$ divides $\frac{mj}{e}$, that is, if and only if $e$ divides $j$.
>>
>> So, in $\mathbb{Z}_{p^k}^\times$, $h$ has order $p-1$ and $u=1+p$ has order $p^{k-1}$, which are coprime. Let us see that $hu$ has order $(p-1)p^{k-1}$. If $(hu)^n=1$, then $h^n=u^{-n}$ lies in $\langle h \rangle \cap \langle u \rangle$, which is trivial, because by Lagrange's theorem its order divides both $p-1$ and $p^{k-1}$. Hence $h^n=1$ and $u^n=1$, so $p-1$ and $p^{k-1}$ divide $n$, and so does their product. Since $(p-1)p^{k-1}=\varphi(p^k)$ is the order of the group, $hu$ generates it.

For example, modulo $9$, the powers of $2$ are $2,4,8,7,5,1$, which are the $\varphi(9)=6$ remainders coprime to $9$.

## Powers of 2

For $p=2$ the lemma fails, because $2$ does not divide $\binom{2}{2}=1$, and the result changes.

>[!general] The units modulo a power of 2
>>[!teorema] Theorem
>> $\mathbb{Z}_2^\times$ is trivial and $\mathbb{Z}_4^\times=\{1,3\}$ is cyclic. For $k \geq 3$,
>> $$
>> \mathbb{Z}_{2^k}^\times=\{\pm 5^i : 0 \leq i<2^{k-2}\} \cong \mathbb{Z}_2 \times \mathbb{Z}_{2^{k-2}},
>> $$
>> which is not cyclic.
>
>>[!demostracion] Proof
>> The cases of $2$ and $4$ are direct. Let $k \geq 3$. If $x=1+c\,2^j$ with $c$ odd and $j \geq 2$, then $x^2=1+c\,2^{j+1}+c^2\,2^{2j}$, and since $2j \geq j+2$, $x^2 \equiv 1+2^{j+1} \pmod{2^{j+2}}$. Applying this to $5=1+4$, we get $5^{2^i} \equiv 1+2^{i+2} \pmod{2^{i+3}}$, and as in the odd case, $5$ has order $2^{k-2}$ modulo $2^k$.
>>
>> The powers of $5$ are all $\equiv 1 \pmod 4$, so $-1$, which is $\equiv 3 \pmod 4$, is not one of them. Hence $\langle -1 \rangle \cap \langle 5 \rangle$ is trivial, and the $2·2^{k-2}=2^{k-1}=\varphi(2^k)$ products $\pm 5^i$ are distinct and make up the whole group, which is isomorphic to $\langle -1 \rangle \times \langle 5 \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_{2^{k-2}}$.
>>
>> It is not cyclic, because it has three elements of order $2$, namely $-1$, $5^{2^{k-3}}$ and $-5^{2^{k-3}}$, and a cyclic group has at most one.

![[numeros-unidades-9-y-8.svg|On the left, six nodes on a circle with the remainders 2, 4, 8, 7, 5 and 1, joined by arrows that multiply by 2 modulo 9. On the right, the four remainders 1, 3, 5 and 7 modulo 8, where from 3, 5 and 7 an arrow goes back to 1 on squaring|560]]

*Modulo $9$, multiplying by $2$ runs through all the units. Modulo $8$, every unit squared gives $1$, so none of them generates the group.*

## When there are primitive roots

>[!general] Existence of primitive roots modulo n
>>[!teorema] Theorem
>> The group $\mathbb{Z}_n^\times$ is cyclic, that is, there are primitive roots modulo $n$, if and only if $n$ is $1$, $2$, $4$, $p^k$ or $2p^k$, with $p$ an odd prime and $k \geq 1$.
>
>>[!demostracion] Proof
>> For those $n$ it is cyclic: $1$, $2$ and $4$ can be checked directly, $p^k$ is the previous theorem, and $\mathbb{Z}_{2p^k}^\times \cong \mathbb{Z}_2^\times \times \mathbb{Z}_{p^k}^\times \cong \mathbb{Z}_{p^k}^\times$, because $\mathbb{Z}_2^\times$ is trivial.
>>
>> For the others, by **units and the Chinese Remainder Theorem**, $\mathbb{Z}_n^\times$ is a product with two factors of even order, or it contains $\mathbb{Z}_{2^k}^\times$ with $k \geq 3$. In the first case, which happens if $n$ has two distinct odd primes, or if $4 \mid n$ and $n$ has an odd prime, each factor has an element of order $2$, by Cauchy's theorem. If $a$ and $b$ are those elements, $(a,1)$, $(1,b)$ and $(a,b)$ are three distinct elements of order $2$ in the product, and a cyclic group has at most one, because in $\mathbb{Z}_m$ the elements with $2x=0$ are only $0$ and, if $m$ is even, $\frac{m}{2}$. In the second case, $\mathbb{Z}_{2^k}^\times$ already has three elements of order $2$.

For example, there are no primitive roots modulo $15$: $\mathbb{Z}_{15}^\times \cong \mathbb{Z}_3^\times \times \mathbb{Z}_5^\times \cong \mathbb{Z}_2 \times \mathbb{Z}_4$, and every element satisfies $a^4 \equiv 1$, even though the group has $8$ elements. We can check this by hand: the elements of $\mathbb{Z}_{15}^\times$ are $1,2,4,7,8,11,13,14$, and those of order $2$ are $4$, $11$ and $14$, because $16$, $121$ and $196$ are $\equiv 1 \pmod{15}$. There are three, so the group is not cyclic.

## Exercises

>[!ejercicio] Exercise
> Compute $\varphi(100)$ and write $\mathbb{Z}_{100}^\times$ as a product of cyclic groups. What is the largest possible order of an element?
>>[!demostracion]- Solution
>> $100=4·25$, so $\mathbb{Z}_{100}^\times \cong \mathbb{Z}_4^\times \times \mathbb{Z}_{25}^\times \cong \mathbb{Z}_2 \times \mathbb{Z}_{20}$, and $\varphi(100)=2·20=40$. The largest order is $\operatorname{lcm}(2,20)=20$, so $a^{20} \equiv 1 \pmod{100}$ for every $a$ coprime to $10$.

>[!ejercicio] Exercise
> Check that $2$ is a primitive root modulo $25$ and modulo $27$.
>>[!demostracion]- Solution
>> Modulo $25$, the order must divide $\varphi(25)=20=2^2·5$, and it is enough to see that $2^{10} \not\equiv 1$ and $2^4 \not\equiv 1$: $2^4=16$ and $2^{10}=1024 \equiv 24 \equiv -1$. Modulo $27$, $\varphi(27)=18=2·3^2$, and it is enough to see that $2^9 \not\equiv 1$ and $2^6 \not\equiv 1$: $2^6=64 \equiv 10$ and $2^9=512 \equiv 26 \equiv -1$.

>[!ejercicio] Exercise
> Prove that if $k \geq 3$, the equation $x^2 \equiv 1 \pmod{2^k}$ has exactly four solutions, and find them.
>>[!demostracion]- Solution
>> By **the units modulo a power of 2**, the solutions are the elements of order $1$ or $2$ of $\mathbb{Z}_2 \times \mathbb{Z}_{2^{k-2}}$, of which there are four. They are $\pm 1$ and $\pm(1+2^{k-1})$: indeed, $(1+2^{k-1})^2=1+2^k+2^{2k-2} \equiv 1$, because $2k-2 \geq k$. This agrees with $\pm 5^{2^{k-3}}$, because $5^{2^{k-3}} \equiv 1+2^{k-1} \pmod{2^k}$.
