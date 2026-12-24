---
description: "The module Hom(M,N) of homomorphisms between two modules, the functors Hom(M,-) and Hom(-,N), and the proof that they preserve exactness on the left but not on the right, with the example of Z_2 and the sequence of even numbers."
---
One way to study a module $N$ is to look at all the homomorphisms that arrive at it from a fixed module $M$. These homomorphisms form a module in turn, $\mathrm{Hom}_R(M,N)$. The question of this article is what happens to an exact sequence when we replace each module by its homomorphisms: the answer is that exactness is only partly preserved, and that failure is the starting point of all of homological algebra.

## The module of homomorphisms

>[!definicion] Definition
> Let $M$ and $N$ be two $R$-modules. $\mathrm{Hom}_R(M,N)$ is the set of homomorphisms $M \to N$, with the sum $(\varphi+\psi)(m)=\varphi(m)+\psi(m)$ and the scalars $(r\varphi)(m)=r\varphi(m)$.

The sum of two homomorphisms is a homomorphism, and so is $r\varphi$, because $(r\varphi)(sm)=r\varphi(sm)=rs\varphi(m)=s(r\varphi(m))$. This computation uses that $R$ is commutative, $rs=sr$. The module axioms hold pointwise, because they hold in $N$.

Some examples with $R=\mathbb{Z}$, where the modules are the abelian groups:
- **$\mathrm{Hom}(\mathbb{Z},N) \cong N$.** A homomorphism $\varphi: \mathbb{Z} \to N$ is determined by $\varphi(1)$, because $\varphi(k)=k\varphi(1)$, and any value of $\varphi(1)$ works. The map $\varphi \mapsto \varphi(1)$ is an isomorphism.
- **$\mathrm{Hom}(\mathbb{Z}_n,N) \cong \{x \in N \mid nx=0\}$.** A homomorphism $\varphi: \mathbb{Z}_n \to N$ is also determined by $x=\varphi(1)$, but now $nx=\varphi(n·1)=\varphi(0)=0$. Conversely, if $nx=0$, the map $k \mapsto kx$ is well defined on $\mathbb{Z}_n$, because if $k \equiv k' \pmod n$, then $kx-k'x$ is a multiple of $nx=0$.
- **$\mathrm{Hom}(\mathbb{Z}_2,\mathbb{Z})=0$.** By the previous example, it corresponds to the integers $x$ with $2x=0$, and the only one is $0$.

## Two functors

Fix a module $M$. A homomorphism $h: N \to N'$ produces a map
$$
h_*: \mathrm{Hom}(M,N) \to \mathrm{Hom}(M,N'), \qquad h_*(\varphi)=h \circ \varphi,
$$
which composes with $h$ on the left. It is a module homomorphism, because $h \circ (\varphi+\psi)=h \circ \varphi+h \circ \psi$, since $h$ respects addition, and the same goes for scalars. It also satisfies $(h \circ k)_*=h_* \circ k_*$, because both send $\varphi$ to $h \circ k \circ \varphi$, and $(\mathrm{id})_*=\mathrm{id}$. In the language of [[Functors]], $\mathrm{Hom}(M,-)$ is a functor from $R$-modules to $R$-modules.

In the same way, fixing the second module $N$, a homomorphism $h: M' \to M$ produces $h^*: \mathrm{Hom}(M,N) \to \mathrm{Hom}(M',N)$, $h^*(\varphi)=\varphi \circ h$, which composes on the right. Now the arrow is reversed: $h$ goes from $M'$ to $M$, and $h^*$ goes from the Hom of $M$ to the Hom of $M'$. We say that $\mathrm{Hom}(-,N)$ is a **contravariant** functor.

## Left exactness

Ideally, $\mathrm{Hom}(M,-)$ would take exact sequences to exact sequences. A functor that takes every short exact sequence $0 \to A \to B \to C \to 0$ to a short exact sequence is called **exact**. We will see that $\mathrm{Hom}(M,-)$ does only part of this: the sequence it produces is exact at the first three places, but the last arrow may fail to be surjective. Such a functor is called **left exact**, because the left side of the sequence, the $0 \to$, is preserved. When the right side, the $\to 0$, is preserved, we say **right exact**.

>[!general] Hom(M,-) is left exact
>>[!teorema] Theorem
>> If $0 \to A \xrightarrow{f} B \xrightarrow{g} C$ is exact, then
>> $$
>> 0 \to \mathrm{Hom}(M,A) \xrightarrow{f_*} \mathrm{Hom}(M,B) \xrightarrow{g_*} \mathrm{Hom}(M,C)
>> $$
>> is exact.
>
>>[!demostracion] Proof
>> **$f_*$ is injective.** If $f \circ \varphi=0$, then $f(\varphi(m))=0$ for all $m$, and since $f$ is injective, $\varphi(m)=0$. So $\varphi=0$.
>>
>> **$\mathrm{Im}\,f_* \subseteq \ker g_*$.** $g_*(f_*(\varphi))=g \circ f \circ \varphi=0$, because $g \circ f=0$.
>>
>> **$\ker g_* \subseteq \mathrm{Im}\,f_*$.** Let $\psi: M \to B$ with $g \circ \psi=0$. For each $m$, $\psi(m) \in \ker g=\mathrm{Im}\,f$, so there is a unique $a \in A$ with $f(a)=\psi(m)$, unique because $f$ is injective. Let $\varphi(m)$ be that $a$. It is a homomorphism: $f(\varphi(m)+\varphi(m'))=\psi(m)+\psi(m')=\psi(m+m')$, so $\varphi(m+m')=\varphi(m)+\varphi(m')$ by uniqueness, and the same goes for scalars. And $f \circ \varphi=\psi$, that is, $\psi=f_*(\varphi)$.

## It is not right exact

Even if the original sequence ends in $\to 0$, that is, even if $g$ is surjective, $g_*$ need not be. Take $M=\mathbb{Z}_2$ and the short exact sequence $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \xrightarrow{g} \mathbb{Z}_2 \to 0$. Applying $\mathrm{Hom}(\mathbb{Z}_2,-)$ and using the examples above, we get
$$
0 \to 0 \to 0 \xrightarrow{\ g_*\ } \mathrm{Hom}(\mathbb{Z}_2,\mathbb{Z}_2) \cong \mathbb{Z}_2.
$$
The last arrow is not surjective: the identity $\mathbb{Z}_2 \to \mathbb{Z}_2$ is not $g \circ \psi$ for any $\psi: \mathbb{Z}_2 \to \mathbb{Z}$, because the only $\psi$ is $0$. In words: the identity of $\mathbb{Z}_2$ cannot be **lifted** to $\mathbb{Z}$ through reduction modulo $2$.

What fails is the same thing as in [[Split Exact Sequences]]. If the sequence splits, with a section $s$, then every $\varphi: M \to C$ lifts as $s \circ \varphi$, and $g_*$ is surjective. The example shows that without a section there may be no lift. The modules $M$ for which we can always lift are the [[Projective Modules]].

## The contravariant functor

>[!general] Hom(-,N) is left exact
>>[!teorema] Theorem
>> If $A \xrightarrow{f} B \xrightarrow{g} C \to 0$ is exact, then
>> $$
>> 0 \to \mathrm{Hom}(C,N) \xrightarrow{g^*} \mathrm{Hom}(B,N) \xrightarrow{f^*} \mathrm{Hom}(A,N)
>> $$
>> is exact.
>
>>[!demostracion] Proof
>> **$g^*$ is injective.** If $\varphi \circ g=0$, since $g$ is surjective, every $c \in C$ is $g(b)$ and $\varphi(c)=\varphi(g(b))=0$.
>>
>> **$\mathrm{Im}\,g^* \subseteq \ker f^*$.** $f^*(g^*(\varphi))=\varphi \circ g \circ f=0$.
>>
>> **$\ker f^* \subseteq \mathrm{Im}\,g^*$.** Let $\psi: B \to N$ with $\psi \circ f=0$. Then $\psi$ vanishes on $\mathrm{Im}\,f=\ker g$. We define $\varphi(g(b))=\psi(b)$: this is well defined, because if $g(b)=g(b')$, then $b-b' \in \ker g$ and $\psi(b)=\psi(b')$, and it is defined on all of $C$ because $g$ is surjective. It is a homomorphism because $\psi$ and $g$ are, and $\varphi \circ g=\psi$.

It is not right exact either. Applying $\mathrm{Hom}(-,\mathbb{Z})$ to $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \to \mathbb{Z}_2 \to 0$, and using $\mathrm{Hom}(\mathbb{Z},\mathbb{Z}) \cong \mathbb{Z}$, we get
$$
0 \to 0 \to \mathbb{Z} \xrightarrow{\ \cdot 2\ } \mathbb{Z},
$$
because composing with multiplication by $2$ multiplies $\varphi(1)$ by $2$. The last arrow is not surjective: the identity homomorphism $\mathbb{Z} \to \mathbb{Z}$ is not $\psi \circ (\cdot 2)$ for any $\psi$, because $\psi(2)=2\psi(1)$ is even and cannot equal $1$.

## Exercises

>[!ejercicio] Exercise
> Compute $\mathrm{Hom}(\mathbb{Z}_4,\mathbb{Z}_6)$.
>>[!demostracion]- Solution
>> It corresponds to the $x \in \mathbb{Z}_6$ with $4x=0$. Trying them, $4·0=0$, $4·3=12=0$, and for the others $4x \in \{4,2,4,2\}$, which is not $0$. So $\mathrm{Hom}(\mathbb{Z}_4,\mathbb{Z}_6) \cong \{0,3\} \cong \mathbb{Z}_2$.
>>
>> In general, $\mathrm{Hom}(\mathbb{Z}_m,\mathbb{Z}_n) \cong \mathbb{Z}_{d}$ with $d=\gcd(m,n)$. Indeed, $mx \equiv 0 \pmod n$ means that $n$ divides $mx$, and dividing by $d$, that $\frac{n}{d}$ divides $\frac{m}{d}x$. Since $\frac{n}{d}$ and $\frac{m}{d}$ are coprime, this happens if and only if $\frac{n}{d}$ divides $x$. The multiples of $\frac{n}{d}$ in $\mathbb{Z}_n$ are $0,\frac{n}{d},2\frac{n}{d},\dots,(d-1)\frac{n}{d}$, which form a cyclic group of order $d$. With $m=4$ and $n=6$ we get $d=2$ and the multiples of $3$, as above.

>[!ejercicio] Exercise
> Prove that if $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ splits, then $0 \to \mathrm{Hom}(M,A) \to \mathrm{Hom}(M,B) \to \mathrm{Hom}(M,C) \to 0$ is short exact.
>>[!demostracion]- Solution
>> By the left exactness theorem, all that remains is for $g_*$ to be surjective. Let $s$ be a section and let $\varphi: M \to C$. Then $s \circ \varphi: M \to B$ satisfies $g_*(s \circ \varphi)=g \circ s \circ \varphi=\varphi$.

>[!ejercicio] Exercise
> Apply $\mathrm{Hom}(\mathbb{Z}_2,-)$ to the sequence $0 \to \mathbb{Z}_2 \to \mathbb{Z}_4 \to \mathbb{Z}_2 \to 0$ from [[Exact Sequences]] and check that the last arrow is not surjective.
>>[!demostracion]- Solution
>> $\mathrm{Hom}(\mathbb{Z}_2,\mathbb{Z}_2) \cong \mathbb{Z}_2$ and $\mathrm{Hom}(\mathbb{Z}_2,\mathbb{Z}_4) \cong \{0,2\}$. A homomorphism $\mathbb{Z}_2 \to \mathbb{Z}_4$ sends $1$ to $0$ or to $2$, which reduce to $0$ modulo $2$. So $g_*$ sends everything to $0$ and is not surjective: this is another way to see that the sequence does not split.
