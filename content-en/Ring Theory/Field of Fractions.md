---
description: "The field of fractions of an integral domain, built the way Q is built from Z: pairs of elements with the rule for equivalent fractions, with its universal property and the examples Q, K(x) and Q(i)."
---
The rationals are built from the integers by adding divisions: a fraction $\frac{a}{b}$ is a pair of integers, with $b \neq 0$, and two fractions are equal when $ad=bc$. The same construction works in any integral domain, and it gives the smallest field that contains it. It is the tool that lets us, for example, pass from polynomials with integer coefficients to polynomials with rational coefficients in Gauss's lemma from [[Irreducible Polynomials]].

Let $D$ be an integral domain, as in [[Integral Domains and Fields]].

## The Construction

Before the definition, it helps to understand where the rule comes from. A fraction is written with two integers, but many different pairs represent the same number: $\frac{1}{2}$, $\frac{2}{4}$ and $\frac{-3}{-6}$ are the same. If we already knew how to divide, we would say that $\frac{a}{b}=\frac{c}{d}$ when $a·b^{-1}=c·d^{-1}$. But in $D$ there are no inverses, so we multiply that equality by $bd$ to remove them, and we are left with $ad=bc$, a condition that only uses the multiplication of $D$. The idea, then, is to take all pairs $(a,b)$ and declare equal those that satisfy this condition, that is, to form the classes of an [[Equivalence Relations|equivalence relation]].

The figure shows the case $D=\mathbb{Z}$, drawing the pair $(a,b)$ at the point with coordinates $(b,a)$. The condition $ad=bc$ says that $(b,a)$ and $(d,c)$ lie on the same line through the origin, so each fraction is a line, and its slope $\frac{a}{b}$ is exactly the rational number it represents.

![[anillos-fracciones-como-rectas.svg|A grid of points with integer coordinates b, horizontal, and a, vertical; the vertical axis is dotted because b is zero there; several colored lines pass through the origin and through the points that represent the same fraction, labeled one half, one, zero and minus two|440]]

*Each pair $(a,b)$ with $b \neq 0$ is a point. Equivalent pairs fall on the same line through the origin: in blue those of $\frac{1}{2}$, such as $(1,2)$, $(2,4)$ and $(-2,-4)$; in green those of $1$; in purple those of $-2$; in orange, on the horizontal axis, those of $0$. The dotted vertical axis has no fractions, because there the denominator is $0$.*

>[!definicion] Definition
> On the set of pairs $(a,b)$ with $a,b \in D$ and $b \neq 0$, we define $(a,b) \sim (c,d)$ if $ad=bc$. The class of $(a,b)$ is written $\frac{a}{b}$, and the set of classes is the **field of fractions** $\mathrm{Frac}(D)$, with the operations
> $$
> \frac{a}{b}+\frac{c}{d}=\frac{ad+bc}{bd}, \qquad \frac{a}{b}·\frac{c}{d}=\frac{ac}{bd}.
> $$

The formulas for the operations are the ones from school: to add, we pass to a common denominator $bd$. The statement uses the word **homomorphism**: a function $\varphi$ between rings that respects addition, multiplication and the one, that is, $\varphi(a+b)=\varphi(a)+\varphi(b)$, $\varphi(ab)=\varphi(a)\varphi(b)$ and $\varphi(1)=1$. They are studied in detail in [[Ring Homomorphisms]]; here that definition is enough. There are several things to check, and almost all of them use the fact that $D$ has no zero divisors. That the operations are **well defined** means that the result does not depend on which pair is chosen to represent each fraction: if instead of $\frac{1}{2}$ we write $\frac{2}{4}$, the sum must give the same fraction, even if we write it with a different pair.

>[!general] The field of fractions
>>[!teorema] Theorem
>> The relation $\sim$ is an equivalence relation, the operations are well defined, and with them $\mathrm{Frac}(D)$ is a field. The function $a \mapsto \frac{a}{1}$ is an injective homomorphism $D \to \mathrm{Frac}(D)$.
>
>>[!demostracion] Proof
>> **Equivalence.** It is reflexive and symmetric because $D$ is commutative. For transitivity, if $ad=bc$ and $cf=de$, multiplying the first by $f$ and using the second, $adf=bcf=bde$. So $d(af-be)=0$, and since $d \neq 0$ and $D$ is a domain, $af=be$, that is, $(a,b) \sim (e,f)$.
>>
>> **The operations.** The denominators $bd$ are not $0$, because $D$ is a domain. If $\frac{a}{b}=\frac{a'}{b'}$, that is, $ab'=a'b$, then $(ad+bc)b'd=(a'd+b'c)bd$, because expanding, the two sides give $ab'd^2+bb'cd$ and $a'bd^2+bb'cd$, which are equal. So the sum does not depend on the representative of the first fraction, and by symmetry not on that of the second either. The same happens with the product: $ac·b'd=a'c·bd$.
>>
>> **It is a field.** A useful tool is that we can **cancel**: if $c \neq 0$, then $\frac{ac}{bc}=\frac{a}{b}$, because $(ac)·b=(bc)·a$. The commutative ring axioms follow from those of $D$, with identities $\frac{0}{1}$ and $\frac{1}{1}$. For example, for distributivity,
>> $$
>> \frac{a}{b}·\frac{c}{d}+\frac{a}{b}·\frac{e}{f}=\frac{ac}{bd}+\frac{ae}{bf}=\frac{acbf+bdae}{b^2df}=\frac{b·a(cf+de)}{b·bdf}=\frac{a(cf+de)}{bdf}=\frac{a}{b}·\left(\frac{c}{d}+\frac{e}{f}\right),
>> $$
>> where in the next-to-last step we cancel $b \neq 0$. Commutativity of the two operations is immediate from the formulas, because $D$ is commutative, and associativity follows in the same way, by expanding both sides: for example, both ways of adding three fractions give $\frac{adf+bcf+bde}{bdf}$. The additive inverse of $\frac{a}{b}$ is $\frac{-a}{b}$, because $\frac{a}{b}+\frac{-a}{b}=\frac{ab-ba}{b^2}=\frac{0}{b^2}$, and $\frac{0}{b^2}=\frac{0}{1}$ because $0·1=b^2·0$. Also $\frac{1}{1} \neq \frac{0}{1}$, because $1·1 \neq 1·0$. Finally, if $\frac{a}{b} \neq \frac{0}{1}$, then $a \neq 0$, and $\frac{b}{a}$ is its inverse, because $\frac{a}{b}·\frac{b}{a}=\frac{ab}{ab}=\frac{1}{1}$, cancelling $ab \neq 0$.
>>
>> **The inclusion.** $\frac{a}{1}+\frac{c}{1}=\frac{a+c}{1}$ and $\frac{a}{1}·\frac{c}{1}=\frac{ac}{1}$, and if $\frac{a}{1}=\frac{0}{1}$, then $a·1=0·1$, so $a=0$.

We identify each $a \in D$ with $\frac{a}{1}$, so that $D \subseteq \mathrm{Frac}(D)$, and every element of the field is $a·b^{-1}$, a quotient of two elements of $D$.

## The Universal Property

>[!general] Universal property of the field of fractions
>>[!teorema] Theorem
>> Let $\iota: D \to K$ be an injective homomorphism from $D$ into a field $K$. Then there exists a unique homomorphism $\bar{\iota}: \mathrm{Frac}(D) \to K$ that extends $\iota$, given by $\bar{\iota}\left(\frac{a}{b}\right)=\iota(a)\iota(b)^{-1}$.
>
>>[!demostracion] Proof
>> Since $\iota$ is injective, $\iota(b) \neq 0$ for $b \neq 0$, so $\iota(b)^{-1}$ exists in $K$. The formula is well defined: if $ad=bc$, then $\iota(a)\iota(d)=\iota(b)\iota(c)$, and dividing by $\iota(b)\iota(d)$, $\iota(a)\iota(b)^{-1}=\iota(c)\iota(d)^{-1}$. It respects the operations because the usual rules for fractions hold in the field $K$. For example, for addition, writing $x=\iota(a)$, $y=\iota(b)$, $z=\iota(c)$ and $w=\iota(d)$,
>> $$
>> \bar{\iota}\left(\frac{a}{b}+\frac{c}{d}\right)=\iota(ad+bc)\,\iota(bd)^{-1}=(xw+yz)(yw)^{-1}=xy^{-1}+zw^{-1}=\bar{\iota}\left(\frac{a}{b}\right)+\bar{\iota}\left(\frac{c}{d}\right),
>> $$
>> where we used that $(yw)^{-1}=y^{-1}w^{-1}$ in $K$. The product is more direct: $\iota(ac)\iota(bd)^{-1}=xz·y^{-1}w^{-1}=(xy^{-1})(zw^{-1})$. Also, $\bar{\iota}\left(\frac{1}{1}\right)=1$. It is unique because a field homomorphism that extends $\iota$ must send $\frac{a}{b}=a·b^{-1}$ to $\iota(a)\iota(b)^{-1}$.

In words: the field of fractions is the smallest field that contains $D$. Every field $K$ that contains a copy of $D$ contains a copy of $\mathrm{Frac}(D)$, made up of the quotients of elements of that copy.

## Examples

- **$\mathrm{Frac}(\mathbb{Z})=\mathbb{Q}$**, by construction.
- **$\mathrm{Frac}(K[x])=K(x)$**, the field of **rational functions** $\frac{f(x)}{g(x)}$ with $g \neq 0$. It should not be confused with $K[x]$: in $K(x)$ we can divide by $x$.
- **$\mathrm{Frac}(\mathbb{Z}[i])=\mathbb{Q}(i)$.** By the universal property, the inclusion $\mathbb{Z}[i] \subseteq \mathbb{C}$ gives an injective homomorphism $\mathrm{Frac}(\mathbb{Z}[i]) \to \mathbb{C}$, whose image consists of the quotients $\frac{a+bi}{c+di}$. Multiplying top and bottom by $c-di$, every quotient has the form $r+si$ with $r,s \in \mathbb{Q}$, so the image is $\mathbb{Q}(i)$.
- **A field is its own field of fractions**, because we can already divide.

## Exercises

>[!ejercicio] Exercise
> Prove that the field of fractions of $\mathbb{Z}[\sqrt{2}]$ is $\mathbb{Q}(\sqrt{2})$.
>>[!demostracion]- Solution
>> As in the example of $\mathbb{Z}[i]$, the inclusion into $\mathbb{R}$ identifies $\mathrm{Frac}(\mathbb{Z}[\sqrt{2}])$ with the quotients $\frac{a+b\sqrt{2}}{c+d\sqrt{2}}$. Multiplying top and bottom by $c-d\sqrt{2}$, which is not $0$ because $\sqrt{2}$ is irrational, the denominator becomes $c^2-2d^2 \in \mathbb{Z}$, which is not $0$. So each quotient is $r+s\sqrt{2}$ with $r,s \in \mathbb{Q}$. Conversely, $r+s\sqrt{2}$ with $r=\frac{m}{k}$ and $s=\frac{n}{k}$ is $\frac{m+n\sqrt{2}}{k}$.

>[!ejercicio] Exercise
> Why does the construction not work for $\mathbb{Z}_6$?
>>[!demostracion]- Solution
>> Transitivity fails. With $a=2$, $b=1$, $c=0$, $d=3$, $e=0$, $f=1$: $(2,1) \sim (0,3)$ because $2·3=0=1·0$, and $(0,3) \sim (0,1)$ because $0·1=3·0$, but $(2,1) \not\sim (0,1)$, because $2·1 \neq 1·0$. That is, $2$ "would be equal to $0$" by passing through $\frac{0}{3}$. The problem is the zero divisor: $2·3=0$. In fact, no ring with zero divisors lies inside a field.

>[!ejercicio] Exercise
> Prove that every field $K$ of characteristic $0$ contains a copy of $\mathbb{Q}$.
>>[!demostracion]- Solution
>> By [[Characteristic and Prime Field]], the homomorphism $\mathbb{Z} \to K$, $n \mapsto n·1$, is injective if the characteristic is $0$. By the universal property, it extends to a homomorphism $\mathbb{Q}=\mathrm{Frac}(\mathbb{Z}) \to K$, which is injective because every homomorphism from a field to a nonzero ring is injective, as shown in an exercise of [[Ring Homomorphisms]].
