---
description: "Prime numbers, the sieve of Eratosthenes, Euclid's proof that there are infinitely many primes, and the fundamental theorem of arithmetic: every integer greater than 1 can be written in a unique way as a product of primes."
---
Prime numbers are the building blocks of multiplication: every integer greater than $1$ is built by multiplying primes, and in only one way. That is the **fundamental theorem of arithmetic**, and although it is learned in school, its proof is not obvious: the uniqueness part needs Euclid's lemma from [[Greatest Common Divisor]]. In this article we look at the primes, how many there are, and that factorization.

## Primes

>[!definicion] Definition
> An integer $p>1$ is **prime** if its only positive divisors are $1$ and $p$. An integer $n>1$ that is not prime is called **composite**: it can be written as $n=ab$ with $1<a,b<n$.

The number $1$ is neither prime nor composite. If it were prime, factorization into primes would no longer be unique, because $6=2·3=1·2·3$.

>[!general] Every integer greater than 1 has a prime divisor
>>[!teorema] Theorem
>> If $n>1$, the smallest divisor of $n$ greater than $1$ is prime. If moreover $n$ is composite, that divisor is at most $\sqrt{n}$.
>
>>[!demostracion] Proof
>> The set of divisors of $n$ greater than $1$ contains $n$, so it has a least element $p$, by the **well-ordering principle** from [[Divisibility and Division with Remainder]]. If $p$ had a divisor $a$ with $1<a<p$, then $a$ would divide $n$, by the **rules of divisibility**, and it would be smaller than $p$. Hence $p$ is prime.
>>
>> If $n$ is composite, $n=pm$ with $m$ a divisor of $n$ greater than $1$, so $m \geq p$ and $n=pm \geq p^2$.

The second part gives a way of recognizing primes: to see that $n$ is prime, it is enough to check that no prime $p \leq \sqrt{n}$ divides it. For example, $97$ is prime, because $\sqrt{97}<10$ and it is not a multiple of $2$, $3$, $5$ or $7$.

## The sieve of Eratosthenes

To find all the primes up to $100$, we write down the numbers from $2$ to $100$, cross out every multiple of $2$ greater than $2$, then every multiple of $3$ greater than $3$, and so on with each number that has not been crossed out. By the previous theorem, it is enough to cross out the multiples of the primes up to $\sqrt{100}=10$, that is, of $2$, $3$, $5$ and $7$. The ones left uncrossed are the primes.

![[aritmetica-criba.svg|A ten-by-ten grid with the numbers from 1 to 100. The primes are in turquoise cells with the number in bold; the composites are in light-colored cells according to their smallest prime factor: 2, 3, 5 or 7; 1 is in gray|480]]

*The sieve of Eratosthenes up to $100$. Each composite number has the color of its smallest prime factor, the prime that crosses it out first: $2$ in blue, $3$ in green, $5$ in orange and $7$ in purple. The $25$ primes are in turquoise.*

## There are infinitely many primes

>[!general] Euclid's Theorem
>>[!teorema] Theorem
>> There are infinitely many prime numbers.
>
>>[!demostracion] Proof
>> Suppose there are only finitely many, $p_1,\dots,p_k$, and let $N=p_1p_2\cdots p_k+1$. By the previous theorem, $N$ has a prime divisor $p$, which has to be one of the $p_i$. But then $p$ divides $N$ and $p_1\cdots p_k$, so it divides their difference, which is $1$, a contradiction.

Careful: the number $N$ need not be prime. With the primes $2,3,5,7,11,13$, $N=30031=59·509$. What the proof guarantees is that its prime factors are not on the list.

## The fundamental theorem of arithmetic

>[!general] Euclid's Lemma for primes
>>[!teorema] Theorem
>> If $p$ is prime and $p \mid ab$, then $p \mid a$ or $p \mid b$. More generally, if $p \mid a_1a_2\cdots a_k$, then $p$ divides some $a_i$.
>
>>[!demostracion] Proof
>> If $p \nmid a$, then $\gcd(p,a)=1$, because the only positive divisors of $p$ are $1$ and $p$. By **Euclid's lemma** from [[Greatest Common Divisor]], $p \mid b$. The version with $k$ factors follows by induction: if $p \mid a_1(a_2\cdots a_k)$, then $p \mid a_1$ or $p \mid a_2\cdots a_k$.

>[!general] Fundamental Theorem of Arithmetic
>>[!teorema] Theorem
>> Every integer $n>1$ can be written as a product of primes $n=p_1p_2\cdots p_k$, and this expression is unique up to the order of the factors.
>
>>[!demostracion] Proof
>> _Existence._ By strong induction on $n$. If $n$ is prime, it is already written, with a single factor. If not, $n=ab$ with $1<a,b<n$, and by the induction hypothesis $a$ and $b$ are products of primes, so $n$ is too.
>>
>> _Uniqueness._ Suppose that $n=p_1\cdots p_k=q_1\cdots q_l$ with all the $p_i$ and $q_j$ prime, and let's do induction on $k$, the number of factors on the left-hand side.
>>
>> In the base case $k=1$, $n=p_1$ is prime. If we had $l \geq 2$, then $q_1$ would be a divisor of $p_1$ with $1<q_1<p_1$, because $p_1=q_1·(q_2\cdots q_l)$ and the second factor is greater than $1$. That can't be, because $p_1$ is prime. Hence $l=1$ and $q_1=p_1$.
>>
>> For the inductive step, let $k \geq 2$. Since $p_1$ divides $q_1\cdots q_l$, by **Euclid's lemma for primes** it divides some $q_j$. Since $q_j$ is prime, its only positive divisors are $1$ and $q_j$, and since $p_1>1$, $p_1=q_j$. Canceling that factor on both sides, which we can do because $p_1 \neq 0$, we are left with
>> $$
>> p_2\cdots p_k=q_1\cdots q_{j-1}q_{j+1}\cdots q_l.
>> $$
>> The left-hand side is a product of $k-1 \geq 1$ primes, so it is greater than $1$, and then the right-hand side can't be an empty product either: $l \geq 2$. By the induction hypothesis, applied to this product of $k-1$ primes, the factors on both sides are the same up to order. Adding $p_1=q_j$ to each side, the same holds for the two factorizations of $n$.

Uniqueness is not an obvious fact, even though we are used to it. To see that it depends on **Euclid's lemma**, let's imagine a world where only the even numbers $2,4,6,8,\dots$ exist. In that world, let's call an "even prime" an even number that is not a product of two even numbers: $2$, $6$, $10$, $14$, $18$, $30$ are even primes, because when we write them as a product of two numbers, one of the factors is odd, whereas $4=2·2$ and $12=2·6$ are not. In this world every number also factors into even primes, but not in just one way:
$$
60=6·10=2·30,
$$
and $2$, $6$, $10$ and $30$ are all distinct even primes. What fails is Euclid's lemma: the even prime $6$ divides $2·30$ within that world, because $60=6·10$, but it divides neither $2$ nor $30$, because $2/6$ is not an integer and $30/6=5$ is not even. In the integers, Euclid's lemma was proved with Bézout's identity, and it is what prevents something like this from happening.

Grouping equal primes, every $n>1$ can be written in a unique way as
$$
n=p_1^{e_1}p_2^{e_2}\cdots p_r^{e_r},
$$
with $p_1<p_2<\cdots<p_r$ primes and $e_i \geq 1$. For example, $360=2^3·3^2·5$ and $1001=7·11·13$.

**What factorization gives us.**
- The positive divisors of $n$ are the numbers $p_1^{f_1}\cdots p_r^{f_r}$ with $0 \leq f_i \leq e_i$. So $n$ has $(e_1+1)\cdots(e_r+1)$ positive divisors. For example, $360$ has $4·3·2=24$.
- The greatest common divisor is obtained with the smaller exponents, and the least common multiple with the larger ones: $\gcd(360,84)=\gcd(2^3·3^2·5,\;2^2·3·7)=2^2·3=12$.

In [[Unique Factorization]] we see which rings have a factorization like this, and in [[Algebraic Number Theory/index|Algebraic Number Theory]] a ring, $\mathbb{Z}[\sqrt{-5}]$, where uniqueness fails.

## Exercises

>[!ejercicio] Exercise
> Decide whether $221$ and $223$ are prime.
>>[!demostracion]- Solution
>> Since $\sqrt{223}<15$, it is enough to try the primes up to $13$. $221=13·17$ is composite. $223$ is not a multiple of $2$, $3$, $5$, $7$, $11$ or $13$, so it is prime.

>[!ejercicio] Exercise
> Prove that $\sqrt{2}$ is irrational using the fundamental theorem of arithmetic.
>>[!demostracion]- Solution
>> If $\sqrt{2}=\frac{a}{b}$, then $a^2=2b^2$. In the factorization of $a^2$, the exponent of the prime $2$ is even, twice that of $a$. In that of $2b^2$, it is odd, one more than twice that of $b$. By the uniqueness of factorization, this is impossible.

>[!ejercicio] Exercise
> How many positive divisors does $10^6$ have? And which $n$ have exactly $3$ positive divisors?
>>[!demostracion]- Solution
>> $10^6=2^6·5^6$ has $7·7=49$ divisors. If $n=p_1^{e_1}\cdots p_r^{e_r}$ has $(e_1+1)\cdots(e_r+1)=3$ divisors, since $3$ is prime, $r=1$ and $e_1=2$: they are the squares of primes, such as $4$, $9$ and $25$.

>[!ejercicio] Exercise
> Prove that there are infinitely many primes of the form $4k+3$. _Hint: imitate Euclid's proof with $N=4p_1\cdots p_k-1$._
>>[!demostracion]- Solution
>> Suppose that $p_1,\dots,p_k$ are all the primes of the form $4m+3$, and let $N=4p_1\cdots p_k-1=4(p_1\cdots p_k-1)+3$, which is of the form $4m+3$ and in particular is odd. Its prime factors are odd, so each one is of the form $4m+1$ or $4m+3$. If all of them were of the form $4m+1$, $N$ would be too, because a product of numbers of the form $4m+1$ is of that form: $(4a+1)(4b+1)=4(4ab+a+b)+1$. But $N$ leaves remainder $3$ on division by $4$, not $1$. So some prime factor $p$ of $N$ is of the form $4m+3$, and it is one of the $p_i$. But then $p$ divides $4p_1\cdots p_k-N=1$, a contradiction.
