---
description: "Pell's equation x^2 - d y^2 = 1: why it always has solutions with y different from 0, how all of them come from a fundamental solution, and what this says about the units of Z[√d]."
---
In [[Units and Factorization]] we saw that $\mathbb{Z}[\sqrt{2}]$ has infinitely many units, the powers of $1+\sqrt{2}$, and we announced without proof that every real quadratic field has units other than $\pm 1$. Finding a unit $x+y\sqrt{d}$ of norm $1$ means solving **Pell's equation** in integers:

$$
x^2-dy^2=1.
$$

It always has the solution $x=\pm 1$, $y=0$, which is of no interest. In this article we see that, if $d$ is not a square, it also has solutions with $y \neq 0$, and that all of them come from a single one. Throughout the article, $d \geq 2$ is an integer that is not a perfect square, so $\sqrt{d}$ is irrational, and $N(x+y\sqrt{d})=x^2-dy^2$ is the norm from [[Quadratic Fields]], which is **multiplicative**.

## The example d = 2

Trying small values of $y$, the first solution of $x^2-2y^2=1$ with $y \geq 1$ is $x=3$, $y=2$: $9-8=1$. In the language of rings, $\varepsilon=3+2\sqrt{2}$ has norm $1$. Since the norm is multiplicative, all the powers of $\varepsilon$ also have norm $1$, and each one gives a new solution:

| $n$ | $\varepsilon^n$ | check |
| --- | --- | --- |
| $1$ | $3+2\sqrt{2}$ | $9-2·4=1$ |
| $2$ | $17+12\sqrt{2}$ | $289-2·144=1$ |
| $3$ | $99+70\sqrt{2}$ | $9801-2·4900=1$ |
| $4$ | $577+408\sqrt{2}$ | $332929-2·166464=1$ |

The solutions grow very fast, because $\varepsilon \approx 5.83$. In the figure, each solution is a point with integer coordinates on the hyperbola $x^2-2y^2=1$, and multiplying by $\varepsilon$ jumps from one point to the next.

![[numeros-pell-2.svg|The right branch of the hyperbola x squared minus 2 y squared equals 1, with the integer points (1,0), (3,2) and (17,12) marked, and arrows going from each one to the next labeled multiply by 3 plus 2 root 2|560]]

*The solutions of $x^2-2y^2=1$ with $x,y \geq 0$ are the integer points of the hyperbola. Multiplying by $3+2\sqrt{2}$ moves from one to the next.*

To multiply we use $(a+b\sqrt{2})(3+2\sqrt{2})=(3a+4b)+(2a+3b)\sqrt{2}$. For example, from $(3,2)$ we get to $(9+8,\,6+6)=(17,12)$.

## There are always solutions

For $d=2$ the solution is found by trial, but for $d=61$ the smallest one is $x=1766319049$, $y=226153980$, and trial will not get there. We need an argument that guarantees it exists. The idea is that if $x+y\sqrt{d}$ has norm $1$, then $x-y\sqrt{d}=\frac{1}{x+y\sqrt{d}}$ is very small, that is, $\frac{x}{y}$ approximates $\sqrt{d}$ very well. So we start by looking for good approximations.

>[!general] Dirichlet's Approximation Theorem
>>[!teorema] Theorem
>> For every integer $N \geq 1$ there are integers $x$ and $y$ with $1 \leq y \leq N$ and $|x-y\sqrt{d}|<\frac{1}{N}$.
>
>>[!demostracion] Proof
>> For each $k=0,1,\dots,N$, let $r_k=k\sqrt{d}-\lfloor k\sqrt{d} \rfloor$ be the fractional part of $k\sqrt{d}$, which lies in $[0,1)$. Let us split $[0,1)$ into the $N$ intervals $\left[\frac{j}{N},\frac{j+1}{N}\right)$. There are $N+1$ numbers $r_k$ and $N$ intervals, so two of them, $r_k$ and $r_l$ with $k>l$, fall in the same interval, and $|r_k-r_l|<\frac{1}{N}$. With $y=k-l$, which satisfies $1 \leq y \leq N$, and $x=\lfloor k\sqrt{d} \rfloor-\lfloor l\sqrt{d} \rfloor$,
>>
>> $$
>> |x-y\sqrt{d}|=|r_k-r_l|<\frac{1}{N}.
>> $$

Let us see the argument with $d=2$ and $N=5$. The fractional parts of $k\sqrt{2}$, for $k=0,\dots,5$, are approximately

$$
r_0=0,\quad r_1=0.414,\quad r_2=0.828,\quad r_3=0.243,\quad r_4=0.657,\quad r_5=0.071.
$$

These are six numbers spread over five intervals of length $\frac{1}{5}$, and $r_0$ and $r_5$ fall in the same one, $\left[0,\frac{1}{5}\right)$. With $y=5-0=5$ and $x=\lfloor 5\sqrt{2} \rfloor-\lfloor 0 \rfloor=7$, we get $|7-5\sqrt{2}| \approx 0.071<\frac{1}{5}$. Incidentally, $N(7+5\sqrt{2})=49-50=-1$, a very small norm.

![[numeros-dirichlet-raiz-2.svg|The interval from 0 to 1 split into five pieces of length one fifth, with six marked points r0 to r5; r0 and r5 fall in the first piece, which is shaded, and the other four each fall in a different piece|620]]

*The fractional parts $r_k$ of $k\sqrt{2}$ for $k=0,\dots,5$. Since there are six points and five pieces, two fall in the same one; here they are $r_0$ and $r_5$, in orange, and their difference gives the approximation $7-5\sqrt{2}$.*

With these approximations, the norm of $x+y\sqrt{d}$ is bounded: since $|x-y\sqrt{d}|<\frac{1}{N} \leq \frac{1}{y}$ and $x+y\sqrt{d}<2y\sqrt{d}+1$,

$$
|x^2-dy^2|=|x-y\sqrt{d}|·|x+y\sqrt{d}|<\frac{1}{y}\left(2y\sqrt{d}+1\right) \leq 2\sqrt{d}+1.
$$

Moreover, there are infinitely many such pairs. Given one, since $\sqrt{d}$ is irrational, $|x-y\sqrt{d}|>0$, and choosing $N$ with $\frac{1}{N}<|x-y\sqrt{d}|$, Dirichlet's approximation gives a new, closer pair. All of them have $x \geq 1$, because $x>y\sqrt{d}-1>0$.

So we have infinitely many elements of small norm, but we want one of norm exactly $1$. The strategy is to divide: if $\alpha_1$ and $\alpha_2$ have the same norm, the quotient $\frac{\alpha_1}{\alpha_2}$ has norm $1$, by multiplicativity. The problem is that the quotient may not have integer coefficients, and for that we choose $\alpha_1$ and $\alpha_2$ "alike" modulo the norm, so that the division is exact.

>[!general] Pell's equation has a solution
>>[!teorema] Theorem
>> There are integers $x,y$ with $y \neq 0$ and $x^2-dy^2=1$.
>
>>[!demostracion] Proof
>> _A norm that repeats._ There are infinitely many $\alpha=x+y\sqrt{d}$ with $x,y \geq 1$ and $|N(\alpha)|<2\sqrt{d}+1$. There are only finitely many integers in that range, so one of them, say $k$, is the norm of infinitely many of them. Moreover $k \neq 0$, because $x^2=dy^2$ with $y \geq 1$ would make $\sqrt{d}=\frac{x}{y}$ rational.
>>
>> _Two that agree modulo $k$._ There are only $k^2$ pairs of remainders $(x \bmod |k|,\ y \bmod |k|)$, so among the infinitely many $\alpha$ of norm $k$ there are two distinct ones, $\alpha_1=x_1+y_1\sqrt{d}$ and $\alpha_2=x_2+y_2\sqrt{d}$, with $x_1 \equiv x_2$ and $y_1 \equiv y_2 \pmod k$.
>>
>> _The quotient._ Let $\beta=\frac{\alpha_1}{\alpha_2}=\frac{\alpha_1\bar{\alpha}_2}{k}$, using $\alpha_2\bar{\alpha}_2=k$. The numerator is
>>
>> $$
>> \alpha_1\bar{\alpha}_2=(x_1x_2-dy_1y_2)+(x_2y_1-x_1y_2)\sqrt{d}.
>> $$
>>
>> Replacing $x_2$ by $x_1$ and $y_2$ by $y_1$, which does not change the remainders modulo $k$, the integer part becomes $x_1^2-dy_1^2=k \equiv 0$ and the other becomes $x_1y_1-x_1y_1=0$. So both parts are divisible by $k$, and $\beta=u+v\sqrt{d}$ with $u,v \in \mathbb{Z}$. By multiplicativity, $N(\beta)=\frac{N(\alpha_1)}{N(\alpha_2)}=1$.
>>
>> _It is not trivial._ If $v=0$, then $u^2=1$ and $\beta=\pm 1$, so $\alpha_1=\pm\alpha_2$. Since both are positive, $\alpha_1=\alpha_2$, which contradicts their being distinct. Hence $v \neq 0$.

## All the solutions

If $x^2-dy^2=1$ with $y \neq 0$, changing signs gives a solution with $x,y \geq 1$. Among these, the one with the smallest $y$ is called the **fundamental solution**, and $\varepsilon=x+y\sqrt{d}$ is the **fundamental unit** of norm $1$. For $d=2$, $\varepsilon=3+2\sqrt{2}$. The next theorem says that all solutions are, up to signs, powers of $\varepsilon$, as in the table for $d=2$.

>[!general] The solutions are powers of the fundamental one
>>[!teorema] Theorem
>> The elements of norm $1$ of $\mathbb{Z}[\sqrt{d}]$ are exactly the $\pm\varepsilon^n$ with $n \in \mathbb{Z}$.
>
>>[!demostracion] Proof
>> The $\pm\varepsilon^n$ have norm $(\pm 1)^2N(\varepsilon)^n=1$, and $\varepsilon^{-1}=\bar{\varepsilon} \in \mathbb{Z}[\sqrt{d}]$, because $\varepsilon\bar{\varepsilon}=1$.
>>
>> _Those of norm $1$ greater than $1$._ Let $\gamma=a+b\sqrt{d}$ with $N(\gamma)=1$ and $\gamma>1$. Then $\bar{\gamma}=\frac{1}{\gamma}$ lies between $0$ and $1$, so $a=\frac{\gamma+\bar{\gamma}}{2}>0$ and $b\sqrt{d}=\frac{\gamma-\bar{\gamma}}{2}>0$. Hence $a,b \geq 1$. Since $a=\sqrt{1+db^2}$, the number $\gamma=\sqrt{1+db^2}+b\sqrt{d}$ grows with $b$, so the smallest of them is the one with minimal $b$, which is $\varepsilon$. That is, there is no element of norm $1$ strictly between $1$ and $\varepsilon$.
>>
>> _Any one is a power._ Let $\eta$ have norm $1$. Changing the sign, we may assume $\eta>0$. Since $\varepsilon>1$, there is an integer $n$ with $\varepsilon^n \leq \eta<\varepsilon^{n+1}$. Then $\gamma=\eta\varepsilon^{-n}$ has norm $1$ and satisfies $1 \leq \gamma<\varepsilon$. By the previous step, $\gamma$ cannot be greater than $1$, so $\gamma=1$ and $\eta=\varepsilon^n$.

Some fundamental solutions:

| $d$ | $2$ | $3$ | $5$ | $6$ | $7$ | $13$ | $61$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | $3$ | $2$ | $9$ | $5$ | $8$ | $649$ | $1766319049$ |
| $y$ | $2$ | $1$ | $4$ | $2$ | $3$ | $180$ | $226153980$ |

The size does not follow $d$: $d=60$ has $31^2-60·4^2=1$, and its neighbor $d=61$ needs ten digits. The efficient way to find the fundamental solution uses the continued fraction of $\sqrt{d}$, which we will not cover here.

## The units of Z[√d]

The units of $\mathbb{Z}[\sqrt{d}]$ are the elements of norm $\pm 1$, with the same proof as the exercise on units in [[Quadratic Fields]]: if $\alpha\beta=1$, then $N(\alpha)N(\beta)=1$, and if $N(\alpha)=\pm 1$, the inverse of $\alpha$ is $\pm\bar{\alpha}$. Sometimes there are units of norm $-1$: in $\mathbb{Z}[\sqrt{2}]$, $1+\sqrt{2}$ has norm $-1$, and its square is $\varepsilon=3+2\sqrt{2}$. With the same argument as in the previous theorem, one proves that the units are always the $\pm u^n$ for a unit $u>1$, the smallest one, which is $\varepsilon$ or a square root of $\varepsilon$. In other words, the group of units is isomorphic to $\mathbb{Z}_2 \times \mathbb{Z}$, unlike imaginary quadratic fields, where it is finite.

## Exercises

>[!ejercicio] Exercise
> For $d=3$, starting from $\varepsilon=2+\sqrt{3}$, find the next three solutions of $x^2-3y^2=1$.
>>[!demostracion]- Solution
>> $(a+b\sqrt{3})(2+\sqrt{3})=(2a+3b)+(a+2b)\sqrt{3}$. From $(2,1)$: $(7,4)$, then $(26,15)$ and then $(97,56)$. Check: $49-48=1$, $676-675=1$ and $9409-9408=1$.

>[!ejercicio] Exercise
> Prove that $x^2-3y^2=-1$ has no integer solutions, so all the units of $\mathbb{Z}[\sqrt{3}]$ have norm $1$.
>>[!demostracion]- Solution
>> Modulo $3$, the equation says $x^2 \equiv -1 \equiv 2$. But the squares modulo $3$ are $0$ and $1$, so there is no solution.

>[!ejercicio] Exercise
> Prove that if $x^2-dy^2=1$ with $x,y \geq 1$, then $\frac{x}{y}$ is within $\frac{1}{2y^2\sqrt{d}}$ of $\sqrt{d}$.
>>[!demostracion]- Solution
>> From $(x-y\sqrt{d})(x+y\sqrt{d})=1$ we get $x-y\sqrt{d}=\frac{1}{x+y\sqrt{d}}$, which is positive and less than $\frac{1}{2y\sqrt{d}}$, because $x>y\sqrt{d}$. Dividing by $y$, $0<\frac{x}{y}-\sqrt{d}<\frac{1}{2y^2\sqrt{d}}$. For example, $\frac{577}{408}=1.4142156\ldots$ and $\sqrt{2}=1.4142135\ldots$
