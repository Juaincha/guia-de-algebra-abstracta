---
description: "What it means for one integer to divide another, the basic rules of divisibility, the well-ordering principle, and the division algorithm, with its proof."
---
Almost everything the guide does with the integers, from the groups $\mathbb{Z}_n$ to factorization in rings, rests on two ideas from school: that one number divides another, and that we can always divide with remainder. In this article we look at these two ideas carefully, because the proofs that come later use them again and again. We use $\mathbb{Z}$ for the integers and $\mathbb{N}=\{1,2,3,\dots\}$ for the natural numbers.

## Divisibility

>[!definicion] Definition
> Let $a,b \in \mathbb{Z}$. We say that $a$ **divides** $b$, and we write $a \mid b$, if there exists $k \in \mathbb{Z}$ with $b=ak$. We also say that $a$ is a **divisor** of $b$, or that $b$ is a **multiple** of $a$. If $a$ does not divide $b$, we write $a \nmid b$.

**Examples.**
- $3 \mid 12$, because $12=3·4$, and $-3 \mid 12$, because $12=(-3)(-4)$. Signs don't matter for divisibility.
- $5 \nmid 12$: the nearby multiples of $5$ are $10$ and $15$.
- Every integer divides $0$, because $0=a·0$. On the other hand, $0$ divides only $0$.
- $1$ and $-1$ divide every integer.

Be careful not to confuse $a \mid b$, which is a statement, true or false, with $a/b$, which is a number.

>[!general] Rules of divisibility
>>[!teorema] Theorem
>> Let $a,b,c \in \mathbb{Z}$.
>> 1. $a \mid a$.
>> 2. If $a \mid b$ and $b \mid c$, then $a \mid c$.
>> 3. If $a \mid b$ and $a \mid c$, then $a \mid bx+cy$ for all $x,y \in \mathbb{Z}$.
>> 4. If $a \mid b$ and $b \neq 0$, then $|a| \leq |b|$.
>> 5. If $a \mid b$ and $b \mid a$, then $a=b$ or $a=-b$.
>
>>[!demostracion] Proof
>> 1. $a=a·1$.
>> 2. If $b=ak$ and $c=bl$, then $c=a(kl)$.
>> 3. If $b=ak$ and $c=al$, then $bx+cy=a(kx+ly)$.
>> 4. If $b=ak$ with $b \neq 0$, then $k \neq 0$, so $|k| \geq 1$ and $|b|=|a|\,|k| \geq |a|$.
>> 5. If $a=0$, then $b$ is a multiple of $0$, so $b=0=a$. Otherwise, neither is $0$, and by part 4, $|a| \leq |b|$ and $|b| \leq |a|$, so $|a|=|b|$.

Part 3 is the one used most: a common divisor of two numbers divides all their combinations. For example, if $d$ divides $n$ and $n+1$, then it divides $(n+1)-n=1$, so $d=\pm 1$. Two consecutive integers have no common divisors apart from $\pm 1$.

## The well-ordering principle

>[!definicion] Well-Ordering Principle
> Every nonempty subset of $\mathbb{N}$ has a least element.

It seems obvious, and it is: if a set of natural numbers had no least element, $1$ would not be in it (it would be the least), so $2$ would not be either, and so on, so the set would be empty. That explanation is a proof by induction, like those in [[Proof Methods]], and in fact the well-ordering principle and the principle of induction are equivalent. The same holds for the nonempty subsets of $\{0,1,2,\dots\}$.

The hypothesis that the numbers are natural numbers is essential. In $\mathbb{Z}$ the principle is false: $\mathbb{Z}$ itself, or the set of negative integers, has no least element, because below each $n$ there is $n-1$. Nor does it hold in the positive rational numbers: the set $\{1,\frac{1}{2},\frac{1}{3},\frac{1}{4},\dots\}$ has no least element, because below each $\frac{1}{n}$ there is $\frac{1}{n+1}$. What is special about the natural numbers is that between $0$ and any natural number there are only finitely many of them, so we can't go down forever.

It is used like this: to find a number with a certain property, we take the smallest number in some set, and we prove that it has the property, because otherwise there would be an even smaller one.

## Division with remainder

>[!general] Division Algorithm
>>[!teorema] Theorem
>> Let $a \in \mathbb{Z}$ and $b \in \mathbb{N}$. There exist unique $q,r \in \mathbb{Z}$ such that
>> $$
>> a=bq+r \quad\text{and}\quad 0 \leq r<b.
>> $$
>> The number $q$ is called the **quotient** and $r$ the **remainder** of dividing $a$ by $b$.
>
>>[!demostracion] Proof
>> _Existence._ Let $S=\{a-bk \mid k \in \mathbb{Z} \text{ and } a-bk \geq 0\}$. It is not empty: with $k=-|a|$, $a-bk=a+b|a| \geq a+|a| \geq 0$, because $b \geq 1$. By the **well-ordering principle**, $S$ has a least element $r=a-bq$, with $r \geq 0$. If we had $r \geq b$, then $r-b=a-b(q+1)$ would be in $S$ and would be less than $r$, a contradiction. Hence $0 \leq r<b$.
>>
>> _Uniqueness._ If $a=bq+r=bq'+r'$ with $0 \leq r,r'<b$, then $b(q-q')=r'-r$. The right-hand side is between $-(b-1)$ and $b-1$, so $|r'-r|<b$. If it were not $0$, it would be a multiple of $b$ different from $0$ with absolute value less than $b$, which contradicts part 4 of the **rules of divisibility**. Hence $r'-r=0$, that is, $r=r'$, and then $b(q-q')=0$ with $b \neq 0$, so $q=q'$.

Let's look at the existence proof in a concrete case, with $a=-17$ and $b=5$. The numbers $a-bk=-17-5k$ are $\dots,-22,-17,-12,-7,-2,3,8,13,\dots$, which go up $5$ at a time, so consecutive ones differ by $5$. The set $S$ keeps the ones that are $\geq 0$, that is, $S=\{3,8,13,\dots\}$, and its least element is $r=3$, which is obtained with $k=q=-4$. The proof says that the least element can't be $5$ or more, because subtracting $5$ from it would leave another element of $S$, still nonnegative and smaller. This is how we get $-17=5·(-4)+3$.

On the number line, the multiples of $b$ cut it into segments of length $b$. The quotient $q$ says which segment $a$ falls in, and the remainder $r$ is the distance from $a$ to the multiple of $b$ immediately to its left.

![[aritmetica-division-con-resto.svg|A number line from minus 20 to 20 with the multiples of 5 marked in blue. Above 17 there is an orange dot and an arrow from 15 to 17 labeled r equals 2; above minus 17 there is another orange dot with an arrow from minus 20 to minus 17 labeled r equals 3|560]]

*Dividing by $b=5$: $17=5·3+2$ and $-17=5·(-4)+3$. In both cases the remainder is the distance from the multiple of $5$ to the left.*

The example of $-17$ shows a common mistake: $-17=5·(-3)-2$ doesn't count, because the remainder has to be between $0$ and $4$. Moreover, $b \mid a$ if and only if the remainder is $0$.

**A useful consequence.** Every integer can be written as $3k$, $3k+1$ or $3k+2$, according to its remainder on division by $3$, and in only one way. This lets us prove things by cases. For example, $n^2$ leaves remainder $0$ or $1$ on division by $3$, never $2$: if $n=3k$, $n^2=3(3k^2)$; if $n=3k+1$, $n^2=3(3k^2+2k)+1$; and if $n=3k+2$, $n^2=3(3k^2+4k+1)+1$.

## Exercises

>[!ejercicio] Exercise
> Find the quotient and the remainder of dividing $100$ by $7$, $-100$ by $7$, and $7$ by $100$.
>>[!demostracion]- Solution
>> $100=7·14+2$, so $q=14$ and $r=2$. $-100=7·(-15)+5$, so $q=-15$ and $r=5$. $7=100·0+7$, so $q=0$ and $r=7$.

>[!ejercicio] Exercise
> Prove that if $a \mid b$, then $a^2 \mid b^2$, and that the converse of "if $a \mid b$ and $a \mid c$ then $a \mid b+c$" is false.
>>[!demostracion]- Solution
>> If $b=ak$, then $b^2=a^2k^2$. For the second part, $2 \mid 1+3$, but $2 \nmid 1$ and $2 \nmid 3$.

>[!ejercicio] Exercise
> Prove that the square of every odd integer leaves remainder $1$ on division by $8$.
>>[!demostracion]- Solution
>> An odd number is $n=2k+1$, and $n^2=4k^2+4k+1=4k(k+1)+1$. One of $k$ and $k+1$ is even, so $k(k+1)=2m$ and $n^2=8m+1$.

>[!ejercicio] Exercise
> Use the well-ordering principle to prove that there is no integer between $0$ and $1$.
>>[!demostracion]- Solution
>> If there were integers $n$ with $0<n<1$, the set of them would be a nonempty subset of $\mathbb{N}$, and it would have a least element $m$. Since $0<m<1$, multiplying by $m$ gives $0<m^2<m$, so $m^2$ is another integer between $0$ and $1$ smaller than $m$, a contradiction.
