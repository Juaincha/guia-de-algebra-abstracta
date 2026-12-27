---
description: "The automorphisms of a field that fix a subfield, why they form a group, why they send roots of a polynomial to roots of the same polynomial, and the examples Q(√2), C and Q(∛2)."
---
Galois theory studies the symmetries of the roots of a polynomial. For example, $\sqrt{2}$ and $-\sqrt{2}$ are the two roots of $x^2-2$, and from the point of view of $\mathbb{Q}$ they are indistinguishable: any equation with rational coefficients that one of them satisfies, the other satisfies too. These symmetries form a group, and Galois's idea was that the structure of this group tells us how equations can be solved.

## The convention of this section

To avoid technical complications, throughout this section **all fields are subfields of $\mathbb{C}$**. They all contain $\mathbb{Q}$, by [[Characteristic and Prime Field]], and every polynomial can be factored in $\mathbb{C}$, by a result proved in [[Fundamental Theorem of Algebra]]:

>[!general] Fundamental Theorem of Algebra
>>[!teorema] Theorem
>> Every polynomial with complex coefficients and degree $n \geq 1$ has a root in $\mathbb{C}$. Consequently, it can be written as $c(x-\alpha_1)\cdots(x-\alpha_n)$ with $c,\alpha_i \in \mathbb{C}$.

The second part follows from the first and the **factor theorem** of [[Polynomials over a Field]], by pulling out one root at a time.

Let us also recall, from [[Extensions and Degree]] and [[Algebraic Elements and Minimal Polynomial]]: if $K \subseteq L$ are fields, $L/K$ is an **extension**, its **degree** $[L:K]$ is the dimension of $L$ as a vector space over $K$, and $K(\alpha)$ is the smallest subfield containing $K$ and $\alpha$. If $\alpha$ is algebraic over $K$, its **minimal polynomial** $m$ is the monic polynomial of lowest degree in $K[x]$ having $\alpha$ as a root; it is irreducible, it divides every polynomial in $K[x]$ having $\alpha$ as a root, and $[K(\alpha):K]=\deg m$.

## Automorphisms

>[!definicion] Definition
> An **automorphism** of a field $L$ is a bijective function $\sigma: L \to L$ such that $\sigma(a+b)=\sigma(a)+\sigma(b)$, $\sigma(ab)=\sigma(a)\sigma(b)$ and $\sigma(1)=1$. If $K \subseteq L$ is a subfield, $\mathrm{Aut}(L/K)$ is the set of automorphisms $\sigma$ of $L$ that fix every element of $K$, that is, with $\sigma(a)=a$ for all $a \in K$.

>[!general] The automorphisms form a group
>>[!teorema] Theorem
>> $\mathrm{Aut}(L/K)$ is a group under composition.
>
>>[!demostracion] Proof
>> The identity is in $\mathrm{Aut}(L/K)$. If $\sigma,\tau \in \mathrm{Aut}(L/K)$, the composition $\sigma \circ \tau$ is bijective, respects the operations and fixes $K$, because $\sigma(\tau(a))=\sigma(a)=a$. The inverse $\sigma^{-1}$ also respects the operations: if $x=\sigma(a)$ and $y=\sigma(b)$, then $\sigma^{-1}(x+y)=\sigma^{-1}(\sigma(a+b))=a+b=\sigma^{-1}(x)+\sigma^{-1}(y)$, and the same goes for the product; and it fixes $K$, because $\sigma(a)=a$ gives $a=\sigma^{-1}(a)$. Composition is associative. Therefore it is a group, a subgroup of the group of bijections of $L$, as in [[Cayley's Theorem]].

Every automorphism fixes $\mathbb{Q}$: it fixes $1$, and therefore the integers, which are sums of ones and their negatives, and their quotients. That is why $\mathrm{Aut}(L)=\mathrm{Aut}(L/\mathbb{Q})$.

## Automorphisms permute roots

The property that makes the whole theory work is this one.

>[!general] An automorphism sends roots to roots
>>[!teorema] Theorem
>> Let $\sigma \in \mathrm{Aut}(L/K)$, $f \in K[x]$ and let $\alpha \in L$ be a root of $f$. Then $\sigma(\alpha)$ is also a root of $f$.
>
>>[!demostracion] Proof
>> Let $f=c_0+c_1x+\cdots+c_nx^n$ with $c_i \in K$. Since $\sigma$ respects sums and products and fixes the $c_i$:
>>
>> $$
>> f(\sigma(\alpha))=\sum_i c_i\,\sigma(\alpha)^i=\sum_i \sigma(c_i)\,\sigma(\alpha^i)=\sigma\left(\sum_i c_i\alpha^i\right)=\sigma(f(\alpha))=\sigma(0)=0.
>> $$

The theorem is mostly useful for ruling out candidates. For example, there is no automorphism of $\mathbb{Q}(\sqrt{2},\sqrt{3})$ with $\sigma(\sqrt{2})=\sqrt{3}$, even though the two numbers "look alike": since $\sqrt{2}$ is a root of $x^2-2$, its image has to be one too, and $\sqrt{3}$ is not. Directly, $\sigma(\sqrt{2})^2=\sigma(\sqrt{2}^2)=\sigma(2)=2$, while $\sqrt{3}^2=3$. An automorphism can move a number, but only to another one that satisfies exactly the same equations with coefficients in $K$.

>[!general] Automorphisms of K(α)
>>[!teorema] Theorem
>> Let $\alpha$ be algebraic over $K$ with minimal polynomial $m$. Every $\sigma \in \mathrm{Aut}(K(\alpha)/K)$ is determined by $\sigma(\alpha)$, which is a root of $m$ in $K(\alpha)$. In particular, $|\mathrm{Aut}(K(\alpha)/K)| \leq \deg m=[K(\alpha):K]$.
>
>>[!demostracion] Proof
>> By the **basis of $K(\alpha)$**, from [[Algebraic Elements and Minimal Polynomial]], every element of $K(\alpha)$ is $c_0+c_1\alpha+\cdots+c_{n-1}\alpha^{n-1}$ with $c_i \in K$, and $\sigma$ sends it to $c_0+c_1\sigma(\alpha)+\cdots+c_{n-1}\sigma(\alpha)^{n-1}$. So $\sigma$ is determined by $\sigma(\alpha)$, which by the previous theorem is a root of $m$. Since $m$ has at most $n=\deg m$ roots, by the **number of roots** from [[Polynomials over a Field]], there are at most $n$ automorphisms.

The theorem gives a list of candidates, one for each root of $m$, but the inequality can be strict for a concrete reason: $\sigma(\alpha)$ has to be a root of $m$ that **lies in $K(\alpha)$**, because $\sigma$ goes from $K(\alpha)$ to itself. If some roots of $m$ lie outside $K(\alpha)$, those candidates are lost. The examples that follow show both cases: in the first one all the roots are in the field, and in the last one two of the three are missing.

![[galois-automorfismos-candidatos.svg|Two complex planes with the real axis highlighted in blue; in the first, the roots square root of 2 and minus square root of 2 are on the real axis, in green, and two orange arrows labeled sigma swap them; in the second, the cube root of 2 is on the real axis, in green, and the other two roots, the cube root of 2 times omega and times omega squared, are off the axis, as empty gray circles|640]]

*The candidates for $\sigma(\alpha)$. The real axis, in blue, contains $\mathbb{Q}(\sqrt{2})$ and $\mathbb{Q}(\sqrt[3]{2})$. On the left, the two roots of $x^2-2$ are in the field, in green, and the conjugation $\sigma$, in orange, swaps them. On the right, of the three roots of $x^3-2$ only the green one is in the field; the other two, in gray, are outside, and those candidates are lost.*

## Examples

**$\mathbb{Q}(\sqrt{2})$.** The minimal polynomial of $\sqrt{2}$ is $x^2-2$, with roots $\pm\sqrt{2}$, both in $\mathbb{Q}(\sqrt{2})$. Besides the identity there is the conjugation $\sigma(a+b\sqrt{2})=a-b\sqrt{2}$, which we saw is an automorphism in [[Subfields and Field Homomorphisms]]. For example, $(1+\sqrt{2})(3+\sqrt{2})=5+4\sqrt{2}$, and if we change the sign of $\sqrt{2}$ everywhere, the equation is still true: $(1-\sqrt{2})(3-\sqrt{2})=5-4\sqrt{2}$. This is what it means for $\sqrt{2}$ and $-\sqrt{2}$ to be indistinguishable from $\mathbb{Q}$. Hence $\mathrm{Aut}(\mathbb{Q}(\sqrt{2})/\mathbb{Q})=\{\mathrm{id},\sigma\} \cong \mathbb{Z}_2$, which has as many elements as the degree.

**$\mathbb{C}$ over $\mathbb{R}$.** Since $\mathbb{C}=\mathbb{R}(i)$ and the minimal polynomial of $i$ is $x^2+1$, an automorphism sends $i$ to $i$ or to $-i$. The two cases are the identity and complex conjugation, so $\mathrm{Aut}(\mathbb{C}/\mathbb{R}) \cong \mathbb{Z}_2$.

**$\mathbb{Q}(\sqrt[3]{2})$.** The minimal polynomial of $\sqrt[3]{2}$ is $x^3-2$, of degree $3$. Its roots are $\sqrt[3]{2}$, $\sqrt[3]{2}\,\omega$ and $\sqrt[3]{2}\,\omega^2$, where $\omega=\frac{-1+i\sqrt{3}}{2}$ satisfies $\omega^3=1$. Only the first is real, and $\mathbb{Q}(\sqrt[3]{2}) \subseteq \mathbb{R}$, so every automorphism sends $\sqrt[3]{2}$ to itself: $\mathrm{Aut}(\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q})=\{\mathrm{id}\}$, with a single element even though the degree is $3$. The field is missing roots to have symmetries. In [[Splitting Field]] we fix this by adjoining all the roots.

## Exercises

>[!ejercicio] Exercise
> Prove that $\mathrm{Aut}(\mathbb{Q}(\sqrt{2},\sqrt{3})/\mathbb{Q})$ has at most $4$ elements.
>>[!demostracion]- Solution
>> An automorphism $\sigma$ sends $\sqrt{2}$ to a root of $x^2-2$, that is, to $\pm\sqrt{2}$, and $\sqrt{3}$ to $\pm\sqrt{3}$. Since every element of $\mathbb{Q}(\sqrt{2},\sqrt{3})$ has the form $a+b\sqrt{2}+c\sqrt{3}+d\sqrt{2}\sqrt{3}$, by the [[Tower Law]], $\sigma$ is determined by $\sigma(\sqrt{2})$ and $\sigma(\sqrt{3})$, and there are at most $2·2=4$ possibilities. In [[Fundamental Theorem of Galois Theory]] we will see that all four are automorphisms.

>[!ejercicio] Exercise
> Let $\sigma$ be an automorphism of $\mathbb{R}$. Prove that if $a \geq 0$, then $\sigma(a) \geq 0$.
>>[!demostracion]- Solution
>> If $a \geq 0$, then $a=b^2$ with $b=\sqrt{a} \in \mathbb{R}$, and $\sigma(a)=\sigma(b)^2 \geq 0$. (With a little more work, this shows that $\sigma$ respects the order and that the only automorphism of $\mathbb{R}$ is the identity.)

>[!ejercicio] Exercise
> Prove that $\mathrm{Aut}(\mathbb{Q}(i)/\mathbb{Q})$ has exactly $2$ elements.
>>[!demostracion]- Solution
>> By the **automorphisms of $K(\alpha)$**, there are at most $2$, because the minimal polynomial of $i$ is $x^2+1$. Complex conjugation restricted to $\mathbb{Q}(i)$, $a+bi \mapsto a-bi$, is an automorphism different from the identity, because it respects sums and products and is its own inverse. Hence there are exactly $2$.
