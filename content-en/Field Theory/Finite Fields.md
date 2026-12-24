---
description: "Finite fields, why every finite field has p^n elements, how they are built from an irreducible polynomial, the examples with 4, 8 and 9 elements, and why their nonzero elements form a cyclic group."
---
The fields $\mathbb{Z}_p$ from [[Definition of a Field]] are finite, but they are not the only ones: in [[Irreducible Polynomials]], from the ring section, we built a field with $4$ elements, which is not $\mathbb{Z}_4$. In this article we see what sizes a finite field can have, how they are built, and that their multiplicative group is always cyclic. Finite fields are used in cryptography and in error-correcting codes, such as those of QR codes.

## The size

>[!general] Every finite field has p^n elements
>>[!teorema] Theorem
>> If $K$ is a finite field, then $|K|=p^n$, where $p=\mathrm{char}(K)$ is prime and $n=[K:\mathbb{Z}_p] \geq 1$.
>
>>[!demostracion] Proof
>> By **finite fields have prime characteristic**, from [[Characteristic and Prime Field]], $\mathrm{char}(K)=p$ is prime, and $K$ contains a copy of $\mathbb{Z}_p$, its prime field. So $K$ is an extension of $\mathbb{Z}_p$, and therefore a vector space over $\mathbb{Z}_p$. Since $K$ is finite, its elements span it, and by **from a spanning list we get a basis**, from [[Vector Spaces over a Field]], it has a finite basis with $n$ elements. By the **size of a finite extension**, from [[Extensions and Degree]], $|K|=p^n$.

So there are no fields with $6$, $10$ or $12$ elements. The possible sizes are $2,3,4,5,7,8,9,11,13,16,\dots$

## How they are built

In [[Algebraic Elements and Minimal Polynomial]] we computed inside a field $K(\alpha)$ using the rule $m(\alpha)=0$. To build a finite field we do not have a large field to live in, but we can use that same rule as a definition.

>[!general] Field of an irreducible polynomial
>>[!teorema] Theorem
>> Let $m \in K[x]$ be irreducible of degree $n$. Let $L$ be the set of polynomials of $K[x]$ of degree less than $n$, together with $0$, with the usual addition and with the product defined as the remainder of dividing the usual product by $m$. Then $L$ is a field, the class $\alpha$ of the polynomial $x$ satisfies $m(\alpha)=0$, and $[L:K]=n$, with basis $1,\alpha,\dots,\alpha^{n-1}$.
>
>>[!demostracion] Proof
>> Addition and multiplication are closed in $L$ by **division with remainder** from [[Polynomials over a Field]], and the product is well defined because the remainder is unique, by the **uniqueness of the quotient and remainder**. The group axioms for addition and distributivity hold because they hold for polynomials and taking remainders respects sums and products: the remainder of $f+g$ is the sum of the remainders, and the remainder of $f·g$ is the remainder of the product of the remainders, because $f=q·m+r$ and $g=q'·m+r'$ give $f·g=(\dots)·m+r·r'$. For the same reason, the product of $L$ is associative and commutative, with identity $1$. The inverse is what remains: if $g \in L$ is not $0$, since $\deg g<n$, $m$ does not divide $g$, and by **the combination that gives one**, $u·g+v·m=1$. Taking remainders, the remainder of $u$ is an inverse of $g$ in $L$. Finally, $\alpha^n$ is the remainder of $x^n$, and $m(\alpha)$ is the remainder of dividing $m$ by $m$, which is $0$. The polynomials of degree less than $n$ are the combinations of $1,x,\dots,x^{n-1}$, in a unique way, so $1,\alpha,\dots,\alpha^{n-1}$ is a basis.

In the language of the ring section, $L$ is the quotient $K[x]/\langle m \rangle$, which is a field because $\langle m \rangle$ is a maximal ideal, as seen in [[Principal Ideal Domains]]. With $K=\mathbb{R}$ and $m=x^2+1$, the construction gives $\mathbb{C}$. With $K=\mathbb{Z}_p$ and $m$ of degree $n$, it gives a field with $p^n$ elements.

## Examples

**The field with 4 elements.** $x^2+x+1$ has no roots in $\mathbb{Z}_2$, so, by the **root criterion**, it is irreducible. The field $\mathbb{F}_4=\{0,1,\alpha,\alpha+1\}$ is computed with $\alpha^2=\alpha+1$, as in [[Irreducible Polynomials]].

Let us see how to compute in $\mathbb{F}_4$ following the definition in the theorem: to multiply $\alpha·(\alpha+1)$, we multiply the polynomials, $x·(x+1)=x^2+x$, and take the remainder of dividing by $m=x^2+x+1$, which is $x^2+x-(x^2+x+1)=-1=1$. So $\alpha(\alpha+1)=1$. The rule $\alpha^2=\alpha+1$ is a shortcut for the same thing: replacing $\alpha^2$ by $\alpha+1$ every time it appears amounts to subtracting multiples of $m(\alpha)=0$. The complete multiplication table of the elements other than $0$ is

| $·$ | $1$ | $\alpha$ | $\alpha+1$ |
| --- | --- | --- | --- |
| $1$ | $1$ | $\alpha$ | $\alpha+1$ |
| $\alpha$ | $\alpha$ | $\alpha+1$ | $1$ |
| $\alpha+1$ | $\alpha+1$ | $1$ | $\alpha$ |

and $1$ appears in every row, so every element other than $0$ has an inverse, as the theorem says.

**The field with 8 elements.** $x^3+x+1$ is irreducible in $\mathbb{Z}_2[x]$, as we saw in an exercise of [[Polynomials over a Field]]. The field $\mathbb{F}_8$ has the elements $c_0+c_1\alpha+c_2\alpha^2$ with $c_i \in \mathbb{Z}_2$, and it is computed with $\alpha^3=\alpha+1$. For example, $\alpha·(\alpha^2+1)=\alpha^3+\alpha=2\alpha+1=1$, so $\alpha^{-1}=\alpha^2+1$.

**The field with 9 elements.** $x^2+1$ has no roots in $\mathbb{Z}_3$, because $0+1=1$, $1+1=2$ and $4+1=5 \equiv 2$, so it is irreducible. The field $\mathbb{F}_9$ has the elements $a+bi$ with $a,b \in \mathbb{Z}_3$ and the rule $i^2=-1$: they are "the complex numbers modulo $3$".

## The multiplicative group is cyclic

In $\mathbb{F}_9$, let us compute the powers of $g=1+i$, remembering that $-1=2$ in $\mathbb{Z}_3$:

$$
g^2=1+2i+i^2=2i, \quad g^3=2i+2i^2=1+2i, \quad g^4=(2i)^2=-4=2,
$$

and then $g^5=2g=2+2i$, $g^6=2g^2=i$, $g^7=2g^3=2+i$ and $g^8=2·2=1$. The eight powers run through all the elements other than $0$, so $\mathbb{F}_9 \setminus \{0\}$ is a cyclic group generated by $1+i$. This is no coincidence.

![[cuerpos-f9-ciclico.svg|Eight nodes on a circle with the nonzero elements of the field with nine elements, in the order 1, 1 plus i, 2i, 1 plus 2i, 2, 2 plus 2i, i, 2 plus i, joined by arrows that multiply by 1 plus i|440]]

*Multiplying by $1+i$ runs through the eight elements of $\mathbb{F}_9$ other than $0$ before returning to $1$.*

The idea of the proof can be seen in a small case. An abelian group of order $4$ is $\mathbb{Z}_4$ or $\mathbb{Z}_2 \times \mathbb{Z}_2$. In $\mathbb{Z}_2 \times \mathbb{Z}_2$ all four elements satisfy $2a=0$; written multiplicatively, they would be four elements with $a^2=1$. But in a field, $a^2=1$ means that $a$ is a root of $x^2-1$, which has at most two roots, $1$ and $-1$. So the multiplicative group of $\mathbb{F}_5$ cannot be $\mathbb{Z}_2 \times \mathbb{Z}_2$, and it has to be cyclic. The general proof does the same with each prime: a polynomial has no more roots than its degree, and that prevents the group from splitting into two copies of the same prime.

>[!general] The multiplicative group of a finite field is cyclic
>>[!teorema] Theorem
>> If $K$ is a finite field, the group $(K \setminus \{0\},·)$ is cyclic.
>
>>[!demostracion] Proof
>> Let $G=K \setminus \{0\}$, which is a finite abelian group. By the **fundamental theorem of finite abelian groups**, from [[Finite Abelian Groups]], $G \cong \mathbb{Z}_{p_1^{n_1}} \times \cdots \times \mathbb{Z}_{p_s^{n_s}}$ with the $p_i$ prime. Suppose two of those primes were equal, say $p_1=p_2=r$. Each of those two factors has a cyclic subgroup of order $r$, because in $\mathbb{Z}_{r^k}$ the element $r^{k-1}$ has order $r$, and the product of those two subgroups gives $r^2$ elements of $G$ whose order divides $r$, that is, $r^2$ elements $a \in K$ with $a^r=1$. But those elements are roots of the polynomial $x^r-1$, which by the **number of roots** from [[Polynomials over a Field]] has at most $r$ roots, and $r^2>r$. So the primes $p_i$ are distinct, and applying **product of cyclic groups**, from [[Direct Product of Groups]], several times, the product is cyclic. Therefore $G$ is cyclic.

A generator of $K \setminus \{0\}$ is called a **primitive element**. In $\mathbb{F}_9$, $1+i$ is primitive, but $i$ is not, because $i^4=1$. In $\mathbb{F}_8$, since the group has order $7$, which is prime, every element other than $0$ and $1$ is primitive, by **groups of prime order** from [[Cosets and Lagrange's Theorem]].

For each prime $p$ and each $n \geq 1$ there is a field with $p^n$ elements, and two fields with the same number of elements are isomorphic. We prove this in [[Existence and Uniqueness of Finite Fields]]. That is why we speak of *the* field $\mathbb{F}_{p^n}$.

## Exercises

>[!ejercicio] Exercise
> Prove that in a field with $q$ elements, every $a$ satisfies $a^q=a$.
>>[!demostracion]- Solution
>> If $a=0$, it is clear. If $a \neq 0$, by the third exercise of [[Definition of a Field]], $a^{q-1}=1$, and multiplying by $a$, $a^q=a$. So the $q$ elements of $K$ are roots of the polynomial $x^q-x$.

>[!ejercicio] Exercise
> In $\mathbb{F}_8$, with $\alpha^3=\alpha+1$, compute the powers $\alpha^1,\dots,\alpha^7$ and check that they run through the seven elements other than $0$.
>>[!demostracion]- Solution
>> $\alpha^3=\alpha+1$, $\alpha^4=\alpha^2+\alpha$, $\alpha^5=\alpha^3+\alpha^2=\alpha^2+\alpha+1$, $\alpha^6=\alpha^3+\alpha^2+\alpha=\alpha^2+2\alpha+1=\alpha^2+1$, and $\alpha^7=\alpha^3+\alpha=2\alpha+1=1$. The powers $1,\alpha,\alpha^2,\alpha+1,\alpha^2+\alpha,\alpha^2+\alpha+1,\alpha^2+1$ are the seven elements other than $0$.

>[!ejercicio] Exercise
> Prove that if $K$ is a field with $p^n$ elements and $F$ is a subfield of $K$, then $|F|=p^d$ with $d \mid n$.
>>[!demostracion]- Solution
>> $F$ is finite and has the same characteristic as $K$, by an exercise of [[Characteristic and Prime Field]], so it contains the same $\mathbb{Z}_p$, and by **every finite field has p^n elements**, $|F|=p^d$ with $d=[F:\mathbb{Z}_p]$. By the **tower law**, $n=[K:\mathbb{Z}_p]=[K:F]·d$, so $d \mid n$. For example, $\mathbb{F}_8$ does not contain $\mathbb{F}_4$, because $2 \nmid 3$.
