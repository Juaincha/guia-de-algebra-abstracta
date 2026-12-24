---
description: "Wedderburn's theorem: every finite division ring is commutative, and therefore a finite field. Witt's proof combines the class equation of the group of units with cyclotomic polynomials."
---
The quaternions show that there are division rings that are not fields. But $\mathbb{H}$ is infinite, and it is natural to ask whether there is a finite one. Wedderburn's theorem, from 1905, says no: in a finite division ring, multiplication is automatically commutative. It is a surprising result, because finiteness is a condition about size, and it does not seem to have anything to do with the order in which we multiply.

The proof we see, due to Witt, counts the elements of the group $D^\times$ with the class equation from [[Class Equation and Center of a Group]], and shows that the count only works out if $D$ is commutative. The tool that makes the count work is cyclotomic polynomials.

## Cyclotomic Polynomials

Recall that the $m$-th roots of unity are the $m$ complex numbers $\zeta_k=e^{2\pi ik/m}$, with $0 \leq k<m$, which satisfy $\zeta^m=1$. Each one has an order in the multiplicative group $\mathbb{C} \setminus \{0\}$, which divides $m$, and it is called **primitive** if its order is exactly $m$.

>[!definicion] Definition
> The **cyclotomic polynomial** $\Phi_m(x)$ is the product of the $x-\zeta$, with $\zeta$ running over the primitive $m$-th roots of unity.

For example, $\Phi_1(x)=x-1$, $\Phi_2(x)=x+1$, $\Phi_4(x)=(x-i)(x+i)=x^2+1$ and $\Phi_3(x)=x^2+x+1$, whose roots are the two cube roots of unity other than $1$.

>[!general] Properties of cyclotomic polynomials
>>[!teorema] Theorem
>> 1. $x^m-1=\prod_{d \mid m}\Phi_d(x)$, with $d$ running over the positive divisors of $m$.
>> 2. Each $\Phi_m(x)$ is monic and has integer coefficients.
>
>>[!demostracion] Proof
>> 1. The roots of $x^m-1$ are the $m$ $m$-th roots of unity, all distinct, so $x^m-1$ is the product of the $x-\zeta$ with $\zeta^m=1$. Each of them has an order $d$ that divides $m$, and then it is a primitive $d$-th root. Conversely, a primitive $d$-th root with $d \mid m$ satisfies $\zeta^m=1$. Grouping the factors according to the order $d$, we get the product of the $\Phi_d$.
>> 2. It is monic because it is a product of monic factors. For the coefficients, we use induction on $m$. $\Phi_1(x)=x-1$. If it holds for all numbers smaller than $m$, let $P(x)=\prod_{d \mid m,\,d<m}\Phi_d(x)$, which is monic with integer coefficients. When dividing $x^m-1$ by $P$, since $P$ is monic, the division algorithm never divides coefficients, so the quotient and the remainder have integer coefficients. By part 1, $x^m-1=\Phi_m(x)P(x)$ with remainder $0$, and by the uniqueness of division with remainder in $\mathbb{C}[x]$, from [[Polynomials over a Field]], the quotient is $\Phi_m$.

What we are going to use is a consequence of part 1. If $d \mid n$ and $d<n$, then
$$
\frac{x^n-1}{x^d-1}=\frac{\prod_{e \mid n}\Phi_e(x)}{\prod_{e \mid d}\Phi_e(x)}=\prod_{e \mid n,\ e \nmid d}\Phi_e(x),
$$
because every divisor of $d$ also divides $n$. Since $n \nmid d$, the factor $\Phi_n(x)$ is in the product on the right, and the other factors have integer coefficients. Evaluating at an integer $q$:

>[!general] A divisibility between integers
>>[!teorema] Theorem
>> Let $q \geq 2$ be an integer and $d<n$ with $d \mid n$. Then the integer $\Phi_n(q)$ divides $q^n-1$ and $\dfrac{q^n-1}{q^d-1}$.
>
>>[!demostracion] Proof
>> By the previous computation, $\dfrac{q^n-1}{q^d-1}=\Phi_n(q)·c$, where $c$ is the product of the other $\Phi_e(q)$, which is an integer. And $q^n-1=\Phi_n(q)·\prod_{e \mid n,\,e<n}\Phi_e(q)$, by part 1.

## Two Lemmas on Finite Division Rings

In what follows, $D$ is a finite division ring, and $Z=Z(D)$ is its center. By the second exercise of [[One-Sided Ideals]], $Z$ is a field, so it is a finite field, with $q \geq 2$ elements.

>[!general] The size of division subrings
>>[!teorema] Theorem
>> Let $E$ be a subring of $D$ that contains $Z$. Then $|E|=q^m$ for some $m \geq 1$. In particular, $|D|=q^n$ for some $n \geq 1$.
>
>>[!demostracion] Proof
>> With the addition of $E$ and multiplication by elements of $Z$, which is done inside $D$, the set $E$ is a vector space over the field $Z$: the vector space axioms are special cases of the associativity and distributivity of $D$. Since $E$ is finite, it has a finite basis $v_1,\dots,v_m$, as in [[Vector Spaces over a Field]], and each element can be written uniquely as $\lambda_1v_1+\cdots+\lambda_mv_m$ with $\lambda_i \in Z$. There are $q$ choices for each $\lambda_i$, so $|E|=q^m$. Since $E \supseteq Z$ and $|Z|=q$, $m \geq 1$.

>[!general] A divisibility between powers
>>[!teorema] Theorem
>> Let $q \geq 2$ and $d,n \geq 1$. If $q^d-1$ divides $q^n-1$, then $d$ divides $n$.
>
>>[!demostracion] Proof
>> We divide $n=sd+t$ with $0 \leq t<d$. Since $x-1$ divides $x^s-1$, with $x=q^d$ we get that $q^d-1$ divides $q^{sd}-1$. Moreover
>> $$
>> q^n-1=q^t(q^{sd}-1)+(q^t-1).
>> $$
>> Since $q^d-1$ divides $q^n-1$ and $q^{sd}-1$, it also divides $q^t-1$. But $0 \leq q^t-1<q^d-1$, so $q^t-1=0$, that is, $t=0$.

## The Theorem

>[!general] Wedderburn's Theorem
>>[!teorema] Theorem
>> Every finite division ring is commutative, and therefore it is a field.
>
>>[!demostracion] Proof
>> Let $D$, $Z$ and $q$ be as before, with $|D|=q^n$. We want to see that $n=1$, because then $D=Z$, which is commutative. Suppose that $n>1$.
>>
>> **The class equation.** We apply the class equation to the group $G=D^\times$, which has $q^n-1$ elements. Its center is $Z^\times=Z \setminus \{0\}$, with $q-1$ elements: an element that commutes with all the elements of $D^\times$ also commutes with $0$. For an $x \in G$ that is not in the center, let $C(x)=\{y \in D \mid xy=yx\}$. It is a subring of $D$ that contains $Z$ and, by the same computation as for the center, the inverse of an element of $C(x)$ other than $0$ is also in $C(x)$. By the first lemma, $|C(x)|=q^d$, and the centralizer of $x$ in $G$ is $C(x) \setminus \{0\}$, with $q^d-1$ elements. Since it is a subgroup of $G$, by [[Cosets and Lagrange's Theorem|Lagrange's theorem]] $q^d-1$ divides $q^n-1$, and by the second lemma $d \mid n$. Moreover $d<n$, because $x$ does not commute with everything, so $C(x) \neq D$. The class of $x$ has $\dfrac{q^n-1}{q^d-1}$ elements, and the class equation becomes
>> $$
>> q^n-1=(q-1)+\sum_{i=1}^k \frac{q^n-1}{q^{d_i}-1}, \qquad d_i \mid n,\ d_i<n.
>> $$
>>
>> **The divisibility.** By the divisibility between integers from the previous section, $\Phi_n(q)$ divides $q^n-1$ and each term of the sum, so it divides the difference, which is $q-1$.
>>
>> **The contradiction.** Since $n>1$, each primitive root $\zeta$ is different from $1$ and lies on the circle of radius $1$, so its real part is less than $1$. The distance from $q$ to $\zeta$ is at least the difference of the real parts:
>> $$
>> |q-\zeta| \geq q-\mathrm{Re}(\zeta)>q-1 \geq 1.
>> $$
>> Multiplying over all the primitive roots, $|\Phi_n(q)|>q-1$. But an integer other than $0$ that divides $q-1 \geq 1$ has absolute value at most $q-1$. This contradiction shows that $n=1$.

The geometric idea at the end is that $\Phi_n(q)$ is the product of the distances from $q$ to several points of the unit circle, all different from $1$, and each of those distances is already greater than the distance $q-1$ from $q$ to the point $1$.

![[anillos-wedderburn-distancias.svg|The circle of radius one with the six sixth roots of unity; the two primitive ones, zeta and its conjugate, in blue, joined to q equal to 2 on the real axis by blue segments; the point 1 in orange, joined to q by a shorter orange segment of length q minus 1|500]]

*The case $n=6$ and $q=2$. The primitive sixth roots of unity are $\zeta=e^{\pi i/3}$ and $\overline{\zeta}$, in blue, and $\Phi_6(2)=|2-\zeta|·|2-\overline{\zeta}|=|2-\zeta|^2$. Each blue segment is longer than the orange segment, which measures $q-1=1$, so $\Phi_6(2)>1$. In numbers, $|2-\zeta|^2=\left(2-\frac{1}{2}\right)^2+\left(\frac{\sqrt{3}}{2}\right)^2=3$, which matches $\Phi_6(2)=2^2-2+1$ from the first exercise, and $3$ does not divide $q-1=1$.*

Combined with [[Finite Fields]], the theorem says that the finite division rings are exactly the fields $\mathbb{F}_{p^n}$. That is why there are no "finite quaternions": if we try to copy the construction of $\mathbb{H}$ with coefficients in $\mathbb{Z}_p$, the result always has zero divisors.

## Exercises

>[!ejercicio] Exercise
> Compute $\Phi_6(x)$ using that $x^6-1=\Phi_1\Phi_2\Phi_3\Phi_6$, and check that $\Phi_6(2)$ divides $\dfrac{2^6-1}{2^2-1}$ and $\dfrac{2^6-1}{2^3-1}$.
>>[!demostracion]- Solution
>> $\Phi_1\Phi_2\Phi_3=(x-1)(x+1)(x^2+x+1)=(x^2-1)(x^2+x+1)=x^4+x^3-x-1$. Dividing, $x^6-1=(x^4+x^3-x-1)(x^2-x+1)$, so $\Phi_6(x)=x^2-x+1$. So $\Phi_6(2)=3$, which divides $63/3=21$ and $63/7=9$.

>[!ejercicio] Exercise
> Prove that every finite ring without zero divisors, with $1 \neq 0$, is a field.
>>[!demostracion]- Solution
>> Let $a \neq 0$. The function $r \mapsto ra$ is injective, because if $ra=sa$ then $(r-s)a=0$ and, since there are no zero divisors, $r=s$. Since the ring is finite, it is bijective, so there exists $b$ with $ba=1$. So every element other than $0$ has a left inverse, and the argument of the theorem **division rings and left ideals**, from [[One-Sided Ideals]], shows that it is also a right inverse. So the ring is a finite division ring, and by Wedderburn's theorem it is a field.

>[!ejercicio] Exercise
> The quaternions $\mathbb{H}$ form a division ring that is not commutative, and their center is $\mathbb{R}$. At what step does the proof of Wedderburn's theorem fail for $\mathbb{H}$?
>>[!demostracion]- Solution
>> It fails from the very beginning: the class equation counts the elements of a finite group, and $\mathbb{H}^\times$ is infinite. Nor does $|D|=q^n$ make sense, because $\mathbb{H}$ is a vector space of dimension $4$ over its center $\mathbb{R}$, which is infinite. The whole proof is a count of elements, and that is why it needs finiteness.
