---
description: "Division rings, which are like fields but without requiring commutativity, and their main example, Hamilton's quaternions, built from complex matrices, with their norm, their inverses and the equation x²=-1, which has infinitely many solutions."
---
A field is a commutative ring in which we can divide by any element other than $0$. If we remove commutativity from that definition we get division rings. For a long time none was known that was not a field, until in 1843 Hamilton found the quaternions, while looking for a way to multiply the points of space the way complex numbers multiply the points of the plane.

## Division Rings

>[!definicion] Definition
> A **division ring** is a ring $D$ with $1 \neq 0$ in which every element $a \neq 0$ has an inverse $a^{-1}$, with $aa^{-1}=a^{-1}a=1$.

A commutative division ring is exactly a field, as in [[Integral Domains and Fields]]. Several properties of fields still hold without commutativity, with the same proof:
- **There are no zero divisors.** If $ab=0$ and $a \neq 0$, then $b=a^{-1}ab=a^{-1}·0=0$.
- **The elements other than $0$ form a group** under multiplication, which we write $D^\times$. In general it is not abelian.

## The Quaternions

In [[Groups of Small Order]] we defined the quaternion group $Q_8$ with the complex matrices
$$
\mathbf{1}=\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix},\quad I=\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix},\quad J=\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix},\quad K=\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix},
$$
which satisfy $I^2=J^2=K^2=-\mathbf{1}$, $IJ=K$, $JK=I$, $KI=J$, and $JI=-K$, $KJ=-I$, $IK=-J$. Each of these rules is a multiplication of $2 \times 2$ matrices; for example,
$$
IJ=\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}=\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}=K, \qquad JI=\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}=\begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix}=-K.
$$
Now we take all their combinations with real coefficients.

>[!definicion] Definition
> The **quaternions** are the set $\mathbb{H}=\{a\mathbf{1}+bI+cJ+dK \mid a,b,c,d \in \mathbb{R}\}$, with matrix addition and multiplication.

Doing the computation, with $z=a+bi$ and $w=c+di$,
$$
a\mathbf{1}+bI+cJ+dK=\begin{pmatrix} a+bi & c+di \\ -c+di & a-bi \end{pmatrix}=\begin{pmatrix} z & w \\ -\overline{w} & \overline{z} \end{pmatrix}.
$$
So $\mathbb{H}$ is the set of complex matrices of this form, one for each pair $z,w \in \mathbb{C}$. It is usual to write quaternions as $a+bi+cj+dk$, with $i$, $j$, $k$ playing the role of $I$, $J$, $K$, and to multiply them with the rules above.

![[no-conmutativos-ciclo-cuaterniones.svg|Three circles with the letters i, j and k at the vertices of a triangle, joined by curved blue arrows that go from i to j, from j to k and from k to i|240]]

*The product of two distinct elements among $i$, $j$, $k$ is the third, with sign $+$ if we follow the direction of the arrows and $-$ if we go against it.*

For example, $(1+i)(1+j)=1+j+i+ij=1+i+j+k$, while $(1+j)(1+i)=1+i+j+ji=1+i+j-k$.

>[!general] The quaternions are a division ring
>>[!teorema] Theorem
>> $\mathbb{H}$ is a division ring that is not commutative.
>
>>[!demostracion] Proof
>> **It is a subring of $M_2(\mathbb{C})$.** It contains $\mathbf{1}$, and the difference of two matrices of the form $\begin{pmatrix} z & w \\ -\overline{w} & \overline{z} \end{pmatrix}$ has the same form. For the product,
>> $$
>> \begin{pmatrix} z & w \\ -\overline{w} & \overline{z} \end{pmatrix}\begin{pmatrix} u & v \\ -\overline{v} & \overline{u} \end{pmatrix}=\begin{pmatrix} zu-w\overline{v} & zv+w\overline{u} \\ -\overline{w}u-\overline{z}\,\overline{v} & -\overline{w}v+\overline{z}\,\overline{u} \end{pmatrix},
>> $$
>> and the bottom row is $-\overline{zv+w\overline{u}}$ and $\overline{zu-w\overline{v}}$, so the product has the same form. Since a subring inherits associativity and distributivity, $\mathbb{H}$ is a ring.
>>
>> **Inverses.** Let $q=\begin{pmatrix} z & w \\ -\overline{w} & \overline{z} \end{pmatrix} \neq 0$ and let $\overline{q}=\begin{pmatrix} \overline{z} & -w \\ \overline{w} & z \end{pmatrix}$, which is also in $\mathbb{H}$. Multiplying,
>> $$
>> q\overline{q}=\begin{pmatrix} |z|^2+|w|^2 & 0 \\ 0 & |z|^2+|w|^2 \end{pmatrix}=(|z|^2+|w|^2)\mathbf{1},
>> $$
>> and $\overline{q}q$ gives the same. Since $q \neq 0$, the real number $|z|^2+|w|^2$ is positive, so $q^{-1}=\dfrac{1}{|z|^2+|w|^2}\,\overline{q}$.
>>
>> **It is not commutative**, because $ij=k$ and $ji=-k$.

In the notation $q=a+bi+cj+dk$, the element $\overline{q}=a-bi-cj-dk$ is the **conjugate** of $q$, and the number
$$
N(q)=q\overline{q}=|z|^2+|w|^2=a^2+b^2+c^2+d^2
$$
is its **norm**. The norm is the determinant of the matrix $q$, so, since the determinant is multiplicative, $N(pq)=N(p)N(q)$. Written in coordinates, this says that the product of two sums of four squares is another sum of four squares, just as in the [[Gaussian Integers]] the product of two sums of two squares is one. With this identity one proves that every positive integer is a sum of four squares, in [[Four-Square Theorem]].

## A Polynomial with Infinitely Many Roots

In a field, a polynomial of degree $n$ has at most $n$ roots, as we saw in [[Polynomials over a Field]]. In $\mathbb{H}$ this fails spectacularly.

>[!general] The square roots of -1
>>[!teorema] Theorem
>> The quaternions $q$ with $q^2=-1$ are exactly the $q=bi+cj+dk$ with $b^2+c^2+d^2=1$. In particular, there are infinitely many.
>
>>[!demostracion] Proof
>> Let $q=bi+cj+dk$. When we expand $q^2$, the cross products cancel in pairs, because $ij+ji=k-k=0$, and the same with $jk+kj$ and $ki+ik$. We are left with $q^2=b^2i^2+c^2j^2+d^2k^2=-(b^2+c^2+d^2)$, which is $-1$ if $b^2+c^2+d^2=1$.
>>
>> Conversely, let $q=a+p$ with $a \in \mathbb{R}$ and $p=bi+cj+dk$. By the previous computation, $p^2=-m$ with $m=b^2+c^2+d^2$, and since $a$ is real it commutes with $p$, so $q^2=a^2-m+2ap$. If $q^2=-1$, comparing the part in $i,j,k$, $2ap=0$. If $a \neq 0$, then $p=0$ and $q^2=a^2 \geq 0$, which is not $-1$. So $a=0$ and $-m=-1$.

The solutions form a sphere of radius $1$ in the space with coordinates $(b,c,d)$. What goes wrong with the proof for fields? There we use that if $p(a)=0$, then $p(x)=(x-a)g(x)$, and that evaluating at another point $c$ gives $p(c)=(c-a)g(c)$. In a noncommutative ring, evaluation does not respect products: $(x-a)(x-b)=x^2-(a+b)x+ab$, and at $x=c$ it gives $c^2-ac-bc+ab$, which need not be $(c-a)(c-b)=c^2-ac-cb+ab$. For example, $x^2+1=(x-i)(x+i)$, but at $x=j$ the left-hand side equals $0$ and $(j-i)(j+i)=j^2+ji-ij-i^2=-2k \neq 0$.

## Exercises

>[!ejercicio] Exercise
> Compute the inverse of $q=1+i+j+k$ and check the result.
>>[!demostracion]- Solution
>> $N(q)=1+1+1+1=4$ and $\overline{q}=1-i-j-k$, so $q^{-1}=\frac{1}{4}(1-i-j-k)$. Checking, $q\overline{q}=N(q)=4$, because the terms with $i$, $j$, $k$ cancel as in the proof.

>[!ejercicio] Exercise
> Prove that the center of $\mathbb{H}$ consists of the real quaternions $a+0i+0j+0k$.
>>[!demostracion]- Solution
>> The reals commute with everything. Let $q=a+bi+cj+dk$ be in the center. Then $qi=iq$. Since $a$ and $i$ commute with $i$, this says that $(cj+dk)i=i(cj+dk)$, that is, $-ck+dj=ck-dj$, so $c=d=0$. In the same way, $qj=jq$ gives $b=0$.

>[!ejercicio] Exercise
> Prove that the group $Q_8$ is contained in the group $\mathbb{H}^\times$ and that the elements of norm $1$ form a subgroup of $\mathbb{H}^\times$.
>>[!demostracion]- Solution
>> The eight elements $\pm1,\pm i,\pm j,\pm k$ have norm $1$, so they are different from $0$ and lie in $\mathbb{H}^\times$, and the product is the same. If $N(p)=N(q)=1$, then $N(pq)=N(p)N(q)=1$, and $N(q^{-1})=1$ because $N(q)N(q^{-1})=N(1)=1$. Moreover $N(1)=1$, so it is a subgroup.
