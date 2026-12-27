---
description: "Complex numbers from scratch: why we need them, their definition as pairs of reals, addition and multiplication, the complex plane, the conjugate, the modulus, the inverse 1/z and their basic properties."
---
The equation $x^2+1=0$ has no solution in the real numbers: the square of a real number is never negative, so $x^2+1 \geq 1$. For centuries this was accepted without fuss, until an awkward situation came up in the sixteenth century. Cardano's formula for solving $x^3=15x+4$ gives
$$
x=\sqrt[3]{2+\sqrt{-121}}+\sqrt[3]{2-\sqrt{-121}},
$$
with a square root of a negative number in the middle, even though the equation has the real solution $x=4$, because $4^3=64=15·4+4$. Bombelli dared to compute with $\sqrt{-1}$ as if it were just another number, with the single rule $\sqrt{-1}·\sqrt{-1}=-1$, and he got exactly $4$, as we see in an exercise at the end. In other words, to find *real* solutions one had to pass through numbers that are not real.

The complex numbers are the orderly way of doing that: we add a number $i$ with $i^2=-1$ and compute with the usual rules. In this article we see how they are defined, how they are added and multiplied, how they are drawn in a plane, and three tools the guide uses all the time: the conjugate, the modulus and the inverse $1/z$.

## The definition

We want a number $i$ with $i^2=-1$ and we want to be able to add and multiply as always. If that were possible, a number like $a+bi$, with $a,b$ real, would be multiplied by another one by distributing:
$$
(a+bi)(c+di)=ac+adi+bci+bd\,i^2=(ac-bd)+(ad+bc)i.
$$
This computation does not prove that $i$ exists, but it tells us what the rule for the product has to be. The definition takes that rule as its starting point, using only pairs of real numbers, which we know exist.

>[!definicion] Definition
> A **complex number** is an ordered pair $(a,b)$ of real numbers. The set of complex numbers is denoted $\mathbb{C}$, and on it we define the sum and the product
> $$
> (a,b)+(c,d)=(a+c,\;b+d), \qquad (a,b)·(c,d)=(ac-bd,\;ad+bc).
> $$

Pairs of the form $(a,0)$ are added and multiplied just like the reals: $(a,0)+(c,0)=(a+c,0)$ and $(a,0)(c,0)=(ac,0)$. That is why we identify the real number $a$ with the pair $(a,0)$, and so $\mathbb{R} \subseteq \mathbb{C}$. We set $i=(0,1)$. Then
$$
i^2=(0,1)(0,1)=(0·0-1·1,\;0·1+1·0)=(-1,0)=-1,
$$
and every pair can be written as $(a,b)=(a,0)+(b,0)(0,1)=a+bi$. From now on we always write $a+bi$. The number $a$ is the **real part** of $z=a+bi$, written $\mathrm{Re}(z)$, and $b$ is the **imaginary part**, $\mathrm{Im}(z)$. Two complex numbers are equal if and only if they have the same real part and the same imaginary part, because they are ordered pairs.

In practice, the definition says that we compute as with polynomials in the letter $i$, replacing $i^2$ by $-1$ every time it appears. For example,
$$
(2+3i)(1-i)=2-2i+3i-3i^2=2+i+3=5+i.
$$
The powers of $i$ repeat every four: $i^1=i$, $i^2=-1$, $i^3=-i$, $i^4=1$, and then $i^5=i$ again.

With these operations, $\mathbb{C}$ satisfies all the usual rules of computation: addition and multiplication are commutative and associative, multiplication distributes over addition, $0$ and $1$ are identities, and every $z$ has an opposite $-z=-a-bi$. Commutativity can be seen directly in the formula for the product, which does not change if $(a,b)$ and $(c,d)$ are swapped. Associativity of the product is a computation: both sides of $\big((a+bi)(c+di)\big)(e+fi)=(a+bi)\big((c+di)(e+fi)\big)$ give
$$
(ace-adf-bcf-bde)+(acf+ade+bce-bdf)\,i.
$$
The only thing missing for a **field**, in the sense of [[Definition of a Field]], is that every $z \neq 0$ has an inverse. We see this below, with the conjugate.

## The complex plane

Since a complex number is a pair of reals, it can be drawn as a point of the plane: $a+bi$ is the point with coordinates $(a,b)$. The horizontal axis holds the reals and is called the **real axis**; the vertical one holds the real multiples of $i$ and is called the **imaginary axis**.

![[complejos-plano-y-conjugado.svg|The complex plane with the blue point z equals 3 plus 2i, its orange conjugate 3 minus 2i reflected below the horizontal axis, and a green segment from the origin to z that measures the square root of 13|360]]

*The number $z=3+2i$ (blue) is the point $(3,2)$. Its conjugate $\overline{z}=3-2i$ (orange) is its reflection in the real axis, and the green segment measures $|z|=\sqrt{13}$.*

Addition has an immediate geometric interpretation: the coordinates are added, so $z+w$ is the fourth vertex of the parallelogram whose sides are the segments from $0$ to $z$ and from $0$ to $w$. It is the same rule by which vectors are added in physics.

![[complejos-suma-paralelogramo.svg|The blue arrow to z equals 1 plus 2i and the orange arrow to w equals 3 plus i form a turquoise parallelogram whose green diagonal reaches z plus w equals 4 plus 3i|400]]

*The sum $z+w$ (green) is the diagonal of the parallelogram formed by $z$ (blue) and $w$ (orange).*

Multiplication also has a geometric meaning, which is more surprising: multiplying by a complex number rotates and stretches the plane. We see this in [[Polar Form and Roots of Unity]]. For now, one case: $i(a+bi)=-b+ai$, and the point $(-b,a)$ is the point $(a,b)$ rotated a quarter turn about the origin. Multiplying by $i$ is rotating by $90°$.

## The conjugate

>[!definicion] Definition
> The **conjugate** of $z=a+bi$ is $\overline{z}=a-bi$.

In the plane, $\overline{z}$ is the reflection of $z$ in the real axis, as in the first figure. Conjugating twice gives back the original number, $\overline{\overline{z}}=z$. The conjugate gets along well with all the operations.

>[!general] Properties of the conjugate
>>[!teorema] Theorem
>> For all $z,w \in \mathbb{C}$, with $z=a+bi$:
>> 1. $\overline{z+w}=\overline{z}+\overline{w}$ and $\overline{zw}=\overline{z}\;\overline{w}$.
>> 2. $z+\overline{z}=2a$ and $z\,\overline{z}=a^2+b^2$. In particular, $z\,\overline{z}$ is a real number greater than or equal to $0$, and it is $0$ only if $z=0$.
>> 3. $z$ is real if and only if $z=\overline{z}$.
>
>>[!demostracion] Proof
>> Let $w=c+di$.
>> 1. $\overline{z+w}=(a+c)-(b+d)i=(a-bi)+(c-di)$. For the product, $zw=(ac-bd)+(ad+bc)i$, so $\overline{zw}=(ac-bd)-(ad+bc)i$, and on the other hand $\overline{z}\;\overline{w}=(a-bi)(c-di)=(ac-bd)+(-ad-bc)i$, which is the same.
>> 2. $z+\overline{z}=(a+bi)+(a-bi)=2a$ and $z\,\overline{z}=(a+bi)(a-bi)=a^2-abi+abi-b^2i^2=a^2+b^2$. A sum of squares of reals is $\geq 0$, and it is $0$ only if $a=b=0$.
>> 3. $z=\overline{z}$ says $a+bi=a-bi$, that is, $2b=0$, or $b=0$.

The first property has a consequence that the guide uses a lot. If $f(x)=c_nx^n+\cdots+c_1x+c_0$ has real coefficients and $f(z)=0$, then, conjugating and using that $\overline{c_k}=c_k$,
$$
0=\overline{f(z)}=c_n\overline{z}^n+\cdots+c_1\overline{z}+c_0=f(\overline{z}).
$$
That is, **the non-real roots of a real polynomial come in conjugate pairs**. For example, the roots of $x^2+2x+5$ are $-1+2i$ and $-1-2i$. This reappears in [[Polynomials with Real Coefficients]].

## The modulus

>[!definicion] Definition
> The **modulus** of $z=a+bi$ is the real number $|z|=\sqrt{a^2+b^2}$.

By the Pythagorean theorem, $|z|$ is the distance from the point $(a,b)$ to the origin, and $|z-w|$ is the distance between $z$ and $w$. If $z$ is real, $|z|=\sqrt{a^2}$ is the usual absolute value. By property 2 of the conjugate,
$$
|z|^2=z\,\overline{z},
$$
and this equality is the most convenient way to work with the modulus, because it avoids square roots.

>[!general] Properties of the modulus
>>[!teorema] Theorem
>> For all $z,w \in \mathbb{C}$:
>> 1. $|z| \geq 0$, and $|z|=0$ if and only if $z=0$.
>> 2. $|zw|=|z|\,|w|$ and $|\overline{z}|=|z|$.
>> 3. $|\mathrm{Re}(z)| \leq |z|$.
>> 4. **Triangle inequality:** $|z+w| \leq |z|+|w|$.
>
>>[!demostracion] Proof
>> 1. This is property 2 of the conjugate.
>> 2. By the properties of the conjugate, $|zw|^2=zw\,\overline{zw}=z\,\overline{z}\,w\,\overline{w}=|z|^2|w|^2$. Since both moduli are $\geq 0$, we can take square roots. Moreover, $|\overline{z}|^2=a^2+(-b)^2=|z|^2$.
>> 3. $|a|=\sqrt{a^2} \leq \sqrt{a^2+b^2}$.
>> 4. Using $|u|^2=u\,\overline{u}$,
>> $$
>> |z+w|^2=(z+w)(\overline{z}+\overline{w})=|z|^2+|w|^2+z\overline{w}+\overline{z\overline{w}}=|z|^2+|w|^2+2\,\mathrm{Re}(z\overline{w}),
>> $$
>> where we used $u+\overline{u}=2\,\mathrm{Re}(u)$ with $u=z\overline{w}$. By part 3 and part 2, $\mathrm{Re}(z\overline{w}) \leq |z\overline{w}|=|z|\,|w|$, so $|z+w|^2 \leq |z|^2+|w|^2+2|z||w|=(|z|+|w|)^2$. Taking square roots gives the inequality.

In the picture of the parallelogram, the triangle inequality says that the diagonal is no longer than the two sides together: going from $0$ to $z+w$ in a straight line is no longer than going by way of $z$. It is one of the tools in the proof of the [[Fundamental Theorem of Algebra]].

The rule $|zw|=|z||w|$ hides an identity about integers. Squaring it with $z=a+bi$ and $w=c+di$:
$$
(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2.
$$
The product of two sums of two squares is again a sum of two squares. For example, $5=1^2+2^2$ and $13=2^2+3^2$, and with $a=1,b=2,c=2,d=3$ we get $65=(2-6)^2+(3+4)^2=4^2+7^2$. This identity is the starting point of [[Sums of Two Squares]].

## The inverse

To divide by $z=a+bi \neq 0$, the idea is to multiply top and bottom by the conjugate, which turns the denominator into the real number $z\,\overline{z}=|z|^2$.

>[!general] Inverse of a complex number
>>[!teorema] Theorem
>> Every $z \neq 0$ has a multiplicative inverse, namely
>> $$
>> \frac{1}{z}=\frac{\overline{z}}{|z|^2}=\frac{a}{a^2+b^2}-\frac{b}{a^2+b^2}\,i.
>> $$
>> Consequently, $\mathbb{C}$ is a field.
>
>>[!demostracion] Proof
>> Since $z \neq 0$, $|z|^2=a^2+b^2$ is a real number other than $0$, and $z·\dfrac{\overline{z}}{|z|^2}=\dfrac{z\,\overline{z}}{|z|^2}=\dfrac{|z|^2}{|z|^2}=1$. We already saw the other rules of a field at the beginning.

For example, $\dfrac{1}{3+4i}=\dfrac{3-4i}{25}=\dfrac{3}{25}-\dfrac{4}{25}i$, and to divide two complex numbers we multiply by the conjugate of the denominator:
$$
\frac{1+2i}{3-i}=\frac{(1+2i)(3+i)}{(3-i)(3+i)}=\frac{3+i+6i+2i^2}{9+1}=\frac{1+7i}{10}.
$$
From the inverse we also get $\left|\frac{1}{z}\right|=\frac{1}{|z|}$, because $|z|·\left|\frac{1}{z}\right|=\left|z·\frac{1}{z}\right|=1$. In particular, if $|z|=1$, then $\frac{1}{z}=\overline{z}$: for the points of the circle of radius $1$, inverting is the same as conjugating. This fact is used in [[Dihedral Group]] and in [[Cyclotomic Extensions]].

## Quadratic equations

With $i$ available, every equation $ax^2+bx+c=0$ with real coefficients and $a \neq 0$ has a solution. Completing the square, the equation is equivalent to $\left(x+\frac{b}{2a}\right)^2=\frac{b^2-4ac}{4a^2}$. If $\Delta=b^2-4ac<0$, the right-hand side is $-\frac{|\Delta|}{4a^2}$, and its square roots are $\pm i\frac{\sqrt{|\Delta|}}{2a}$, because $\left(i\frac{\sqrt{|\Delta|}}{2a}\right)^2=-\frac{|\Delta|}{4a^2}$. Therefore
$$
x=\frac{-b \pm i\sqrt{|\Delta|}}{2a}.
$$
For $x^2+2x+5$, $\Delta=4-20=-16$ and $x=\frac{-2 \pm 4i}{2}=-1 \pm 2i$, two conjugate roots, as the section on the conjugate predicts. That *every* polynomial, of any degree and even with complex coefficients, has roots in $\mathbb{C}$ is the [[Fundamental Theorem of Algebra]].

## Exercises

>[!ejercicio] Exercise
> Check that $(2+i)^3=2+11i$ and that $(2-i)^3=2-11i$. Since $\sqrt{-121}=11i$, deduce that Cardano's formula from the beginning gives $x=(2+i)+(2-i)=4$.
>>[!demostracion]- Solution
>> $(2+i)^2=4+4i+i^2=3+4i$, and $(3+4i)(2+i)=6+3i+8i+4i^2=2+11i$. Conjugating, $(2-i)^3=\overline{(2+i)^3}=2-11i$. So $2+\sqrt{-121}=2+11i$ has $2+i$ as a cube root and $2-\sqrt{-121}=2-11i$ has $2-i$, and the sum is $(2+i)+(2-i)=4$.

>[!ejercicio] Exercise
> Write the numbers $(1+i)^4$, $\dfrac{2-i}{1+i}$ and $i^{2027}$ in the form $a+bi$.
>>[!demostracion]- Solution
>> $(1+i)^2=1+2i+i^2=2i$, so $(1+i)^4=(2i)^2=-4$. Next, $\dfrac{2-i}{1+i}=\dfrac{(2-i)(1-i)}{(1+i)(1-i)}=\dfrac{2-2i-i+i^2}{2}=\dfrac{1-3i}{2}$. Finally, the powers of $i$ repeat every $4$ and $2027=4·506+3$, so $i^{2027}=i^3=-i$.

>[!ejercicio] Exercise
> Find the $z \in \mathbb{C}$ with $z^2=-8+6i$.
>>[!demostracion]- Solution
>> Let $z=a+bi$. Then $z^2=(a^2-b^2)+2ab\,i$, and we have to solve $a^2-b^2=-8$ and $ab=3$. Moreover, taking moduli, $|z|^2=|z^2|=|-8+6i|=\sqrt{64+36}=10$, that is, $a^2+b^2=10$. Adding and subtracting with $a^2-b^2=-8$ gives $a^2=1$ and $b^2=9$. Since $ab=3>0$, $a$ and $b$ have the same sign, and the solutions are $z=1+3i$ and $z=-1-3i$. Indeed, $(1+3i)^2=1+6i+9i^2=-8+6i$.

>[!ejercicio] Exercise
> Prove that $|z|=1$ if and only if $z \neq 0$ and $\dfrac{1}{z}=\overline{z}$. Deduce that if $|z|=|w|=1$, then $|zw|=1$ and $\left|\frac{1}{z}\right|=1$.
>>[!demostracion]- Solution
>> If $|z|=1$, then $z \neq 0$ and $\frac{1}{z}=\frac{\overline{z}}{|z|^2}=\overline{z}$. Conversely, if $\frac{1}{z}=\overline{z}$, then $z\,\overline{z}=1$, that is, $|z|^2=1$, and $|z|=1$. If $|z|=|w|=1$, by the properties of the modulus $|zw|=|z||w|=1$ and $\left|\frac{1}{z}\right|=|\overline{z}|=|z|=1$. This says that the complex numbers of modulus $1$ are closed under products and inverses; in [[Polar Form and Roots of Unity]] we see that they form a group.

>[!ejercicio] Exercise
> Prove that $|z+w|^2+|z-w|^2=2|z|^2+2|w|^2$, and interpret it in the parallelogram of $z$ and $w$.
>>[!demostracion]- Solution
>> As in the proof of the triangle inequality, $|z+w|^2=|z|^2+|w|^2+2\,\mathrm{Re}(z\overline{w})$, and replacing $w$ by $-w$, $|z-w|^2=|z|^2+|w|^2-2\,\mathrm{Re}(z\overline{w})$. Adding, the terms with $\mathrm{Re}$ cancel. In the parallelogram, $|z+w|$ and $|z-w|$ are the two diagonals, and $|z|$ and $|w|$ are the sides: the sum of the squares of the diagonals is the sum of the squares of the four sides.
