---
description: "The definition of a field with all its axioms, the examples Q, R, C and Z_p, why Z and Z_6 are not fields, and the first properties, such as the fact that a field has no zero divisors and every equation ax=b has a unique solution."
---
In the rational, real, and complex numbers you can add, subtract, multiply, and divide by any nonzero number, and the operations follow the usual rules. A field is any set with two operations that behave this way.

## Definition

>[!definicion] Definition
> A **field** is a set $K$ with two operations, an addition $+$ and a multiplication $·$, such that:
> 1. $(K,+)$ is an abelian group, whose identity is denoted $0$ and in which the inverse of $a$ is denoted $-a$.
> 2. $(K \setminus \{0\},·)$ is an abelian group, whose identity is denoted $1$ and in which the inverse of $a$ is denoted $a^{-1}$.
> 3. **Distributivity.** For all $a,b,c \in K$, $a·(b+c)=a·b+a·c$ and $(a+b)·c=a·c+b·c$.

The second condition asks for several things at once: that $1 \neq 0$, because $1$ has to be in $K \setminus \{0\}$; that the product of two elements other than $0$ is not $0$, because the operation has to be closed on $K \setminus \{0\}$; and that every $a \neq 0$ has a multiplicative inverse. Multiplication is defined on all of $K$, even though we only ask it to form a group away from $0$; below we see that multiplying by $0$ always gives $0$, so associativity and commutativity also hold when some factor is $0$. We write $a-b$ for $a+(-b)$, $\frac{a}{b}$ for $a·b^{-1}$ and, often, $ab$ for $a·b$.

In the language of [[Ring Theory/index|Ring Theory]], a field is a commutative ring with $1 \neq 0$ in which every element other than $0$ is a unit, as in [[Integral Domains and Fields]].

## Examples

- **The familiar fields.** $\mathbb{Q}$, $\mathbb{R}$ and $\mathbb{C}$, with the usual addition and multiplication, are fields.
- **Not the integers.** $\mathbb{Z}$ satisfies everything except one thing: $2$ has no multiplicative inverse in $\mathbb{Z}$, because $2·b=1$ has no integer solution.
- **The integers modulo a prime.** Let $p$ be prime and let $\mathbb{Z}_p=\{[0],[1],\dots,[p-1]\}$, with $[a]+[b]=[a+b]$ and $[a]·[b]=[a·b]$, as in [[Additive Group of Integers mod n]]. Then $\mathbb{Z}_p$ is a field, as we prove below.
- **Not $\mathbb{Z}_6$.** In $\mathbb{Z}_6$, $[2]·[3]=[6]=[0]$, so the product of two elements other than $0$ is $0$, and $(\mathbb{Z}_6 \setminus \{[0]\},·)$ is not even closed.

![[cuerpos-tablas-z5-z6.svg|The multiplication tables of Z5 and of Z6 side by side; in the table of Z5, every row other than the row of 0 has exactly one 1, marked in turquoise, and no 0 outside the row and the column of 0; in the table of Z6, the rows of 2, 3 and 4 have no 1 and have zeros marked in red|560]]

*The multiplication tables of $\mathbb{Z}_5$ and of $\mathbb{Z}_6$. In $\mathbb{Z}_5$, every row other than the row of $0$ has a $1$, in turquoise, which points to the inverse of the element of that row. In $\mathbb{Z}_6$, the rows of $2$, $3$ and $4$ have no $1$, and instead they have zeros, in red, which come from multiplying two elements other than $0$.*

>[!general] Z_p is a field
>>[!teorema] Theorem
>> If $p$ is prime, $\mathbb{Z}_p$ is a field.
>
>>[!demostracion] Proof
>> By [[Additive Group of Integers mod n]], $(\mathbb{Z}_p,+)$ is an abelian group. Multiplication is well defined, because if $a \equiv a'$ and $b \equiv b'$ modulo $p$, then $a'b'-ab=a'(b'-b)+b(a'-a)$ is a multiple of $p$. It is associative, commutative, distributive, and has identity $[1]$ because integer multiplication is. It remains to see that every $[a] \neq [0]$ has an inverse. Since $p \nmid a$ and $p$ is prime, $\gcd(a,p)=1$, so, by **Bézout's identity** from [[Greatest Common Divisor]], there exist $x,y \in \mathbb{Z}$ with $ax+py=1$. Then $[a]·[x]=[1-py]=[1]$, and $[x]$ is the inverse of $[a]$. In particular, the product of two classes different from $[0]$ is different from $[0]$: if $[a][b]=[0]$ with $[a] \neq [0]$, multiplying by $[a]^{-1}$ gives $[b]=[0]$. Therefore $(\mathbb{Z}_p \setminus \{[0]\},·)$ is an abelian group, and $\mathbb{Z}_p$ is a field.

For example, in $\mathbb{Z}_7$, $[3]·[5]=[15]=[1]$, so $[3]^{-1}=[5]$. In [[Integral Domains and Fields]] we also see that $\mathbb{Z}_n$ is a field only when $n$ is prime.

**How to compute an inverse in practice.** In $\mathbb{Z}_7$ we can try all six candidates, but in $\mathbb{Z}_{101}$ that is no longer convenient. The proof gives a method: find $x,y$ with $ax+py=1$ by running the Euclidean algorithm backward, as in [[Greatest Common Divisor]]. For example, to find $[5]^{-1}$ in $\mathbb{Z}_{17}$, we divide:

$$
17=3·5+2, \qquad 5=2·2+1.
$$

Solving for the remainders from the bottom up, $1=5-2·2=5-2·(17-3·5)=7·5-2·17$. Reading this equation modulo $17$, the term $-2·17$ disappears and we are left with $[7]·[5]=[1]$. Indeed, $7·5=35=2·17+1$, so $[5]^{-1}=[7]$.

## First properties

All the rules of school algebra hold in a field. We prove the ones used most often. Throughout what follows, $K$ is a field.

>[!general] Multiplying by zero
>>[!teorema] Theorem
>> For all $a \in K$, $a·0=0·a=0$.
>
>>[!demostracion] Proof
>> By distributivity, $a·0=a·(0+0)=a·0+a·0$. Adding $-(a·0)$ to both sides, $0=a·0$. In the same way, with distributivity on the right, $0·a=(0+0)·a=0·a+0·a$, and $0·a=0$.

>[!general] There are no zero divisors
>>[!teorema] Theorem
>> Let $a,b \in K$. If $a·b=0$, then $a=0$ or $b=0$.
>
>>[!demostracion] Proof
>> If $a=0$ there is nothing to prove. If $a \neq 0$, multiplying $a·b=0$ by $a^{-1}$, and by **multiplying by zero**, $b=a^{-1}·0=0$.

This is the property we use when solving $(x-2)(x-3)=0$: in a field, if a product is zero, one of the factors is.

>[!general] Rules of signs
>>[!teorema] Theorem
>> For all $a,b \in K$, $(-a)·b=-(a·b)$ and $(-a)·(-b)=a·b$.
>
>>[!demostracion] Proof
>> By distributivity and by **multiplying by zero**, $a·b+(-a)·b=(a+(-a))·b=0·b=0$, so $(-a)·b$ is the additive inverse of $a·b$, that is, $(-a)·b=-(a·b)$. Applying this twice, $(-a)·(-b)=-(a·(-b))=-(-(a·b))=a·b$.

>[!general] Linear equations
>>[!teorema] Theorem
>> Let $a,b \in K$ with $a \neq 0$. Then the equation $a·x=b$ has a unique solution in $K$, namely $x=a^{-1}·b$. In particular, if $a·x=a·y$ with $a \neq 0$, then $x=y$.
>
>>[!demostracion] Proof
>> The element $x=a^{-1}·b$ is a solution, because $a·(a^{-1}·b)=(a·a^{-1})·b=b$. If $x$ and $y$ are solutions, then $a·(x-y)=b-b=0$, and since $a \neq 0$, by **there are no zero divisors**, $x-y=0$. Therefore the solution is unique.

The second part is called **cancellation**: in a field you can cancel a nonzero factor, which you cannot do in $\mathbb{Z}_6$, because $[2]·[1]=[2]·[4]$ with $[1] \neq [4]$.

## Exercises

>[!ejercicio] Exercise
> Write the multiplication table of $\mathbb{Z}_5 \setminus \{[0]\}$ and find the inverse of each element.
>>[!demostracion]- Solution
>> The products are $[1][a]=[a]$, $[2][2]=[4]$, $[2][3]=[1]$, $[2][4]=[3]$, $[3][3]=[4]$, $[3][4]=[2]$ and $[4][4]=[1]$. So $[1]^{-1}=[1]$, $[2]^{-1}=[3]$, $[3]^{-1}=[2]$ and $[4]^{-1}=[4]$.

>[!ejercicio] Exercise
> Solve $[4]·x+[3]=[2]$ in $\mathbb{Z}_7$.
>>[!demostracion]- Solution
>> Subtracting $[3]$, $[4]·x=[2]-[3]=[-1]=[6]$. Since $[4]·[2]=[8]=[1]$, $[4]^{-1}=[2]$, and by **linear equations**, $x=[2]·[6]=[12]=[5]$. Indeed, $[4]·[5]+[3]=[23]=[2]$.

>[!ejercicio] Exercise
> Prove that every finite field $K$ satisfies that $(K \setminus \{0\},·)$ has $|K|-1$ elements, and deduce that $a^{|K|-1}=1$ for all $a \neq 0$.
>>[!demostracion]- Solution
>> $K \setminus \{0\}$ has $|K|-1$ elements, and it is a group by the definition of a field. By **the order of an element divides the order of the group**, from [[Cosets and Lagrange's Theorem]], the order of each $a \neq 0$ divides $|K|-1$, so $a^{|K|-1}=1$. With $K=\mathbb{Z}_p$, this is **Fermat's little theorem**: $a^{p-1} \equiv 1 \pmod p$ if $p \nmid a$.
