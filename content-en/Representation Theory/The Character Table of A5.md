---
description: "The five irreducible representations of the alternating group A_5, the rotation group of the icosahedron: the trivial one, one of degree 4 from permuting five points, two of degree 3 from rotating the icosahedron, which are swapped by an outer automorphism, and one of degree 5, with the golden ratio in the table."
---
The group $A_5$ is the smallest non-abelian simple group, as we saw in [[Simple Groups]], and it is the rotation group of the icosahedron. In this article we put together its character table. It has five irreducibles, and since $A_5$ is simple, only one has degree $1$. The ones of degree $3$ come from rotating the icosahedron, and that is why the golden ratio, which is present in all the measurements of the icosahedron, appears in the table.

Throughout the article, $\varphi=\frac{1+\sqrt{5}}{2}$ is the golden ratio, which satisfies $\varphi^2=\varphi+1$, and $1-\varphi=-\frac{1}{\varphi}$ is the other root of $x^2-x-1$.

## Review

- By **centralizers in A_n** from [[Simple Groups]], the conjugacy classes of $A_5$ are those of $e$, $(12)(34)$, $(123)$, $(12345)$ and $(13524)=(12345)^2$, with $1$, $15$, $20$, $12$ and $12$ elements.
- There are as many irreducibles as classes, and if $d_1,\dots,d_5$ are their degrees, $\chi_{\mathrm{reg}}=\sum d_i\chi_i$, where $\chi_{\mathrm{reg}}$ is $60$ at $e$ and $0$ elsewhere, by [[The Regular Representation]].
- A representation is irreducible if and only if $\langle \chi,\chi \rangle=1$, by [[Orthogonality Relations]].

## The Degrees

A representation of degree $1$ is a homomorphism $\lambda:A_5 \to \mathbb{C}^\times$. Its kernel is a normal subgroup, and since $A_5$ is simple, it is $\{e\}$ or $A_5$. It cannot be $\{e\}$, because then $A_5$ would be isomorphic to a subgroup of $\mathbb{C}^\times$, which is abelian. Hence $\lambda$ is the trivial one, and there is **only one** of degree $1$.

The other four degrees are at least $2$ and their squares add up to $60-1=59$. As we will see, they are $3$, $3$, $4$ and $5$: $9+9+16+25=59$.

## The One of Degree 4

$A_5$ permutes the five numbers $1,\dots,5$. The permutation representation has as its character the number of fixed points: $5$, $1$, $2$, $0$ and $0$ on the five classes. It contains the trivial one once, and subtracting it leaves
$$
\chi_4=(4,\,0,\,1,\,-1,\,-1),
$$
with $\langle \chi_4,\chi_4 \rangle=\frac{1}{60}\big(16+15·0+20·1+12·1+12·1\big)=\frac{60}{60}=1$. Thus $\chi_4$ is irreducible.

## The Ones of Degree 3

If we view $A_5$ as the rotation group of the icosahedron, which we use without proof, each element is a rotation of space, and that is a representation of degree $3$. A rotation by an angle $\theta$ has trace $1+2\cos\theta$, because in a basis with the axis first its matrix has a $1$ and a block for a rotation of the plane. The types of rotations of the icosahedron are:
- The identity, with trace $3$.
- Half turns about axes through the midpoints of opposite edges, which are the $15$ elements of order $2$: trace $1+2\cos\pi=-1$.
- One-third turns about axes through the centers of opposite faces, which are the $20$ of order $3$: trace $1+2\cos\frac{2\pi}{3}=0$.
- One-fifth turns about axes through opposite vertices, which are the $24$ of order $5$. If an element $g$ rotates by $\frac{2\pi}{5}$, its square rotates by $\frac{4\pi}{5}$, so the two classes of order $5$ correspond to these two angles.

We choose the identification so that $(12345)$ rotates by $\frac{2\pi}{5}$. The two cosines that appear can be computed without trigonometry. Let $\zeta=e^{2\pi i/5}$, and let $c=\zeta+\zeta^4=2\cos\frac{2\pi}{5}$ and $c'=\zeta^2+\zeta^3=2\cos\frac{4\pi}{5}$. Since $1+\zeta+\zeta^2+\zeta^3+\zeta^4=0$, because $\zeta$ is a root of $x^5-1=(x-1)(x^4+x^3+x^2+x+1)$ and is not $1$,
$$
c+c'=\zeta+\zeta^2+\zeta^3+\zeta^4=-1, \qquad cc'=\zeta^3+\zeta^4+\zeta^6+\zeta^7=\zeta^3+\zeta^4+\zeta+\zeta^2=-1.
$$
Thus $c$ and $c'$ are the roots of $x^2+x-1$, which are $\frac{-1 \pm \sqrt{5}}{2}$. Since $\frac{2\pi}{5}<\frac{\pi}{2}$, $c>0$, so
$$
2\cos\frac{2\pi}{5}=\frac{\sqrt{5}-1}{2}=\varphi-1, \qquad 2\cos\frac{4\pi}{5}=-\frac{1+\sqrt{5}}{2}=-\varphi.
$$
With this, the character is
$$
\chi_3=(3,\,-1,\,0,\,\varphi,\,1-\varphi).
$$

![[representaciones-icosaedro.svg|Three icosahedra, each with a rotation axis in color: in the first, an orange axis through two opposite vertices, labeled 72 degrees; in the second, a green axis through the centers of two opposite faces, labeled 120 degrees; in the third, a blue axis through the midpoints of two opposite edges, labeled 180 degrees|620]]

*The three types of axes of the icosahedron, with the smallest rotation angle about each one. The rotations about them are the elements of order $5$, $3$ and $2$ of $A_5$.*

The second one of degree $3$ comes from an automorphism. Conjugating by the transposition $(12)$, which is not in $A_5$, is an automorphism $c$ of $A_5$, because $A_5$ is normal in $S_5$. It is not inner, as in [[Inner Automorphisms]], because it takes the class of $(12345)$ to the other class of order $5$, that of $(13524)$. Indeed, if $c(\sigma)=(12)\sigma(12)$ were $\alpha\sigma\alpha^{-1}$ with $\alpha \in A_5$, then for $\sigma=(12345)$ the permutation $\alpha^{-1}(12)$ would commute with $\sigma$, and in [[Simple Groups]] we saw that everything that commutes with $\sigma$ in $S_5$ is even, whereas $\alpha^{-1}(12)$ is odd. Composing a representation with an automorphism gives another representation, of the same degree and also irreducible, and its character is $\chi_3 \circ c$, which swaps the values on the two classes of order $5$:
$$
\chi_3'=(3,\,-1,\,0,\,1-\varphi,\,\varphi).
$$
Both are irreducible, because
$$
\langle \chi_3,\chi_3 \rangle=\frac{1}{60}\Big(9+15+0+12\big(\varphi^2+(1-\varphi)^2\big)\Big)=\frac{1}{60}(24+12·3)=1,
$$
using $\varphi^2+(1-\varphi)^2=2\varphi^2-2\varphi+1=2(\varphi+1)-2\varphi+1=3$. And they are not equivalent, because their characters are different.

## The One of Degree 5

The last character comes from the regular representation: $\chi_{\mathrm{reg}}=\chi_1+4\chi_4+3\chi_3+3\chi_3'+5\chi_5$. On each class other than that of $e$, the left-hand side is $0$, so $\chi_5=-\frac{1}{5}\big(1+4\chi_4+3\chi_3+3\chi_3'\big)$:
- At $(12)(34)$: $-\frac{1}{5}(1+0-3-3)=1$.
- At $(123)$: $-\frac{1}{5}(1+4+0+0)=-1$.
- On the classes of order $5$: $\chi_3+\chi_3'=\varphi+(1-\varphi)=1$, so $-\frac{1}{5}(1-4+3)=0$.

Thus $\chi_5=(5,\,1,\,-1,\,0,\,0)$, with $\langle \chi_5,\chi_5 \rangle=\frac{1}{60}(25+15+20)=1$. This confirms that the last degree is $5$, as we said.

## The Table

| size | $1$ | $15$ | $20$ | $12$ | $12$ |
|---|---|---|---|---|---|
| | $e$ | $(12)(34)$ | $(123)$ | $(12345)$ | $(13524)$ |
| $\chi_1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_3$ | $3$ | $-1$ | $0$ | $\varphi$ | $1-\varphi$ |
| $\chi_3'$ | $3$ | $-1$ | $0$ | $1-\varphi$ | $\varphi$ |
| $\chi_4$ | $4$ | $0$ | $1$ | $-1$ | $-1$ |
| $\chi_5$ | $5$ | $1$ | $-1$ | $0$ | $0$ |

## Exercises

>[!ejercicio] Exercise
> Check that $\chi_3$ and $\chi_3'$ are orthogonal, using $\varphi(1-\varphi)=-1$.
>>[!demostracion]- Solution
>> $\langle \chi_3,\chi_3' \rangle=\frac{1}{60}\big(9+15+0+12\,\varphi(1-\varphi)+12\,(1-\varphi)\varphi\big)=\frac{1}{60}(24-12-12)=0$. And $\varphi(1-\varphi)=\varphi-\varphi^2=\varphi-(\varphi+1)=-1$.

>[!ejercicio] Exercise
> Compute $\chi_3^2$ and decompose it into irreducibles.
>>[!demostracion]- Solution
>> $\chi_3^2=(9,1,0,\varphi^2,(1-\varphi)^2)=(9,1,0,\varphi+1,2-\varphi)$. The products are $\langle \chi_3^2,\chi_1 \rangle=\frac{1}{60}\big(9+15+12(\varphi+1)+12(2-\varphi)\big)=\frac{60}{60}=1$, $\langle \chi_3^2,\chi_3 \rangle=\frac{1}{60}\big(27-15+12\varphi(\varphi+1)+12(1-\varphi)(2-\varphi)\big)=\frac{1}{60}(12+12·4)=1$, because $\varphi(\varphi+1)+(1-\varphi)(2-\varphi)=\varphi^2+\varphi+2-3\varphi+\varphi^2=2(\varphi+1)-2\varphi+2=4$, and $\langle \chi_3^2,\chi_5 \rangle=\frac{1}{60}(45+15)=1$. Those with $\chi_3'$ and $\chi_4$ give $0$. Thus $\chi_3^2=\chi_1+\chi_3+\chi_5$, and the degrees confirm it: $9=1+3+5$.

>[!ejercicio] Exercise
> Without using the table, prove that the degrees of the irreducibles of $A_5$ are $1$, $3$, $3$, $4$ and $5$, knowing that there are five and that only one has degree $1$.
>>[!demostracion]- Solution
>> The other four degrees $d_i$ satisfy $d_i \geq 2$ and $d_1^2+d_2^2+d_3^2+d_4^2=59$, so each one is at most $7$. Going through the cases, the only way to write $59$ as a sum of four squares of numbers between $2$ and $7$ is $9+9+16+25$. For example, with a $7$ we would have $10$ left for three squares that are each at least $4$, which add up to at least $12$; with a $6$ we would have $23$ left, and no sum of three of $4,9,16,25$ gives $23$.
