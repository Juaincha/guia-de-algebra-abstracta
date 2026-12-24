---
description: "Euclidean domains, where we can divide with a smaller remainder, with Z, polynomials over a field and the Gaussian integers as examples, and the Euclidean algorithm for computing a greatest common divisor."
---
In $\mathbb{Z}$ we can divide with remainder: the **division algorithm** from [[Additive Group of Integers mod n]] gives $a=qn+r$ with $0 \leq r<n$. In [[Polynomial Rings]] we saw that the same happens in $K[x]$, with a remainder of smaller degree. In both cases, this division was the tool for proving that all ideals are principal. A Euclidean domain is a domain where we can divide in this way, with some way of measuring that the remainder is "smaller".

## Definition

>[!definicion] Definition
> A **Euclidean domain** is an integral domain $R$ together with a function $\delta: R \setminus \{0\} \to \mathbb{N}_0$ such that, for all $a,b \in R$ with $b \neq 0$, there exist $q,r \in R$ with
>
> $$
> a=q·b+r, \qquad r=0 \ \text{ or } \ \delta(r)<\delta(b).
> $$
>
> The function $\delta$ is called a **Euclidean norm**, $q$ is a **quotient** and $r$ a **remainder**.

Unlike in $\mathbb{Z}$, we do not require $q$ and $r$ to be unique. What matters is that there exists a division whose remainder is smaller than the divisor.

## The Main Examples

**The integers.** $\mathbb{Z}$ is a Euclidean domain with $\delta(a)=|a|$. Let $a,b$ with $b \neq 0$. By the division algorithm with $n=|b|$, $a=q'|b|+r$ with $0 \leq r<|b|$. If $b>0$, we take $q=q'$, and if $b<0$, we take $q=-q'$. In both cases $a=q·b+r$, with $r=0$ or $|r|<|b|$.

**Polynomials over a field.** $K[x]$ is a Euclidean domain with $\delta(f)=\deg f$. It is a domain by the **degree of a product**, and the division is **division with remainder**, both from [[Polynomial Rings]].

**The Gaussian integers.** Let $\mathbb{Z}[i]=\{a+bi \mid a,b \in \mathbb{Z}\}$, the subring of $\mathbb{C}$ we saw in [[Subrings and Ideals]]. Since it is a subring of a field, it is a domain. Its norm is $N(a+bi)=a^2+b^2=|a+bi|^2$, which is multiplicative because $|zw|^2=|z|^2|w|^2$.

>[!general] Z[i] is Euclidean
>>[!teorema] Theorem
>> $\mathbb{Z}[i]$ is a Euclidean domain with the norm $N(a+bi)=a^2+b^2$.
>
>>[!demostracion] Proof
>> Let $a,b \in \mathbb{Z}[i]$ with $b \neq 0$. In $\mathbb{C}$, the quotient $\frac{a}{b}$ is a number $x+yi$ with $x,y \in \mathbb{Q}$. Let $m,n \in \mathbb{Z}$ be the integers closest to $x$ and to $y$, so that $|x-m| \leq \frac{1}{2}$ and $|y-n| \leq \frac{1}{2}$, and let $q=m+ni \in \mathbb{Z}[i]$. Let $r=a-q·b$, which is in $\mathbb{Z}[i]$ because $a$, $q$ and $b$ are. Then $a=q·b+r$, and since the norm is multiplicative in $\mathbb{C}$:
>>
>> $$
>> N(r)=\left|\frac{a}{b}-q\right|^2|b|^2=\left((x-m)^2+(y-n)^2\right)N(b) \leq \left(\frac{1}{4}+\frac{1}{4}\right)N(b)<N(b).
>> $$
>>
>> Therefore $r=0$ or $N(r)<N(b)$.

The idea is geometric: the Gaussian integers form a lattice of squares of side $1$ in the complex plane, and every point of the plane is at distance at most $\frac{\sqrt{2}}{2}$ from some point of the lattice. That closest point to $\frac{a}{b}$ is the quotient.

![[anillos-division-gauss.svg|The lattice of the Gaussian integers between 0 and 4 plus 4i; the point a over b, equal to 12 fifths plus 11 fifths i, falls inside the turquoise square with corner 2 plus 2i, and an arrow joins it to q equal to 2 plus 2i, surrounded by a dotted circle of radius root 2 over 2|460]]

*The division of $a=7+2i$ by $b=2-i$. In $\mathbb{C}$, $\frac{a}{b}=\frac{12}{5}+\frac{11}{5}i$, and the closest point of the lattice is $q=2+2i$. The remainder is $r=a-q·b=1$, of norm $1<N(b)=5$.*

## The Euclidean Algorithm

In a Euclidean domain, repeated division lets us find a generator of the ideal $\langle a \rangle+\langle b \rangle=\{r·a+s·b \mid r,s \in R\}$, which is the ideal from [[Subrings and Ideals]] made up of the combinations of $a$ and $b$.

>[!general] The ideal does not change when dividing
>>[!teorema] Theorem
>> Let $a,b,q,r \in R$ with $a=q·b+r$. Then $\langle a \rangle+\langle b \rangle=\langle b \rangle+\langle r \rangle$.
>
>>[!demostracion] Proof
>> Since $r=a-q·b$, every $s·b+t·r$ can be written as $t·a+(s-tq)·b$, so $\langle b \rangle+\langle r \rangle \subseteq \langle a \rangle+\langle b \rangle$. Since $a=q·b+r$, every $s·a+t·b$ can be written as $(sq+t)·b+s·r$, so $\langle a \rangle+\langle b \rangle \subseteq \langle b \rangle+\langle r \rangle$. By both inclusions, they are equal.

The **Euclidean algorithm** divides $a$ by $b$, then $b$ by the remainder, then the previous remainder by the new one, and so on. The norm of the remainders goes down at each step, and a sequence of natural numbers cannot go down forever, so some remainder is $0$. If $d$ is the last remainder other than $0$, dividing by $d$ leaves remainder $0$, and by the theorem, the ideal is the same at every step:

$$
\langle a \rangle+\langle b \rangle=\cdots=\langle d \rangle+\langle 0 \rangle=\langle d \rangle.
$$

So $d$ is a combination of $a$ and $b$, and it divides both. In [[Principal Ideal Domains]] we will see that this says that $d$ is a greatest common divisor of $a$ and $b$.

**Example.** In $\mathbb{Z}$, with $a=252$ and $b=198$:

$$
\begin{aligned}
252&=1·198+54,\\
198&=3·54+36,\\
54&=1·36+18,\\
36&=2·18.
\end{aligned}
$$

The last remainder other than $0$ is $18$, so $\langle 252 \rangle+\langle 198 \rangle=\langle 18 \rangle$. Going back through the divisions we get the combination: $18=54-36=54-(198-3·54)=4·54-198=4·(252-198)-198=4·252-5·198$.

**Example in $\mathbb{Z}[i]$.** The algorithm works the same way with the Gaussian integers, using at each step the division from the proof of **$\mathbb{Z}[i]$ is Euclidean**: we compute $\frac{a}{b}$ in $\mathbb{C}$ and round each coordinate to the nearest integer. Let $a=4+7i$ and $b=8-i$.

1. $\frac{4+7i}{8-i}=\frac{(4+7i)(8+i)}{65}=\frac{25+60i}{65} \approx 0.38+0.92i$, which rounds to $q=i$. The remainder is $4+7i-i(8-i)=4+7i-(1+8i)=3-i$, of norm $10<65$.
2. $\frac{8-i}{3-i}=\frac{(8-i)(3+i)}{10}=\frac{25+5i}{10}=2.5+0.5i$. Here there is a tie when rounding, and either choice works; with $q=2$, the remainder is $8-i-2(3-i)=2+i$, of norm $5<10$.
3. $\frac{3-i}{2+i}=\frac{(3-i)(2-i)}{5}=\frac{5-5i}{5}=1-i$, exactly, so the remainder is $0$.

The last remainder other than $0$ is $2+i$, so $\langle 4+7i \rangle+\langle 8-i \rangle=\langle 2+i \rangle$. Going backwards: $2+i=(8-i)-2(3-i)=(8-i)-2\big((4+7i)-i(8-i)\big)=(1+2i)(8-i)-2(4+7i)$. We can check it: $(1+2i)(8-i)=10+15i$, and $10+15i-(8+14i)=2+i$.

## Exercises

>[!ejercicio] Exercise
> Check the division in the figure: compute $\frac{7+2i}{2-i}$ in $\mathbb{C}$, and verify that $7+2i=(2+2i)(2-i)+1$.
>>[!demostracion]- Solution
>> Multiplying by the conjugate, $\frac{7+2i}{2-i}=\frac{(7+2i)(2+i)}{(2-i)(2+i)}=\frac{14+7i+4i+2i^2}{5}=\frac{12+11i}{5}$. The integers closest to $\frac{12}{5}=2.4$ and to $\frac{11}{5}=2.2$ are $2$ and $2$, so $q=2+2i$. Then $(2+2i)(2-i)=4-2i+4i-2i^2=6+2i$, and $7+2i-(6+2i)=1$.

>[!ejercicio] Exercise
> Use the Euclidean algorithm in $\mathbb{Q}[x]$ with $a=x^3-1$ and $b=x^2-1$.
>>[!demostracion]- Solution
>> Dividing, $x^3-1=x·(x^2-1)+(x-1)$, and then $x^2-1=(x+1)·(x-1)+0$. The last remainder other than $0$ is $x-1$, so $\langle x^3-1 \rangle+\langle x^2-1 \rangle=\langle x-1 \rangle$. Indeed, $x-1=(x^3-1)-x·(x^2-1)$, and $x-1$ divides both polynomials.

>[!ejercicio] Exercise
> Let $R$ be a Euclidean domain and let $b \neq 0$ be an element whose norm $\delta(b)$ is the smallest among the norms of the nonzero elements. Prove that $b$ is a unit.
>>[!demostracion]- Solution
>> Let us divide $1$ by $b$: $1=q·b+r$ with $r=0$ or $\delta(r)<\delta(b)$. Since $\delta(b)$ is the smallest possible norm, we cannot have $\delta(r)<\delta(b)$, so $r=0$ and $1=q·b$. So $b$ is a unit.
