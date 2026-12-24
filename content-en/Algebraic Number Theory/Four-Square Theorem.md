---
description: "Lagrange's theorem: every positive integer is a sum of four squares, proved with the norm of the quaternions, which gives Euler's identity, and with a descent for the primes. Includes the statement of the three-square theorem."
---
Not every number is a sum of two squares, as we saw in [[Sums of Two Squares]], nor of three: $7$ is not, because the squares less than $7$ are $0$, $1$ and $4$, and no sum of three of them gives $7$. But four are always enough: $7=2^2+1^2+1^2+1^2$. In this article we see the **four-square theorem**, which Lagrange proved in 1770: every positive integer is a sum of four squares of integers, counting $0$ as a square.

![[numeros-cuatro-cuadrados.svg|A table with the numbers from 1 to 48 in six rows of eight, colored according to the smallest number of squares that add up to the number: turquoise for one, blue for two, green for three and orange for four; the orange ones are 7, 15, 23, 28, 31, 39 and 47|560]]

*The numbers from $1$ to $48$, according to the smallest number of nonzero squares that add up to the number, as the legend indicates. Those that need four, in orange, are of the form $4^a(8b+7)$.*

The proof has two parts, like the one for two squares: the product of two sums of four squares is another sum of four squares, and every prime is a sum of four squares. For the first part, the role of the Gaussian integers is played by the quaternions.

## Review: the quaternions

By [[Division Rings and Quaternions]], the **quaternions** are the expressions $q=a+bi+cj+dk$ with $a,b,c,d \in \mathbb{R}$, which are added coordinatewise and multiplied with the rules
$$
i^2=j^2=k^2=-1,\qquad ij=k=-ji,\qquad jk=i=-kj,\qquad ki=j=-ik.
$$
They form a division ring $\mathbb{H}$ that is not commutative. The **conjugate** of $q$ is $\overline{q}=a-bi-cj-dk$, and its **norm** is
$$
N(q)=q\overline{q}=a^2+b^2+c^2+d^2.
$$
Conjugation respects products, but reversing the order: $\overline{pq}=\overline{q}\,\overline{p}$. With that, the norm is multiplicative even though $\mathbb{H}$ is not commutative:

$$
N(pq)=pq\,\overline{pq}=p\,(q\overline{q})\,\overline{p}=p\,N(q)\,\overline{p}=N(q)\,p\overline{p}=N(p)N(q),
$$

where we used that $N(q)$ is a real number, and real numbers commute with all quaternions. Moreover, $N(\overline{q})=N(q)$, because changing the signs of $b,c,d$ does not change $a^2+b^2+c^2+d^2$.

What matters to us is that an integer $n$ is a sum of four squares exactly when it is the norm of a quaternion with integer coordinates, just as, for two squares, $n$ is a sum of two squares when it is the norm of a Gaussian integer. And if $p$ and $q$ have integer coordinates, so does $pq$, because the multiplication rules only add and subtract products of coordinates.

## Euler's identity

>[!general] Euler's Four-Square Identity
>>[!teorema] Theorem
>> If $m$ and $n$ are sums of four squares, so is $mn$. Explicitly,
>> $$
>> (x_1^2+x_2^2+x_3^2+x_4^2)(y_1^2+y_2^2+y_3^2+y_4^2)=z_1^2+z_2^2+z_3^2+z_4^2,
>> $$
>> with
>> $$
>> \begin{aligned}
>> z_1&=x_1y_1+x_2y_2+x_3y_3+x_4y_4, & z_2&=x_2y_1-x_1y_2+x_4y_3-x_3y_4,\\
>> z_3&=x_3y_1-x_1y_3+x_2y_4-x_4y_2, & z_4&=x_4y_1-x_1y_4+x_3y_2-x_2y_3.
>> \end{aligned}
>> $$
>
>>[!demostracion] Proof
>> Let $\alpha=x_1+x_2i+x_3j+x_4k$ and $\beta=y_1+y_2i+y_3j+y_4k$. By the multiplicativity of the norm,
>> $$
>> N(\alpha\overline{\beta})=N(\alpha)N(\overline{\beta})=N(\alpha)N(\beta),
>> $$
>> which is the left-hand side. When we multiply $\alpha\overline{\beta}$ with the quaternion rules, its coordinates are $z_1,z_2,z_3,z_4$, so $N(\alpha\overline{\beta})=z_1^2+z_2^2+z_3^2+z_4^2$.

Euler found this identity in 1748, before quaternions existed, by checking it by hand. With quaternions there is nothing to expand: it is the multiplicativity of the norm written in coordinates. For example, $3=1+1+1+0$ and $7=4+1+1+1$, and with $x=(1,1,1,0)$ and $y=(2,1,1,1)$ the identity gives $z=(4,0,2,-1)$, that is, $21=4^2+0^2+2^2+1^2$.

## The primes

By **Euler's identity**, since every integer greater than $1$ is a product of primes, it is enough to see that each prime is a sum of four squares. For $p=2$, $2=1^2+1^2+0^2+0^2$. So let $p$ be an odd prime.

>[!general] A multiple of p that is a sum of four squares
>>[!teorema] Theorem
>> If $p$ is an odd prime, there are integers $x,y$ with $x^2+y^2+1 \equiv 0 \pmod p$. In particular, there is an $m$ with $1 \leq m<p$ such that $mp$ is a sum of four squares.
>
>>[!demostracion] Proof
>> Consider the $\frac{p+1}{2}$ numbers $x^2$ with $0 \leq x \leq \frac{p-1}{2}$. They are distinct modulo $p$: if $x^2 \equiv x'^2$, then $p \mid (x-x')(x+x')$, and since $|x-x'|<p$ and $0 \leq x+x'<p$, one of the two factors is $0$, so $x=x'$. For the same reason, the $\frac{p+1}{2}$ numbers $-1-y^2$ with $0 \leq y \leq \frac{p-1}{2}$ are distinct modulo $p$.
>>
>> Between the two lists there are $p+1$ numbers, and there are only $p$ remainders modulo $p$, so a number in the first list and one in the second have the same remainder: $x^2 \equiv -1-y^2 \pmod p$. That is, $x^2+y^2+1=mp$ for some $m \geq 1$, and $mp=x^2+y^2+1^2+0^2$ is a sum of four squares. Moreover,
>> $$
>> mp=x^2+y^2+1 \leq 2\left(\frac{p-1}{2}\right)^2+1<p^2,
>> $$
>> so $m<p$.

For example, with $p=7$, $2^2+3^2+1=14=2·7$, and with $p=17$, $5^2+5^2+1=51=3·17$. The idea now is to shrink $m$ until it reaches $1$.

>[!general] Every prime is a sum of four squares
>>[!teorema] Theorem
>> Every prime $p$ is a sum of four squares.
>
>>[!demostracion] Proof
>> We already handled $p=2$. Let $p$ be odd, and let $m$ be the smallest positive integer such that $mp$ is a sum of four squares. By the previous theorem, $m<p$. Suppose that $m>1$ and let us look for a contradiction.
>>
>> _If $m$ is even._ Let $mp=x_1^2+x_2^2+x_3^2+x_4^2$. Since the sum is even, the number of odd $x_i$ is even, and we can order them so that $x_1$ and $x_2$ have the same parity, and so do $x_3$ and $x_4$. Then
>> $$
>> \frac{mp}{2}=\left(\frac{x_1+x_2}{2}\right)^2+\left(\frac{x_1-x_2}{2}\right)^2+\left(\frac{x_3+x_4}{2}\right)^2+\left(\frac{x_3-x_4}{2}\right)^2,
>> $$
>> with all four fractions integers, which can be checked by expanding. That contradicts the minimality of $m$.
>>
>> _If $m$ is odd._ For each $i$, let $y_i$ be the integer with $y_i \equiv x_i \pmod m$ and $|y_i| \leq \frac{m-1}{2}$, which exists because the integers from $-\frac{m-1}{2}$ to $\frac{m-1}{2}$ are $m$ distinct remainders. Then
>> $$
>> y_1^2+y_2^2+y_3^2+y_4^2 \equiv x_1^2+x_2^2+x_3^2+x_4^2=mp \equiv 0 \pmod m,
>> $$
>> so $y_1^2+\cdots+y_4^2=mr$ with
>> $$
>> mr \leq 4\left(\frac{m-1}{2}\right)^2<m^2,
>> $$
>> that is, $r<m$. Moreover $r \geq 1$: if $r=0$, all the $y_i$ are $0$, so $m$ divides each $x_i$, $m^2$ divides $mp$ and $m$ divides $p$, which is impossible because $1<m<p$.
>>
>> Now let $\alpha=x_1+x_2i+x_3j+x_4k$ and $\beta=y_1+y_2i+y_3j+y_4k$. By **Euler's identity**,
>> $$
>> N(\alpha\overline{\beta})=N(\alpha)N(\beta)=mp·mr=m^2pr.
>> $$
>> The coordinates of $\alpha\overline{\beta}$ are multiples of $m$. Indeed, they are the $z_i$ of **Euler's identity**, which are sums and differences of products $x_iy_j$, and if in them we replace each $y_j$ by $x_j$, which has the same remainder modulo $m$, we get
>> $$
>> z_1 \equiv x_1^2+x_2^2+x_3^2+x_4^2=mp \equiv 0, \qquad z_2 \equiv x_2x_1-x_1x_2+x_4x_3-x_3x_4=0,
>> $$
>> and in the same way $z_3 \equiv 0$ and $z_4 \equiv 0 \pmod m$. That is, the coordinates of $\alpha\overline{\beta}$ are congruent to those of $\alpha\overline{\alpha}=N(\alpha)=mp$, which are $mp,0,0,0$. Hence $\alpha\overline{\beta}=m\gamma$ with $\gamma$ having integer coordinates, and
>> $$
>> m^2pr=N(m\gamma)=m^2N(\gamma),
>> $$
>> so $rp=N(\gamma)$ is a sum of four squares with $1 \leq r<m$. That contradicts the minimality of $m$. Hence $m=1$.

In the example $p=17$, we start with $3·17=5^2+5^2+1^2+0^2$, with $m=3$ odd. The remainders are $y=(-1,-1,1,0)$, with $1+1+1+0=3=3·1$, so $r=1$. The coordinates of $\alpha\overline{\beta}$, by **Euler's identity**, are $(-9,0,-6,-6)$, all multiples of $3$, and dividing gives $17=3^2+0^2+2^2+2^2$. With $p=7$, on the other hand, $m=2$ is even, and $14=3^2+1^2+2^2+0^2$ gives $7=2^2+1^2+1^2+1^2$.

>[!general] Four-Square Theorem
>>[!teorema] Theorem
>> Every integer $n \geq 0$ is a sum of four squares of integers.
>
>>[!demostracion] Proof
>> $0=0^2+0^2+0^2+0^2$ and $1=1^2+0^2+0^2+0^2$. If $n>1$, it is a product of primes, each prime is a sum of four squares by the previous theorem, and by **Euler's identity** so is the product.

## Three squares

For three squares there is no identity like Euler's: $3=1+1+1$ and $5=4+1+0$ are sums of three squares, but $15$ is not. The complete answer is a theorem of Legendre and Gauss, which we do not prove here: **an integer $n \geq 0$ is a sum of three squares if and only if it is not of the form $4^a(8b+7)$**. One direction is easy, and it is the last exercise. The other is much harder, and it uses the theory of quadratic forms.

## Exercises

>[!ejercicio] Exercise
> Write $p=11$ as a sum of four squares following the proof: first find $x,y$ with $x^2+y^2+1 \equiv 0 \pmod{11}$.
>>[!demostracion]- Solution
>> With $x=1$ and $y=3$, $1+9+1=11$, so already $m=1$ and $11=3^2+1^2+1^2+0^2$. Other choices give larger multiples, such as $x=y=4$, with $16+16+1=33=3·11$, and then we would have to descend.

>[!ejercicio] Exercise
> Use **Euler's identity** to write $7·17=119$ as a sum of four squares, starting from $7=2^2+1^2+1^2+1^2$ and $17=3^2+0^2+2^2+2^2$.
>>[!demostracion]- Solution
>> With $x=(2,1,1,1)$ and $y=(3,0,2,2)$:
>> $$
>> \begin{aligned}
>> z_1&=6+0+2+2=10, & z_2&=3-0+2-2=3,\\
>> z_3&=3-4+2-0=1, & z_4&=3-4+0-2=-3.
>> \end{aligned}
>> $$
>> Indeed, $10^2+3^2+1^2+3^2=100+9+1+9=119$.

>[!ejercicio] Exercise
> Prove that if $m$ is even and $m=x_1^2+x_2^2+x_3^2+x_4^2$, then the $x_i$ can be ordered so that $x_1 \equiv x_2$ and $x_3 \equiv x_4 \pmod 2$, and check the equality in the proof for $\frac{m}{2}$.
>>[!demostracion]- Solution
>> Since $x^2 \equiv x \pmod 2$, the number of odd $x_i$ has the parity of $m$, so it is $0$, $2$ or $4$. With $0$ or $4$, any order works. With $2$, we put the two odd ones as $x_1,x_2$. Then $x_1 \pm x_2$ and $x_3 \pm x_4$ are even, and
>> $$
>> \left(\frac{x_1+x_2}{2}\right)^2+\left(\frac{x_1-x_2}{2}\right)^2=\frac{2x_1^2+2x_2^2}{4}=\frac{x_1^2+x_2^2}{2},
>> $$
>> and the same with $x_3,x_4$. Adding up, we get $\frac{m}{2}$.

>[!ejercicio] Exercise
> Prove that no number of the form $4^a(8b+7)$ is a sum of three squares.
>>[!demostracion]- Solution
>> A square is $0$, $1$ or $4$ modulo $8$: if $x$ is odd, $x^2=4t(t+1)+1$ with $x=2t+1$, and $t(t+1)$ is even; if $x=2t$, $x^2=4t^2$, which is $0$ or $4$ modulo $8$. The sums of three of them modulo $8$ are $0,1,2,3,4,5,6$, never $7$. So $8b+7$ is not a sum of three squares.
>>
>> For $a \geq 1$, suppose that $4n=x^2+y^2+z^2$. Modulo $4$ the squares are $0$ or $1$, and the sum is $0$, so all three are even, and $n=\left(\frac{x}{2}\right)^2+\left(\frac{y}{2}\right)^2+\left(\frac{z}{2}\right)^2$. Hence if $4^a(8b+7)$ were a sum of three squares, so would $4^{a-1}(8b+7)$ be, and going down we would reach $8b+7$.
