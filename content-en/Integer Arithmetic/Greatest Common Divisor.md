---
description: "The greatest common divisor of two integers, how to compute it with the Euclidean algorithm, Bézout's identity and how to find its coefficients, Euclid's lemma for coprime numbers, and the least common multiple."
---
The greatest common divisor of $12$ and $18$ is $6$, and it can be found by listing divisors. With large numbers that doesn't work, but there is a method more than two thousand years old, the Euclidean algorithm, that computes it with a few divisions. In this article we look at that algorithm and its most important consequence, Bézout's identity, which says that the greatest common divisor can be written as a combination of the two numbers. We use [[Divisibility and Division with Remainder]].

## The definition

>[!definicion] Definition
> Let $a,b \in \mathbb{Z}$, not both $0$. A **common divisor** of $a$ and $b$ is a $d$ with $d \mid a$ and $d \mid b$. The **greatest common divisor** of $a$ and $b$, $\gcd(a,b)$, is the largest of their common divisors. If $\gcd(a,b)=1$, we say that $a$ and $b$ are **coprime**.

It is well defined: $1$ is a common divisor, and if, say, $a \neq 0$, every common divisor satisfies $d \leq |a|$, by the **rules of divisibility**. So the greatest common divisor is at least $1$. Moreover, $\gcd(a,b)=\gcd(|a|,|b|)$ and $\gcd(a,0)=|a|$.

For example, the positive divisors of $12$ are $1,2,3,4,6,12$ and those of $18$ are $1,2,3,6,9,18$. The common ones are $1,2,3,6$, so $\gcd(12,18)=6$. On the other hand, $\gcd(8,15)=1$: they are coprime, even though neither of them is prime.

## The Euclidean algorithm

>[!general] Subtracting multiples does not change the gcd
>>[!teorema] Theorem
>> If $a=bq+r$, then $a$ and $b$ have the same common divisors as $b$ and $r$. In particular, $\gcd(a,b)=\gcd(b,r)$.
>
>>[!demostracion] Proof
>> If $d$ divides $a$ and $b$, it divides $a-bq=r$, by the **rules of divisibility**. If $d$ divides $b$ and $r$, it divides $bq+r=a$.

The **Euclidean algorithm** applies this over and over. For $a \geq b>0$, we divide $a$ by $b$ with remainder $r_1$, then $b$ by $r_1$ with remainder $r_2$, then $r_1$ by $r_2$, and so on until a remainder is $0$. The remainders keep going down, $b>r_1>r_2>\cdots \geq 0$, so at some point $0$ arrives. The last remainder different from $0$ is the greatest common divisor, because at each step the gcd doesn't change, and at the end $\gcd(r_k,0)=r_k$.

**Example.** Let's compute $\gcd(252,198)$:
$$
\begin{aligned}
252&=1·198+54,\\
198&=3·54+36,\\
54&=1·36+18,\\
36&=2·18+0.
\end{aligned}
$$
Hence $\gcd(252,198)=\gcd(198,54)=\gcd(54,36)=\gcd(36,18)=18$.

The algorithm has a picture. For a rectangle with sides $a$ and $b$, we cut out squares of side $b$ as long as they fit; in the leftover rectangle we cut out squares as large as possible, and so on. The smallest squares, those of the last step, have side $\gcd(a,b)$, and the whole rectangle could be tiled with them.

![[aritmetica-euclides-rectangulo.svg|A 42 by 30 rectangle divided into squares: a large blue one of side 30, two green ones of side 12 and two orange ones of side 6|480]]

*The Euclidean algorithm for $42$ and $30$: $42=1·30+12$, $30=2·12+6$ and $12=2·6$. One square of side $30$, two of side $12$ and two of side $6=\gcd(42,30)$.*

## Bézout's identity

>[!general] Bézout's Identity
>>[!teorema] Theorem
>> Let $a,b \in \mathbb{Z}$, not both $0$, and let $d=\gcd(a,b)$. There exist $x,y \in \mathbb{Z}$ with
>> $$
>> ax+by=d.
>> $$
>> Moreover, $d$ is the smallest positive number of the form $ax+by$, and every common divisor of $a$ and $b$ divides $d$.
>
>>[!demostracion] Proof
>> Let $S=\{ax+by \mid x,y \in \mathbb{Z} \text{ and } ax+by>0\}$. It is not empty, because it contains $a^2+b^2$. By the **well-ordering principle**, it has a least element $e=ax_0+by_0$.
>>
>> Let's see that $e \mid a$. By the **division algorithm**, $a=eq+r$ with $0 \leq r<e$. Then $r=a-eq=a(1-qx_0)+b(-qy_0)$ is of the form $ax+by$, and it is less than $e$, so it can't be in $S$: it must be $r=0$. In the same way, $e \mid b$. So $e$ is a common divisor, and $e \leq d$.
>>
>> On the other hand, $d$ divides $a$ and $b$, so it divides $ax_0+by_0=e$, and then $d \leq e$. Hence $d=e$. Finally, the same argument shows that every common divisor divides $e=d$.

The last part gives another way of thinking about the greatest common divisor: not only is it the largest of the common divisors, but all the others divide it. That is the form that generalizes to other rings, in [[Euclidean Domains]].

Bézout's identity answers a natural question: which numbers can be obtained by adding and subtracting copies of $a$ and $b$?

>[!general] Combinations are the multiples of the gcd
>>[!teorema] Theorem
>> Let $a,b \in \mathbb{Z}$, not both $0$, and let $d=\gcd(a,b)$. An integer $c$ can be written as $c=ax+by$ with $x,y \in \mathbb{Z}$ if and only if $d \mid c$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: $d$ divides $a$ and $b$, so it divides $ax+by$, by the **rules of divisibility**.
>> - _Direction $\Leftarrow$_: if $c=dk$, by **Bézout's identity** there are $x,y$ with $ax+by=d$, and multiplying by $k$, $a(xk)+b(yk)=dk=c$.

For example, if only $6$-peso and $10$-peso coins existed, by paying and receiving change we could pay exactly the even amounts, because $\gcd(6,10)=2$: a payment with $x$ coins of $6$ and $y$ of $10$, counting the ones received as change with a negative sign, is $6x+10y=2(3x+5y)$, which is even, and any even amount can be reached, like $2=6·2+10·(-1)$: we pay two $6$-peso coins and receive one $10$-peso coin. By contrast, with $3$-peso and $5$-peso coins we can pay any whole amount, because they are coprime and $1=3·2+5·(-1)$. In particular, $a$ and $b$ are coprime if and only if $ax+by=1$ has a solution, which is how coprimality is used in almost every proof.

**How to find $x$ and $y$.** We run the Euclidean algorithm backwards. In the example of $252$ and $198$, solving for each remainder:
$$
\begin{aligned}
18&=54-36\\
&=54-(198-3·54)=4·54-198\\
&=4·(252-198)-198=4·252-5·198.
\end{aligned}
$$
Indeed, $4·252-5·198=1008-990=18$. The coefficients are not unique: $(4+11t)·252-(5+14t)·198=18$ for all $t$, because $11·252=14·198$.

## Euclid's lemma

>[!general] Euclid's Lemma
>>[!teorema] Theorem
>> If $a \mid bc$ and $\gcd(a,b)=1$, then $a \mid c$.
>
>>[!demostracion] Proof
>> By **Bézout's identity**, $ax+by=1$ for some $x,y$. Multiplying by $c$, $c=acx+bcy$. Since $a$ divides $acx$ and $bc$, it divides $c$.

The hypothesis of being coprime is necessary: $6 \mid 4·3$, but $6 \nmid 4$ and $6 \nmid 3$. The lemma is the key to unique factorization into primes, in [[Prime Numbers and Factorization]].

## The least common multiple

>[!definicion] Definition
> Let $a,b \in \mathbb{Z}$ be different from $0$. The **least common multiple** $\operatorname{lcm}(a,b)$ is the smallest positive number that is a multiple of both $a$ and $b$.

It exists by the **well-ordering principle**, because $|ab|$ is a positive common multiple. For example, $\operatorname{lcm}(12,18)=36$, and we have $\gcd(12,18)·\operatorname{lcm}(12,18)=6·36=216=12·18$. This always holds for $a,b>0$, as we see in the exercises.

## Exercises

>[!ejercicio] Exercise
> Compute $\gcd(1071,462)$ with the Euclidean algorithm and write it as $1071x+462y$.
>>[!demostracion]- Solution
>> $1071=2·462+147$, $462=3·147+21$ and $147=7·21$, so the gcd is $21$. Backwards: $21=462-3·147=462-3·(1071-2·462)=7·462-3·1071$. Indeed, $3234-3213=21$.

>[!ejercicio] Exercise
> Prove that $\gcd(n,n+2)$ is $1$ or $2$, and that it is $2$ exactly when $n$ is even.
>>[!demostracion]- Solution
>> A common divisor divides $(n+2)-n=2$, so the gcd is $1$ or $2$. It is $2$ if and only if $2$ divides $n$ and $n+2$, that is, if $n$ is even.

>[!ejercicio] Exercise
> Prove that if $\gcd(a,b)=d$, then $\gcd(a/d,b/d)=1$.
>>[!demostracion]- Solution
>> By **Bézout's identity**, $ax+by=d$. Dividing by $d$, $\frac{a}{d}x+\frac{b}{d}y=1$, so every common divisor of $a/d$ and $b/d$ divides $1$.

>[!ejercicio] Exercise
> Let $a,b>0$ and $d=\gcd(a,b)$. Prove that $\operatorname{lcm}(a,b)=\frac{ab}{d}$.
>>[!demostracion]- Solution
>> Let $m=\frac{ab}{d}=a·\frac{b}{d}=b·\frac{a}{d}$, which is a common multiple of $a$ and $b$. Let $n$ be another positive common multiple, $n=ak=bl$. Dividing by $d$, $\frac{a}{d}k=\frac{b}{d}l$, so $\frac{b}{d}$ divides $\frac{a}{d}k$. By the previous exercise and **Euclid's lemma**, $\frac{b}{d} \mid k$, say $k=\frac{b}{d}t$. Then $n=\frac{ab}{d}t=mt \geq m$.
