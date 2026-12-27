---
description: "Hilbert's Nullstellensatz: the maximal ideals of C[x_1, ..., x_n] are those of the points, every system of equations with no solution has an algebraic proof of that fact, and the ideal of the polynomials vanishing on V(J) is the radical of J."
---
A system of polynomial equations with complex coefficients either has a solution, or has an algebraic reason for not having one: its equations can be combined to obtain $1=0$. This is Hilbert's theorem on zeros, in German _Nullstellensatz_, and it is the basis of the correspondence between algebra and geometry. It is a generalization to several variables of the fundamental theorem of algebra. Throughout the article, $A=\mathbb{C}[x_1,\dots,x_n]$.

## Review

- If $L$ is a field containing $\mathbb{C}$, then $L$ is a vector space over $\mathbb{C}$, as in [[Vector Spaces over a Field]]. An element $t \in L$ is **algebraic** over $\mathbb{C}$ if it is a root of a nonzero polynomial with coefficients in $\mathbb{C}$, and **transcendental** if not.
- By the **fundamental theorem of algebra**, the irreducible polynomials over $\mathbb{C}$ have degree $1$. Thus the minimal polynomial of an element algebraic over $\mathbb{C}$, from [[Algebraic Elements and Minimal Polynomial]], is $x-t$, and $t \in \mathbb{C}$.
- $\mathbb{C}$ is uncountable, like $\mathbb{R}$, by Cantor's diagonal argument.

## Maximal Ideals Are Points

The plan is as follows. If $\mathfrak{m}$ is a maximal ideal, $A/\mathfrak{m}$ is a field containing $\mathbb{C}$, and we want to see that it is $\mathbb{C}$ itself: then each $x_i$ is equal, modulo $\mathfrak{m}$, to a number $a_i$, and $\mathfrak{m}$ is the ideal of the point $(a_1,\dots,a_n)$. What could go wrong? That $A/\mathfrak{m}$ might be a larger field, like the field of fractions $\frac{p(t)}{q(t)}$ in one variable $t$. But that field is "too large": it contains $\frac{1}{t-a}$ for each of the uncountably many $a \in \mathbb{C}$, and these fractions are independent. On the other hand, $A/\mathfrak{m}$ is spanned by the monomials, which are countable. The first theorem makes this comparison of sizes precise.

>[!general] A field spanned by countably many elements
>>[!teorema] Theorem
>> Let $L$ be a field containing $\mathbb{C}$ that, as a vector space over $\mathbb{C}$, is spanned by countably many elements. Then $L=\mathbb{C}$.
>
>>[!demostracion] Proof
>> _Few independent elements._ Let $s_1,s_2,\dots$ be the spanning elements. Every element of $L$ is a combination of finitely many of them, so it lies in some $W_N=\langle s_1,\dots,s_N \rangle$. By the **exchange lemma**, from [[Vector Spaces over a Field]], a linearly independent set has at most $N$ elements in $W_N$. Hence every independent set in $L$ is a countable union of finite sets, and is countable.
>>
>> _No element is transcendental._ Let $t \in L$ be transcendental. For each $a \in \mathbb{C}$, $t-a \neq 0$, so $\frac{1}{t-a} \in L$ exists. These elements are independent: if $\sum_{i=1}^kc_i\frac{1}{t-a_i}=0$ with the $a_i$ distinct, multiplying by $\prod_j(t-a_j)$ leaves $p(t)=0$ with $p(x)=\sum_ic_i\prod_{j \neq i}(x-a_j)$. Since $t$ is transcendental, $p=0$, and evaluating at $a_i$, $c_i\prod_{j \neq i}(a_i-a_j)=0$, so $c_i=0$. This gives an uncountable independent set, contradicting the previous part.
>>
>> _Conclusion._ Every $t \in L$ is algebraic over $\mathbb{C}$, and therefore lies in $\mathbb{C}$.

>[!general] Weak Nullstellensatz
>>[!teorema] Theorem
>> 1. The maximal ideals of $A$ are exactly the $\mathfrak{m}_p=\langle x_1-a_1,\dots,x_n-a_n \rangle$, with $p=(a_1,\dots,a_n) \in \mathbb{C}^n$, and $\mathfrak{m}_p=I(\{p\})$.
>> 2. If $J$ is a proper ideal of $A$, then $V(J) \neq \emptyset$.
>
>>[!demostracion] Proof
>> _$\mathfrak{m}_p$ is maximal._ Evaluating at $p$ is a surjective homomorphism $A \to \mathbb{C}$. Its kernel $I(\{p\})$ contains $\mathfrak{m}_p$, and conversely, writing each $x_i$ as $(x_i-a_i)+a_i$ and expanding, every $f$ is $f(p)$ plus an element of $\mathfrak{m}_p$, so if $f(p)=0$, then $f \in \mathfrak{m}_p$. By the **first isomorphism theorem for rings**, $A/\mathfrak{m}_p \cong \mathbb{C}$, a field, and by **maximal ideals and fields**, from [[Prime and Maximal Ideals]], $\mathfrak{m}_p$ is maximal.
>>
>> _Every maximal ideal is an $\mathfrak{m}_p$._ Let $\mathfrak{m}$ be maximal and let $L=A/\mathfrak{m}$, which is a field. The map $c \mapsto c+\mathfrak{m}$ is injective on $\mathbb{C}$, because if $c \in \mathfrak{m}$ with $c \neq 0$, then $\mathfrak{m}$ would contain the unit $c$ and would be all of $A$. Thus $L$ contains a copy of $\mathbb{C}$, and it is spanned by the classes of the monomials, which are countable. By the previous theorem, $L=\mathbb{C}$: each $x_i+\mathfrak{m}$ is equal to some $a_i+\mathfrak{m}$, that is, $x_i-a_i \in \mathfrak{m}$. Hence $\mathfrak{m}_p \subseteq \mathfrak{m}$ with $p=(a_1,\dots,a_n)$, and since $\mathfrak{m}_p$ is maximal and $\mathfrak{m}$ is proper, $\mathfrak{m}=\mathfrak{m}_p$.
>>
>> _Part 2._ By **polynomials in several variables**, $A$ is Noetherian, and by the **existence of maximal ideals**, from [[Noetherian Rings]], $J \subseteq \mathfrak{m}_p$ for some $p$. Hence every $f \in J$ satisfies $f(p)=0$, and $p \in V(J)$.

Part 2 says: if a system $f_1=\cdots=f_m=0$ has no solutions in $\mathbb{C}^n$, then $\langle f_1,\dots,f_m \rangle=A$, that is, there are polynomials $h_i$ with $h_1f_1+\cdots+h_mf_m=1$. For example, $x=0$ and $x=1$ have no common solution, and $1·x+(-1)·(x-1)=1$. Over $\mathbb{R}$ this fails: $x^2+1=0$ has no real solutions, but $\langle x^2+1 \rangle$ is not all of $\mathbb{R}[x]$.

## The Strong Form

The strong form follows from the weak one by a one-line trick, due to Rabinowitsch. Saying that $f$ vanishes at all the zeros of $J$ is saying that the system "$f_1=\cdots=f_m=0$ and $f \neq 0$" has no solution. The condition $f \neq 0$ is not an equation, but it can be written as one: $f \neq 0$ if and only if there is a $y$ with $yf=1$. Thus the system $f_1=\cdots=f_m=0$, $1-yf=0$, in one more variable, has no solution, and the weak form gives a combination equal to $1$. What remains is to remove the $y$ from that combination.


>[!general] Hilbert's Nullstellensatz
>>[!teorema] Theorem
>> For every ideal $J$ of $A$, $I(V(J))=\sqrt{J}$.
>
>>[!demostracion] Proof
>> By [[Algebraic Sets]], $\sqrt{J} \subseteq I(V(J))$. Let $f \in I(V(J))$; if $f=0$, it is in $\sqrt{J}$. Otherwise, by Hilbert's basis theorem, $J=\langle f_1,\dots,f_m \rangle$. We add a variable $y$ and consider, in $\mathbb{C}[x_1,\dots,x_n,y]$, the ideal $J'=\langle f_1,\dots,f_m,\ 1-yf \rangle$.
>>
>> _$J'$ has no zeros._ If $(p,b)$ made all the $f_i$ vanish, then $p \in V(J)$, so $f(p)=0$, and $1-bf(p)=1 \neq 0$. By the **weak Nullstellensatz**, $J'$ is the whole ring: $1=\sum_ig_if_i+h(1-yf)$ for some polynomials $g_i,h$ in $x_1,\dots,x_n,y$.
>>
>> _Removing the $y$._ Let $N$ be the largest degree in $y$ of the $g_i$, and write $g_i=\sum_{k=0}^{N}g_{ik}y^k$ with $g_{ik} \in A$. Multiplying by $f^N$,
>>
>> $$
>> f^N=\sum_i\Big(\sum_kg_{ik}f^{N-k}(yf)^k\Big)f_i+f^Nh(1-yf).
>> $$
>>
>> Since $(yf)^k-1$ is a multiple of $yf-1$, replacing each $(yf)^k$ by $1$ changes the right-hand side by a multiple of $1-yf$. Thus, with $G_i=\sum_kg_{ik}f^{N-k} \in A$, the polynomial $f^N-\sum_iG_if_i$ lies in $A$ and is a multiple of $1-yf$. But a multiple $q·(1-yf)$ with $q \neq 0$ has degree at least $1$ in $y$, because the coefficient of the highest power of $y$ is that of $q$ times $-f$, which is not $0$. Hence $f^N-\sum_iG_if_i=0$, that is, $f^N \in J$ and $f \in \sqrt{J}$.

Let us see the trick in the smallest case. Let $J=\langle x^2 \rangle \subseteq \mathbb{C}[x]$ and $f=x$, which vanishes on $V(J)=\{0\}$. In $\mathbb{C}[x,y]$, the system $x^2=0$, $1-yx=0$ has no solution, and indeed
$$
1=y^2·x^2+(1+yx)(1-yx),
$$
because $(1+yx)(1-yx)=1-y^2x^2$. Here $g_1=y^2$, so $N=2$. Multiplying by $f^2=x^2$, the first term becomes $(yx)^2·x^2$, and replacing $(yx)^2$ by $1$ leaves $x^2=1·x^2$: the conclusion $f^2 \in J$, which in this case could already be seen at a glance. The $y$ only served to write "$f \neq 0$" as an equation, and at the end it is eliminated.

## The Correspondence

>[!general] Radical ideals and algebraic sets
>>[!teorema] Theorem
>> The maps $J \mapsto V(J)$ and $X \mapsto I(X)$ are mutually inverse bijections between the radical ideals of $A$ and the algebraic sets of $\mathbb{C}^n$, and they reverse inclusions. In this correspondence, the maximal ideals correspond to the points.
>
>>[!demostracion] Proof
>> If $J$ is radical, by **Hilbert's Nullstellensatz**, $I(V(J))=\sqrt{J}=J$. If $X$ is algebraic, $V(I(X))=X$ by the **properties of V and I**, and $I(X)$ is radical by **the ideal of a set is radical**. Inclusions are reversed by part 1 of the properties. By the **weak Nullstellensatz**, the maximal ideals are the $\mathfrak{m}_p=I(\{p\})$, which correspond to the points.

![[conmutativa-ideales-y-ceros.svg|Two columns joined by pairs of arrows, blue ones pointing right labeled V and orange ones pointing left labeled I. On the left, from top to bottom, the ideals generated by 0, by xy, by x, by x and y, and by 1, with inclusion signs between them; on the right, their zero sets: a square filled in turquoise, the cross formed by the two axes, the vertical axis, the origin and the empty set, with inclusion signs reversed|440]]

*On the left, radical ideals of $\mathbb{C}[x,y]$, each one contained in the one below; on the right, their zero sets, drawn only at their real points: the whole plane, the cross $xy=0$, the line $x=0$, the origin and the empty set. The blue arrows are $V$ and the orange ones are $I$: going down, the ideals grow and the sets shrink.*

## Exercises

>[!ejercicio] Exercise
> Find polynomials $h_1,h_2$ with $h_1·(x^2+y^2-1)+h_2·(x^2+y^2-4)=1$, and explain what this says about the two circles.
>>[!demostracion]- Solution
>> The difference is $(x^2+y^2-1)-(x^2+y^2-4)=3$, so $h_1=\frac{1}{3}$ and $h_2=-\frac{1}{3}$ work. This proves that the circles of radii $1$ and $2$ centered at the origin do not meet, not even in $\mathbb{C}^2$.

>[!ejercicio] Exercise
> Prove that $f \in \mathbb{C}[x]$ vanishes at all the roots of $g \neq 0$ if and only if $f^k$ is a multiple of $g$ for some $k$.
>>[!demostracion]- Solution
>> This is **Hilbert's Nullstellensatz** with $n=1$ and $J=\langle g \rangle$, because $V(g)$ is the set of roots of $g$. Directly: if $g=c\prod(x-a_i)^{e_i}$ and $f$ vanishes at each $a_i$, then $(x-a_i) \mid f$, and with $k$ the largest $e_i$, $g \mid f^k$.

>[!ejercicio] Exercise
> Compute $I(V(J))$ for $J=\langle x^2,\ y^3 \rangle \subseteq \mathbb{C}[x,y]$.
>>[!demostracion]- Solution
>> $V(J)=\{(0,0)\}$, so $I(V(J))=\mathfrak{m}_{(0,0)}=\langle x,y \rangle$. It agrees with $\sqrt{J}$: $x$ and $y$ are in $\sqrt{J}$ because $x^2,y^3 \in J$, and $\langle x,y \rangle$ is maximal, so there cannot be a larger proper ideal.
