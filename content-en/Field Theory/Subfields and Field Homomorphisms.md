---
description: "Subfields, with a test to recognize them and Q(√2) as an example, the intersection of subfields, and field homomorphisms, which are always injective, with conjugation as an example."
---
Just as in [[Subgroups]] we studied the groups that live inside another group, here we study the fields that live inside another field, and the functions between fields that respect both operations. Throughout the article, $K$ and $L$ are fields, as in [[Definition of a Field]].

## Subfields

>[!definicion] Definition
> A **subfield** of $L$ is a subset $K \subseteq L$ that is a field with the same addition and the same multiplication as $L$.

For example, $\mathbb{Q}$ is a subfield of $\mathbb{R}$, and $\mathbb{R}$ is a subfield of $\mathbb{C}$. As with subgroups, we do not need to check all the axioms, because associativity, commutativity and distributivity are inherited from $L$.

>[!general] Subfield test
>>[!teorema] Theorem
>> Let $K \subseteq L$. Then $K$ is a subfield of $L$ if and only if:
>> 1. $1 \in K$.
>> 2. For all $a,b \in K$, $a-b \in K$.
>> 3. For all $a,b \in K$ with $b \neq 0$, $a·b^{-1} \in K$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: If $K$ is a subfield, its $1$ is a multiplicative identity inside $L$, so, by the uniqueness of the identity in the group $(L \setminus \{0\},·)$, it is the $1$ of $L$. Since $K$ is a field with the operations of $L$, it is closed under subtraction and under division by elements other than $0$.
>> - _Direction $\Leftarrow$_: By condition 2 and the **one-step test** from [[Subgroups]], in additive notation, $(K,+)$ is a subgroup of $(L,+)$, because $K$ is nonempty. Since $1 \in K$ and $1 \neq 0$, the set $K \setminus \{0\}$ is nonempty, and by condition 3 and the same test, $(K \setminus \{0\},·)$ is a subgroup of $(L \setminus \{0\},·)$. Both are abelian because those of $L$ are, and distributivity is inherited. Therefore $K$ is a field with the operations of $L$.

The product does not appear in the test, but it follows: if $a,b \in K$ with $b \neq 0$, by condition 3, $b^{-1}=1·b^{-1} \in K$, and again by condition 3, $a·b=a·(b^{-1})^{-1} \in K$. If $b=0$, $a·b=0=1-1 \in K$.

**Two non-examples.** The test also helps to see that something is **not** a subfield, by showing which condition fails.

The first is $\mathbb{Z} \subseteq \mathbb{Q}$, which satisfies conditions 1 and 2, but not 3: $1·2^{-1}=\frac{1}{2} \notin \mathbb{Z}$.

The second is more subtle. Let $\alpha=\sqrt[3]{2}$ and let $S=\{a+b\alpha \mid a,b \in \mathbb{Q}\} \subseteq \mathbb{R}$. It contains $1$ and is closed under subtraction, but not under products, so, by the above, it does not satisfy condition 3 either. Indeed, $\alpha·\alpha=\sqrt[3]{4}$, and if $\alpha^2=a+b\alpha$ with $a,b \in \mathbb{Q}$, multiplying by $\alpha$ and using $\alpha^3=2$,

$$
2=a\alpha+b\alpha^2=a\alpha+b(a+b\alpha)=ab+(a+b^2)\alpha.
$$

The number $\alpha$ is irrational, by an argument like the one for $\sqrt{2}$ below, so we must have $a+b^2=0$, because otherwise $\alpha=\frac{2-ab}{a+b^2}$ would be rational. Then $a=-b^2$ and $2=ab=-b^3$, so $(-b)^3=2$ and $\alpha=-b$ would be rational, a contradiction. To get a field we must also adjoin $\sqrt[3]{4}$, as we will see in [[Algebraic Elements and Minimal Polynomial]].

## The example of Q(√2)

Let $\mathbb{Q}(\sqrt{2})=\{a+b\sqrt{2} \mid a,b \in \mathbb{Q}\} \subseteq \mathbb{R}$. It is a subfield of $\mathbb{R}$, and it is the simplest example of a field strictly between $\mathbb{Q}$ and $\mathbb{R}$.

>[!general] Q(√2) is a field
>>[!teorema] Theorem
>> $\mathbb{Q}(\sqrt{2})$ is a subfield of $\mathbb{R}$.
>
>>[!demostracion] Proof
>> We use the **subfield test**. It contains $1=1+0\sqrt{2}$. The difference of two of its elements is $(a-c)+(b-d)\sqrt{2}$, which lies in it. For division, it is enough to see that the inverse of an element $a+b\sqrt{2} \neq 0$ lies in $\mathbb{Q}(\sqrt{2})$, because the product of two elements of $\mathbb{Q}(\sqrt{2})$ does too: $(a+b\sqrt{2})(c+d\sqrt{2})=(ac+2bd)+(ad+bc)\sqrt{2}$. Multiplying by the **conjugate** $a-b\sqrt{2}$:
>>
>> $$
>> (a+b\sqrt{2})(a-b\sqrt{2})=a^2-2b^2.
>> $$
>>
>> This number is rational, and it is not $0$: if $a^2=2b^2$ with $b \neq 0$, then $\left(\frac{a}{b}\right)^2=2$, which is impossible because $\sqrt{2}$ is irrational, and if $b=0$, then $a \neq 0$ and $a^2 \neq 0$. Hence
>>
>> $$
>> (a+b\sqrt{2})^{-1}=\frac{a}{a^2-2b^2}-\frac{b}{a^2-2b^2}\sqrt{2} \in \mathbb{Q}(\sqrt{2}).
>> $$
>>
>> Therefore $\mathbb{Q}(\sqrt{2})$ is a subfield of $\mathbb{R}$.

Let us recall why $\sqrt{2}$ is irrational: if $\sqrt{2}=\frac{m}{n}$ with the fraction in lowest terms, then $m^2=2n^2$, so $m^2$ is even and so is $m$, $m=2k$; then $4k^2=2n^2$, $n^2=2k^2$ and $n$ is even too, which contradicts the fraction being in lowest terms. This is a proof by contradiction, as in [[Proof Methods]].

For example, $\frac{1}{1+\sqrt{2}}=\frac{1-\sqrt{2}}{1-2}=-1+\sqrt{2}$. In the same way, $\mathbb{Q}(i)=\{a+bi \mid a,b \in \mathbb{Q}\}$ is a subfield of $\mathbb{C}$, with $(a+bi)^{-1}=\frac{a-bi}{a^2+b^2}$.

## Intersections

>[!general] Intersection of subfields
>>[!teorema] Theorem
>> Let $\{K_j\}_{j \in J}$ be a nonempty family of subfields of $L$. Then $\bigcap_{j \in J} K_j$ is a subfield of $L$.
>
>>[!demostracion] Proof
>> Let $F=\bigcap_j K_j$. Since $1 \in K_j$ for all $j$, $1 \in F$. If $a,b \in F$, then $a,b \in K_j$ for all $j$, and since each $K_j$ is a subfield, $a-b \in K_j$ and, if $b \neq 0$, $a·b^{-1} \in K_j$. Hence $a-b \in F$ and $a·b^{-1} \in F$. By the **subfield test**, $F$ is a subfield.

This lets us speak of the **smallest** subfield containing a given set: the intersection of all the subfields that contain it. We will use it in [[Characteristic and Prime Field]] and in [[Extensions and Degree]].

## Field homomorphisms

>[!definicion] Definition
> A **field homomorphism** is a function $\varphi: K \to L$ such that, for all $a,b \in K$:
> 1. $\varphi(a+b)=\varphi(a)+\varphi(b)$.
> 2. $\varphi(a·b)=\varphi(a)·\varphi(b)$.
> 3. $\varphi(1)=1$.
>
> A bijective homomorphism is an **isomorphism**, and an isomorphism from $K$ to itself is an **automorphism**.

By the first condition, $\varphi$ is a homomorphism of the additive groups, so, by the **properties of homomorphisms** from [[Homomorphisms and Isomorphisms]], $\varphi(0)=0$ and $\varphi(-a)=-\varphi(a)$.

>[!general] Field homomorphisms are injective
>>[!teorema] Theorem
>> Let $\varphi: K \to L$ be a field homomorphism. Then $\varphi(a^{-1})=\varphi(a)^{-1}$ for all $a \neq 0$, and $\varphi$ is injective.
>
>>[!demostracion] Proof
>> Let $a \neq 0$. Then $\varphi(a)·\varphi(a^{-1})=\varphi(a·a^{-1})=\varphi(1)=1$. In particular, $\varphi(a) \neq 0$, because if it were $0$, by **multiplying by zero**, the product would be $0 \neq 1$. Thus $\varphi(a)$ has an inverse, and it is $\varphi(a^{-1})$. For injectivity, if $\varphi(a)=\varphi(b)$, then $\varphi(a-b)=0$, and by the above, $a-b=0$. Therefore $\varphi$ is injective.

So a field homomorphism $\varphi: K \to L$ always identifies $K$ with a copy of itself inside $L$, the image $\varphi(K)$, which is a subfield of $L$, as an exercise asks you to prove. In [[Ring Homomorphisms]] the same result is seen through ideals: the kernel is an ideal, and a field has no ideals other than $\{0\}$ and itself.

## Examples

- **Complex conjugation.** The function $\mathbb{C} \to \mathbb{C}$, $z \mapsto \overline{z}$, is an automorphism of $\mathbb{C}$, because $\overline{z+w}=\overline{z}+\overline{w}$, $\overline{zw}=\overline{z}·\overline{w}$, $\overline{1}=1$, and it is its own inverse.
- **Conjugation in $\mathbb{Q}(\sqrt{2})$.** The function $\sigma(a+b\sqrt{2})=a-b\sqrt{2}$ is an automorphism of $\mathbb{Q}(\sqrt{2})$, as we check below.

Before checking anything, we must see that $\sigma$ is well defined: the formula reads the numbers $a$ and $b$ off the expression $a+b\sqrt{2}$, so that expression has to be unique. It is: if $a+b\sqrt{2}=c+d\sqrt{2}$ with $b \neq d$, then $\sqrt{2}=\frac{a-c}{d-b}$ would be rational; so $b=d$, and then $a=c$. With that, $\sigma$ respects addition, because

$$
\sigma\big((a+b\sqrt{2})+(c+d\sqrt{2})\big)=(a+c)-(b+d)\sqrt{2}=(a-b\sqrt{2})+(c-d\sqrt{2}),
$$

and it also respects products:

$$
\sigma\big((a+b\sqrt{2})(c+d\sqrt{2})\big)=(ac+2bd)-(ad+bc)\sqrt{2}=(a-b\sqrt{2})(c-d\sqrt{2}).
$$

Moreover $\sigma(1)=1$ and $\sigma(\sigma(x))=x$, so it is bijective. Note that $\sigma$ swaps $\sqrt{2}$ and $-\sqrt{2}$, the two roots of $x^2-2$: seen from $\mathbb{Q}$, they are indistinguishable.

**Homomorphisms send roots to roots.** This is not a coincidence of $\sigma$. Let $\varphi: \mathbb{Q}(\sqrt{2}) \to \mathbb{R}$ be any field homomorphism. With the same proof as in the second exercise below, $\varphi$ fixes every rational number: $\varphi(1)=1$ forces $\varphi(n)=n$ for the integers, and then $\varphi\left(\frac{m}{n}\right)=\frac{m}{n}$. Then

$$
\varphi(\sqrt{2})^2=\varphi(\sqrt{2}·\sqrt{2})=\varphi(2)=2,
$$

so $\varphi(\sqrt{2})$ is a root of $x^2-2$, that is, $\sqrt{2}$ or $-\sqrt{2}$. And since $\varphi(a+b\sqrt{2})=a+b\,\varphi(\sqrt{2})$, the homomorphism is determined by that choice: it is the identity or it is $\sigma$. Thus there are exactly two homomorphisms from $\mathbb{Q}(\sqrt{2})$ to $\mathbb{R}$. Counting the homomorphisms of a field by looking at where the roots can go is the starting idea of [[Galois Theory/index|Galois Theory]].

## Exercises

>[!ejercicio] Exercise
> Let $\varphi: K \to L$ be a field homomorphism. Prove that the image $\varphi(K)$ is a subfield of $L$.
>>[!demostracion]- Solution
>> It contains $\varphi(1)=1$. If $\varphi(a),\varphi(b) \in \varphi(K)$, then $\varphi(a)-\varphi(b)=\varphi(a-b) \in \varphi(K)$, and if $\varphi(b) \neq 0$, then $b \neq 0$, because $\varphi(0)=0$, and $\varphi(a)·\varphi(b)^{-1}=\varphi(a)·\varphi(b^{-1})=\varphi(a·b^{-1}) \in \varphi(K)$. By the **subfield test**, it is a subfield.

>[!ejercicio] Exercise
> Prove that the only field homomorphism $\varphi: \mathbb{Q} \to \mathbb{Q}$ is the identity.
>>[!demostracion]- Solution
>> Since $\varphi(1)=1$ and $\varphi$ respects addition, for all $n \in \mathbb{N}$, $\varphi(n)=\varphi(1+\cdots+1)=n$, and $\varphi(-n)=-\varphi(n)=-n$. Thus $\varphi(m)=m$ for every integer $m$. For $\frac{m}{n}$ with $n \neq 0$, by **field homomorphisms are injective**, $\varphi\left(\frac{m}{n}\right)=\varphi(m)·\varphi(n)^{-1}=\frac{m}{n}$. Therefore $\varphi$ is the identity.

>[!ejercicio] Exercise
> Write $\frac{3}{2-\sqrt{2}}$ as an element $a+b\sqrt{2}$ of $\mathbb{Q}(\sqrt{2})$.
>>[!demostracion]- Solution
>> Multiplying numerator and denominator by the conjugate $2+\sqrt{2}$: $\frac{3(2+\sqrt{2})}{4-2}=\frac{6+3\sqrt{2}}{2}=3+\frac{3}{2}\sqrt{2}$.
