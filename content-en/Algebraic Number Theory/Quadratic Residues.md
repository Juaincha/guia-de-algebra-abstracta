---
description: "Quadratic residues modulo a prime p, the numbers that are squares modulo p: there are exactly (p-1)/2 of them, the Legendre symbol, Euler's criterion, and the rule for deciding when -1 is a square modulo p."
---
When does the equation $x^2 \equiv a \pmod p$ have a solution? This question, which looks like elementary arithmetic, lies behind many results in the guide: Fermat's theorem on sums of two squares from [[Gaussian Integers]] depends on knowing when $-1$ is a square modulo $p$, and in [[Primes in Quadratic Rings]] we see that the way a prime factors in $\mathbb{Z}[\sqrt{d}]$ depends on whether $d$ is a square modulo $p$.

Throughout the article, $p$ is an odd prime.

## Quadratic residues

>[!definicion] Definition
> An integer $a$ that is not a multiple of $p$ is a **quadratic residue** modulo $p$ if there is an $x$ with $x^2 \equiv a \pmod p$, and a **nonresidue** if there is none.

![[numeros-residuos-mod-11.svg|The eleven elements of Z11 on a circle: 0 in white, the quadratic residues 1, 3, 4, 5 and 9 in turquoise, and the nonresidues 2, 6, 7, 8 and 10 in orange|340]]

*Modulo $11$, the squares of $1,\dots,10$ are $1,4,9,5,3,3,5,9,4,1$. The residues, in turquoise, are exactly half of the nonzero elements.*

>[!general] Half are residues
>>[!teorema] Theorem
>> There are exactly $\frac{p-1}{2}$ quadratic residues modulo $p$ among $1,\dots,p-1$, and they are the squares of $1,2,\dots,\frac{p-1}{2}$.
>
>>[!demostracion] Proof
>> We work in the field $\mathbb{Z}_p$. If $x^2=y^2$, then $(x-y)(x+y)=0$, and since $\mathbb{Z}_p$ is a field, $y=x$ or $y=-x$. Since $p$ is odd, $x \neq -x$ for $x \neq 0$. So the map $x \mapsto x^2$ from $\mathbb{Z}_p \setminus \{0\}$ to itself sends exactly two elements, $x$ and $-x$, to each square, and its image has $\frac{p-1}{2}$ elements. Since $-x \equiv p-x$, each pair $\{x,-x\}$ has one element between $1$ and $\frac{p-1}{2}$.

## The Legendre symbol

>[!definicion] Definition
> The **Legendre symbol** of $a$ modulo $p$ is
> $$
> \left(\frac{a}{p}\right)=\begin{cases} 1 & \text{if } a \text{ is a quadratic residue,} \\ -1 & \text{if } a \text{ is a nonresidue,} \\ 0 & \text{if } p \mid a. \end{cases}
> $$

>[!general] Euler's Criterion
>>[!teorema] Theorem
>> For every integer $a$, $\left(\frac{a}{p}\right) \equiv a^{(p-1)/2} \pmod p$.
>
>>[!demostracion] Proof
>> If $p \mid a$, both sides are $0$. If not, we use that the group $\mathbb{Z}_p^\times$ is cyclic, from [[Finite Fields]]: let $g$ be a generator, of order $p-1$, and $a \equiv g^k$. The squares are the even powers of $g$, because $(g^j)^2=g^{2j}$ and there are $\frac{p-1}{2}$ distinct even powers, which by the previous theorem are all the residues. If $k$ is even, $a^{(p-1)/2}=(g^{p-1})^{k/2}=1$. If $k$ is odd, $a^{(p-1)/2}=g^{(p-1)/2}·(g^{p-1})^{(k-1)/2}=g^{(p-1)/2}$. This element satisfies $(g^{(p-1)/2})^2=1$, so it is $\pm 1$, and it is not $1$ because $g$ has order $p-1$. Hence it is $-1$.

As a consequence, the symbol is multiplicative: $\left(\frac{ab}{p}\right)=\left(\frac{a}{p}\right)\left(\frac{b}{p}\right)$, because $(ab)^{(p-1)/2}=a^{(p-1)/2}b^{(p-1)/2}$ and two numbers equal to $\pm1$ that are congruent modulo $p>2$ are equal. In words: residue times residue is a residue, nonresidue times nonresidue is a residue, and residue times nonresidue is a nonresidue.

The middle rule is the surprising one, and it can be seen well with a generator $g$: the nonresidues are the odd powers of $g$, and the sum of two odd exponents is even. For example, is $10$ a square modulo $13$? By Euler's criterion, $2^6=64 \equiv -1$ and $5^6=(5^2)^3 \equiv (-1)^3=-1$, because $5^2=25 \equiv -1$. So $2$ and $5$ are nonresidues, and their product $10$ is a residue: indeed, $6^2=36 \equiv 10 \pmod{13}$.

## When -1 is a square

>[!general] The symbol of -1
>>[!teorema] Theorem
>> $\left(\frac{-1}{p}\right)=(-1)^{(p-1)/2}$. That is, $-1$ is a quadratic residue modulo $p$ if and only if $p \equiv 1 \pmod 4$.
>
>>[!demostracion] Proof
>> By Euler's criterion, $\left(\frac{-1}{p}\right) \equiv (-1)^{(p-1)/2} \pmod p$, and since both sides are $\pm 1$ and $p>2$, they are equal. The exponent $\frac{p-1}{2}$ is even if and only if $p \equiv 1 \pmod 4$.

For example, modulo $13$, $5^2=25 \equiv -1$, and modulo $11$, $-1 \equiv 10$ is not among the residues in the figure. This is the arithmetic piece of Fermat's theorem. If $p \equiv 1 \pmod 4$, there is an $x$ with $x^2 \equiv -1$, that is, $p$ divides $x^2+1=(x+i)(x-i)$. But in $\mathbb{Z}[i]$, $p$ does not divide $x+i$: if $x+i=p(a+bi)$, comparing imaginary parts, $1=pb$, which is impossible. In the same way it does not divide $x-i$. So $p$ divides a product without dividing either factor, and that is why it is not prime in $\mathbb{Z}[i]$.

## Exercises

>[!ejercicio] Exercise
> Use Euler's criterion to decide whether $3$ is a quadratic residue modulo $13$.
>>[!demostracion]- Solution
>> We need to compute $3^6 \bmod 13$. $3^3=27 \equiv 1$, so $3^6 \equiv 1$, and $3$ is a residue. Indeed, $4^2=16 \equiv 3$.

>[!ejercicio] Exercise
> Prove that the product of all the quadratic residues modulo $p$ is $\equiv (-1)^{(p+1)/2} \pmod p$.
>>[!demostracion]- Solution
>> With a generator $g$, the residues are $g^0,g^2,\dots,g^{p-3}$, and their product is $g^{2(0+1+\cdots+\frac{p-3}{2})}=g^{\frac{p-1}{2}·\frac{p-3}{2}}$. Since $g^{(p-1)/2}=-1$, this is $(-1)^{(p-3)/2}=(-1)^{(p+1)/2}$, because $\frac{p-3}{2}$ and $\frac{p+1}{2}$ differ by $2$.

>[!ejercicio] Exercise
> Prove that if $p \equiv 3 \pmod 4$ and $a$ is a residue, then $x=a^{(p+1)/4}$ satisfies $x^2 \equiv a$.
>>[!demostracion]- Solution
>> $x^2=a^{(p+1)/2}=a·a^{(p-1)/2} \equiv a·1=a$, by Euler's criterion. The exponent $\frac{p+1}{4}$ is an integer because $p \equiv 3 \pmod 4$. It is an explicit formula for the square root modulo $p$ in that case.
