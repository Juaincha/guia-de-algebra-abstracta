---
description: "Divisible abelian groups, such as Q, Q/Z and the Prüfer group, which over the integers are the injective ones; their quotients; and the proof that every abelian group lives inside a divisible group."
---
An abelian group $D$ is **divisible** if for every $x \in D$ and every integer $n \geq 1$ there is $y \in D$ with $ny=x$: in $D$ we can always "divide by $n$", although the result need not be unique. In [[Injective Modules]] we saw that, over $\mathbb{Z}$, divisible is the same as injective. This article studies the examples, which have a very concrete form.

## Examples

- **$\mathbb{Q}$ is divisible.** Given $x$ and $n$, it is enough to take $y=\frac{x}{n}$. The same holds for $\mathbb{R}$ and for every vector space over $\mathbb{Q}$.
- **$\mathbb{Z}$ is not divisible.** There is no integer $y$ with $2y=1$.
- **No finite group other than $0$ is divisible.** If $|G|=n$, then $ny=0$ for every $y$, by [[Cosets and Lagrange's Theorem|Lagrange's theorem]], and an $x \neq 0$ is not $n$ times anything.

The most important example is $\mathbb{Q}/\mathbb{Z}$, the group of rational numbers in which two numbers are equal if they differ by an integer. Each class has a unique representative in $[0,1)$, and adding means adding and dropping the integer part, so it can be drawn as a circle, like a clock on which a full turn is worth $1$.

![[homologica-q-sobre-z.svg|Two circles. The one on the left, Q over Z, has 0 on the right and colored points at one half, at the thirds, at the quarters and at the sixths. The one on the right, Z of 2 infinity, has 0 on the right and points at one half, at the quarters, at the eighths and at the sixteenths|520]]

*On the left, some elements of $\mathbb{Q}/\mathbb{Z}$: those of order $2$ in turquoise, $3$ in orange, $4$ in blue and $6$ in gray. On the right, the elements of order $2$, $4$, $8$ and $16$ of the Prüfer group, whose orders are all powers of $2$.*

In $\mathbb{Q}/\mathbb{Z}$ every element has finite order: the class of $\frac{a}{n}$ satisfies $n·\frac{a}{n}=a \equiv 0$. And for each $n$, the elements with $ny=0$ are the classes of $0,\frac{1}{n},\dots,\frac{n-1}{n}$, which form a copy of $\mathbb{Z}_n$. So $\mathbb{Q}/\mathbb{Z}$ contains a copy of every finite cyclic group.

>[!general] Quotients of divisible groups are divisible
>>[!teorema] Theorem
>> If $D$ is divisible and $K$ is a subgroup of $D$, then $D/K$ is divisible.
>
>>[!demostracion] Proof
>> Let $x+K \in D/K$ and $n \geq 1$. Since $D$ is divisible, there is $y \in D$ with $ny=x$, and then $n(y+K)=ny+K=x+K$.

In particular $\mathbb{Q}/\mathbb{Z}$ is divisible, since it is a quotient of $\mathbb{Q}$. This can also be seen on the circle: dividing a point by $n$ means taking a point that, after $n$ steps of its own size, lands on the original one, and there are always $n$ choices.

**The Prüfer group.** Let $p$ be a prime, and let $\mathbb{Z}(p^\infty)$ be the subgroup of $\mathbb{Q}/\mathbb{Z}$ formed by the classes of the fractions $\frac{a}{p^k}$, with $a \in \mathbb{Z}$ and $k \geq 0$. It is divisible, although it is not enough that $\mathbb{Q}/\mathbb{Z}$ is: we have to find the "division" inside $\mathbb{Z}(p^\infty)$. Let $x$ be the class of $\frac{a}{p^k}$.
- **Dividing by $p$.** The class of $\frac{a}{p^{k+1}}$ is in $\mathbb{Z}(p^\infty)$ and $p·\frac{a}{p^{k+1}}=\frac{a}{p^k}$.
- **Dividing by an $m$ coprime to $p$.** Since $\gcd(m,p^k)=1$, there is an integer $u$ with $mu \equiv 1 \pmod{p^k}$, say $mu=1+tp^k$. Let $y$ be the class of $\frac{ua}{p^k}$. Then $my$ is the class of $\frac{mua}{p^k}=\frac{a}{p^k}+ta$, and since $ta$ is an integer, $my=x$.
- **Dividing by any $n$.** Write $n=p^jm$ with $m$ coprime to $p$, and divide $j$ times by $p$ and once by $m$.

For example, with $p=2$, to divide the class of $\frac{1}{4}$ by $3$ we take $u=3$, because $3·3=9 \equiv 1 \pmod 4$, and the class of $\frac{3}{4}$ satisfies $3·\frac{3}{4}=\frac{9}{4}=\frac{1}{4}+2$. Its subgroups are very simple: the elements with $p^ky=0$ form a copy of $\mathbb{Z}_{p^k}$, and these copies sit one inside the other, $\mathbb{Z}_p \subseteq \mathbb{Z}_{p^2} \subseteq \mathbb{Z}_{p^3} \subseteq \cdots$.

A theorem that we do not prove here says that every divisible group is a direct sum of copies of $\mathbb{Q}$ and of Prüfer groups $\mathbb{Z}(p^\infty)$, in the same way that the theorem in [[Finitely Generated Abelian Groups]] describes the finitely generated groups with copies of $\mathbb{Z}$ and of $\mathbb{Z}_{p^k}$.

## Every group lives inside a divisible one

For projectives, every module is a quotient of a free module, which is projective. For injectives the arrows-reversed version holds: every module sits inside an injective one. Over $\mathbb{Z}$ the proof is short.

>[!general] Embedding in a divisible group
>>[!teorema] Theorem
>> Every abelian group $G$ is isomorphic to a subgroup of a divisible group, and therefore of an injective group.
>
>>[!demostracion] Proof
>> Let $F$ be the free abelian group with a basis $\{e_g\}$ indexed by the elements of $G$. The homomorphism $F \to G$ that sends $e_g$ to $g$ is surjective, so $G \cong F/K$ for some subgroup $K$. Now let $V$ be the vector space over $\mathbb{Q}$ with basis $\{e_g\}$, made up of the finite combinations with rational coefficients. Then $F \subseteq V$, because integer combinations are also rational ones, and $V$ is divisible, because dividing $v$ by $n$ is multiplying it by the scalar $\frac{1}{n}$. Since $K \subseteq F \subseteq V$, the function $F/K \to V/K$, $x+K \mapsto x+K$, is a homomorphism, and it is injective: if $x \in F$ satisfies $x+K=0$ in $V/K$, then $x \in K$, so $x+K=0$ in $F/K$. So
>> $$
>> G \cong F/K \subseteq V/K,
>> $$
>> and $V/K$ is divisible, being a quotient of a divisible group.

Combining this with the second exercise of [[Injective Modules]]: since every group $G$ lives inside an injective $I$, there is an exact sequence $0 \to G \to I \to I/G \to 0$, and since $I/G$ is also divisible, we can keep going. This is how **injective resolutions** are built, the arrows-reversed version of [[Projective Resolutions]], and $\mathrm{Ext}$ can also be computed with them.

## Exercises

>[!ejercicio] Exercise
> Prove that division in $\mathbb{Q}/\mathbb{Z}$ is not unique: find all $y$ with $3y=\frac{1}{2}$.
>>[!demostracion]- Solution
>> If $3y \equiv \frac{1}{2} \pmod 1$, then $3y=\frac{1}{2}+k$ with $k$ an integer, so $y=\frac{1}{6}+\frac{k}{3}$. Modulo $1$ there are three options: $y=\frac{1}{6}$, $\frac{1}{2}$ and $\frac{5}{6}$. Checking, $3·\frac{5}{6}=\frac{5}{2} \equiv \frac{1}{2}$.

>[!ejercicio] Exercise
> Prove that $\mathbb{Q}$ has no subgroups of finite index other than $\mathbb{Q}$.
>>[!demostracion]- Solution
>> If $H$ is a subgroup with finite index $[\mathbb{Q}:H]=n$, then $\mathbb{Q}/H$ is a finite group of order $n$, and it is divisible, being a quotient of $\mathbb{Q}$. But the only finite divisible group is $0$, so $\mathbb{Q}/H=0$ and $H=\mathbb{Q}$.

>[!ejercicio] Exercise
> Find a divisible group that contains a copy of $\mathbb{Z}_6$ and one that contains a copy of $\mathbb{Z}$.
>>[!demostracion]- Solution
>> The classes of $0,\frac{1}{6},\dots,\frac{5}{6}$ in $\mathbb{Q}/\mathbb{Z}$ form a copy of $\mathbb{Z}_6$. And $\mathbb{Z} \subseteq \mathbb{Q}$, which is divisible.
