---
description: "The homomorphisms from a field into C that fix a subfield, and the theorem that there are exactly [L:K] of them, with the consequence that the automorphism group has at most [L:K] elements."
---
In [[Field Automorphisms]] we saw that an automorphism of $K(\alpha)$ sends $\alpha$ to another root of its minimal polynomial, but that this root may not lie in $K(\alpha)$, as happens with $\mathbb{Q}(\sqrt[3]{2})$. If we let the automorphism "leave" the field and land in $\mathbb{C}$, the count becomes exact: there are as many ways to do it as the degree. This is the central technical result of the section. All fields are subfields of $\mathbb{C}$.

## Definition

>[!definicion] Definition
> Let $L/K$ be an extension. A **$K$-homomorphism** from $L$ into $\mathbb{C}$ is a field homomorphism $\varphi: L \to \mathbb{C}$ that fixes every element of $K$. More generally, if $\tau: K \to \mathbb{C}$ is a homomorphism, an **extension** of $\tau$ to $L$ is a homomorphism $\varphi: L \to \mathbb{C}$ with $\varphi(a)=\tau(a)$ for all $a \in K$.

A field homomorphism respects sums, products and $1$, and by **field homomorphisms are injective**, from [[Subfields and Field Homomorphisms]], it is always injective. Every element of $\mathrm{Aut}(L/K)$ is a $K$-homomorphism from $L$ into $\mathbb{C}$ whose image is $L$.

If $\tau: K \to \mathbb{C}$ is a homomorphism and $f=\sum c_ix^i \in K[x]$, we write $f^\tau=\sum \tau(c_i)x^i$, the polynomial with transformed coefficients. Since $\tau$ respects sums and products, $(fg)^\tau=f^\tau g^\tau$, and if $\varphi$ extends $\tau$, then $\varphi(f(\alpha))=f^\tau(\varphi(\alpha))$, by the same computation as in **an automorphism sends roots to roots**.

For example, if $K=\mathbb{Q}(\sqrt{2})$, $\tau$ is the conjugation $a+b\sqrt{2} \mapsto a-b\sqrt{2}$ and $f=x^2-\sqrt{2}$, then $f^\tau=x^2+\sqrt{2}$. The roots of $f$ are $\pm\sqrt[4]{2}$ and those of $f^\tau$ are $\pm i\sqrt[4]{2}$: when the coefficients change, the roots change too, and an extension of $\tau$ has to send the former to the latter.

Why extend an arbitrary $\tau$, and not just the identity of $K$? Because the count is done floor by floor. To count the homomorphisms from $\mathbb{Q}(\sqrt{2},\sqrt{3})$ into $\mathbb{C}$, we first choose where $\sqrt{2}$ goes, which gives two homomorphisms from $\mathbb{Q}(\sqrt{2})$ into $\mathbb{C}$: the identity and the conjugation. Then we have to extend **each** of them to the floor above. The conjugation no longer fixes the bottom field, $\mathbb{Q}(\sqrt{2})$, so we need a theorem that can extend homomorphisms that move the bottom field. That is the role of $\tau$.

## The case of a single element

>[!general] Extensions to K(α)
>>[!teorema] Theorem
>> Let $\alpha$ be algebraic over $K$ with minimal polynomial $m$ of degree $n$, and let $\tau: K \to \mathbb{C}$ be a homomorphism. Then $\tau$ has exactly $n$ extensions to $K(\alpha)$, one for each root $\beta$ of $m^\tau$, and the corresponding one sends $\alpha$ to $\beta$.
>
>>[!demostracion] Proof
>> If $\varphi$ extends $\tau$, then $m^\tau(\varphi(\alpha))=\varphi(m(\alpha))=0$, so $\varphi(\alpha)$ is a root of $m^\tau$, and $\varphi$ is determined by $\varphi(\alpha)$, because every element of $K(\alpha)$ is $\sum_{i<n} c_i\alpha^i$ and $\varphi$ sends it to $\sum \tau(c_i)\varphi(\alpha)^i$.
>>
>> Conversely, let $\beta$ be a root of $m^\tau$, and define $\varphi\left(\sum_{i<n} c_i\alpha^i\right)=\sum_{i<n} \tau(c_i)\beta^i$. It is well defined because $1,\alpha,\dots,\alpha^{n-1}$ is a basis, and it respects sums and $1$. For products, if $f,g \in K[x]$ have degree less than $n$, by **division with remainder**, $fg=qm+r$ with $\deg r<n$, so $f(\alpha)g(\alpha)=r(\alpha)$. Applying $\tau$ to the coefficients, $f^\tau g^\tau=q^\tau m^\tau+r^\tau$, and evaluating at $\beta$, $f^\tau(\beta)g^\tau(\beta)=r^\tau(\beta)$, because $m^\tau(\beta)=0$. That is, $\varphi(f(\alpha))\varphi(g(\alpha))=\varphi(r(\alpha))=\varphi(f(\alpha)g(\alpha))$.
>>
>> It remains to count the roots of $m^\tau$. Since $\tau: K \to \tau(K)$ is an isomorphism that respects products of polynomials, $m^\tau$ is irreducible in $\tau(K)[x]$, because a factorization of $m^\tau$ would give, by applying $\tau^{-1}$, one of $m$. By **irreducibles have no repeated roots**, from [[Splitting Field]], $m^\tau$ has $n$ distinct roots. Therefore there are exactly $n$ extensions.

Going back to the example of $K=\mathbb{Q}(\sqrt{2})$ with $\tau$ the conjugation: $\alpha=\sqrt[4]{2}$ has minimal polynomial $m=x^2-\sqrt{2}$ over $K$, and $m^\tau=x^2+\sqrt{2}$ has the roots $\pm i\sqrt[4]{2}$. By the theorem, the conjugation extends in exactly two ways to $K(\sqrt[4]{2})=\mathbb{Q}(\sqrt[4]{2})$: sending $\sqrt[4]{2}$ to $i\sqrt[4]{2}$ or to $-i\sqrt[4]{2}$. Neither of them can leave $\sqrt[4]{2}$ in place, and that makes sense: if $\varphi(\sqrt[4]{2})=\sqrt[4]{2}$, then $\varphi(\sqrt{2})=\varphi(\sqrt[4]{2})^2=\sqrt{2}$, and $\varphi$ would not extend the conjugation.

## The general case

>[!general] Number of homomorphisms
>>[!teorema] Theorem
>> Let $L/K$ be a finite extension and let $\tau: K \to \mathbb{C}$ be a homomorphism. Then $\tau$ has exactly $[L:K]$ extensions to $L$. In particular, there are exactly $[L:K]$ homomorphisms from $L$ into $\mathbb{C}$ that fix $K$.
>
>>[!demostracion] Proof
>> By strong induction on $[L:K]$. If $[L:K]=1$, then $L=K$, by **degree one** from [[Extensions and Degree]], and the only extension is $\tau$. If $[L:K]>1$, let $\alpha \in L \setminus K$, of degree $n>1$ over $K$. By the previous theorem, $\tau$ has $n$ extensions $\tau_1,\dots,\tau_n$ to $K(\alpha)$. Since $[L:K(\alpha)]=\frac{[L:K]}{n}<[L:K]$, by the [[Tower Law]], each $\tau_j$ has, by the induction hypothesis, exactly $[L:K(\alpha)]$ extensions to $L$. Every extension of $\tau$ to $L$, restricted to $K(\alpha)$, is one of the $\tau_j$, and extensions of different $\tau_j$ are different. Hence $\tau$ has $n·[L:K(\alpha)]=[L:K]$ extensions to $L$.

>[!general] The automorphism group is bounded by the degree
>>[!teorema] Theorem
>> If $L/K$ is finite, then $|\mathrm{Aut}(L/K)| \leq [L:K]$.
>
>>[!demostracion] Proof
>> Each element of $\mathrm{Aut}(L/K)$ is a $K$-homomorphism from $L$ into $\mathbb{C}$, and there are exactly $[L:K]$ of those.

Equality holds exactly when all the $K$-homomorphisms land inside $L$. These are the Galois extensions, the topic of [[Galois Extensions]].

The proof counts like a tree: first we choose where $\alpha$ goes, and for each choice, in how many ways we can continue. For $L=\mathbb{Q}(\sqrt[3]{2},\omega)$ over $\mathbb{Q}$, with $\alpha=\sqrt[3]{2}$, there are $3$ ways to choose the image of $\sqrt[3]{2}$, and for each one, $2$ ways to choose that of $\omega$, which is a root of $x^2+x+1$:

![[galois-arbol-homomorfismos.svg|A tree that starts at Q, splits into three branches according to the image of the cube root of 2, and each branch splits into two according to the image of omega, giving six leaves|560]]

*The $3·2=6$ homomorphisms from $\mathbb{Q}(\sqrt[3]{2},\omega)$ into $\mathbb{C}$. Each path from the root is one of them, and at the top, $\times 3$ and $\times 2$ indicate how many options there are at each step, and the count is the **tower law**: $[L:\mathbb{Q}]=[L:\mathbb{Q}(\sqrt[3]{2})]·[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]$.*

## The example of Q(∛2)

There are $[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3$ homomorphisms from $\mathbb{Q}(\sqrt[3]{2})$ into $\mathbb{C}$, one for each root of $x^3-2$:

$$
\sqrt[3]{2} \mapsto \sqrt[3]{2}, \qquad \sqrt[3]{2} \mapsto \sqrt[3]{2}\,\omega, \qquad \sqrt[3]{2} \mapsto \sqrt[3]{2}\,\omega^2.
$$

Only the first has image $\mathbb{Q}(\sqrt[3]{2})$. The other two send the real field $\mathbb{Q}(\sqrt[3]{2})$ to the non-real fields $\mathbb{Q}(\sqrt[3]{2}\,\omega)$ and $\mathbb{Q}(\sqrt[3]{2}\,\omega^2)$. That is why there is only one automorphism.

## Exercises

>[!ejercicio] Exercise
> How many homomorphisms are there from $\mathbb{Q}(\sqrt{2},\sqrt{3})$ into $\mathbb{C}$? Describe them.
>>[!demostracion]- Solution
>> By the **number of homomorphisms**, there are $[\mathbb{Q}(\sqrt{2},\sqrt{3}):\mathbb{Q}]=4$. Each one sends $\sqrt{2}$ to $\pm\sqrt{2}$ and $\sqrt{3}$ to $\pm\sqrt{3}$, and is determined by those images, so they are the four combinations of signs. All of them have image $\mathbb{Q}(\sqrt{2},\sqrt{3})$.

>[!ejercicio] Exercise
> Let $\alpha$ be algebraic over $K$ with minimal polynomial $m$. Prove that $|\mathrm{Aut}(K(\alpha)/K)|$ is the number of roots of $m$ that lie in $K(\alpha)$.
>>[!demostracion]- Solution
>> By **extensions to $K(\alpha)$** with $\tau$ the identity, the $K$-homomorphisms from $K(\alpha)$ into $\mathbb{C}$ are the $\varphi_\beta$, with $\varphi_\beta(\alpha)=\beta$ for each root $\beta$ of $m$. The image of $\varphi_\beta$ is $K(\beta)$. If $\beta \in K(\alpha)$, then $K(\beta) \subseteq K(\alpha)$, and since both have degree $\deg m$ over $K$, they are equal, so $\varphi_\beta$ is an automorphism. If $\beta \notin K(\alpha)$, the image is not $K(\alpha)$. Hence the automorphisms are the $\varphi_\beta$ with $\beta \in K(\alpha)$.
