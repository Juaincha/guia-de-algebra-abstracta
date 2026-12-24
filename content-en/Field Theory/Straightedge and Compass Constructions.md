---
description: "Which numbers can be constructed with straightedge and compass, why they form a field closed under square roots, why their degree over Q is always a power of 2, and the proof that it is impossible to double the cube and to trisect a 60-degree angle."
---
The Greek geometers asked whether, using only an unmarked straightedge and a compass, one could construct a cube with twice the volume of a given one, or divide any angle into three equal parts. Nobody managed it in more than two thousand years, and the answer only came in 1837, from Pierre Wantzel: it is impossible. The proof is not geometric but algebraic, and it uses the degree from [[Extensions and Degree]], the minimal polynomial from [[Algebraic Elements and Minimal Polynomial]] and the [[Tower Law]].

## The rules

We start with two points of the plane, $(0,0)$ and $(1,0)$, and keep constructing new points. With the points already constructed, we are allowed to:

1. **Straightedge:** draw the line through two constructed points.
2. **Compass:** draw the circle centered at a constructed point with radius equal to the distance between two constructed points.

A new point is **constructed** if it is the intersection of two lines, of a line and a circle, or of two circles, drawn in this way. A real number $a$ is **constructible** if the point $(a,0)$ can be constructed in a finite number of steps.

With these rules we can carry out the constructions of school geometry, which we will use several times. Let us recall how they are done, to see that they only use the two rules:

- **Copying a segment.** To carry the length $|PQ|$ onto a line through a constructed point $A$, we draw the circle with center $A$ and radius $|PQ|$, which the compass rule allows directly, and intersect it with the line. We get two points, one on each side of $A$.
- **The perpendicular bisector.** Given two constructed points $P \neq Q$, the circle with center $P$ and radius $|PQ|$ and the circle with center $Q$ and radius $|PQ|$ meet in two points. The line through them is the perpendicular bisector of $PQ$: the points at the same distance from $P$ and from $Q$, perpendicular to $PQ$ through its midpoint.
- **The perpendicular through a point.** Let $\ell$ be a drawn line and $P$ a constructed point. We take a constructed point $A \in \ell$, different from $P$, and the circle with center $P$ and radius $|PA|$, which meets $\ell$ at $A$ and at another point $A'$. Since $P$ is at the same distance from $A$ and from $A'$, the perpendicular bisector of $AA'$ passes through $P$, and it is the perpendicular to $\ell$ through $P$. If the circle touches $\ell$ only at $A$, the line $PA$ is already perpendicular to $\ell$.
- **The parallel through a point.** We draw the perpendicular $m$ to $\ell$ through $P$, and then the perpendicular to $m$ through $P$.

In particular, if $a$ and $b$ are constructible, so is the point $(a,b)$: the vertical axis is the perpendicular to the horizontal axis through $(0,0)$, copying $|b|$ onto it gives $(0,b)$, and the perpendiculars to the axes through $(a,0)$ and through $(0,b)$ meet at $(a,b)$. Conversely, if the point $(a,b)$ is constructible, the perpendicular to the horizontal axis through it meets that axis at $(a,0)$, so $a$ is constructible, and likewise $b$.

## What can be constructed

>[!general] The constructible numbers form a field
>>[!teorema] Theorem
>> The set of constructible real numbers is a subfield of $\mathbb{R}$, and if $a>0$ is constructible, so is $\sqrt{a}$.
>
>>[!demostracion] Proof
>> We use the **subfield test** from [[Subfields and Field Homomorphisms]]. The number $1$ is constructible by definition. Let $a,b$ be constructible.
>> - _Subtraction._ The circle centered at $(a,0)$ with radius $|b|$, which is the distance between $(0,0)$ and $(b,0)$, meets the horizontal axis at $(a-b,0)$ and at $(a+b,0)$.
>> - _Division._ Let $b \neq 0$. We construct the points $(0,b)$ and $(0,a)$ on the vertical axis, copying the lengths with the compass. The line joining $(0,b)$ to $(1,0)$ has equation $x+\frac{y}{b}=1$, and its parallel through $(0,a)$ has equation $x+\frac{y}{b}=\frac{a}{b}$. The latter meets the horizontal axis, where $y=0$, at the point $\left(\frac{a}{b},0\right)$, so $\frac{a}{b}$ is constructible.
>> - _Square root._ Let $a>0$. On the horizontal axis, we mark $(-1,0)$ and $(a,0)$, and draw the circle that has this segment as a diameter, whose center $\left(\frac{a-1}{2},0\right)$ is constructible. The perpendicular to the axis through $(0,0)$ meets it at a point $(0,h)$. The triangle with vertices $(-1,0)$, $(a,0)$ and $(0,h)$ is inscribed in a semicircle, so it has a right angle at $(0,h)$, and its altitude satisfies $h^2=1·a$. So $h=\sqrt{a}$, and copying that segment onto the horizontal axis, $\sqrt{a}$ is constructible.
>>
>> By the **subfield test**, the constructible numbers form a subfield of $\mathbb{R}$, closed under square roots of positive numbers.

![[cuerpos-division-con-paralelas.svg|Two parallel lines going down from left to right: the blue one joins b on the vertical axis with 1 on the horizontal axis, and the orange one joins a on the vertical axis with a over b on the horizontal axis; the two triangles they form with the axes are shaded|340]]

*Division with parallels. The blue triangle, with legs $1$ and $b$, and the orange one, with legs $\frac{a}{b}$ and $a$, are similar because their hypotenuses are parallel, so their legs are proportional: $\frac{a/b}{1}=\frac{a}{b}$. This is the intercept theorem (Thales' theorem).*

![[cuerpos-raiz-con-compas.svg|A semicircle over the segment from minus 1 to a on the horizontal axis; the perpendicular at the origin meets it at height root of a, forming an inscribed right triangle|460]]

*The construction of $\sqrt{a}$. The triangle inscribed in the semicircle has a right angle, and the altitude onto the hypotenuse divides the base into segments of lengths $1$ and $a$, so it measures $\sqrt{a}$.*

So every number that can be written with integers, sums, differences, products, quotients and nested square roots is constructible, such as $\sqrt{2}$, $\frac{1+\sqrt{5}}{2}$ or $\sqrt{3+\sqrt{2}}$.

## What cannot be constructed

The converse is also true: square roots are the only thing added at each step. That limits the degree.

>[!general] The degree of a constructible number
>>[!teorema] Theorem
>> If $\alpha \in \mathbb{R}$ is constructible, then $[\mathbb{Q}(\alpha):\mathbb{Q}]$ is a power of $2$.
>
>>[!demostracion] Proof
>> Let $P_1,\dots,P_N$ be the points constructed, in order, to reach $(\alpha,0)$, starting with $P_1=(0,0)$ and $P_2=(1,0)$. Let $F_k$ be the subfield of $\mathbb{R}$ generated by $\mathbb{Q}$ and the coordinates of $P_1,\dots,P_k$, so that $\mathbb{Q}=F_2 \subseteq F_3 \subseteq \cdots \subseteq F_N$.
>>
>> A line through two points with coordinates in $F_{k-1}$ has an equation $ux+vy=w$ with $u,v,w \in F_{k-1}$, and a circle with such a center and radius has an equation $x^2+y^2+ux+vy=w$ with $u,v,w \in F_{k-1}$, because the square of the radius is a sum of squares of differences of coordinates. Let us see that the coordinates of $P_k$ lie in $F_{k-1}$ or in an extension $F_{k-1}(\sqrt{d})$ with $d \in F_{k-1}$:
>> - _Two lines._ Solving a system of two linear equations with coefficients in $F_{k-1}$ only requires adding, subtracting, multiplying and dividing, so the coordinates lie in $F_{k-1}$.
>> - _A line and a circle._ Solving for one variable in the equation of the line and substituting into that of the circle gives an equation of degree $2$ with coefficients in $F_{k-1}$, whose solutions, by the quadratic formula, lie in $F_{k-1}(\sqrt{d})$, with $d$ the discriminant. The other coordinate is obtained from the line, in the same field.
>> - _Two circles._ Subtracting their equations makes $x^2+y^2$ disappear, and what remains is the equation of a line, which brings us back to the previous case.
>>
>> So $F_k=F_{k-1}$ or $F_k=F_{k-1}(\sqrt{d})$, and in the second case, $\sqrt{d}$ is a root of $x^2-d$, so its degree is $1$ or $2$. In any case, $[F_k:F_{k-1}] \in \{1,2\}$, and by the **tower law**, $[F_N:\mathbb{Q}]$ is a power of $2$. Since $\alpha \in F_N$, by **the degree of an element divides that of the extension**, from [[Tower Law]], $[\mathbb{Q}(\alpha):\mathbb{Q}]$ divides a power of $2$, so it is a power of $2$.

To see the theorem at work, take $\alpha=\sqrt{3+\sqrt{2}}$, which is constructible because it is obtained with two square roots. The chain of fields is $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt{2}) \subseteq \mathbb{Q}(\sqrt{2},\alpha)$, and each step adjoins the square root of an element of the previous one, so it has degree $1$ or $2$. Hence the last field has degree $1$, $2$ or $4$ over $\mathbb{Q}$, and the degree of $\alpha$ divides that number. In fact, $\alpha^2=3+\sqrt{2}$ gives $(\alpha^2-3)^2=2$, so $\alpha$ is a root of $x^4-6x^2+7$, a polynomial of degree $4$, in agreement with the above.

The converse of the theorem is false: having degree a power of $2$ is not enough to be constructible. For example, $x^4-4x+2$ is irreducible by **Eisenstein's criterion** with $p=2$, from [[Irreducible Polynomials]], and it has a real root between $0$ and $1$, because it equals $2$ at $0$ and $-1$ at $1$; that root has degree $4$, but it is not constructible. Proving this requires knowing whether it can be reached with steps of degree $2$, and that is decided by [[Galois Theory/index|Galois Theory]], as in [[Constructible Regular Polygons]]. To prove that something can **not** be constructed, on the other hand, the theorem is enough, as we see next.

## Doubling the cube

A cube with edge $1$ has volume $1$. A cube with volume $2$ has edge $\sqrt[3]{2}$. Doubling the cube with straightedge and compass means constructing $\sqrt[3]{2}$.

>[!general] Doubling the cube is impossible
>>[!teorema] Theorem
>> The number $\sqrt[3]{2}$ is not constructible.
>
>>[!demostracion] Proof
>> In [[Algebraic Elements and Minimal Polynomial]] we saw that the minimal polynomial of $\sqrt[3]{2}$ over $\mathbb{Q}$ is $x^3-2$, so $[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3$. Since $3$ is not a power of $2$, by **the degree of a constructible number**, $\sqrt[3]{2}$ is not constructible.

## Trisecting an angle

The $60°$ angle can be constructed: the circles of radius $1$ centered at $(0,0)$ and at $(1,0)$ meet at $\left(\frac{1}{2},\frac{\sqrt{3}}{2}\right)$, which makes a $60°$ angle with the axis. Trisecting it means constructing a $20°$ angle, and that would let us construct $\cos 20°$, by intersecting with the circle of radius $1$ and dropping a perpendicular.

![[cuerpos-trisecar-60.svg|The unit circle with a 60-degree angle in blue and its third part, a 20-degree angle, in orange; the projection of the 20-degree point onto the axis marks cosine of 20 degrees|440]]

*The $60°$ angle is constructible, but its third part is not: if it were, $\cos 20°$, the orange length on the axis, would be constructible.*

>[!general] Trisecting the 60-degree angle is impossible
>>[!teorema] Theorem
>> The number $\cos 20°$ is not constructible. In particular, the $60°$ angle cannot be trisected with straightedge and compass.
>
>>[!demostracion] Proof
>> First, the triple-angle formula. With $c=\cos\theta$ and $s=\sin\theta$, by the angle-addition and double-angle formulas,
>>
>> $$
>> \cos 3\theta=\cos 2\theta\cos\theta-\sin 2\theta\sin\theta=(2c^2-1)c-2s^2c=(2c^2-1)c-2(1-c^2)c=4c^3-3c.
>> $$
>>
>> With $\theta=20°$ and $c=\cos 20°$, since $\cos 60°=\frac{1}{2}$, we have $4c^3-3c=\frac{1}{2}$, and with $y=2c$:
>>
>> $$
>> y^3-3y-1=0.
>> $$
>>
>> Let us see that $y^3-3y-1$ has no rational roots. If $\frac{p}{q}$ with $\gcd(p,q)=1$ and $q>0$ were a root, multiplying by $q^3$, $p^3-3pq^2-q^3=0$, so $q \mid p^3$. Since $q$ and $p$ have no common prime factors, $q=1$, and then $p \mid 1$, that is, $p=\pm 1$. But $1-3-1=-3$ and $-1+3-1=1$, so neither $1$ nor $-1$ is a root. By the **root criterion** from [[Polynomials over a Field]], $y^3-3y-1$ is irreducible in $\mathbb{Q}[x]$, so it is the minimal polynomial of $2c$, and $[\mathbb{Q}(2c):\mathbb{Q}]=3$. Since $\mathbb{Q}(c)=\mathbb{Q}(2c)$, $[\mathbb{Q}(c):\mathbb{Q}]=3$, which is not a power of $2$. By **the degree of a constructible number**, $\cos 20°$ is not constructible.

Some angles can be trisected, such as the $90°$ angle, because $\cos 30°=\frac{\sqrt{3}}{2}$ is constructible. What the theorem says is that there is no method that works for every angle.

The third classical problem, **squaring the circle**, asks to construct a square with the same area as a circle of radius $1$, that is, to construct $\sqrt{\pi}$. It is also impossible, but the reason is deeper: Lindemann proved in 1882 that $\pi$ is transcendental, so it does not even have a minimal polynomial.

## Exercises

>[!ejercicio] Exercise
> Prove that $\sqrt[4]{2}$ is constructible.
>>[!demostracion]- Solution
>> Since $2$ is constructible, by **the constructible numbers form a field**, $\sqrt{2}$ is constructible, and taking the square root again, $\sqrt{\sqrt{2}}=\sqrt[4]{2}$ is too. This is consistent with the degree: $\sqrt[4]{2}$ is a root of $x^4-2$, of degree $4=2^2$.

>[!ejercicio] Exercise
> Prove that $\sqrt[6]{2}$ is not constructible. (Use **Eisenstein's criterion** from [[Irreducible Polynomials]].)
>>[!demostracion]- Solution
>> By Eisenstein's criterion with $p=2$, $x^6-2$ is irreducible in $\mathbb{Q}[x]$, so it is the minimal polynomial of $\sqrt[6]{2}$, and its degree is $6$, which is not a power of $2$. By **the degree of a constructible number**, it is not constructible.

>[!ejercicio] Exercise
> Prove that the regular hexagon is constructible, that is, that the points $\left(\cos(60°k),\sin(60°k)\right)$ for $k=0,\dots,5$ can be constructed.
>>[!demostracion]- Solution
>> The cosines and sines of the multiples of $60°$ are $\pm 1$, $\pm\frac{1}{2}$, $0$ and $\pm\frac{\sqrt{3}}{2}$. All of them are in the field of constructible numbers, because $\frac{1}{2}$ and $\sqrt{3}$ are. Since points with constructible coordinates can be constructed, the six vertices are constructible.
