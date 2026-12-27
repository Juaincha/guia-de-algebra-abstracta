---
description: "The polar form of a complex number, why multiplying complex numbers means rotating and stretching, De Moivre's formula, the nth roots of unity as vertices of a regular polygon, primitive roots, the cyclic group they form, and the nth roots of any complex number."
---
In [[Complex Numbers]] we saw that adding complex numbers is adding vectors in the plane, and that multiplying by $i$ rotates the plane a quarter turn. But in the form $a+bi$ the general product, $(ac-bd)+(ad+bc)i$, does not reveal any geometry. To see it, we have to describe each point differently: not by its two coordinates, but by its distance from the origin and its angle. With that description, the product becomes very simple: distances multiply and angles add.

In this article we look at this **polar form**, De Moivre's formula for powers, and its most important consequence for algebra: the solutions of $z^n=1$, which are the vertices of a regular polygon and form a cyclic group. These roots of unity appear in [[Dihedral Group]], in [[Cyclotomic Extensions]] and in the characters of [[Definition of a Representation]]. We use sine and cosine with their addition formulas, and we measure angles in radians: a full turn is $2\pi$.

## The argument and the polar form

Let $z=a+bi \neq 0$ and $r=|z|=\sqrt{a^2+b^2}$. The point $\frac{z}{r}=\frac{a}{r}+\frac{b}{r}i$ has modulus $1$, so it lies on the circle of radius $1$ centered at the origin. Every point of that circle is of the form $(\cos\theta,\sin\theta)$ for some angle $\theta$, measured counterclockwise from the positive real axis. Hence $\frac{a}{r}=\cos\theta$ and $\frac{b}{r}=\sin\theta$, and
$$
z=r(\cos\theta+i\sin\theta).
$$

>[!definicion] Definition
> Let $z \neq 0$. An **argument** of $z$ is an angle $\theta$ such that $z=|z|(\cos\theta+i\sin\theta)$. This way of writing $z$ is its **polar form**.

The argument is not unique: if $\theta$ works, so do $\theta+2\pi$, $\theta-2\pi$ and in general $\theta+2\pi k$ with $k \in \mathbb{Z}$, because going around a full turn returns to the same point. Conversely, two arguments of $z$ give the same point of the circle, so they differ by an integer multiple of $2\pi$. With that caveat, $z$ is determined by its modulus and its argument: two nonzero complex numbers are equal if and only if they have the same modulus and their arguments differ by a multiple of $2\pi$.

**Examples.**
- $1+i$ has modulus $\sqrt{2}$ and makes an angle of $45°$ with the real axis: $1+i=\sqrt{2}\left(\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}\right)$.
- $-2=2(\cos\pi+i\sin\pi)$, and $i=\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}$.
- $-1+\sqrt{3}\,i$ has modulus $\sqrt{1+3}=2$, and $\cos\theta=-\frac12$, $\sin\theta=\frac{\sqrt3}{2}$ give $\theta=\frac{2\pi}{3}$: $-1+\sqrt3\,i=2\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right)$.

## Multiplying is rotating and stretching

>[!general] Product in polar form
>>[!teorema] Theorem
>> If $z=r(\cos\alpha+i\sin\alpha)$ and $w=s(\cos\beta+i\sin\beta)$, then
>> $$
>> zw=rs\big(\cos(\alpha+\beta)+i\sin(\alpha+\beta)\big).
>> $$
>> That is, the modulus of the product is the product of the moduli, and an argument of the product is the sum of the arguments.
>
>>[!demostracion] Proof
>> Multiplying,
>> $$
>> (\cos\alpha+i\sin\alpha)(\cos\beta+i\sin\beta)=(\cos\alpha\cos\beta-\sin\alpha\sin\beta)+i(\sin\alpha\cos\beta+\cos\alpha\sin\beta).
>> $$
>> By the addition formulas, the real part is $\cos(\alpha+\beta)$ and the imaginary part is $\sin(\alpha+\beta)$. Multiplying by $rs$ gives the result.

![[complejos-producto-rotacion.svg|Three arrows from the origin: blue to z with angle alpha, orange to w with angle beta, and green to zw with angle alpha plus beta and longer than the other two|400]]

*The product $zw$ (green) has as its angle the sum of the angles of $z$ (blue) and $w$ (orange), and as its length the product of their lengths. The dotted line is the circle of radius $1$.*

Seen as a function, multiplying by a fixed $w$, $z \mapsto wz$, takes each point of the plane, rotates it by the angle $\beta$ of $w$ and moves it away from the origin by multiplying its distance by $|w|$. If $|w|=1$, it is just a rotation. Thus multiplying by $i=\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}$ is rotating by $90°$, as we saw in [[Complex Numbers]], and multiplying by $-1$ is rotating by $180°$. Now we understand why $i^2=-1$: two rotations by $90°$ make a rotation by $180°$.

The product formula also gives the formula for the inverse. Since $(\cos\theta+i\sin\theta)(\cos(-\theta)+i\sin(-\theta))=\cos 0+i\sin 0=1$,
$$
\frac{1}{r(\cos\theta+i\sin\theta)}=\frac{1}{r}\big(\cos(-\theta)+i\sin(-\theta)\big),
$$
and since $\cos(-\theta)=\cos\theta$ and $\sin(-\theta)=-\sin\theta$, if $r=1$ this is the conjugate, in agreement with [[Complex Numbers]].

**Exponential notation.** It is customary to abbreviate
$$
e^{i\theta}=\cos\theta+i\sin\theta.
$$
For us it is only an abbreviation, although it is chosen to agree with the exponential function from calculus: what justifies it is that, with it, the previous theorem reads $e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$, the same rule that powers satisfy. With this notation, every $z \neq 0$ can be written $z=r\,e^{i\theta}$ with $r=|z|$, and we have $e^{i·0}=1$, $e^{i\pi}=-1$, $e^{2\pi i}=1$, $\overline{e^{i\theta}}=e^{-i\theta}$ and $|e^{i\theta}|=1$. This is the notation used, for example, in [[Dihedral Group]] and in the [[Fundamental Theorem of Algebra]].

## De Moivre's formula

If multiplying by $z$ adds its angle, multiplying $n$ times by $z$ adds its angle $n$ times.

>[!general] De Moivre's formula
>>[!teorema] Theorem
>> For every angle $\theta$ and every integer $n$,
>> $$
>> (\cos\theta+i\sin\theta)^n=\cos(n\theta)+i\sin(n\theta),
>> $$
>> that is, $(e^{i\theta})^n=e^{in\theta}$. Consequently, $(r\,e^{i\theta})^n=r^n e^{in\theta}$.
>
>>[!demostracion] Proof
>> For $n=0$ both sides are $1$. If it holds for $n \geq 0$, then by the **product in polar form** $(e^{i\theta})^{n+1}=e^{in\theta}e^{i\theta}=e^{i(n+1)\theta}$, so by induction it holds for all $n \geq 0$. For $n=-m$ with $m>0$, since $e^{im\theta}e^{-im\theta}=e^{0}=1$, we have $(e^{i\theta})^{-m}=\big((e^{i\theta})^m\big)^{-1}=(e^{im\theta})^{-1}=e^{-im\theta}$. The last claim follows from $(r\,e^{i\theta})^n=r^n(e^{i\theta})^n$, which holds because the product is commutative.

**Examples.**
- Since $1+i=\sqrt2\,e^{i\pi/4}$, we have $(1+i)^8=(\sqrt2)^8e^{2\pi i}=16$, and $(1+i)^{10}=32\,e^{i\,10\pi/4}=32\,e^{i\pi/2}·e^{2\pi i}=32i$. Doing these computations in the form $a+bi$ would take ten multiplications.
- **Trigonometric formulas.** With $n=3$ and $c=\cos\theta$, $s=\sin\theta$, expanding the cube,
$$
\cos 3\theta+i\sin 3\theta=(c+is)^3=(c^3-3cs^2)+i(3c^2s-s^3).
$$
Equating real parts and using $s^2=1-c^2$, $\cos 3\theta=c^3-3c(1-c^2)=4c^3-3c$. This is the formula used in [[Straightedge and Compass Constructions]] to prove that an angle of $60°$ cannot be trisected.

## The roots of unity

>[!definicion] Definition
> Let $n \geq 1$. An **$n$th root of unity** is a $z \in \mathbb{C}$ with $z^n=1$.

In the reals, $z^n=1$ has only the solutions $1$, and $-1$ if $n$ is even. In the complex numbers there are exactly $n$.

>[!general] The nth roots of unity
>>[!teorema] Theorem
>> Let $n \geq 1$ and $\zeta_n=e^{2\pi i/n}$. The $n$th roots of unity are exactly the $n$ distinct numbers
>> $$
>> 1,\ \zeta_n,\ \zeta_n^2,\ \dots,\ \zeta_n^{n-1}, \qquad \zeta_n^k=e^{2\pi i k/n}=\cos\frac{2\pi k}{n}+i\sin\frac{2\pi k}{n}.
>> $$
>> They are the vertices of a regular polygon with $n$ sides inscribed in the circle of radius $1$, with one vertex at $1$.
>
>>[!demostracion] Proof
>> By **De Moivre**, $(\zeta_n^k)^n=e^{2\pi i k}=\cos(2\pi k)+i\sin(2\pi k)=1$, so they are all roots. They are distinct because their arguments $\frac{2\pi k}{n}$, with $0 \leq k \leq n-1$, lie in $[0,2\pi)$: two different ones differ by a number between $0$ and $2\pi$, which is not a multiple of $2\pi$.
>>
>> Conversely, let $z^n=1$. Taking moduli, $|z|^n=1$, and since $|z|$ is a positive real number, $|z|=1$. We write $z=e^{i\theta}$. By **De Moivre**, $e^{in\theta}=1=e^{i·0}$, so $n\theta$ is an argument of $1$ and therefore $n\theta=2\pi m$ for some integer $m$. Dividing $m$ by $n$, $m=nq+k$ with $0 \leq k \leq n-1$, and then $\theta=\frac{2\pi k}{n}+2\pi q$, which is an argument of $\zeta_n^k$. Hence $z=\zeta_n^k$.
>>
>> Finally, the $\zeta_n^k$ have modulus $1$ and arguments $\frac{2\pi k}{n}$ separated by the same angle $\frac{2\pi}{n}$, so they are the vertices of a regular polygon.

![[complejos-raices-sextas.svg|A regular hexagon inscribed in the unit circle with vertices 1 in gray, zeta and zeta to the fifth in orange, zeta squared and zeta to the fourth in blue, and zeta cubed in green; an orange arc marks the angle 2 pi over 6|380]]

*The sixth roots of unity, with $\zeta=\zeta_6$. Each one has the color of its order: $1$ (gray) has order $1$, $\zeta^3=-1$ (green) order $2$, $\zeta^2$ and $\zeta^4$ (blue) order $3$, and $\zeta$ and $\zeta^5$ (orange) order $6$.*

For example, $\zeta_4=i$ and the fourth roots are $1,i,-1,-i$, the vertices of a square. The sixth roots are $\pm1$ and $\pm\frac12\pm\frac{\sqrt3}{2}i$. The cube roots are $1$ and $-\frac12\pm\frac{\sqrt3}{2}i$, which are the sixth roots $1,\zeta_6^2,\zeta_6^4$: in general, every $d$th root of unity is also an $n$th root when $d \mid n$.

## The group of roots of unity

Let us write $\mu_n$ for the set of $n$th roots of unity. If $z^n=1$ and $w^n=1$, then $(zw)^n=z^nw^n=1$ and $\left(\frac1z\right)^n=\frac{1}{z^n}=1$. So $\mu_n$ contains $1$ and is closed under products and inverses. Moreover, the product on $\mu_n$ is associative and commutative because the product on $\mathbb{C}$ is. A set with an operation like this, associative, with an identity and with inverses, is what is called a **group**, studied in depth starting from [[Definitions of a Group]].

What is special about $\mu_n$ is that all its elements are powers of a single one, $\zeta_n$, and that multiplying them means adding exponents:
$$
\zeta_n^k\,\zeta_n^l=\zeta_n^{k+l}, \qquad \zeta_n^{k}=\zeta_n^{l} \text{ if and only if } k \equiv l \pmod n.
$$
The second rule comes from the previous proof: $\zeta_n^k=\zeta_n^l$ means $\zeta_n^{k-l}=1$, and that happens if and only if $\frac{2\pi(k-l)}{n}$ is a multiple of $2\pi$, that is, if $n \mid k-l$. Therefore, multiplying in $\mu_n$ is the same as adding exponents modulo $n$, as on the clock of $\mathbb{Z}_n$ in [[Additive Group of Integers mod n]] and in [[Congruences]]. A group whose elements are all powers of one element is called **cyclic**; cyclic groups are studied in [[Cyclic Groups]], and $\mu_n$ is the example worth keeping in mind.

## Primitive roots

$\zeta_n$ is not the only element that generates $\mu_n$. In the figure, the powers of $\zeta^5$ are $\zeta^5,\zeta^{10}=\zeta^4,\zeta^{15}=\zeta^3,\zeta^2,\zeta,1$, all the roots, but those of $\zeta^2$ are only $\zeta^2,\zeta^4,1$.

>[!definicion] Definition
> The **order** of a root of unity $w$ is the smallest integer $m \geq 1$ with $w^m=1$. An $n$th root of unity is **primitive** if its order is $n$.

That $w$ has order $m$ means that its powers $1,w,\dots,w^{m-1}$ are distinct and then repeat, so $w$ generates $m$ roots. An $n$th root is primitive when its powers run through all of $\mu_n$.

>[!general] Order of a root of unity
>>[!teorema] Theorem
>> Let $d=\gcd(k,n)$. Then $\zeta_n^k$ has order $\frac{n}{d}$. In particular, $\zeta_n^k$ is primitive if and only if $\gcd(k,n)=1$, and there are exactly $\varphi(n)$ primitive roots, where $\varphi(n)$ is the number of integers between $1$ and $n$ coprime to $n$.
>
>>[!demostracion] Proof
>> Let $m \geq 1$. By the rule for exponents, $(\zeta_n^k)^m=\zeta_n^{km}=1$ if and only if $n \mid km$. We write $n=dn'$ and $k=dk'$, with $\gcd(n',k')=1$. Then $n \mid km$ is equivalent to $n' \mid k'm$, and by **Euclid's lemma**, from [[Greatest Common Divisor]], that is equivalent to $n' \mid m$. The smallest $m \geq 1$ satisfying this is $m=n'=\frac{n}{d}$. The order is $n$ exactly when $d=1$, and the $k$ between $0$ and $n-1$ with $\gcd(k,n)=1$ are $\varphi(n)$ in number (for $n=1$, the only one is $k=0$).

For $n=6$, the $k$ coprime to $6$ are $1$ and $5$, so the primitive ones are $\zeta_6$ and $\zeta_6^5$, the orange ones in the figure; $\zeta_6^2$ has order $\frac{6}{2}=3$ and $\zeta_6^3$ has order $\frac63=2$. For $n=12$, the primitive ones are $\zeta_{12}^k$ with $k=1,5,7,11$. Primitive roots are the main characters of [[Cyclotomic Extensions]], where we see that the Galois group of $\mathbb{Q}(\zeta_n)$ permutes them among themselves.

## nth roots of any complex number

The same reasoning solves $z^n=w$ for any $w \neq 0$.

>[!general] nth roots
>>[!teorema] Theorem
>> Let $w=s\,e^{i\varphi}$ with $s>0$, and $n \geq 1$. The equation $z^n=w$ has exactly $n$ solutions,
>> $$
>> z_k=\sqrt[n]{s}\;e^{i(\varphi+2\pi k)/n}, \qquad k=0,1,\dots,n-1,
>> $$
>> where $\sqrt[n]{s}$ is the positive real root. Equivalently, they are $z_0\,\zeta_n^k$: any one solution multiplied by the $n$th roots of unity.
>
>>[!demostracion] Proof
>> Let $z_0=\sqrt[n]{s}\,e^{i\varphi/n}$. By **De Moivre**, $z_0^n=s\,e^{i\varphi}=w$, so $z_0 \neq 0$. For any $z$, $z^n=w=z_0^n$ if and only if $\left(\frac{z}{z_0}\right)^n=1$, that is, if and only if $\frac{z}{z_0}=\zeta_n^k$ for some $0 \leq k \leq n-1$. The solutions are then the $n$ distinct numbers $z_0\zeta_n^k=\sqrt[n]{s}\,e^{i\varphi/n}e^{2\pi ik/n}=z_k$.

Geometrically, the $n$th roots of $w$ also form a regular polygon with $n$ sides, now of radius $\sqrt[n]{s}$ and rotated. For example, $8i=8\,e^{i\pi/2}$, and its cube roots are $2e^{i\pi/6}=\sqrt3+i$, $2e^{i5\pi/6}=-\sqrt3+i$ and $2e^{i3\pi/2}=-2i$, the vertices of an equilateral triangle. We can check one: $(-2i)^3=-8i^3=8i$.

## Exercises

>[!ejercicio] Exercise
> Write $\sqrt3+i$ in polar form and compute $(\sqrt3+i)^6$.
>>[!demostracion]- Solution
>> Its modulus is $\sqrt{3+1}=2$, and $\cos\theta=\frac{\sqrt3}{2}$, $\sin\theta=\frac12$ give $\theta=\frac{\pi}{6}$. So $\sqrt3+i=2e^{i\pi/6}$, and by **De Moivre** $(\sqrt3+i)^6=2^6e^{i\pi}=-64$.

>[!ejercicio] Exercise
> Let $n \geq 2$. Prove that the sum of the $n$th roots of unity is $0$: $1+\zeta_n+\zeta_n^2+\cdots+\zeta_n^{n-1}=0$.
>>[!demostracion]- Solution
>> Let $S$ be the sum. Multiplying by $\zeta_n$, each term moves to the next one and $\zeta_n^{n-1}$ moves to $\zeta_n^n=1$, so $\zeta_nS=S$. Hence $(\zeta_n-1)S=0$, and since $\zeta_n \neq 1$ when $n \geq 2$, we can divide by $\zeta_n-1$ and $S=0$. Geometrically, the vertices of a regular polygon centered at the origin have their center of mass at the origin.

>[!ejercicio] Exercise
> Find the four roots of $z^4=-4$ and use the result to factor $x^4+4$ as a product of two polynomials of degree $2$ with integer coefficients.
>>[!demostracion]- Solution
>> $-4=4e^{i\pi}$, so the roots are $\sqrt2\,e^{i(\pi+2\pi k)/4}$ for $k=0,1,2,3$, with arguments $\frac{\pi}{4},\frac{3\pi}{4},\frac{5\pi}{4},\frac{7\pi}{4}$. Since $\sqrt2\,e^{i\pi/4}=1+i$, the roots are $1+i$, $-1+i$, $-1-i$ and $1-i$. Grouping each root with its conjugate, $(x-(1+i))(x-(1-i))=x^2-2x+2$ and $(x-(-1+i))(x-(-1-i))=x^2+2x+2$. Hence $x^4+4=(x^2-2x+2)(x^2+2x+2)$, which can be checked by multiplying.

>[!ejercicio] Exercise
> Which are the primitive roots of order $8$? Write them in the form $a+bi$. What is the order of $\zeta_8^6$?
>>[!demostracion]- Solution
>> The $k$ between $0$ and $7$ coprime to $8$ are $1,3,5,7$, so the primitive ones are $\zeta_8,\zeta_8^3,\zeta_8^5,\zeta_8^7$, with arguments $45°,135°,225°,315°$: they are $\pm\frac{\sqrt2}{2}\pm\frac{\sqrt2}{2}i$. Since $\gcd(6,8)=2$, $\zeta_8^6$ has order $\frac82=4$; indeed, $\zeta_8^6=e^{3\pi i/2}=-i$.
