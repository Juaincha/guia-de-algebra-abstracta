---
description: "Two ways to see that transcendental numbers exist: by counting, because the algebraic numbers are countable and the reals are not, and by building one, Liouville's number, which is approximated too well by rationals to be algebraic."
---
A number is **transcendental** if it is not a root of any polynomial other than $0$ with rational coefficients, as in [[Algebraic Elements and Minimal Polynomial]]. There we said that $\pi$ and $e$ are, and in [[Straightedge and Compass Constructions]] we used that $\pi$ is transcendental to see that the circle cannot be squared. But proving that $\pi$ is transcendental is hard. In this article we see two simpler ways of knowing that transcendental numbers exist: a count that shows that almost all numbers are transcendental, without producing a single one, and an explicit construction.

## Counting

Cantor's idea is that there are "more" real numbers than algebraic ones. A set is **countable** if its elements can be put in a list $a_1,a_2,a_3,\dots$, which may repeat elements, as in [[Countable Sets]].

>[!general] The algebraic numbers are countable
>>[!teorema] Theorem
>> The set $\overline{\mathbb{Q}}$ of algebraic numbers is countable.
>
>>[!demostracion] Proof
>> Every algebraic number is a root of a polynomial with integer coefficients: it is enough to multiply its minimal polynomial by the product of the denominators. For each $N \geq 1$, let $P_N$ be the set of polynomials $a_0+a_1x+\cdots+a_dx^d$ other than $0$ with $d \leq N$ and all $|a_i| \leq N$. It is finite, because there are at most $(2N+1)^{N+1}$ choices of coefficients, and each of its polynomials has at most $N$ roots, by the **number of roots** from [[Polynomials over a Field]]. So the roots of the polynomials in $P_N$ form a finite set $R_N$. Listing first the elements of $R_1$, then those of $R_2$, and so on, we get a list of all the algebraic numbers, because every polynomial with integer coefficients is in some $P_N$.

>[!general] The reals are uncountable
>>[!teorema] Theorem
>> The interval $[0,1)$ is not countable.
>
>>[!demostracion] Proof
>> Suppose that $a_1,a_2,a_3,\dots$ is a list of all the numbers in $[0,1)$. We write each one in decimal, $a_n=0.d_{n1}d_{n2}d_{n3}\dots$, without infinite tails of nines. We build $b=0.b_1b_2b_3\dots$ with $b_n=5$ if $d_{nn} \neq 5$ and $b_n=4$ if $d_{nn}=5$. Then $b \in [0,1)$, and $b$ differs from each $a_n$ in the $n$-th decimal digit. That is enough for $b \neq a_n$, because a number in $[0,1)$ has only one decimal expansion without infinite tails of nines: two different expansions give the same number only in cases like $0.4999\ldots=0.5$, where one of them ends in nines. The expansion of $b$ only uses the digits $4$ and $5$, so it does not end in nines, and neither does that of $a_n$, by how we chose it. So $b$ is not in the list. This contradicts the list containing all the numbers.

Putting the two theorems together: if all the numbers in $[0,1)$ were algebraic, they would be countable. So **transcendental real numbers exist**, and in fact they are the vast majority, in the sense that the algebraic numbers fit in a list and the reals do not. But the argument does not say which number is transcendental.

## Approximating by rationals

To build a transcendental number, Liouville used a property of algebraic numbers: they cannot be approximated "too well" by fractions. Every real number can be approximated by fractions $\frac{p}{q}$, but getting very close requires a large denominator $q$. Liouville's theorem says how large.

>[!general] Liouville's Theorem
>>[!teorema] Theorem
>> Let $\alpha$ be a real algebraic number of degree $n$ over $\mathbb{Q}$. There is a constant $c>0$ such that
>>
>> $$
>> \left|\alpha-\frac{p}{q}\right| \geq \frac{c}{q^n}
>> $$
>>
>> for all fractions $\frac{p}{q} \neq \alpha$ with $q \geq 1$.
>
>>[!demostracion] Proof
>> Let $f \in \mathbb{Z}[x]$ be the minimal polynomial of $\alpha$ multiplied by an integer so that its coefficients are integers. It has degree $n$, it is irreducible and $f(\alpha)=0$.
>>
>> _$f(\frac{p}{q})$ is not too small._ If $n=1$, $\alpha$ is the only root of $f$, and since $\frac{p}{q} \neq \alpha$, $f(\frac{p}{q}) \neq 0$. If $n \geq 2$, $f$ has no rational roots, because a rational root $r$ would give a factor $x-r$. In both cases $f(\frac{p}{q}) \neq 0$, and $q^nf(\frac{p}{q})$ is an integer, because each term $a_kp^kq^{n-k}$ is. An integer other than $0$ has absolute value at least $1$, so $|f(\frac{p}{q})| \geq \frac{1}{q^n}$.
>>
>> _$f$ does not change too fast._ Let $M$ be the maximum of $|f'|$ on the interval $[\alpha-1,\alpha+1]$. If $|\alpha-\frac{p}{q}| \leq 1$, by the mean value theorem there is a $\xi$ between $\alpha$ and $\frac{p}{q}$ with $f(\frac{p}{q})-f(\alpha)=f'(\xi)(\frac{p}{q}-\alpha)$, so
>>
>> $$
>> \frac{1}{q^n} \leq \left|f\left(\frac{p}{q}\right)\right| \leq M\left|\frac{p}{q}-\alpha\right|.
>> $$
>>
>> With $c=\min(1,\frac{1}{M})$: if $|\alpha-\frac{p}{q}| \leq 1$, we get $|\alpha-\frac{p}{q}| \geq \frac{1}{Mq^n} \geq \frac{c}{q^n}$, and if $|\alpha-\frac{p}{q}|>1$, then $|\alpha-\frac{p}{q}|>1 \geq \frac{c}{q^n}$.

To understand what the theorem says, think of $\sqrt{2}$, of degree $2$. Its best approximations, such as $\frac{3}{2}$, $\frac{7}{5}$, $\frac{17}{12}$ and $\frac{41}{29}$, have errors $\left|\sqrt{2}-\frac{p}{q}\right|$ of approximately $\frac{0.34}{q^2}$, $\frac{0.36}{q^2}$, $\frac{0.35}{q^2}$ and $\frac{0.35}{q^2}$. The denominator grows and the error goes down, but always as a constant divided by $q^2$: it never drops below $\frac{c}{q^2}$ with $c=\frac{1}{4}$, as an exercise asks you to prove. The intuition behind the proof is that $f\left(\frac{p}{q}\right)$ is a fraction with denominator $q^n$ that is not $0$, so it cannot be smaller than $\frac{1}{q^n}$; and if $\frac{p}{q}$ were too close to the root $\alpha$, $f\left(\frac{p}{q}\right)$ would be too close to $f(\alpha)=0$. To construct a transcendental number, then, it is enough to have a number that can be approximated better than $\frac{c}{q^n}$, for every $n$.

## Liouville's number

Liouville's number has a $1$ in the decimal positions $1!=1$, $2!=2$, $3!=6$, $4!=24$, and so on, and $0$ in all the others:

$$
L=\sum_{k=1}^{\infty}10^{-k!}=0.110001000000000000000001000\ldots
$$

![[cuerpos-liouville.svg|A row of cells with the first forty decimal digits of Liouville's number; the cells at positions 1, 2, 6 and 24 hold a 1 and are colored, and the rest hold zeros; the runs of zeros get longer and longer|560]]

*The first decimal digits of $L$. The ones are at positions $1$, $2$, $6$, $24$, $120,\dots$, and the runs of zeros between them grow so fast that cutting the sum off at a one gives a fraction very close to $L$.*

For example, cutting off after the second one gives $\frac{11}{100}$, with $q=100$, and the error is $L-0.11=0.000001000\ldots$, close to $10^{-6}=\frac{1}{q^3}$. Cutting off after the third one gives $\frac{110001}{10^6}$, with $q=10^6$, and the error is close to $10^{-24}=\frac{1}{q^4}$. Each cut gives an error of the order of $\frac{1}{q^{m+1}}$, with an ever larger exponent. An algebraic number of degree $n$ cannot do that beyond the exponent $n$.

>[!general] Liouville's number is transcendental
>>[!teorema] Theorem
>> $L$ is transcendental.
>
>>[!demostracion] Proof
>> _The approximations._ For each $m$, let $\frac{p_m}{q_m}=\sum_{k=1}^{m}10^{-k!}$, with $q_m=10^{m!}$. Since $L$ has more ones later, $\frac{p_m}{q_m} \neq L$, and
>>
>> $$
>> 0<L-\frac{p_m}{q_m}=\sum_{k>m}10^{-k!}<2·10^{-(m+1)!}=\frac{2}{q_m^{m+1}},
>> $$
>>
>> because $10^{-(m+1)!}$ is the first term and the following ones are much smaller. More precisely, the exponents $k!$ with $k>m$ are distinct integers greater than or equal to $(m+1)!$, so the sum is at most that of all the $10^{-j}$ with $j \geq (m+1)!$:
>>
>> $$
>> \sum_{k>m}10^{-k!} \leq \sum_{j \geq (m+1)!}10^{-j}=10^{-(m+1)!}\left(1+\tfrac{1}{10}+\tfrac{1}{100}+\cdots\right)=\tfrac{10}{9}·10^{-(m+1)!}<2·10^{-(m+1)!}.
>> $$
>>
>> Moreover, $10^{-(m+1)!}=\left(10^{m!}\right)^{-(m+1)}=q_m^{-(m+1)}$, because $(m+1)!=(m+1)·m!$.
>>
>> _The contradiction._ If $L$ were algebraic of degree $n$, by **Liouville's theorem** there would be a $c>0$ with $\frac{c}{q_m^n} \leq \frac{2}{q_m^{m+1}}$ for all $m$, that is, $c \leq 2\,q_m^{\,n-m-1}$. For $m>n$, the exponent is negative, and since $q_m \to \infty$, the right-hand side tends to $0$. That contradicts $c>0$.

Today much more is known: Hermite proved in 1873 that $e$ is transcendental and Lindemann proved in 1882 that $\pi$ is, but their proofs use integrals and do not fit here. For numbers like $e+\pi$ it is not even known whether they are rational.

## Exercises

>[!ejercicio] Exercise
> Prove that the set of transcendental real numbers is not countable.
>>[!demostracion]- Solution
>> If it were, merging a list of the transcendental numbers with a list of the real algebraic numbers, alternating their elements, would give a list of all the reals, and in particular of $[0,1)$, which contradicts **the reals are uncountable**.

>[!ejercicio] Exercise
> For $\alpha=\sqrt{2}$, of degree $2$, find a constant $c$ that works in Liouville's theorem.
>>[!demostracion]- Solution
>> If $\frac{p}{q} \neq \sqrt{2}$, then $|p^2-2q^2| \geq 1$, because it is an integer other than $0$. So $|\sqrt{2}-\frac{p}{q}|·|\sqrt{2}+\frac{p}{q}|=\frac{|2q^2-p^2|}{q^2} \geq \frac{1}{q^2}$. If $|\sqrt{2}-\frac{p}{q}| \leq 1$, then $|\sqrt{2}+\frac{p}{q}| \leq 2\sqrt{2}+1<4$, and $|\sqrt{2}-\frac{p}{q}| \geq \frac{1}{4q^2}$. If $|\sqrt{2}-\frac{p}{q}|>1$, the inequality $|\sqrt{2}-\frac{p}{q}| \geq \frac{1}{4q^2}$ is clear. So $c=\frac{1}{4}$ works.

>[!ejercicio] Exercise
> Prove that $2L$, $L+\sqrt{2}$ and $L^2$ are also transcendental.
>>[!demostracion]- Solution
>> If $2L$ were algebraic, $L=\frac{2L}{2}$ would be too, by **sums and products of algebraic numbers** from [[The Algebraic Numbers]]. If $L+\sqrt{2}$ were, $L=(L+\sqrt{2})-\sqrt{2}$ would be too. If $L^2$ were algebraic, $L$ would be a root of $x^2-L^2$, a polynomial with algebraic coefficients, and by **algebraic over algebraic is algebraic**, it would be algebraic. In all three cases this contradicts the theorem.
