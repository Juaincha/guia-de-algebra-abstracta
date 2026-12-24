---
description: "The characteristic of a field, which is 0 or a prime number, the prime field, which is a copy of Q or of Z_p inside every field, and the Frobenius homomorphism, which makes (a+b)^p=a^p+b^p in characteristic p."
---
In $\mathbb{Q}$, adding $1$ to itself never gives $0$: $1+1+1+\cdots$ keeps growing. In $\mathbb{Z}_5$, on the other hand, $[1]+[1]+[1]+[1]+[1]=[0]$. This difference splits all fields into two families, and inside each field there is a copy of $\mathbb{Q}$ or of some $\mathbb{Z}_p$. Throughout the article, $K$ is a field, as in [[Definition of a Field]].

## The characteristic

For $n \in \mathbb{N}$ and $a \in K$, we write $n·a=a+a+\cdots+a$, with $n$ terms, as in the additive notation of [[Additive Group of Integers mod n]], and $0·a=0$, $(-n)·a=-(n·a)$. By distributivity, $(m·1)·(n·1)=(mn)·1$ and $(n·1)·a=n·a$.

>[!definicion] Definition
> The **characteristic** of $K$, written $\mathrm{char}(K)$, is the smallest $n \in \mathbb{N}$ such that $n·1=0$, if it exists. If $n·1 \neq 0$ for all $n \in \mathbb{N}$, we say that $K$ has characteristic $0$.

In other words, the characteristic is the order of $1$ in the group $(K,+)$, or $0$ if that order is infinite. For example, $\mathbb{Q}$, $\mathbb{R}$ and $\mathbb{C}$ have characteristic $0$, and $\mathbb{Z}_p$ has characteristic $p$.

>[!general] The characteristic is zero or a prime
>>[!teorema] Theorem
>> The characteristic of a field is $0$ or a prime number.
>
>>[!demostracion] Proof
>> Suppose that $\mathrm{char}(K)=n \neq 0$. Since $1·1=1 \neq 0$, $n \geq 2$. If $n$ were not prime, $n=r·s$ with $1<r,s<n$. Then $(r·1)·(s·1)=(rs)·1=n·1=0$, and by **there are no zero divisors**, from [[Definition of a Field]], $r·1=0$ or $s·1=0$. This contradicts $n$ being the smallest natural number with $n·1=0$. Therefore $n$ is prime.

>[!general] Multiples in characteristic p
>>[!teorema] Theorem
>> If $\mathrm{char}(K)=p$, then $p·a=0$ for all $a \in K$.
>
>>[!demostracion] Proof
>> By distributivity, $p·a=(p·1)·a=0·a=0$.

In characteristic $2$, for example, $a+a=0$, that is, $-a=a$ for all $a$: subtracting is the same as adding.

## The prime field

By the **intersection of subfields**, from [[Subfields and Field Homomorphisms]], the intersection of all the subfields of $K$ is a subfield, the smallest of them all. It is called the **prime field** of $K$. Every subfield contains $1$ and is closed under sums, differences and quotients, so the prime field contains all the $n·1$ and all their quotients.

>[!general] The prime field in characteristic p
>>[!teorema] Theorem
>> If $\mathrm{char}(K)=p$, the prime field of $K$ is $\{0,1,2·1,\dots,(p-1)·1\}$, and it is isomorphic to $\mathbb{Z}_p$.
>
>>[!demostracion] Proof
>> Let $\varphi: \mathbb{Z}_p \to K$, $\varphi([k])=k·1$. It is well defined: if $[k]=[k']$, then $k-k'=mp$ for some $m \in \mathbb{Z}$, and $(k-k')·1=m·(p·1)=0$. It is a field homomorphism, because $(k+l)·1=k·1+l·1$, $(kl)·1=(k·1)·(l·1)$ and $\varphi([1])=1$. By **field homomorphisms are injective**, $\varphi$ is injective, and its image $\{0,1,\dots,(p-1)·1\}$ is a subfield isomorphic to $\mathbb{Z}_p$. Since every subfield of $K$ contains the elements $k·1$, this image is contained in every subfield, so it is the prime field.

>[!general] The prime field in characteristic zero
>>[!teorema] Theorem
>> If $\mathrm{char}(K)=0$, the prime field of $K$ is $\{(m·1)·(n·1)^{-1} \mid m,n \in \mathbb{Z},\ n \neq 0\}$, and it is isomorphic to $\mathbb{Q}$.
>
>>[!demostracion] Proof
>> Since the characteristic is $0$, $n·1 \neq 0$ for all $n \neq 0$, so it has an inverse. Let $\varphi: \mathbb{Q} \to K$, $\varphi\left(\frac{m}{n}\right)=(m·1)·(n·1)^{-1}$. It is well defined: if $\frac{m}{n}=\frac{m'}{n'}$, then $mn'=m'n$, so $(m·1)(n'·1)=(m'·1)(n·1)$, and dividing by $(n·1)(n'·1)$, the two images agree. It is a field homomorphism, because the formulas $\frac{m}{n}+\frac{m'}{n'}=\frac{mn'+m'n}{nn'}$ and $\frac{m}{n}·\frac{m'}{n'}=\frac{mm'}{nn'}$ hold just the same in $K$ for the quotients $(m·1)(n·1)^{-1}$, and $\varphi(1)=1$. By **field homomorphisms are injective**, its image is a subfield isomorphic to $\mathbb{Q}$, and since every subfield contains the elements $m·1$ and their quotients, that image is the prime field.

So every field contains a copy of $\mathbb{Q}$ or of some $\mathbb{Z}_p$, and the characteristic decides which of the two. For example, the prime field of $\mathbb{R}$ and of $\mathbb{Q}(\sqrt{2})$ is $\mathbb{Q}$. Since $\mathbb{Q}$ is infinite, a finite field cannot have characteristic $0$:

>[!general] Finite fields have prime characteristic
>>[!teorema] Theorem
>> If $K$ is finite, $\mathrm{char}(K)=p$ for some prime $p$, and $K$ contains a copy of $\mathbb{Z}_p$.
>
>>[!demostracion] Proof
>> If the characteristic were $0$, by the previous theorem $K$ would contain a copy of $\mathbb{Q}$, which is infinite. So the characteristic is a prime $p$, and by **the prime field in characteristic p**, $K$ contains a copy of $\mathbb{Z}_p$.

## The Frobenius homomorphism

In characteristic $p$ something happens that would be a classic mistake in $\mathbb{R}$: raising a sum to the $p$-th power is the same as adding the powers. Let us first see it with $p=5$. By the binomial theorem, $(a+b)^5=a^5+5a^4b+10a^3b^2+10a^2b^3+5ab^4+b^5$, and the middle coefficients, $5$, $10$, $10$ and $5$, are all multiples of $5$. In characteristic $5$ those terms are $0$, and we are left with $(a+b)^5=a^5+b^5$. The theorem says that the same happens with any prime.

>[!general] Frobenius homomorphism
>>[!teorema] Theorem
>> If $\mathrm{char}(K)=p$, then $(a+b)^p=a^p+b^p$ for all $a,b \in K$. In particular, $F(a)=a^p$ is an injective homomorphism from $K$ to itself, and if $K$ is finite, it is an automorphism.
>
>>[!demostracion] Proof
>> Since multiplication is commutative, the binomial theorem holds, with the same proof as in $\mathbb{R}$:
>>
>> $$
>> (a+b)^p=\sum_{k=0}^{p} \binom{p}{k} a^k b^{p-k}.
>> $$
>>
>> For $0<k<p$, the number $\binom{p}{k}=\frac{p!}{k!\,(p-k)!}$ is an integer and $p$ divides the numerator $p!$. The prime $p$ does not divide $k!\,(p-k)!$, because all its factors are smaller than $p$, so, by **Euclid's lemma** from [[Cyclic Groups]], $p$ divides $\binom{p}{k}$. By **multiples in characteristic p**, those terms are $0$, and only $k=0$ and $k=p$ remain: $(a+b)^p=a^p+b^p$. Moreover, $(ab)^p=a^pb^p$ and $1^p=1$, so $F$ is a field homomorphism, injective by **field homomorphisms are injective**. If $K$ is finite, an injective function from $K$ to $K$ is bijective, so $F$ is an automorphism.

## Exercises

>[!ejercicio] Exercise
> Use the Frobenius homomorphism to prove **Fermat's little theorem**: if $p$ is prime, $a^p \equiv a \pmod p$ for all $a \in \mathbb{Z}$.
>>[!demostracion]- Solution
>> It is enough to see that $[k]^p=[k]$ in $\mathbb{Z}_p$ for $k=0,1,\dots,p-1$. By induction on $k$: $[0]^p=[0]$, and if $[k]^p=[k]$, then, by the **Frobenius homomorphism**, $[k+1]^p=([k]+[1])^p=[k]^p+[1]^p=[k]+[1]=[k+1]$.

>[!ejercicio] Exercise
> Let $K$ be a field of characteristic $3$. Simplify $(a+b)^3$ and $(a+b)^9$.
>>[!demostracion]- Solution
>> By the **Frobenius homomorphism**, $(a+b)^3=a^3+b^3$. Applying it twice, $(a+b)^9=((a+b)^3)^3=(a^3+b^3)^3=a^9+b^9$.

>[!ejercicio] Exercise
> Prove that if $L$ is a subfield of $K$, then $\mathrm{char}(L)=\mathrm{char}(K)$.
>>[!demostracion]- Solution
>> The $1$ of $L$ is the $1$ of $K$, and the addition of $L$ is that of $K$, so $n·1$ is the same element whether computed in $L$ or in $K$. Hence the smallest $n$ with $n·1=0$, if it exists, is the same in both.
