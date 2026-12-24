---
description: "The law of quadratic reciprocity, which relates whether p is a square modulo q to whether q is a square modulo p, with Eisenstein's proof that counts lattice points on the two sides of a diagonal, Gauss's lemma and the rule for 2."
---
To know whether $a$ is a square modulo $p$, Euler's criterion from [[Quadratic Residues]] asks us to compute $a^{(p-1)/2}$, which is a lot of work when $p$ is large. The law of quadratic reciprocity, which Gauss called the "golden theorem," gives a surprising shortcut: if $p$ and $q$ are odd primes, the question "is $q$ a square modulo $p$?" has almost the same answer as "is $p$ a square modulo $q$?". Since one of the two primes is smaller, the problem reduces again and again, as in the Euclidean algorithm.

Throughout the article, $p$ and $q$ are distinct odd primes.

## The statement

>[!general] Law of Quadratic Reciprocity
>>[!teorema] Theorem
>> $$
>> \left(\frac{p}{q}\right)\left(\frac{q}{p}\right)=(-1)^{\frac{p-1}{2}·\frac{q-1}{2}}.
>> $$
>> That is, the two questions have the same answer, except when $p$ and $q$ are both $\equiv 3 \pmod 4$, in which case they have opposite answers.

For example, is $7$ a square modulo $11$? Since $7$ and $11$ are both $\equiv 3 \pmod 4$, the answer is the opposite of the answer to "is $11$ a square modulo $7$?". And $11 \equiv 4=2^2 \pmod 7$, which is indeed a square. Hence $7$ is not a square modulo $11$, as can be seen in the figure in [[Quadratic Residues]].

## Gauss's lemma

>[!general] Gauss's Lemma
>>[!teorema] Theorem
>> Let $a$ not be a multiple of $p$, and let $\mu$ be the number of the numbers $a,2a,\dots,\frac{p-1}{2}a$ whose remainder modulo $p$, between $0$ and $p-1$, is greater than $\frac{p}{2}$. Then $\left(\frac{a}{p}\right)=(-1)^\mu$.
>
>>[!demostracion] Proof
>> Let $h=\frac{p-1}{2}$, and let $r_j$ be the remainder of $ja$ modulo $p$, for $1 \leq j \leq h$. We replace the remainders greater than $\frac{p}{2}$ by $p-r_j$, which is less than $\frac{p}{2}$. This gives $h$ numbers between $1$ and $h$. They are distinct: if two of them coincided, we would have $ia \equiv \pm ja \pmod p$, that is, $i \equiv \pm j$, which with $1 \leq i,j \leq h$ only happens if $i=j$. Hence they are exactly $1,2,\dots,h$ in some order.
>>
>> Since $p-r_j \equiv -r_j$, multiplying the $h$ numbers gives
>> $$
>> h! \equiv (-1)^\mu \prod_{j=1}^h ja=(-1)^\mu a^h h! \pmod p.
>> $$
>> Since $h!$ is not a multiple of $p$, it can be canceled: $a^h \equiv (-1)^\mu$. By Euler's criterion, $\left(\frac{a}{p}\right)=(-1)^\mu$.

An example before going on: for $\left(\frac{5}{11}\right)$, with $h=5$, the numbers are $5,10,15,20,25$, with remainders $5,10,4,9,3$ modulo $11$. Those greater than $5.5$ are $10$ and $9$, so $\mu=2$ and $\left(\frac{5}{11}\right)=1$. Indeed, $4^2=16 \equiv 5 \pmod{11}$. The idea of the proof is that the $h$ remainders, after replacing the large ones by $p-r_j$, are a rearrangement of $1,\dots,h$, and each replacement contributes a sign.

**The rule for 2.** With $a=2$, the numbers are $2,4,\dots,p-1$, which are already their own remainders, and $\mu$ counts those greater than $\frac{p}{2}$. Going through the four cases of $p$ modulo $8$ we get:

>[!general] The symbol of 2
>>[!teorema] Theorem
>> $\left(\frac{2}{p}\right)=1$ if $p \equiv \pm 1 \pmod 8$, and $\left(\frac{2}{p}\right)=-1$ if $p \equiv \pm 3 \pmod 8$.
>
>>[!demostracion] Proof
>> The even numbers $2j \leq \frac{p}{2}$ are those with $j \leq \frac{p}{4}$, and there are $\lfloor p/4 \rfloor$ of them. Hence $\mu=\frac{p-1}{2}-\lfloor p/4 \rfloor$. With $p=8k+r$: if $r=1$, $\mu=4k-2k=2k$; if $r=3$, $\mu=4k+1-2k=2k+1$; if $r=5$, $\mu=4k+2-(2k+1)=2k+1$; if $r=7$, $\mu=4k+3-(2k+1)=2k+2$. Gauss's lemma gives the result.

## Counting lattice points

Eisenstein's idea is to count $\mu$ in another way, as a number of points with integer coordinates.

>[!general] Eisenstein's Lemma
>>[!teorema] Theorem
>> Let $q$ be odd and not a multiple of $p$, and let $\mu$ be as in Gauss's lemma with $a=q$. Then
>> $$
>> \mu \equiv \sum_{j=1}^{(p-1)/2}\left\lfloor \frac{jq}{p} \right\rfloor \pmod 2.
>> $$
>
>>[!demostracion] Proof
>> Let $h=\frac{p-1}{2}$. Dividing, $jq=p\left\lfloor \frac{jq}{p} \right\rfloor+r_j$. Summing over $j$, with $S=\sum_j \lfloor jq/p \rfloor$,
>> $$
>> q\sum_{j=1}^h j=pS+\sum_j r_j.
>> $$
>> We split the remainders into the $s_i<\frac{p}{2}$ and the $t_i>\frac{p}{2}$, of which there are $\mu$. In the proof of Gauss's lemma we saw that the $s_i$ together with the $p-t_i$ are $1,\dots,h$, so $\sum s_i+\mu p-\sum t_i=\sum_{j=1}^h j$. Subtracting this equality from the previous one:
>> $$
>> (q-1)\sum_{j=1}^h j=pS-\mu p+2\sum t_i.
>> $$
>> Modulo $2$, the left-hand side is $0$ because $q-1$ is even, and $2\sum t_i \equiv 0$. Since $p$ is odd, we are left with $0 \equiv S-\mu \pmod 2$.

![[numeros-red-eisenstein.svg|A grid of fifteen points with x coordinates from 1 to 5 and y coordinates from 1 to 3, inside a rectangle, and the diagonal y equals seven elevenths of x; the seven points below the diagonal are blue and the eight above it are orange|440]]

*With $p=11$ and $q=7$: the points below the diagonal $y=\frac{7}{11}x$, in blue, number $\sum_{j=1}^{5}\lfloor 7j/11 \rfloor=0+1+1+2+3=7$. Those above it, in orange, number $\sum_{k=1}^{3}\lfloor 11k/7 \rfloor=1+3+4=8$.*

## The proof of reciprocity

Consider the points $(x,y)$ with integer coordinates, $1 \leq x \leq \frac{p-1}{2}$ and $1 \leq y \leq \frac{q-1}{2}$. There are $\frac{p-1}{2}·\frac{q-1}{2}$ of them, and none lies on the line $y=\frac{q}{p}x$, because $py=qx$ with $p \nmid x$ is impossible.

- For each $x=j$, the points below the line are the $y$ with $1 \leq y<\frac{jq}{p}$, of which there are $\left\lfloor \frac{jq}{p} \right\rfloor$, and $\frac{jq}{p}<\frac{q}{2}$, so they all fit in the rectangle. In total there are $\sum_j \lfloor jq/p \rfloor$ points below, which by Eisenstein's lemma has the parity of the $\mu$ of $\left(\frac{q}{p}\right)$.
- In the same way, exchanging the roles of the axes: for each height $y=k$, the points above the line are the $x$ with $1 \leq x<\frac{kp}{q}$, which number $\left\lfloor \frac{kp}{q} \right\rfloor$, and $\frac{kp}{q}<\frac{p}{2}$ because $k \leq \frac{q-1}{2}$. In total there are $\sum_k \lfloor kp/q \rfloor$ points above, with the parity of the $\mu$ of $\left(\frac{p}{q}\right)$, by Eisenstein's lemma with the roles of $p$ and $q$ exchanged.

Adding up, $\mu_q+\mu_p \equiv \frac{p-1}{2}·\frac{q-1}{2} \pmod 2$, and by Gauss's lemma,
$$
\left(\frac{q}{p}\right)\left(\frac{p}{q}\right)=(-1)^{\mu_q+\mu_p}=(-1)^{\frac{p-1}{2}·\frac{q-1}{2}}.
$$

## A computation

Is $37$ a square modulo $103$? Both are prime, and $37 \equiv 1 \pmod 4$, so
$$
\left(\frac{37}{103}\right)=\left(\frac{103}{37}\right)=\left(\frac{29}{37}\right)=\left(\frac{37}{29}\right)=\left(\frac{8}{29}\right)=\left(\frac{2}{29}\right)^3.
$$
Since $29 \equiv 5 \pmod 8$, $\left(\frac{2}{29}\right)=-1$, and the result is $-1$: $37$ is not a square modulo $103$. Each step either uses reciprocity or reduces the top number modulo the bottom one, and the last one uses multiplicativity and the rule for $2$.

One caution: the reciprocity law talks about two **primes**, so before inverting a symbol, the top number must be factored. For example, to find out whether $15$ is a square modulo $17$, since $17 \equiv 1 \pmod 4$,

$$
\left(\frac{15}{17}\right)=\left(\frac{3}{17}\right)\left(\frac{5}{17}\right)=\left(\frac{17}{3}\right)\left(\frac{17}{5}\right)=\left(\frac{2}{3}\right)\left(\frac{2}{5}\right)=(-1)(-1)=1,
$$

and indeed $7^2=49 \equiv 15 \pmod{17}$. In the computation with $37$ and $103$, on the other hand, each top number that was inverted, $37$ and $29$, was prime.

## Exercises

>[!ejercicio] Exercise
> Decide whether $5$ is a square modulo $29$, and find a root if it is.
>>[!demostracion]- Solution
>> Since $5 \equiv 1 \pmod 4$, $\left(\frac{5}{29}\right)=\left(\frac{29}{5}\right)=\left(\frac{4}{5}\right)=1$, because $4=2^2$. It is a square. Trying values, $11^2=121=4·29+5$, so $11^2 \equiv 5$.

>[!ejercicio] Exercise
> Prove that $3$ is a square modulo $p$, for a prime $p>3$, if and only if $p \equiv \pm 1 \pmod{12}$.
>>[!demostracion]- Solution
>> By reciprocity, $\left(\frac{3}{p}\right)=\left(\frac{p}{3}\right)(-1)^{\frac{p-1}{2}}$. The first factor is $1$ if $p \equiv 1 \pmod 3$ and $-1$ if $p \equiv 2 \pmod 3$. The second is $1$ if $p \equiv 1 \pmod 4$ and $-1$ if $p \equiv 3 \pmod 4$. The product is $1$ when the two agree: $p \equiv 1 \pmod{12}$ or $p \equiv 11 \pmod{12}$.

>[!ejercicio] Exercise
> Use Gauss's lemma to compute $\left(\frac{3}{7}\right)$.
>>[!demostracion]- Solution
>> With $h=3$, the numbers are $3,6,9$, with remainders $3,6,2$ modulo $7$. The only one greater than $3.5$ is $6$, so $\mu=1$ and $\left(\frac{3}{7}\right)=-1$. Indeed, the squares modulo $7$ are $1,2,4$.
