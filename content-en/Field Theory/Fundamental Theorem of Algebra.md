---
description: "The proof that every nonconstant complex polynomial has a complex root, with the argument of d'Alembert and Argand: the modulus of a polynomial attains a minimum, and if that minimum were not zero, it could be pushed a little lower."
---
In [[Polynomials over a Field]] we saw that a polynomial of degree $n$ has at most $n$ roots in a field, and in [[Extensions and Degree]], that $x^2+1$ has no roots in $\mathbb{R}$, so we had to enlarge the field to $\mathbb{C}$. One might fear that for $x^5-x-1$, or for a polynomial with complex coefficients, we would have to enlarge $\mathbb{C}$ again. The fundamental theorem of algebra says no: all the roots are already in $\mathbb{C}$. In this article we see a proof, which is the one used by [[Galois Theory/index|Galois Theory]] and many other sections of the guide.

Unlike the rest of the section, the proof is not purely algebraic: it uses two facts from calculus about the complex numbers, which we review first (the complex numbers are introduced from scratch in [[Complex Numbers]]).

## Review of the complex numbers

- The **modulus** of $z=a+bi$ is $|z|=\sqrt{a^2+b^2}$, the distance from $z$ to $0$ in the plane. It satisfies $|zw|=|z||w|$ and the **triangle inequality** $|z+w| \leq |z|+|w|$, from which also $|z+w| \geq |z|-|w|$.
- **Polar form.** Every $z \neq 0$ can be written $z=r\,e^{i\theta}$ with $r=|z|>0$ and $e^{i\theta}=\cos\theta+i\sin\theta$. We have $e^{i\theta}e^{i\varphi}=e^{i(\theta+\varphi)}$, so $\big(e^{i\varphi}\big)^k=e^{ik\varphi}$ for every integer $k$.
- **Minima.** A continuous function from a closed and bounded region of the plane to $\mathbb{R}$ attains a minimum value. This is Weierstrass's theorem from multivariable calculus, which we use without proof. A polynomial $f$ defines a continuous function $z \mapsto f(z)$, and its modulus $z \mapsto |f(z)|$ is continuous too.

## The statement

>[!general] Fundamental Theorem of Algebra
>>[!teorema] Theorem
>> Every polynomial $f \in \mathbb{C}[x]$ of degree $n \geq 1$ has a root in $\mathbb{C}$. Consequently, it can be written as
>> $$
>> f=c\,(x-\alpha_1)(x-\alpha_2)\cdots(x-\alpha_n)
>> $$
>> with $c,\alpha_1,\dots,\alpha_n \in \mathbb{C}$.

The second sentence follows from the first with the **factor theorem** from [[Polynomials over a Field]]: if $\alpha_1$ is a root, $f=(x-\alpha_1)\,g$ with $\deg g=n-1$, and if $n-1 \geq 1$, we repeat with $g$.

The idea of the proof is to look for the point where $|f(z)|$ is smallest. First we see that this point exists, and then that $f$ is $0$ there, because otherwise we could find a nearby point where $|f|$ is even smaller.

## Step 1: far from zero, the polynomial is large

>[!general] A polynomial grows
>>[!teorema] Theorem
>> Let $f=a_nx^n+\cdots+a_1x+a_0$ with $a_n \neq 0$ and $n \geq 1$. For every $M>0$ there is an $R>0$ such that $|f(z)|>M$ whenever $|z|>R$.
>
>>[!demostracion] Proof
>> Let $A=|a_0|+|a_1|+\cdots+|a_{n-1}|$. If $|z| \geq 1$, each $|a_k z^k| \leq |a_k|\,|z|^{n-1}$ for $k<n$, and by the triangle inequality,
>> $$
>> |f(z)| \geq |a_n|\,|z|^n-A\,|z|^{n-1}=|z|^{n-1}\big(|a_n|\,|z|-A\big).
>> $$
>> If moreover $|z| \geq \frac{2A}{|a_n|}$, the parenthesis is at least $\frac{|a_n|\,|z|}{2}$, so $|f(z)| \geq \frac{|a_n|}{2}|z|^n \geq \frac{|a_n|}{2}|z|$. It is enough to take $R$ larger than $1$, than $\frac{2A}{|a_n|}$ and than $\frac{2M}{|a_n|}$.

## Step 2: the minimum exists

>[!general] The modulus of a polynomial has a minimum
>>[!teorema] Theorem
>> If $f \in \mathbb{C}[x]$ has degree $n \geq 1$, there is a $z_0 \in \mathbb{C}$ such that $|f(z_0)| \leq |f(z)|$ for all $z \in \mathbb{C}$.
>
>>[!demostracion] Proof
>> By **a polynomial grows** with $M=|f(0)|$, there is an $R$ such that $|f(z)|>|f(0)|$ whenever $|z|>R$. The disk $D=\{z : |z| \leq R\}$ is closed and bounded, so $|f|$ attains a minimum on $D$ at some $z_0$. That minimum is at most $|f(0)|$, because $0 \in D$. Outside $D$, $|f(z)|>|f(0)| \geq |f(z_0)|$. So $z_0$ is a minimum on all of $\mathbb{C}$.

Step 1 is needed because $\mathbb{C}$ is not bounded: a continuous function on the whole plane need not have a minimum, like $|e^{z}|$, which gets close to $0$ without reaching it.

## Step 3: if it is not zero, we can go lower

This is the heart of the proof, and it is due to d'Alembert and Argand. The figure shows the idea with $f(x)=x^3-2x+2$ and $z_0=0$: the values of $f$ on a small circle around $0$ form a curve that surrounds $f(0)=2$, and some of those values are closer to $0$ than $f(0)$ is.

![[cuerpos-dalembert.svg|The complex plane with the origin marked and the point f of 0 equal to 2 on the real axis; around 2 there is an almost circular orange curve, which is the values of f on a small circle around 0; an arrow goes from 2 to the point of the curve closest to the origin|520]]

*The values of $f(x)=x^3-2x+2$ on the circle $|z|=0.3$ surround $f(0)=2$. The marked point is $f(0.3)$, which is closer to $0$.*

>[!general] d'Alembert's Lemma
>>[!teorema] Theorem
>> Let $f \in \mathbb{C}[x]$ be nonconstant and $z_0 \in \mathbb{C}$ with $f(z_0) \neq 0$. Then there is a $z \in \mathbb{C}$ with $|f(z)|<|f(z_0)|$.
>
>>[!demostracion] Proof
>> Let $q(w)=\frac{f(z_0+w)}{f(z_0)}$. Expanding the powers of $z_0+w$, $q$ is a polynomial in $w$ of the same degree as $f$, with $q(0)=1$. Since it is not constant, it has some term with $w$, and we can write it as
>> $$
>> q(w)=1+b\,w^k+w^{k+1}h(w),
>> $$
>> where $b\,w^k$ is the first nonconstant term, with $b \neq 0$ and $k \geq 1$, and $h$ is a polynomial, possibly $0$. It is enough to find a $w$ with $|q(w)|<1$.
>>
>> Let us write $b=|b|\,e^{i\theta}$ and take $w=t\,e^{i\varphi}$ with $t>0$ and $\varphi=\frac{\pi-\theta}{k}$. Then
>> $$
>> b\,w^k=|b|\,e^{i\theta}\,t^k e^{i(\pi-\theta)}=|b|\,t^k e^{i\pi}=-|b|\,t^k,
>> $$
>> which is a negative real number: the direction of $w$ was chosen so that the term $b\,w^k$ points toward $0$. Let $C$ be the maximum of $|h|$ on the disk $|w| \leq 1$, which exists because $|h|$ is continuous. If $0<t \leq 1$ and $|b|\,t^k<1$,
>> $$
>> |q(w)| \leq \big|1-|b|\,t^k\big|+t^{k+1}C=1-|b|\,t^k+t^{k+1}C=1-t^k\big(|b|-t\,C\big).
>> $$
>> If moreover $t\,C<|b|$, the parenthesis is positive and $|q(w)|<1$. These three conditions on $t$ hold for every small enough $t>0$. So $z=z_0+w$ satisfies $|f(z)|=|f(z_0)|\,|q(w)|<|f(z_0)|$.

The idea is that, very close to $w=0$, the polynomial $q(w)$ looks like $1+b\,w^k$: the terms of degree greater than $k$ are much smaller. For example, with $t=0.01$, we have $t^k=10^{-2k}$ and $t^{k+1}=10^{-2k-2}$, a hundred times smaller. And $1+b\,w^k$ can be made smaller than $1$ in absolute value by choosing the direction of $w$ well, because when $w$ is rotated by an angle $\varphi$, the number $w^k$ rotates by $k\varphi$, and so $b\,w^k$ can be made to point wherever we want.

Let us see the proof with the polynomial in the figure, $f(x)=x^3-2x+2$ and $z_0=0$. There $q(w)=\frac{f(w)}{2}=1-w+\frac{1}{2}w^3$, so $b=-1$, $k=1$ and $h(w)=\frac{1}{2}w$. Since $b=e^{i\pi}$, we have $\theta=\pi$ and $\varphi=\frac{\pi-\pi}{1}=0$: we must move in the positive real direction. With $t=0.3$, $f(0.3)=0.027-0.6+2=1.427$, which is less than $f(0)=2$, as the figure shows.

## The proof

>[!general] Proof of the Fundamental Theorem
>>[!teorema] Theorem
>> Every nonconstant complex polynomial has a complex root.
>
>>[!demostracion] Proof
>> By **the modulus of a polynomial has a minimum**, there is a $z_0$ where $|f|$ is minimal. If $f(z_0) \neq 0$, by **d'Alembert's lemma** there would be a $z$ with $|f(z)|<|f(z_0)|$, which contradicts $|f(z_0)|$ being the minimum. So $f(z_0)=0$.

The proof says that there is a root, but it does not say where it is or give a formula for finding it. That is not a flaw in the proof: by [[Solvability by Radicals]], for degree $5$ or more there is no formula with radicals that works for all polynomials.

## Consequences

In the language of the section, the theorem says that $\mathbb{C}$ is **algebraically closed**: every nonconstant polynomial in $\mathbb{C}[x]$ has a root in $\mathbb{C}$. From this:
- The irreducible polynomials of $\mathbb{C}[x]$ are those of degree $1$, because a polynomial of degree $n \geq 2$ has a root $\alpha$ and therefore the factor $x-\alpha$.
- $\mathbb{C}$ has no proper algebraic extensions: if $\alpha$ is algebraic over $\mathbb{C}$, its minimal polynomial is irreducible, so it has degree $1$, and $\alpha \in \mathbb{C}$.
- Over $\mathbb{R}$, the irreducibles have degree $1$ or $2$, as we see in [[Polynomials with Real Coefficients]].

## Exercises

>[!ejercicio] Exercise
> Where does the proof fail for $\mathbb{R}$? That is, for $f(x)=x^2+1$ as a function from $\mathbb{R}$ to $\mathbb{R}$, why can we not go lower from the minimum?
>>[!demostracion]- Solution
>> The minimum of $x^2+1$ on $\mathbb{R}$ is at $x_0=0$, with value $1$. There $q(w)=1+w^2$, with $b=1$ and $k=2$. For $b\,w^2$ to be negative, $w$ has to be a multiple of $e^{i\pi/2}=i$, which is not real. In $\mathbb{R}$ we can only move $w$ in two directions, and in neither of them is $w^2$ negative. Step 3 needs to be able to choose any direction, and only $\mathbb{C}$ provides that.

>[!ejercicio] Exercise
> For $f(x)=x^2+2x+5$, find a $z$ with $|f(z)|<|f(0)|=5$ by following the proof of **d'Alembert's lemma**.
>>[!demostracion]- Solution
>> $q(w)=\frac{f(w)}{5}=1+\frac{2}{5}w+\frac{1}{5}w^2$, so $b=\frac{2}{5}$, $k=1$ and $\theta=0$. The direction is $\varphi=\pi$, that is, $w=-t$. With $t=1$: $f(-1)=1-2+5=4$, and $|4|<5$. Following the same idea from $-1$, we get close to the roots $-1 \pm 2i$.

>[!ejercicio] Exercise
> Prove that every square matrix $A$ of size $n \geq 1$ with complex entries has an eigenvalue, that is, a $\lambda \in \mathbb{C}$ and a vector $v \neq 0$ with $A\,v=\lambda\,v$. Why does this fail for real matrices and real eigenvalues?
>>[!demostracion]- Solution
>> The characteristic polynomial $p(x)=\det(x\,I-A)$ has degree $n \geq 1$, so it has a root $\lambda \in \mathbb{C}$. Then $\det(\lambda I-A)=0$, the matrix $\lambda I-A$ is not invertible, and there is a $v \neq 0$ with $(\lambda I-A)\,v=0$. For real matrices it fails because the characteristic polynomial may have no real roots: the quarter-turn rotation of the plane, $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, has characteristic polynomial $x^2+1$, and no direction of the plane stays fixed.
