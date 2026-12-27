---
description: "The units of quadratic rings of integers, which are finite in imaginary fields and infinite in real ones, and the example of Z[√-5], where 6 factors into irreducibles in two different ways."
---
In $\mathbb{Z}$, every integer factors into primes in only one way, up to order and signs. In the rings of integers of quadratic fields, the norm lets us study factorization with ordinary integers, and it shows that sometimes uniqueness is lost. Throughout the article, $\mathcal{O}$ is the ring of integers of a [[Quadratic Fields|quadratic field]] and $N(\alpha)=\alpha\bar{\alpha}$ is its norm.

## Review

In a domain, an element other than $0$ that is not a unit is **irreducible** if it cannot be written as a product of two non-units, and it is **prime** if whenever it divides a product it divides one of the factors, as in [[Divisibility in a Domain]]. Since **every prime is irreducible**, in a domain the primes are irreducible. By an exercise in [[Quadratic Fields]], $\alpha \in \mathcal{O}$ is a unit if and only if $N(\alpha)=\pm 1$.

The norm turns questions about divisibility in $\mathcal{O}$ into questions about integers. If $\beta$ divides $\alpha$ in $\mathcal{O}$, that is, $\alpha=\beta\gamma$ with $\gamma \in \mathcal{O}$, then $N(\alpha)=N(\beta)N(\gamma)$, and since all three norms are integers, **$N(\beta)$ divides $N(\alpha)$ in $\mathbb{Z}$**. So to look for the divisors of $\alpha$ it is enough to look at the elements whose norm divides $N(\alpha)$, which are few. We will use this several times.

## Units

>[!general] Units of imaginary quadratic fields
>>[!teorema] Theorem
>> Let $d<0$ be squarefree and let $\mathcal{O}$ be the ring of integers of $\mathbb{Q}(\sqrt{d})$. Then:
>> 1. If $d=-1$, the units are $\pm 1,\pm i$.
>> 2. If $d=-3$, the units are the six sixth roots of unity, $\pm 1,\pm\omega,\pm\omega^2$, with $\omega=\frac{-1+\sqrt{-3}}{2}$.
>> 3. In every other case, the units are only $\pm 1$.
>
>>[!demostracion] Proof
>> If $d<0$, the norm $N(\alpha)=|\alpha|^2$ is positive, so the units are the $\alpha$ with $N(\alpha)=1$. Writing $\alpha=\frac{a+b\sqrt{d}}{2}$ with $a,b \in \mathbb{Z}$, which covers both cases of the **ring of integers of a quadratic field**, the condition is $a^2+|d|b^2=4$.
>> - If $b=0$, then $a=\pm 2$ and $\alpha=\pm 1$.
>> - If $b \neq 0$, then $|d|b^2 \leq 4$, so $|d| \leq 4$. Since $d$ is squarefree, $d \in \{-1,-2,-3\}$.
>> - If $d=-1$: $a^2+b^2=4$ with $b \neq 0$ gives $a=0$, $b=\pm 2$, that is, $\alpha=\pm i$.
>> - If $d=-2$: $a^2+2b^2=4$ with $b \neq 0$ forces $2b^2 \leq 4$, $b=\pm 1$ and $a^2=2$, which has no solution.
>> - If $d=-3$: $a^2+3b^2=4$ with $b \neq 0$ gives $b=\pm 1$, $a=\pm 1$, which are the four numbers $\frac{\pm 1 \pm \sqrt{-3}}{2}$, that is, $\pm\omega$ and $\pm\omega^2$.

The proof has a geometric reading. If $d<0$, the norm $N(\alpha)=|\alpha|^2$ is the square of the distance to the origin in the complex plane, so the units are the points of the ring on the circle of radius $1$. Since the points of the ring form a lattice, as in the figure in [[Quadratic Fields]], the circle can only pass through finitely many of them: four in $\mathbb{Z}[i]$, six in $\mathbb{Z}[\omega]$ and two in the others. If $d>0$, on the other hand, $N(a+b\sqrt{d})=a^2-db^2=\pm 1$ describes hyperbolas, which are not bounded, and they can pass through infinitely many points of the ring.

![[numeros-unidades-en-el-circulo.svg|Three lattices of blue points in the complex plane, each with the circle of radius 1 drawn as a dashed orange line; in the square lattice of Z of i, the circle passes through four points, 1, i, minus 1 and minus i; in the triangular lattice of Z of omega, it passes through six points; in the lattice of Z of the square root of minus 5, whose rows are the square root of 5 apart, it passes only through 1 and minus 1; the points on the circle are orange|700]]

*The units of the imaginary rings are the lattice points on the circle of radius $1$, in orange: four in $\mathbb{Z}[i]$, six in $\mathbb{Z}[\omega]$ and two in $\mathbb{Z}[\sqrt{-5}]$, whose rows of points are at distance $\sqrt{5}>1$ from the real axis.*

In real quadratic fields the opposite happens: there are always infinitely many units. For example, those of $\mathbb{Z}[\sqrt{2}]$ are exactly the $\pm(1+\sqrt{2})^n$ with $n \in \mathbb{Z}$. The existence of units other than $\pm 1$ is equivalent to **Pell's equation** $a^2-db^2=\pm 1$ having solutions with $b \neq 0$, and in [[Pell's Equation]] we prove that it always has them, although the smallest one can be huge: for $d=61$, it is $a=29718$, $b=3805$, with norm $-1$.

## Factorization into irreducibles

>[!general] Existence of the factorization
>>[!teorema] Theorem
>> In the ring of integers $\mathcal{O}$ of a quadratic field, every element other than $0$ that is not a unit is a product of irreducibles.
>
>>[!demostracion] Proof
>> By strong induction on $|N(\alpha)| \geq 2$. If $\alpha$ is irreducible, we are done. If not, $\alpha=\beta\gamma$ with $\beta,\gamma$ non-units, so $|N(\beta)|,|N(\gamma)| \geq 2$, and since $|N(\beta)|·|N(\gamma)|=|N(\alpha)|$, both are smaller than $|N(\alpha)|$. By the induction hypothesis, $\beta$ and $\gamma$ are products of irreducibles, and so is $\alpha$.

What can fail is uniqueness. In $\mathbb{Z}[\sqrt{-5}]$, which is the ring of integers of $\mathbb{Q}(\sqrt{-5})$,

$$
6=2·3=(1+\sqrt{-5})(1-\sqrt{-5}).
$$

As we see in [[Divisibility in a Domain]], the four factors are irreducible. For example, if $1+\sqrt{-5}=\beta\gamma$ with $\beta,\gamma$ not units, their norms would be divisors of $N(1+\sqrt{-5})=6$ other than $1$, with product $6$, that is, $2$ and $3$. But there are no elements of norm $2$ or $3$, because $a^2+5b^2$ is never $2$ or $3$: if $b \neq 0$, already $5b^2 \geq 5$, and if $b=0$, $a^2$ is neither $2$ nor $3$. The same happens with $2$, of norm $4=2·2$, and with $3$, of norm $9=3·3$. And they are not associates: the only units are $\pm 1$, by the previous theorem, and $2$ is not $\pm(1 \pm \sqrt{-5})$. So $\mathbb{Z}[\sqrt{-5}]$ is not a unique factorization domain. In particular, $2$ is irreducible but not prime: it divides $(1+\sqrt{-5})(1-\sqrt{-5})=6$ and divides neither of the two factors, because $\frac{1 \pm \sqrt{-5}}{2} \notin \mathbb{Z}[\sqrt{-5}]$.

This phenomenon is what led Kummer and Dedekind to invent ideals: in [[Factorization of Ideals]] we will see that, although elements do not factor uniquely, ideals do.

## Exercises

>[!ejercicio] Exercise
> Prove that $3$ is irreducible in $\mathbb{Z}[i]$ and that $5$ is not.
>>[!demostracion]- Solution
>> $N(3)=9$. If $3=\beta\gamma$ with non-units, then $N(\beta)=3$, but $a^2+b^2=3$ has no integer solutions. On the other hand, $5=(2+i)(2-i)$, and $N(2 \pm i)=5$, so neither factor is a unit.

>[!ejercicio] Exercise
> Find another factorization of $21$ in $\mathbb{Z}[\sqrt{-5}]$ besides $3·7$.
>>[!demostracion]- Solution
>> There are no elements of norm $3$ or $7$, because $a^2+5b^2 \in \{3,7\}$ has no solutions, so we look for elements of norm $21$, which will be irreducible. They are $\pm 1 \pm 2\sqrt{-5}$ and $\pm 4 \pm \sqrt{-5}$. For example, $(1+2\sqrt{-5})(1-2\sqrt{-5})=1+20=21$ and $(4+\sqrt{-5})(4-\sqrt{-5})=16+5=21$. So $21=3·7=(1+2\sqrt{-5})(1-2\sqrt{-5})=(4+\sqrt{-5})(4-\sqrt{-5})$: three different factorizations into irreducibles.

>[!ejercicio] Exercise
> Check that $u=1+\sqrt{2}$ has norm $-1$, and compute $u^2$ and $N(u^2)$.
>>[!demostracion]- Solution
>> $N(u)=1-2=-1$. $u^2=1+2\sqrt{2}+2=3+2\sqrt{2}$, with $N(u^2)=9-8=1=N(u)^2$. It gives the solution $3^2-2·2^2=1$ of Pell's equation.
