---
description: "The quotient ring of a ring by an ideal, built just like the quotient group, the proof that the multiplication is well defined precisely because the ideal absorbs, and Z/nZ as the central example."
---
In [[Normal Subgroups and Quotient Groups]] we built the group $G/N$ by operating on cosets, and we saw that the operation is well defined exactly when $N$ is normal. For a ring $R$ and an ideal $I$ we do the same, but now there are two operations to check: addition and multiplication. Addition poses no problem, and multiplication works precisely because an ideal absorbs. Throughout the article, $R$ is a commutative ring and $I \trianglelefteq R$.

## The Classes

Since $(R,+)$ is abelian, every additive subgroup is normal, so the quotient group $(R/I,+)$ already exists. In additive notation, its elements are the cosets

$$
a+I=\{a+i \mid i \in I\},
$$

with addition $(a+I)+(b+I)=(a+b)+I$, identity $0+I=I$ and inverses $-(a+I)=(-a)+I$. By the theorem that **cosets are equivalence classes** from [[Cosets and Lagrange's Theorem]], written in additive notation, $a+I=b+I$ if and only if $a-b \in I$.

## The Multiplication

>[!definicion] Definition
> The **quotient ring** $R/I$ is the set $\{a+I \mid a \in R\}$ with the addition above and the multiplication $(a+I)·(b+I) \coloneqq (a·b)+I$.

>[!general] The multiplication of the quotient is well defined
>>[!teorema] Theorem
>> Let $a,a',b,b' \in R$ with $a+I=a'+I$ and $b+I=b'+I$. Then $a·b+I=a'·b'+I$.
>
>>[!demostracion] Proof
>> Since $a+I=a'+I$ and $b+I=b'+I$, there exist $i,j \in I$ with $a'=a+i$ and $b'=b+j$. Then, by distributivity:
>>
>> $$
>> a'·b'=(a+i)·(b+j)=a·b+a·j+i·b+i·j.
>> $$
>>
>> By absorption, $a·j$, $i·b$ and $i·j$ are in $I$, and since $I$ is an additive subgroup, so is their sum. So $a'·b'-a·b \in I$, and therefore $a'·b'+I=a·b+I$.

In the proof, absorption was used for three products of an arbitrary element by an element of $I$. If $I$ were only an additive subgroup, without absorbing, the multiplication would not be well defined. For example, $\mathbb{Z}$ is an additive subgroup of $\mathbb{Q}$ that does not absorb. The classes $\frac{1}{2}+\mathbb{Z}$ and $\frac{3}{2}+\mathbb{Z}$ are equal, because $\frac{3}{2}-\frac{1}{2}=1 \in \mathbb{Z}$, but multiplying them by $\frac{1}{2}+\mathbb{Z}$ we would get $\frac{1}{4}+\mathbb{Z}$ with one representative and $\frac{3}{4}+\mathbb{Z}$ with the other, which are different classes, because $\frac{3}{4}-\frac{1}{4}=\frac{1}{2} \notin \mathbb{Z}$. The result would depend on how the class is written, and that is not an operation.

>[!general] The quotient is a ring
>>[!teorema] Theorem
>> $R/I$ is a commutative ring, with zero $0+I=I$ and multiplicative identity $1+I$.
>
>>[!demostracion] Proof
>> By **the quotient is a group** from [[Normal Subgroups and Quotient Groups]], $(R/I,+)$ is a group, abelian because $(a+I)+(b+I)=(a+b)+I=(b+a)+I=(b+I)+(a+I)$. By the previous theorem, the multiplication is well defined. Each remaining axiom follows from the corresponding axiom in $R$, by operating on representatives. For example, distributivity:
>>
>> $$
>> (a+I)·((b+I)+(c+I))=(a·(b+c))+I=(a·b+a·c)+I=(a+I)·(b+I)+(a+I)·(c+I).
>> $$
>>
>> In the same way, $((a+I)(b+I))(c+I)=(abc)+I=(a+I)((b+I)(c+I))$, $(1+I)(a+I)=a+I$ and $(a+I)(b+I)=ab+I=ba+I=(b+I)(a+I)$. Therefore $R/I$ is a commutative ring.

## The Central Example: Z/nZ

Let $n \geq 1$. By what we saw in [[Subrings and Ideals]], $n\mathbb{Z}$ is an ideal of $\mathbb{Z}$, and the elements of the quotient $\mathbb{Z}/n\mathbb{Z}$ are the classes $a+n\mathbb{Z}$, which are exactly the classes $[a]$ from [[Additive Group of Integers mod n]]: the integers that leave the same remainder as $a$ when divided by $n$. The operations of the quotient are $[a]+[b]=[a+b]$ and $[a]·[b]=[a·b]$, which are those of $\mathbb{Z}_n$. So the ring $\mathbb{Z}_n$ is the quotient ring $\mathbb{Z}/n\mathbb{Z}$, just as the group $\mathbb{Z}_n$ was the quotient group.

This explains, for example, the rule of nines: since $10-1=9 \in 9\mathbb{Z}$, in $\mathbb{Z}/9\mathbb{Z}$ we have $10+9\mathbb{Z}=1+9\mathbb{Z}$, and since the multiplication is well defined, $10^k+9\mathbb{Z}=1+9\mathbb{Z}$ for all $k$. So a number $\overline{d_k \cdots d_1 d_0}=d_k·10^k+\cdots+d_0$ leaves the same remainder when divided by $9$ as the sum of its digits $d_k+\cdots+d_0$.

## More Examples

- **Quotients of $\mathbb{Z}_n$.** In $\mathbb{Z}_{12}$, the ideal $I=\langle [4] \rangle=\{[0],[4],[8]\}$ has a quotient $\mathbb{Z}_{12}/I$ with $4$ elements. By the **third isomorphism theorem** from [[Second and Third Isomorphism Theorems]], as a group it is $\mathbb{Z}_4$, and in [[Ring Homomorphisms]] we will see that it is also isomorphic to it as a ring.
- **The trivial quotients.** $R/R$ has a single element, so it is the zero ring, and $R/\{0\}$ has one class for each element, so it is a copy of $R$.
- **Polynomials.** In $\mathbb{R}[x]$, the ideal $\langle x^2+1 \rangle$ gives a quotient in which $x^2+1$ is zero, that is, in which the class of $x$ satisfies $x^2=-1$. This quotient is a copy of $\mathbb{C}$, as we will see in [[Polynomial Rings]].

![[anillos-cociente-z12-por-4.svg|On the left, the twelve elements of Z12 on a circle, colored with four colors that repeat every four, and on the right, four circles with the classes 0, 1, 2 and 3 bar in those same colors, with an arrow pi between the two|600]]

*The quotient $\mathbb{Z}_{12}/\langle [4] \rangle$. Each color is a class: turquoise for $\{0,4,8\}$, blue for $\{1,5,9\}$, green for $\{2,6,10\}$ and orange for $\{3,7,11\}$. The projection $\pi$ sends each element to its class, and the quotient is left with the four elements on the right.*

## How to compute in a quotient

In practice, to operate in $R/I$ we choose representatives, operate with them in $R$, and at the end replace the result with a simpler representative of the same class, by adding or subtracting elements of $I$. The theorem that **the multiplication of the quotient is well defined** guarantees that the result does not depend on the representatives chosen.

Let us see it in $\mathbb{R}[x]/\langle x^2+1 \rangle$, writing $\overline{f}$ for the class of $f$. Since $x^2+1$ is in the ideal, $\overline{x^2}=\overline{x^2-(x^2+1)}=\overline{-1}$: in the quotient, $x^2$ can be replaced by $-1$. For example,
$$
\overline{2+3x}·\overline{1-x}=\overline{2+x-3x^2}=\overline{2+x-3x^2+3(x^2+1)}=\overline{5+x}.
$$
If instead of $2+3x$ we use another representative of the same class, such as $2+3x+x(x^2+1)=x^3+4x+2$, the product in $\mathbb{R}[x]$ is a different polynomial, $(x^3+4x+2)(1-x)=-x^4+x^3-4x^2+2x+2$. But when we replace $x^2$ by $-1$, and therefore $x^3=x·x^2$ by $-x$ and $x^4=(x^2)^2$ by $1$, we get $-1-x+4+2x+2=5+x$, the same class. Notice also that the computation is the one for complex numbers: $(2+3i)(1-i)=2+i-3i^2=5+i$.

## Exercises

>[!ejercicio] Exercise
> Write the multiplication table of $\mathbb{Z}_{12}/\langle [4] \rangle$, using $[0],[1],[2],[3]$ as representatives.
>>[!demostracion]- Solution
>> Let $I=\langle [4] \rangle$ and write $\overline{a}$ for $[a]+I$. Since $[4] \in I$, $\overline{4}=\overline{0}$, so the products reduce modulo $4$: $\overline{2}·\overline{2}=\overline{4}=\overline{0}$, $\overline{2}·\overline{3}=\overline{6}=\overline{2}$, $\overline{3}·\overline{3}=\overline{9}=\overline{1}$, and the products with $\overline{0}$ and $\overline{1}$ are the obvious ones. The table is that of $\mathbb{Z}_4$: $\overline{a}·\overline{b}=\overline{ab \bmod 4}$.

>[!ejercicio] Exercise
> Prove that a number is divisible by $3$ if and only if the sum of its digits is.
>>[!demostracion]- Solution
>> Since $10-1=9 \in 3\mathbb{Z}$, in $\mathbb{Z}/3\mathbb{Z}$ we have $10+3\mathbb{Z}=1+3\mathbb{Z}$, and therefore $10^k+3\mathbb{Z}=1+3\mathbb{Z}$ for all $k$. So $d_k·10^k+\cdots+d_0+3\mathbb{Z}=d_k+\cdots+d_0+3\mathbb{Z}$; that is, the number and the sum of its digits leave the same remainder when divided by $3$. In particular, one is divisible by $3$ if and only if the other is.

>[!ejercicio] Exercise
> Let $R=\mathbb{Z}$ and $I=2\mathbb{Z}$. Prove that $\mathbb{Z}/2\mathbb{Z}$ is a field with two elements and write its tables.
>>[!demostracion]- Solution
>> The classes are $\overline{0}$, the even numbers, and $\overline{1}$, the odd numbers. Addition says that even plus even is even, even plus odd is odd, and odd plus odd is even: $\overline{0}+\overline{0}=\overline{0}$, $\overline{0}+\overline{1}=\overline{1}$ and $\overline{1}+\overline{1}=\overline{0}$. Multiplication says that only odd times odd is odd: $\overline{1}·\overline{1}=\overline{1}$ and the other products are $\overline{0}$. The only nonzero element is $\overline{1}$, which is its own inverse, so it is a field. It coincides with $\mathbb{Z}_2$, which by [[Integral Domains and Fields]] is a field because $2$ is prime.
