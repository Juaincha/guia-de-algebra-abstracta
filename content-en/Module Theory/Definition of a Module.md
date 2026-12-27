---
description: "The definition of a module over a ring, which generalizes vector spaces by replacing the field of scalars with a ring, and the main examples: vector spaces, abelian groups as Z-modules, R^n, ideals and the quotients R/I."
---
A vector space is an abelian group in which we can multiply by scalars from a field. A module is the same thing, but with the scalars in a ring. The generalization seems small, but it brings together in a single concept vector spaces, abelian groups and ideals, and it lets us prove results about all of them at once. The central application is a structure theorem that gives, at the same time, the classification of finitely generated abelian groups and the canonical forms of matrices.

## Rings

Recall, from [[Definition of a Ring]], that a **commutative ring** is a set $R$ with an addition and a multiplication such that $(R,+)$ is an abelian group, the multiplication is associative, commutative and has an identity $1$, and the distributive law $a(b+c)=ab+ac$ holds. The examples we will use most are $\mathbb{Z}$, fields such as $\mathbb{Q}$, $\mathbb{R}$ and $\mathbb{Z}_p$, and the polynomials $K[x]$ with coefficients in a field $K$. Throughout the section, $R$ is a commutative ring.

## Definition

>[!definicion] Definition
> A **module** over $R$, or **$R$-module**, is an abelian group $(M,+)$ together with a scalar multiplication $R \times M \to M$, $(r,m) \mapsto rm$, such that, for all $r,s \in R$ and $m,n \in M$:
> 1. $r(m+n)=rm+rn$.
> 2. $(r+s)m=rm+sm$.
> 3. $(rs)m=r(sm)$.
> 4. $1m=m$.

These are exactly the axioms of [[Vector Spaces over a Field]], with $R$ in place of a field. Just as there, $0m=0$, $r0=0$ and $(-1)m=-m$: for example, $0m=(0+0)m=0m+0m$, and subtracting $0m$ gives $0m=0$.

## Examples

**Vector spaces.** If $R=K$ is a field, a $K$-module is exactly a vector space over $K$.

**Abelian groups.** Every abelian group $(A,+)$ is a $\mathbb{Z}$-module, in exactly one way: for $n \in \mathbb{N}$, $na=a+\cdots+a$ with $n$ summands, $0a=0$ and $(-n)a=-(na)$, as in the additive notation of [[Additive Group of Integers mod n]]. The axioms are the laws of exponents written in additive notation. And there is no other way, because axiom 4 forces $1a=a$, and axioms 2 and 3 determine $na$ for every integer $n$. So **$\mathbb{Z}$-modules are the same thing as abelian groups**, and everything we prove about modules holds for them.

**$R^n$.** The lists $(r_1,\dots,r_n)$ with $r_i \in R$, with componentwise addition and scalar multiplication, form an $R$-module. In particular, $R$ itself is an $R$-module, multiplying on the left.

**Ideals.** An **ideal** of $R$ is a subset $I \subseteq R$ that is a subgroup of $(R,+)$ and satisfies $ra \in I$ for all $r \in R$ and $a \in I$, as in [[Subrings and Ideals]]. That condition says precisely that $I$ is closed under scalar multiplication, so every ideal is an $R$-module. For example, $n\mathbb{Z}$ is a $\mathbb{Z}$-module.

**Quotients of $R$.** If $I$ is an ideal, the quotient group $R/I$, made up of the classes $a+I$, is an $R$-module with $r(a+I)=ra+I$. It is well defined: if $a+I=a'+I$, then $a-a' \in I$, and $ra-ra'=r(a-a') \in I$. For example, $\mathbb{Z}_n=\mathbb{Z}/n\mathbb{Z}$ is a $\mathbb{Z}$-module, which is simply the group $\mathbb{Z}_n$.

**A vector space with an operator.** Let $V$ be a vector space over $K$ and let $T: V \to V$ be a linear map. Defining $f·v=f(T)(v)$ for $f \in K[x]$, that is, $(c_0+c_1x+\cdots+c_kx^k)·v=c_0v+c_1T(v)+\cdots+c_kT^k(v)$, the space $V$ becomes a $K[x]$-module. The variable $x$ acts as $T$. For example, with $V=\mathbb{R}^2$ and $T(a,b)=(2a,3b)$, we have $x·(1,1)=T(1,1)=(2,3)$ and

$$
(x^2-1)·(1,1)=T^2(1,1)-(1,1)=(4,9)-(1,1)=(3,8).
$$

It is strange at first sight for a polynomial to multiply a vector, but it is nothing more than a compact way of writing combinations of $v$, $T(v)$, $T^2(v)$, etc. This example is the one that connects modules with matrices, in [[Matrices and Canonical Forms]].

![[modulos-operador-en-el-plano.svg|A plane with a grid and four arrows from the origin: in blue v equal to 1 1, in green x times v equal to 2 3, in orange x squared times v equal to 4 9, and in purple x squared minus 1 times v equal to 3 8; a dotted gray arrow representing minus v goes from the orange tip to the purple tip|380]]

*With $T(a,b)=(2a,3b)$, multiplying by $x$ means applying $T$: from $v=(1,1)$, in blue, we go to $x\cdot v=(2,3)$, in green, and to $x^2\cdot v=(4,9)$, in orange. Subtracting $v$, the dotted gray arrow, we reach $(x^2-1)\cdot v=(3,8)$, in purple.*

This example also shows that a module is not just a group: it is a group **together with** a way of multiplying by scalars, and the same group can be a module in several ways. The space $\mathbb{R}^2$ with $T=\mathrm{id}$ and with $T(a,b)=(2a,3b)$ gives two different $\mathbb{R}[x]$-modules on the same group. In the first, $x·v=v$ for every $v$, and the polynomial $x-1$ kills the whole module. In the second, $(x-1)·(1,1)=(2,3)-(1,1)=(1,2) \neq 0$, and what kills the whole module is $(x-2)(x-3)$: $(x-2)(x-3)·(a,b)=(T-2)(T-3)(a,b)=(T-2)(-a,0)=(0,0)$. So all the information about $T$ is stored in how $x$ acts, and studying the operator is the same as studying its $K[x]$-module.

## What changes compared to vector spaces

In a vector space, if $\lambda v=0$ with $\lambda \neq 0$, then $v=0$, because we can multiply by $\lambda^{-1}$. In a module this fails: in the $\mathbb{Z}$-module $\mathbb{Z}_6$, we have $3·[2]=[6]=[0]$, with $3 \neq 0$ and $[2] \neq [0]$.

>[!definicion] Definition
> An element $m \in M$ is a **torsion** element if $rm=0$ for some $r \in R$ other than $0$. The module is **torsion-free** if its only torsion element is $0$, and it is a **torsion** module if all its elements are torsion elements.

For example, $\mathbb{Z}^n$ is torsion-free, and every finite abelian group is torsion as a $\mathbb{Z}$-module, because, since **the order of an element divides the order of the group** from [[Cosets and Lagrange's Theorem]], $|A|·a=0$ for every $a$. Torsion is what distinguishes modules from vector spaces, and the structure theorem will say that, over good rings, a module is a free part plus a torsion part.

## Exercises

>[!ejercicio] Exercise
> Prove that in an $R$-module, $r(-m)=-(rm)$ and $(-r)m=-(rm)$.
>>[!demostracion]- Solution
>> By axiom 1, $rm+r(-m)=r(m+(-m))=r0=0$, so $r(-m)$ is the additive inverse of $rm$. By axiom 2, $rm+(-r)m=(r+(-r))m=0m=0$, so $(-r)m=-(rm)$.

>[!ejercicio] Exercise
> Prove that if $R$ is an integral domain, the torsion elements of an $R$-module $M$ form a subgroup.
>>[!demostracion]- Solution
>> $0$ is a torsion element, because $1·0=0$. If $rm=0$ and $sn=0$ with $r,s \neq 0$, then $rs \neq 0$, because $R$ has no zero divisors, and $rs(m-n)=s(rm)-r(sn)=0$. Hence $m-n$ is a torsion element, and by the **one-step test** from [[Subgroups]], the torsion elements form a subgroup.

>[!ejercicio] Exercise
> Let $V=\mathbb{R}^2$ with $T(a,b)=(-b,a)$, the rotation by $90^\circ$. Compute $(x^2+1)·v$ in the $\mathbb{R}[x]$-module defined by $T$.
>>[!demostracion]- Solution
>> $(x^2+1)·v=T(T(v))+v$. Since $T(T(a,b))=T(-b,a)=(-a,-b)$, we have $(x^2+1)·(a,b)=(0,0)$. So every vector is a torsion element: the polynomial $x^2+1$ annihilates the whole module, because rotating twice by $90^\circ$ is multiplying by $-1$.
