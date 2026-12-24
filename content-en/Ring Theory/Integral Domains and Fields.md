---
description: "Zero divisors, integral domains, where we can cancel, and fields, where we can divide, with the proof that Z_n is a field if and only if n is prime and that every finite domain is a field."
---
In $\mathbb{Z}$, if $a·b=0$ then $a=0$ or $b=0$. This property is so familiar that we use it without thinking, for example when solving $(x-2)(x-3)=0$. But in an arbitrary ring it can fail: in $\mathbb{Z}_6$, $[2]·[3]=[6]=[0]$, and neither $[2]$ nor $[3]$ is zero. In this article we study the rings where it does hold, which are called integral domains, and the rings where we can also divide, which are called fields. Throughout the article, $R$ is a commutative ring with $1 \neq 0$.

## Zero Divisors and Integral Domains

>[!definicion] Definition
> An element $a \in R$ with $a \neq 0$ is a **zero divisor** if there exists $b \in R$ with $b \neq 0$ and $a·b=0$. An **integral domain** is a commutative ring with $1 \neq 0$ that has no zero divisors. That is, for all $a,b \in R$, $a·b=0$ implies $a=0$ or $b=0$.

For example, $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$ and $\mathbb{C}$ are integral domains, and $\mathbb{Z}_6$ is not, because $[2]$ and $[3]$ are zero divisors. Other examples and non-examples:

- **Products.** If $R$ and $S$ are nonzero rings, $R \times S$ is never a domain, because $(1,0)·(0,1)=(0,0)$ with both factors other than $(0,0)$. So $\mathbb{Z} \times \mathbb{Z}$ is not a domain even though $\mathbb{Z}$ is.
- **Functions.** The ring of functions $\mathbb{R} \to \mathbb{R}$ from [[Definition of a Ring]] is not a domain: two functions that vanish on complementary parts of the line have product $0$.
- **Polynomials.** $\mathbb{Z}[x]$ and $\mathbb{R}[x]$ are domains, because the leading coefficient of a product is the product of the leading coefficients, as shown in [[Polynomial Rings]]. The name comes from the fact that domains resemble the integers, in Latin _integer_: they are the rings where arithmetic works as in $\mathbb{Z}$, even though we cannot divide.

The property that makes domains useful is that in them we can cancel, even though we cannot divide.

>[!general] Cancellation in a domain
>>[!teorema] Theorem
>> $R$ is an integral domain if and only if, for all $a,b,c \in R$ with $a \neq 0$, $a·b=a·c$ implies $b=c$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: Let $a \neq 0$ with $a·b=a·c$. By distributivity and the **rules of signs** from [[Definition of a Ring]], $a·(b-c)=a·b-a·c=0$. Since $R$ has no zero divisors and $a \neq 0$, $b-c=0$, that is, $b=c$.
>> - _Direction $\Leftarrow$_: Let $a,b$ with $a·b=0$ and $a \neq 0$. By **multiplying by zero**, $a·b=0=a·0$, and canceling $a$, $b=0$. So there are no zero divisors.

In $\mathbb{Z}_6$, on the other hand, $[2]·[1]=[2]·[4]=[2]$, and we cannot cancel the $[2]$.

## Fields

>[!definicion] Definition
> A **field** is a commutative ring with $1 \neq 0$ in which every element other than $0$ is a unit. That is, for every $a \neq 0$ there exists $a^{-1}$ with $a·a^{-1}=1$.

For example, $\mathbb{Q}$, $\mathbb{R}$ and $\mathbb{C}$ are fields, and $\mathbb{Z}$ is not, because $2$ has no inverse. In a field, the units are all the nonzero elements, so, since **the units form a group**, $(K \setminus \{0\},·)$ is an abelian group. A field is then a set with two operations that form abelian groups, except for $0$ in the multiplication.

>[!general] Every field is a domain
>>[!teorema] Theorem
>> Every field is an integral domain.
>
>>[!demostracion] Proof
>> Let $K$ be a field and let $a,b \in K$ with $a·b=0$ and $a \neq 0$. Multiplying by $a^{-1}$ and using **multiplying by zero**, $b=1·b=(a^{-1}·a)·b=a^{-1}·(a·b)=a^{-1}·0=0$. So $K$ has no zero divisors.

The converse is false, as $\mathbb{Z}$ shows. But for finite rings it is true.

>[!general] Every finite domain is a field
>>[!teorema] Theorem
>> If $R$ is a finite integral domain, then $R$ is a field.
>
>>[!demostracion] Proof
>> Let $a \in R$ with $a \neq 0$, and let $f: R \to R$ be defined by $f(x)=a·x$. By **cancellation in a domain**, if $a·x=a·y$ then $x=y$, so $f$ is injective. Since $R$ is finite, an injective function from $R$ to $R$ is bijective, because its $|R|$ images are distinct and fit inside $R$. So $f$ is surjective, and there exists $b \in R$ with $a·b=f(b)=1$. Since $R$ is commutative, also $b·a=1$. Therefore every $a \neq 0$ is a unit, and $R$ is a field.

It is the same argument as the **bijectivity of the product** from [[Bijectivity of the Product and Order]]: multiplying by a fixed element permutes the elements.

## When Z_n Is a Field

The figure shows the multiplication tables of $\mathbb{Z}_5$ and $\mathbb{Z}_6$, writing $a$ instead of $[a]$.

![[anillos-producto-z5-y-z6.svg|Two multiplication tables; the one for Z5 has a blue 1 in every row from the second on, and the one for Z6 has red zeros in rows 2, 3 and 4 outside the first column, and a blue 1 only in rows 1 and 5|620]]

*In $\mathbb{Z}_5$, every row except that of $0$ has a $1$, marked in blue, so every nonzero element has an inverse. In $\mathbb{Z}_6$ zeros appear outside the row and column of $0$, marked in red, which are the zero divisors, and only $1$ and $5$ have inverses.*

>[!general] Z_n is a field if and only if n is prime
>>[!teorema] Theorem
>> Let $n \geq 2$. The following statements are equivalent:
>> 1. $n$ is prime.
>> 2. $\mathbb{Z}_n$ is an integral domain.
>> 3. $\mathbb{Z}_n$ is a field.
>
>>[!demostracion] Proof
>> We prove the cycle $1 \Rightarrow 2 \Rightarrow 3 \Rightarrow 1$, as explained in [[Proof Methods]].
>>
>> - $1 \Rightarrow 2$: Let $n=p$ be prime and let $[a]·[b]=[0]$, that is, $p$ divides $a·b$. Since $p$ is prime, $p$ divides $a$ or $b$: if $p$ does not divide $a$, then $\gcd(p,a)=1$, because the only positive divisors of $p$ are $1$ and $p$, and by **Euclid's lemma** from [[Cyclic Groups]], $p$ divides $b$; that is, $[a]=[0]$ or $[b]=[0]$. So $\mathbb{Z}_p$ has no zero divisors. Moreover, it is commutative and $[1] \neq [0]$ because $p \geq 2$.
>> - $2 \Rightarrow 3$: $\mathbb{Z}_n$ has $n$ elements, so it is a finite domain, and since **every finite domain is a field**, it is a field.
>> - $3 \Rightarrow 1$: Suppose that $n$ is not prime. Since $n \geq 2$, $n=a·b$ with $1<a,b<n$. Then $[a] \neq [0]$, $[b] \neq [0]$ and $[a]·[b]=[n]=[0]$, so $[a]$ is a zero divisor. Since **every field is a domain**, $\mathbb{Z}_n$ is not a field. By contrapositive, if $\mathbb{Z}_n$ is a field, $n$ is prime.

So for each prime $p$ there is a field with $p$ elements, usually written $\mathbb{F}_p$.

The table of $\mathbb{Z}_6$ shows something more: each element other than $0$ is a unit, like $1$ and $5$, or a zero divisor, like $2$, $3$ and $4$, and none is left outside these two categories. This happens in every finite ring, with the same argument as **every finite domain is a field**.

>[!general] Units and zero divisors in a finite ring
>>[!teorema] Theorem
>> Let $R$ be a finite commutative ring. Every $a \in R$ other than $0$ is a unit or a zero divisor, and not both.
>
>>[!demostracion] Proof
>> Let $a \neq 0$ be an element that is not a zero divisor, and let $f(x)=a·x$. If $a·x=a·y$, then $a·(x-y)=0$, and since $a$ is not a zero divisor, $x-y=0$. So $f$ is injective, and since $R$ is finite, it is surjective, so $a·b=1$ for some $b$. Therefore $a$ is a unit. Finally, a unit $u$ is not a zero divisor: if $u·b=0$, then $b=u^{-1}·u·b=u^{-1}·0=0$.

In an infinite ring this fails: in $\mathbb{Z}$, $2$ is neither a unit nor a zero divisor. For example, in $\mathbb{Z}_{12}$, by the first exercise of this article, the units are $1,5,7,11$, and each of the other elements other than $0$ is a zero divisor, with a partner that annihilates it: in $\mathbb{Z}_{12}$, the products $2·6$, $3·4$, $4·3$, $6·2$, $8·3$, $9·4$ and $10·6$ are all $0$.

## Exercises

>[!ejercicio] Exercise
> Prove that $[a]$ is a unit of $\mathbb{Z}_n$ if and only if $\gcd(a,n)=1$. Use the fact that $\gcd(a,n)=1$ if and only if there exist integers $x,y$ with $ax+ny=1$. This is Bézout's identity, which is proved in [[Greatest Common Divisor]]; for example, $\gcd(5,7)=1$ and $3·5-2·7=1$.
>>[!demostracion]- Solution
>> If $\gcd(a,n)=1$, there exist $x,y$ with $ax+ny=1$. Then $[a]·[x]=[ax]=[1-ny]=[1]$, so $[a]$ is a unit with inverse $[x]$. Conversely, if $[a]·[x]=[1]$, then $n$ divides $ax-1$, that is, $ax-1=ny$ for some $y$, and $ax-ny=1$. So $\gcd(a,n)=1$. For example, the units of $\mathbb{Z}_6$ are $[1]$ and $[5]$, as the figure shows.

>[!ejercicio] Exercise
> Prove that in an integral domain, if $a^2=a$, then $a=0$ or $a=1$.
>>[!demostracion]- Solution
>> If $a^2=a$, then $a·a-a·1=0$, that is, $a·(a-1)=0$. Since there are no zero divisors, $a=0$ or $a-1=0$. Therefore $a=0$ or $a=1$.

>[!ejercicio] Exercise
> Compute the inverse of $[7]$ in $\mathbb{Z}_{11}$.
>>[!demostracion]- Solution
>> We look for $x$ with $7x \equiv 1 \pmod{11}$. Trying values, $7·8=56=5·11+1$, so $[7]·[8]=[1]$. Therefore $[7]^{-1}=[8]$. Since $11$ is prime, the theorem guarantees that this inverse exists.
