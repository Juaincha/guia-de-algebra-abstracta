---
description: "The tower law, which says that the degrees of chained extensions multiply, with its proof via bases, its consequences for the degree of an element, and the example of Q(√2, √3), of degree 4."
---
If $K \subseteq F \subseteq L$ are fields, the extension $L/K$ can be climbed in two steps: first from $K$ to $F$, and then from $F$ to $L$. The tower law says that the degrees of the steps multiply, just as **Lagrange's theorem** from [[Cosets and Lagrange's Theorem]] multiplies indices of subgroups. It is the most used tool for computing degrees and for proving that something is impossible.

## The theorem

>[!general] Tower Law
>>[!teorema] Theorem
>> Let $K \subseteq F \subseteq L$ be fields with $[F:K]=m$ and $[L:F]=n$ finite. Then $[L:K]=m·n$. More precisely, if $u_1,\dots,u_m$ is a basis of $F$ over $K$ and $v_1,\dots,v_n$ is a basis of $L$ over $F$, then the $m·n$ products $u_iv_j$ form a basis of $L$ over $K$.
>
>>[!demostracion] Proof
>> _They span._ Let $w \in L$. Since the $v_j$ are a basis over $F$, $w=\sum_{j} b_jv_j$ with $b_j \in F$. Since the $u_i$ are a basis of $F$ over $K$, each $b_j=\sum_i a_{ij}u_i$ with $a_{ij} \in K$. Then
>>
>> $$
>> w=\sum_{j}\left(\sum_{i} a_{ij}u_i\right)v_j=\sum_{i,j} a_{ij}\,u_iv_j,
>> $$
>>
>> which is a combination of the $u_iv_j$ with coefficients in $K$.
>>
>> _They are independent._ Suppose that $\sum_{i,j} a_{ij}u_iv_j=0$ with $a_{ij} \in K$. Grouping, $\sum_j \left(\sum_i a_{ij}u_i\right)v_j=0$, where each $\sum_i a_{ij}u_i$ is in $F$. Since the $v_j$ are independent over $F$, $\sum_i a_{ij}u_i=0$ for each $j$. Since the $u_i$ are independent over $K$, $a_{ij}=0$ for all $i,j$.
>>
>> Therefore the $u_iv_j$ are a basis, and $[L:K]=m·n$.

The infinite version also holds: $L/K$ is finite if and only if $L/F$ and $F/K$ are, as an exercise asks you to show.

## Consequences

>[!general] The degree of an element divides that of the extension
>>[!teorema] Theorem
>> Let $L/K$ be a finite extension and let $\alpha \in L$. Then $\alpha$ is algebraic over $K$ and its degree divides $[L:K]$.
>
>>[!demostracion] Proof
>> By **finite extensions are algebraic**, from [[Algebraic Elements and Minimal Polynomial]], $\alpha$ is algebraic, and by the **basis of $K(\alpha)$**, its degree is $[K(\alpha):K]$. By the **tower law** applied to $K \subseteq K(\alpha) \subseteq L$, $[L:K]=[L:K(\alpha)]·[K(\alpha):K]$, so the degree of $\alpha$ divides $[L:K]$.

This gives a quick way to prove that a number is not in a field. For example, $\sqrt[3]{2} \notin \mathbb{Q}(\sqrt{2})$: its degree over $\mathbb{Q}$ is $3$, which does not divide $[\mathbb{Q}(\sqrt{2}):\mathbb{Q}]=2$.

**A polynomial that stays irreducible.** The tower law also helps to see that a polynomial does not factor over a larger field, without looking for factors. Let us see that $x^3-2$, which is irreducible over $\mathbb{Q}$, is still irreducible over $F=\mathbb{Q}(\sqrt{2})$. Let $E=\mathbb{Q}(\sqrt{2},\sqrt[3]{2})$. Since $E$ contains $\mathbb{Q}(\sqrt{2})$ and $\mathbb{Q}(\sqrt[3]{2})$, of degrees $2$ and $3$, by the tower law both numbers divide $[E:\mathbb{Q}]$, so $6 \mid [E:\mathbb{Q}]$. On the other hand, $E=F(\sqrt[3]{2})$ and $\sqrt[3]{2}$ is a root of $x^3-2 \in F[x]$, so its degree over $F$ is at most $3$, and

$$
[E:\mathbb{Q}]=[E:F]·[F:\mathbb{Q}] \leq 3·2=6.
$$

So $[E:\mathbb{Q}]=6$ and $[E:F]=3$. The minimal polynomial of $\sqrt[3]{2}$ over $F$ then has degree $3$ and divides $x^3-2$, so it is $x^3-2$, which is therefore irreducible over $F$. Doing this by hand would require checking that $x^3-2$ has no roots of the form $a+b\sqrt{2}$.

## The example of Q(√2, √3)

Let $L=\mathbb{Q}(\sqrt{2},\sqrt{3}) \subseteq \mathbb{R}$, the smallest subfield that contains $\mathbb{Q}$, $\sqrt{2}$ and $\sqrt{3}$. It can be built in two steps: $L=F(\sqrt{3})$ with $F=\mathbb{Q}(\sqrt{2})$.

**First step.** $[F:\mathbb{Q}]=2$, with basis $1,\sqrt{2}$.

**Second step.** $\sqrt{3}$ is a root of $x^2-3 \in F[x]$. Let us see that it has no roots in $F$, that is, that $\sqrt{3} \notin \mathbb{Q}(\sqrt{2})$. If $(a+b\sqrt{2})^2=3$ with $a,b \in \mathbb{Q}$, then $a^2+2b^2+2ab\sqrt{2}=3$, and by the independence of $1,\sqrt{2}$, $2ab=0$ and $a^2+2b^2=3$. If $b=0$, $a^2=3$, which is impossible because $\sqrt{3}$ is irrational. If $a=0$, $2b^2=3$, so $(2b)^2=6$ and $\sqrt{6}=|2b|$ would be rational, which is false. So $x^2-3$ is irreducible over $F$ by the **root criterion**, it is the minimal polynomial of $\sqrt{3}$ over $F$, and $[L:F]=2$, with basis $1,\sqrt{3}$.

**Total.** By the **tower law**, $[L:\mathbb{Q}]=2·2=4$, with basis given by the products

$$
1,\quad \sqrt{2},\quad \sqrt{3},\quad \sqrt{2}\sqrt{3}=\sqrt{6}.
$$

![[cuerpos-torre-base-de-productos.svg|A multiplication table with 1 and root of 2 in the rows, 1 and root of 3 in the columns, and in the four cells the products 1, root of 3, root of 2 and root of 6|340]]

*The basis from the tower law as a multiplication table: the rows, in blue, are the basis $1,\sqrt{2}$ of $F$ over $\mathbb{Q}$; the columns, in orange, are the basis $1,\sqrt{3}$ of $L$ over $F$; the four turquoise cells form the basis of $L$ over $\mathbb{Q}$.*

So every element of $\mathbb{Q}(\sqrt{2},\sqrt{3})$ can be written in a unique way as $a+b\sqrt{2}+c\sqrt{3}+d\sqrt{6}$ with $a,b,c,d \in \mathbb{Q}$. For example, the element $w=(1+\sqrt{2})·1+(3-\sqrt{2})·\sqrt{3}$ has coordinates $1+\sqrt{2}$ and $3-\sqrt{2}$ in the basis $1,\sqrt{3}$ over $F$; expanding each coordinate in the basis $1,\sqrt{2}$, as in the proof,

$$
w=1+\sqrt{2}+3\sqrt{3}-\sqrt{2}\sqrt{3}=1·1+1·\sqrt{2}+3·\sqrt{3}+(-1)·\sqrt{6},
$$

so its coordinates over $\mathbb{Q}$ are $(1,1,3,-1)$.

![[cuerpos-torre-raiz-2-raiz-3.svg|A diagram with Q at the bottom, Q of root 2, Q of root 6 and Q of root 3 in the middle, and Q of root 2 and root 3 at the top; each line joining two fields carries the number 2|460]]

*The intermediate fields of $\mathbb{Q}(\sqrt{2},\sqrt{3})/\mathbb{Q}$ that can be seen at a glance. Each line is an extension of degree $2$, and any path from bottom to top multiplies $2·2=4$.*

## Exercises

>[!ejercicio] Exercise
> Prove that $\mathbb{Q}(\sqrt{2}+\sqrt{3})=\mathbb{Q}(\sqrt{2},\sqrt{3})$.
>>[!demostracion]- Solution
>> Let $\gamma=\sqrt{2}+\sqrt{3}$. Since $\gamma \in \mathbb{Q}(\sqrt{2},\sqrt{3})$, $\mathbb{Q}(\gamma) \subseteq \mathbb{Q}(\sqrt{2},\sqrt{3})$. Moreover, $\gamma^{-1}=\frac{1}{\sqrt{3}+\sqrt{2}}=\frac{\sqrt{3}-\sqrt{2}}{3-2}=\sqrt{3}-\sqrt{2}$, which is in $\mathbb{Q}(\gamma)$. So $\mathbb{Q}(\gamma)$ contains $\frac{\gamma+\gamma^{-1}}{2}=\sqrt{3}$ and $\frac{\gamma-\gamma^{-1}}{2}=\sqrt{2}$, hence it contains $\mathbb{Q}(\sqrt{2},\sqrt{3})$. By both inclusions, they are equal.

>[!ejercicio] Exercise
> Using the previous exercise, prove that the minimal polynomial of $\sqrt{2}+\sqrt{3}$ over $\mathbb{Q}$ has degree $4$, and find it.
>>[!demostracion]- Solution
>> By the previous exercise and the **basis of $K(\alpha)$**, the degree of $\gamma$ is $[\mathbb{Q}(\gamma):\mathbb{Q}]=4$. To find it, $\gamma^2=5+2\sqrt{6}$, so $\gamma^2-5=2\sqrt{6}$ and $(\gamma^2-5)^2=24$, that is, $\gamma^4-10\gamma^2+1=0$. The polynomial $x^4-10x^2+1$ is monic, has degree $4$ and root $\gamma$; since the minimal polynomial divides it and also has degree $4$, they are equal.

>[!ejercicio] Exercise
> Let $K \subseteq F \subseteq L$ be fields. Prove that if $[L:K]$ is finite, then $[L:F]$ and $[F:K]$ are finite too.
>>[!demostracion]- Solution
>> $F$ is a subspace of $L$ over $K$, as in [[Vector Spaces over a Field]], and a space of dimension $[L:K]$ has no more than $[L:K]$ independent vectors, by the **exchange lemma**. Taking in $F$ an independent list that is as long as possible, every other $u \in F$ is a combination of it, because otherwise, adding $u$ would keep it independent. So that list is a basis, and $[F:K] \leq [L:K]$. Moreover, a basis of $L$ over $K$ also spans $L$ over $F$, because $K \subseteq F$, and by **from a spanning list we get a basis**, $[L:F] \leq [L:K]$.
