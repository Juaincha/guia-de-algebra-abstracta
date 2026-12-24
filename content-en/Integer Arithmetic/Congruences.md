---
description: "Congruences modulo n, why they can be added and multiplied like equalities, when a number has an inverse modulo n, how to solve a linear congruence ax ≡ b, and the Chinese Remainder Theorem for two moduli."
---
To find out what day of the week a date falls on, or what the last digit of $7^{100}$ is, we don't need to know the whole numbers: knowing their remainders is enough. Congruences are the way to work only with remainders, and they behave almost exactly like equalities: they can be added and multiplied. In this article we look at the rules of this calculus, which is the basis of the groups $\mathbb{Z}_n$ in [[Additive Group of Integers mod n]]. We use [[Divisibility and Division with Remainder]] and [[Greatest Common Divisor]].

## The definition

>[!definicion] Definition
> Let $n \in \mathbb{N}$. Two integers $a$ and $b$ are **congruent modulo $n$**, and we write $a \equiv b \pmod n$, if $n \mid a-b$.

For example, $17 \equiv 2 \pmod 5$, because $17-2=15$, and $-3 \equiv 4 \pmod 7$, because $-3-4=-7$. Congruence is an equivalence relation, as we saw in [[Equivalence Relations]], and it is best read in terms of remainders:

>[!general] Congruence and remainder
>>[!teorema] Theorem
>> $a \equiv b \pmod n$ if and only if $a$ and $b$ have the same remainder on division by $n$. In particular, every integer is congruent to exactly one of $0,1,\dots,n-1$.
>
>>[!demostracion] Proof
>> Let $a=nq+r$ and $b=nq'+r'$ with $0 \leq r,r'<n$. Then $a-b=n(q-q')+(r-r')$, so $n \mid a-b$ if and only if $n \mid r-r'$. Since $-n<r-r'<n$, that happens if and only if $r=r'$.

## The rules of calculation

>[!general] Congruences can be added and multiplied
>>[!teorema] Theorem
>> If $a \equiv a' \pmod n$ and $b \equiv b' \pmod n$, then
>> $$
>> a+b \equiv a'+b' \pmod n \quad\text{and}\quad ab \equiv a'b' \pmod n.
>> $$
>> In particular, $a^k \equiv a'^k \pmod n$ for all $k \in \mathbb{N}$.
>
>>[!demostracion] Proof
>> $(a+b)-(a'+b')=(a-a')+(b-b')$ is a sum of two multiples of $n$. For the product, $ab-a'b'=a(b-b')+b'(a-a')$, which is one too. The part about powers follows by multiplying $k$ times.

This lets us replace a number by any other congruent one, at any point in a calculation. This is how we do calculations that would be impossible with the whole numbers.

**Examples.**
- **The remainder of $3^{100}$ modulo $7$.** Since $3^3=27 \equiv -1 \pmod 7$, we have $3^6 \equiv 1$. Hence $3^{100}=(3^6)^{16}·3^4 \equiv 1·81 \equiv 4 \pmod 7$.
- **The last digit of $7^{100}$.** The last digit is the remainder modulo $10$. Since $7^2=49 \equiv -1 \pmod{10}$, $7^4 \equiv 1$, and $7^{100}=(7^4)^{25} \equiv 1$. The last digit is $1$.
- **The rule of $9$.** Since $10 \equiv 1 \pmod 9$, also $10^k \equiv 1$, so a number $a_k10^k+\cdots+a_110+a_0$ is congruent modulo $9$ to the sum of its digits $a_k+\cdots+a_1+a_0$. That is why a number is a multiple of $9$ if and only if the sum of its digits is.

What we can't always do is **cancel**. $2·3 \equiv 2·0 \pmod 6$, but $3 \not\equiv 0 \pmod 6$. The problem is that $2$ and $6$ are not coprime, as we see now.

Nor can **exponents** be reduced modulo $n$. The rule lets us replace the base of a power by a congruent one, but the exponent counts how many times we multiply, and it is not a number "modulo $n$". For example, $5 \equiv 0 \pmod 5$, but $2^5=32 \equiv 2 \pmod 5$, whereas $2^0=1$. In the example of $3^{100}$, what we used was not reducing $100$ modulo $7$, but the fact that $3^6 \equiv 1$, which lets us discard blocks of $6$ in the exponent. When that happens in general is the subject of [[Fermat's and Euler's Theorems]].

## Inverses modulo n

>[!general] Inverses modulo n
>>[!teorema] Theorem
>> There exists $x$ with $ax \equiv 1 \pmod n$ if and only if $\gcd(a,n)=1$. In that case, $a$ can be canceled: if $ab \equiv ac \pmod n$, then $b \equiv c \pmod n$.
>
>>[!demostracion] Proof
>> If $\gcd(a,n)=1$, by **Bézout's identity** there are $x,y$ with $ax+ny=1$, and then $ax \equiv 1 \pmod n$. Conversely, if $ax=1+nk$, every common divisor of $a$ and $n$ divides $ax-nk=1$, so $\gcd(a,n)=1$. To cancel, we multiply both sides of $ab \equiv ac$ by $x$: $b \equiv xab \equiv xac \equiv c$.

The inverse is computed with the Euclidean algorithm run backwards. For example, to invert $7$ modulo $26$: $26=3·7+5$, $7=1·5+2$, $5=2·2+1$, and backwards $1=5-2·2=5-2(7-5)=3·5-2·7=3(26-3·7)-2·7=3·26-11·7$. So $7·(-11) \equiv 1$, and since $-11 \equiv 15 \pmod{26}$, the inverse is $15$: indeed, $7·15=105=4·26+1$.

In particular, if $p$ is prime, every $a \not\equiv 0 \pmod p$ has an inverse modulo $p$. That is what makes $\mathbb{Z}_p$ a field, in [[Definition of a Field]].

## Linear congruences

>[!general] Solutions of ax ≡ b
>>[!teorema] Theorem
>> Let $d=\gcd(a,n)$. The congruence $ax \equiv b \pmod n$ has a solution if and only if $d \mid b$. In that case it has exactly $d$ solutions among $0,1,\dots,n-1$.
>
>>[!demostracion] Proof
>> If $ax=b+nk$, then $b=ax-nk$ is a multiple of $d$. Conversely, if $d \mid b$, the congruence is equivalent to $\frac{a}{d}x \equiv \frac{b}{d} \pmod{\frac{n}{d}}$, because $n \mid ax-b$ if and only if $\frac{n}{d} \mid \frac{a}{d}x-\frac{b}{d}$. Since $\frac{a}{d}$ and $\frac{n}{d}$ are coprime, by **inverses modulo $n$** the new congruence has a unique solution $x_0$ between $0$ and $\frac{n}{d}-1$, and its solutions are the numbers $x_0+t\frac{n}{d}$. Between $0$ and $n-1$ lie those with $t=0,1,\dots,d-1$.

**Example.** $6x \equiv 4 \pmod{10}$. Since $\gcd(6,10)=2$ divides $4$, there are two solutions. Dividing by $2$, $3x \equiv 2 \pmod 5$, and since the inverse of $3$ modulo $5$ is $2$, $x \equiv 4 \pmod 5$. The solutions modulo $10$ are $4$ and $9$: $6·4=24 \equiv 4$ and $6·9=54 \equiv 4$. On the other hand, $6x \equiv 3 \pmod{10}$ has no solution, because $2 \nmid 3$.

## Two congruences at once

>[!general] Chinese Remainder Theorem for two moduli
>>[!teorema] Theorem
>> If $m$ and $n$ are coprime, the system $x \equiv a \pmod m$, $x \equiv b \pmod n$ has a solution, and any two solutions are congruent modulo $mn$.
>
>>[!demostracion] Proof
>> By **Bézout's identity**, $mu+nv=1$. Let $x=a\,nv+b\,mu$. Modulo $m$, $nv=1-mu \equiv 1$, so $x \equiv a$. Modulo $n$, $mu \equiv 1$, so $x \equiv b$. If $x$ and $x'$ are solutions, $m$ and $n$ divide $x-x'$. Writing $x-x'=mk$, since $n \mid mk$ and $\gcd(n,m)=1$, by **Euclid's lemma** $n \mid k$, say $k=nt$, and then $x-x'=mnt$, that is, $mn \mid x-x'$.

The formula $x=a\,nv+b\,mu$ has a simple idea behind it. The number $e_1=nv$ is $\equiv 1 \pmod m$ and $\equiv 0 \pmod n$, and the number $e_2=mu$ is the other way around, $\equiv 0 \pmod m$ and $\equiv 1 \pmod n$. They work like switches: $e_1$ "turns on" the first congruence without touching the second, and $e_2$ the other way around. That is why $a\,e_1+b\,e_2$ has remainder $a$ modulo $m$ and remainder $b$ modulo $n$.

For example, for $x \equiv 2 \pmod 3$ and $x \equiv 3 \pmod 5$: from $3·2+5·(-1)=1$, $x=2·5·(-1)+3·3·2=8$, and indeed $8$ leaves remainder $2$ on division by $3$ and remainder $3$ on division by $5$. All the solutions are the numbers $8+15t$.

One way to see the theorem is to place each number $k$ from $0$ to $mn-1$ in a table, in the row of its remainder modulo $m$ and in the column of its remainder modulo $n$. The theorem says that, when $m$ and $n$ are coprime, each of the $mn$ cells receives exactly one number: existence means that no cell is left empty, and uniqueness modulo $mn$ means that none receives two.

![[anillos-teorema-chino-15.svg|Grid with 3 rows and 5 columns containing the numbers from 0 to 14, each in the row of its remainder on division by 3 and in the column of its remainder on division by 5; each cell has exactly one number|480]]

*The numbers from $0$ to $14$ according to their remainder modulo $3$ (row) and modulo $5$ (column). Each cell has a single number: for example, $8$ is in row $2$ and column $3$, as in the example.*

If $m$ and $n$ are not coprime, the table is only partly filled. With $m=4$ and $n=6$, the numbers from $0$ to $11$ already repeat all the possible combinations, because $12$ is a multiple of $4$ and of $6$ and behaves like $0$. Since the table has $24$ cells, half of them stay empty. For example, no number satisfies $x \equiv 0 \pmod 4$ and $x \equiv 1 \pmod 6$: the first makes it even and the second odd.

![[aritmetica-chino-4-y-6.svg|Grid with 4 rows and 6 columns in which the numbers from 0 to 11 are placed in the row of their remainder on division by 4 and in the column of their remainder on division by 6; only twelve of the twenty-four cells have a number and the rest are gray|520]]

*The numbers from $0$ to $11$ according to their remainder modulo $4$ (row) and modulo $6$ (column). The gray cells correspond to systems with no solution: since $4$ and $6$ are even, a number and its two remainders always have the same parity, so only the cells where row and column have the same parity are occupied.*

The general version, with any number of moduli and in any ring, is in [[Chinese Remainder Theorem]].

## Exercises

>[!ejercicio] Exercise
> Compute the remainder of $2^{50}$ on division by $11$.
>>[!demostracion]- Solution
>> $2^5=32 \equiv -1 \pmod{11}$, so $2^{10} \equiv 1$ and $2^{50}=(2^{10})^5 \equiv 1$. The remainder is $1$.

>[!ejercicio] Exercise
> Find the inverse of $5$ modulo $17$, and solve $5x \equiv 3 \pmod{17}$.
>>[!demostracion]- Solution
>> $5·7=35=2·17+1$, so the inverse is $7$. Multiplying by $7$, $x \equiv 21 \equiv 4 \pmod{17}$. Indeed, $5·4=20 \equiv 3$.

>[!ejercicio] Exercise
> Prove that a number is a multiple of $11$ if and only if the alternating sum of its digits, $a_0-a_1+a_2-\cdots$, is.
>>[!demostracion]- Solution
>> Since $10 \equiv -1 \pmod{11}$, $10^k \equiv (-1)^k$, so $a_k10^k+\cdots+a_110+a_0 \equiv a_0-a_1+a_2-\cdots \pmod{11}$.

>[!ejercicio] Exercise
> Find all $x$ with $x \equiv 1 \pmod 4$ and $x \equiv 2 \pmod 9$.
>>[!demostracion]- Solution
>> The numbers $\equiv 2 \pmod 9$ are $2,11,20,29,\dots$, and the first one that is $\equiv 1 \pmod 4$ is $29$. By the **Chinese Remainder Theorem for two moduli**, the solutions are the numbers $29+36t$.
