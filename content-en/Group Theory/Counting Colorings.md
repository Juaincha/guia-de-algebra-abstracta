---
description: "How to count colorings that are considered equal if a symmetry takes one to the other: a symmetry fixes a coloring when each cycle has a single color, so it's enough to count the cycles of each symmetry. The examples are necklaces of n beads and the faces of the cube."
---
In [[Burnside's Lemma]] we counted necklaces by computing, for each rotation, how many paintings it fixes. In every case the count was the same idea: a symmetry fixes a painting when the positions it mixes have the same color. In this article we turn that idea into a formula that depends only on how each symmetry decomposes into cycles, and we use it to paint the faces of a cube. Throughout the article, a finite group $G$ acts on a finite set $P$ of **positions**, such as the beads of a necklace or the faces of a cube, and we have $k$ colors.

## Painting with k colors

A **coloring** is a function $c: P \to \{1,\dots,k\}$, and there are $k^{|P|}$ of them. The group acts on the colorings by moving the colors along with the positions: $(g \star c)(p)=c(g^{-1} \star p)$, that is, $g \star c$ puts at $g \star p$ the color that $c$ put at $p$. Two colorings are **equivalent** if they are in the same orbit.

For example, in a necklace of $4$ beads, let $r$ be the rotation that takes each position to the next one, $1 \mapsto 2 \mapsto 3 \mapsto 4 \mapsto 1$. The coloring $\mathrm{BWWW}$ has the black bead in position $1$, and $r \star \mathrm{BWWW}$ has it in position $r \star 1=2$: it is $\mathrm{WBWW}$. That is, $g \star c$ is the coloring we see after moving the object by $g$.

The $g^{-1}$ in the formula is what makes this an action. Clearly $e \star c=c$, and for $g,h \in G$ and $p \in P$,

$$
(g \star (h \star c))(p)=(h \star c)(g^{-1} \star p)=c\big(h^{-1} \star (g^{-1} \star p)\big)=c\big((gh)^{-1} \star p\big)=((gh) \star c)(p),
$$

using that $(gh)^{-1}=h^{-1}g^{-1}$. If instead we defined $(g \star c)(p)=c(g \star p)$, the same computation would give $c(h \star (g \star p))=((hg) \star c)(p)$, with $g$ and $h$ in the opposite order, and in a non-abelian group, like the group of rotations of the cube, that is not an action.

Each $g \in G$ is a permutation of $P$, and as in [[Symmetric Group]], it can be written as a product of disjoint cycles, counting the fixed points as cycles of length $1$. Let $\mathrm{cyc}(g)$ be the number of cycles.

>[!general] Fixed colorings
>>[!teorema] Theorem
>> A coloring $c$ is fixed by $g$ if and only if $c$ is constant on each cycle of $g$. In particular, $g$ fixes exactly $k^{\mathrm{cyc}(g)}$ colorings.
>
>>[!demostracion] Proof
>> $g \star c=c$ means $c(g^{-1} \star p)=c(p)$ for all $p$, or, replacing $p$ by $g \star p$, $c(p)=c(g \star p)$. So $c$ has the same color at $p$, $g \star p$, $g^2 \star p$, etc., which are the points of the cycle of $p$. Conversely, if $c$ is constant on each cycle, $c(g \star p)=c(p)$. A coloring that is constant on each cycle is chosen with one color per cycle, in $k^{\mathrm{cyc}(g)}$ ways.

Putting this together with **Burnside's lemma**:

>[!general] Number of colorings
>>[!teorema] Theorem
>> The number of non-equivalent colorings with $k$ colors is
>>
>> $$
>> \frac{1}{|G|}\sum_{g \in G}k^{\mathrm{cyc}(g)}.
>> $$

The formula is a polynomial in $k$, valid for all $k$ at once. To use it, it's enough to know, for each $s$, how many elements of $G$ have $s$ cycles.

## Necklaces of n beads

The rotations of a necklace of $n$ beads form the cyclic group $\{e,r,\dots,r^{n-1}\}$. The rotation $r^j$ advances $j$ positions. By the **order of a power** from [[Cyclic Groups]], the order of $r^j$ is $\frac{n}{\gcd(j,n)}$, so each cycle of $r^j$ has that length, and there are $\gcd(j,n)$ cycles. For $n=6$ and $j=2$, the cycles are $\{1,3,5\}$ and $\{2,4,6\}$, and $\gcd(2,6)=2$. The number of necklaces is

$$
\frac{1}{n}\sum_{j=0}^{n-1}k^{\gcd(j,n)}.
$$

For $n=p$ prime, every $j \neq 0$ has $\gcd(j,p)=1$, and the formula gives $\frac{k^p+(p-1)k}{p}=\frac{k^p-k}{p}+k$. Since the number of necklaces is an integer, $p$ divides $k^p-k$: this is **Fermat's little theorem**, obtained by counting necklaces.

## The faces of a cube

Let's paint the $6$ faces of a cube, considering two cubes equal if one can be obtained from the other by rotating. In [[Group Actions and the Orbit-Stabilizer Theorem]] we saw that the cube has $24$ rotations. They are grouped according to their axis.

![[grupos-ejes-cubo.svg|Three cubes drawn in perspective. In the first, a vertical axis goes through the centers of two opposite faces; in the second, an axis joins two opposite vertices; in the third, an axis joins the midpoints of two opposite edges. Below each one, the rotation angles and the number of rotations of that kind|560]]

*The three kinds of rotation axes of the cube: through the centers of two faces, through two opposite vertices, and through the midpoints of two opposite edges. Below each cube, the rotation angles and the count of rotations, axes times rotations about each axis: $3 \times 3=9$, $4 \times 2=8$ and $6 \times 1=6$.*

| Rotation | Number | Cycles on the faces | $\mathrm{cyc}(g)$ |
| --- | --- | --- | --- |
| Identity | $1$ | six cycles of length $1$ | $6$ |
| $90°$ or $270°$, axis through faces | $6$ | the two faces on the axis fixed and one cycle of $4$ | $3$ |
| $180°$, axis through faces | $3$ | the two on the axis fixed and two pairs | $4$ |
| $120°$ or $240°$, axis through vertices | $8$ | two cycles of $3$ | $2$ |
| $180°$, axis through edges | $6$ | three pairs | $3$ |

The numbers come from counting axes: there are $3$ axes through opposite faces, each with two rotations of $90°$ or $270°$ and one of $180°$; there are $4$ axes through opposite vertices, with two rotations each; and there are $6$ axes through opposite edges, with one rotation each. In total, $1+6+3+8+6=24$. In a $120°$ rotation about a vertex, the three faces that touch that vertex move in a cycle, and so do the three at the opposite vertex.

By the **number of colorings**,

$$
\frac{k^6+3k^4+12k^3+8k^2}{24}.
$$

With $k=2$ this gives $\frac{64+48+96+32}{24}=10$ cubes, and with $k=3$, $\frac{729+243+324+72}{24}=57$.

## With a fixed number of each color

Sometimes the question imposes conditions: how many cubes are there with $3$ red faces and $3$ blue ones? Burnside's lemma still works, with $X$ the set of the $\binom{6}{3}=20$ colorings with exactly three red faces. The rotations act on $X$, because moving the faces doesn't change how many of them are red. One of them is fixed by $g$ if it is constant on the cycles, so the red faces must be a union of cycles with $3$ faces in total.
- The identity fixes all $20$.
- A $90°$ rotation has cycles of lengths $1$, $1$ and $4$, and no union of them adds up to $3$: it fixes $0$.
- A $180°$ rotation through faces has cycles $1,1,2,2$, and the unions that add up to $3$ are one face on the axis and one pair: $2·2=4$.
- A rotation through vertices has cycles $3,3$: there are $2$.
- A rotation through edges has cycles $2,2,2$: none.

The total is $\frac{20+3·4+8·2}{24}=\frac{48}{24}=2$: the three red faces meet at a vertex, or they form a "U" around the cube.

## Exercises

>[!ejercicio] Exercise
> How many necklaces of $5$ beads are there with $3$ colors, if only rotation is allowed?
>>[!demostracion]- Solution
>> Since $5$ is prime, the formula gives $\frac{3^5+4·3}{5}=\frac{243+12}{5}=51$.

>[!ejercicio] Exercise
> In how many ways can the $4$ squares of a $2 \times 2$ board be painted with $k$ colors, if two boards that can be obtained from each other by rotating the board are considered equal?
>>[!demostracion]- Solution
>> The squares form a cycle of $4$, just like the beads of a necklace of $4$, so the answer is the one for necklaces: $\frac{k^4+k^2+2k}{4}$. For $k=2$ this gives $\frac{16+4+4}{4}=6$.

>[!ejercicio] Exercise
> How many cubes are there with $2$ red faces and $4$ blue ones?
>>[!demostracion]- Solution
>> There are $\binom{6}{2}=15$ colorings. The identity fixes $15$. A $90°$ rotation (cycles $1,1,4$): the red ones must be the two faces on the axis, $1$. A $180°$ rotation through faces (cycles $1,1,2,2$): the two faces on the axis or one of the two pairs, $3$. Through vertices (cycles $3,3$): $0$. Through edges (cycles $2,2,2$): one of the three pairs, $3$. The total is $\frac{15+6·1+3·3+0+6·3}{24}=\frac{48}{24}=2$: the two red faces are opposite or adjacent.
