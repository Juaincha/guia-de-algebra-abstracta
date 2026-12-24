---
description: "The quadratic fields Q(√d), their conjugation, the norm and the trace, and the computation of their ring of integers: Z[√d] if d ≡ 2 or 3 modulo 4, and Z[(1+√d)/2] if d ≡ 1 modulo 4."
---
The simplest examples of number fields are those of degree $2$ over $\mathbb{Q}$. In them everything can be computed by hand, and even so all the phenomena of the theory show up: rings of integers that are not the ones we expect, infinitely many units, and factorizations that are not unique.

## The fields

Let $d \neq 0,1$ be a **squarefree** integer: no square of a prime divides it. For example, $d=-1,2,-5$, but not $d=8$, because $\sqrt{8}=2\sqrt{2}$ gives the same field as $d=2$. The **quadratic field** is

$$
\mathbb{Q}(\sqrt{d})=\{a+b\sqrt{d} \mid a,b \in \mathbb{Q}\},
$$

where, if $d<0$, $\sqrt{d}=\sqrt{|d|}\,i$. By [[Extensions and Degree]], it has degree $2$ over $\mathbb{Q}$, with basis $1,\sqrt{d}$, because $\sqrt{d} \notin \mathbb{Q}$. If $d<0$ it is called **imaginary**, and if $d>0$, **real**.

**Conjugation** $\sigma(a+b\sqrt{d})=a-b\sqrt{d}$ is an automorphism of $\mathbb{Q}(\sqrt{d})$, by [[Field Automorphisms]]: it respects sums, and it respects products because $\sqrt{d}$ and $-\sqrt{d}$ have the same square. We write $\bar{\alpha}=\sigma(\alpha)$; if $d<0$, it is complex conjugation.

>[!definicion] Definition
> For $\alpha=a+b\sqrt{d}$, the **norm** and the **trace** are
>
> $$
> N(\alpha)=\alpha\bar{\alpha}=a^2-db^2, \qquad T(\alpha)=\alpha+\bar{\alpha}=2a.
> $$

Both are rational, and since $\sigma$ is an automorphism, the norm is **multiplicative**: $N(\alpha\beta)=\alpha\beta\bar{\alpha}\bar{\beta}=N(\alpha)N(\beta)$. Moreover, $\alpha$ is a root of $(x-\alpha)(x-\bar{\alpha})=x^2-T(\alpha)x+N(\alpha)$, which has rational coefficients.

## The ring of integers

>[!general] Integers and the norm
>>[!teorema] Theorem
>> Let $\alpha \in \mathbb{Q}(\sqrt{d})$. Then $\alpha$ is an algebraic integer if and only if $T(\alpha) \in \mathbb{Z}$ and $N(\alpha) \in \mathbb{Z}$.
>
>>[!demostracion] Proof
>> If the trace and the norm are integers, $\alpha$ is a root of the monic polynomial $x^2-T(\alpha)x+N(\alpha)$ with integer coefficients. Conversely, if $\alpha$ is a root of a monic polynomial $f \in \mathbb{Z}[x]$, then so is $\bar{\alpha}$, because $f(\bar{\alpha})=\sigma(f(\alpha))=0$. Hence $\bar{\alpha}$ is an algebraic integer, and since **the algebraic integers form a ring**, $T(\alpha)=\alpha+\bar{\alpha}$ and $N(\alpha)=\alpha\bar{\alpha}$ are rational algebraic integers. Since **rational algebraic integers are integers**, they lie in $\mathbb{Z}$.

We might expect the integers of $\mathbb{Q}(\sqrt{d})$ to be the $a+b\sqrt{d}$ with $a,b$ integers, but sometimes there are more. The golden ratio $\varphi=\frac{1+\sqrt{5}}{2}$ has trace $1$ and norm $\frac{1-5}{4}=-1$, both integers, so it is an algebraic integer even though it has a $2$ in the denominator. On the other hand, $\frac{1+\sqrt{3}}{2}$ has norm $\frac{1-3}{4}=-\frac{1}{2}$, and it is not one. The difference lies in the remainder of $d$ on division by $4$: $5 \equiv 1$ and $3 \equiv 3 \pmod 4$. The next theorem shows that this is the only thing that matters.

>[!general] Ring of integers of a quadratic field
>>[!teorema] Theorem
>> Let $\mathcal{O}$ be the ring of integers of $\mathbb{Q}(\sqrt{d})$.
>> 1. If $d \equiv 2$ or $d \equiv 3 \pmod 4$, then $\mathcal{O}=\mathbb{Z}[\sqrt{d}]=\{a+b\sqrt{d} \mid a,b \in \mathbb{Z}\}$.
>> 2. If $d \equiv 1 \pmod 4$, then $\mathcal{O}=\mathbb{Z}\left[\frac{1+\sqrt{d}}{2}\right]=\left\{\frac{a+b\sqrt{d}}{2} \mid a,b \in \mathbb{Z},\ a \equiv b \pmod 2\right\}$.
>
>>[!demostracion] Proof
>> Let $\alpha=a+b\sqrt{d}$ with $a,b \in \mathbb{Q}$. By **integers and the norm**, $\alpha \in \mathcal{O}$ if and only if $2a \in \mathbb{Z}$ and $a^2-db^2 \in \mathbb{Z}$. Let us write $a=\frac{A}{2}$ with $A \in \mathbb{Z}$. Then $4(a^2-db^2)=A^2-d(2b)^2$ is an integer, so $d(2b)^2 \in \mathbb{Z}$. Let us see that this forces $2b \in \mathbb{Z}$. Write $2b=\frac{u}{v}$ with $\gcd(u,v)=1$ and $v \geq 1$. That $\frac{du^2}{v^2}$ is an integer says that $v^2 \mid du^2$, and since $v$ has no factors in common with $u$, $v^2 \mid d$. Since $d$ is squarefree, $v=1$. Thus $2b=B \in \mathbb{Z}$. The condition becomes $A^2-dB^2 \equiv 0 \pmod 4$.
>>
>> The squares modulo $4$ are $0$ and $1$, depending on parity.
>> - If $d \equiv 2$ or $3 \pmod 4$: if $B$ is odd, $A^2-dB^2 \equiv A^2-d$, which is $A^2-2$ or $A^2-3$ modulo $4$, and is never $0$. Hence $B$ is even, and then $A^2 \equiv 0$, so $A$ is even. That is, $a,b \in \mathbb{Z}$.
>> - If $d \equiv 1 \pmod 4$: the condition is $A^2 \equiv B^2 \pmod 4$, which holds if and only if $A$ and $B$ have the same parity. These are the $\frac{A+B\sqrt{d}}{2}$ of the statement, which equal $\frac{A-B}{2}+B·\frac{1+\sqrt{d}}{2}$, with $\frac{A-B}{2} \in \mathbb{Z}$.
>>
>> Since $d$ is squarefree, $d \not\equiv 0 \pmod 4$, so the cases cover everything.

**Examples.** $\mathcal{O}_{\mathbb{Q}(i)}=\mathbb{Z}[i]$, the Gaussian integers of [[Gaussian Integers]]. $\mathcal{O}_{\mathbb{Q}(\sqrt{-5})}=\mathbb{Z}[\sqrt{-5}]$, because $-5 \equiv 3 \pmod 4$. On the other hand, $\mathcal{O}_{\mathbb{Q}(\sqrt{-3})}=\mathbb{Z}[\omega]$ with $\omega=\frac{-1+\sqrt{-3}}{2}$, which is bigger than $\mathbb{Z}[\sqrt{-3}]$, and $\mathcal{O}_{\mathbb{Q}(\sqrt{5})}=\mathbb{Z}[\varphi]$, with the golden ratio.

![[numeros-redes-cuadraticas.svg|Two lattices of points in the complex plane: on the left the Gaussian integers forming a grid of squares, and on the right the integers of Q of the square root of minus 3 forming a lattice of equilateral triangles, with the points of Z of the square root of minus 3 drawn larger|560]]

*On the left, $\mathbb{Z}[i]$. On the right, $\mathbb{Z}[\omega]$: the large points form $\mathbb{Z}[\sqrt{-3}]$, which leaves out half of the integers of the field.*

## Why we must take all the integers

It might seem more convenient to always work with $\mathbb{Z}[\sqrt{d}]$ and forget about denominators. The case $d=-3$ shows that this comes at a cost. In $\mathbb{Z}[\sqrt{-3}]$,

$$
4=2·2=(1+\sqrt{-3})(1-\sqrt{-3}).
$$

All three factors have norm $4$, and $\mathbb{Z}[\sqrt{-3}]$ has no elements of norm $2$, because $a^2+3b^2=2$ has no integer solutions. So none of them can be split into two factors that are not units, because the norms of those factors would have to be $2$ and $2$. Moreover, $2$ and $1 \pm \sqrt{-3}$ are not obtained from one another by multiplying by $\pm 1$, which are the only units of $\mathbb{Z}[\sqrt{-3}]$. They are two factorizations of $4$ that have nothing to do with each other.

In $\mathbb{Z}[\omega]$ the problem disappears. The number $\frac{1+\sqrt{-3}}{2}=-\omega^2$ has norm $\frac{1+3}{4}=1$, so it is a unit, and

$$
1+\sqrt{-3}=2·\frac{1+\sqrt{-3}}{2}, \qquad 1-\sqrt{-3}=2·\frac{1-\sqrt{-3}}{2},
$$

with both factors on the right being units. That is, in $\mathbb{Z}[\omega]$, $1+\sqrt{-3}$ and $1-\sqrt{-3}$ are $2$ times a unit, and the two factorizations of $4$ are the same. In fact, $\mathbb{Z}[\omega]$ has unique factorization, as we see in [[Factorization of Ideals]]. The denominators that the theorem adds are not a technical detail: they are the elements that $\mathbb{Z}[\sqrt{-3}]$ was missing for its arithmetic to work.

## Exercises

>[!ejercicio] Exercise
> What is the ring of integers of $\mathbb{Q}(\sqrt{-7})$? Check that $\frac{1+\sqrt{-7}}{2}$ is an algebraic integer.
>>[!demostracion]- Solution
>> $-7 \equiv 1 \pmod 4$, so the ring is $\mathbb{Z}\left[\frac{1+\sqrt{-7}}{2}\right]$. For $\alpha=\frac{1+\sqrt{-7}}{2}$, $T(\alpha)=1$ and $N(\alpha)=\frac{1+7}{4}=2$, so it is a root of $x^2-x+2$.

>[!ejercicio] Exercise
> Prove that the norm of an algebraic integer of $\mathbb{Q}(\sqrt{d})$ is an integer, and that $\alpha \in \mathcal{O}$ is a unit of $\mathcal{O}$ if and only if $N(\alpha)=\pm 1$.
>>[!demostracion]- Solution
>> The first part is **integers and the norm**. If $\alpha\beta=1$ with $\beta \in \mathcal{O}$, then $N(\alpha)N(\beta)=1$ with both integers, so $N(\alpha)=\pm 1$. Conversely, if $\alpha\bar{\alpha}=\pm 1$, then $\alpha·(\pm\bar{\alpha})=1$, and $\pm\bar{\alpha} \in \mathcal{O}$ because it has the same trace, up to sign, and the same norm as $\alpha$.

>[!ejercicio] Exercise
> Prove that $\mathbb{Z}[\sqrt{2}]$ has infinitely many units.
>>[!demostracion]- Solution
>> $N(1+\sqrt{2})=1-2=-1$, so $u=1+\sqrt{2}$ is a unit, and so are all its powers. Since $u>1$, the powers $u,u^2,u^3,\dots$ are distinct real numbers, larger and larger. So, unlike imaginary quadratic fields, real ones can have infinitely many units.
