---
description: "Left, right and two-sided ideals in a noncommutative ring, why only two-sided ones let us form a quotient, the characterization of division rings by their left ideals, and the proof that M_n(K) is simple even though it has zero divisors."
---
In [[Subrings and Ideals]] an ideal is an additive subgroup that **absorbs** multiplication: if $a \in I$ and $r \in R$, then $ra \in I$. In a commutative ring it does not matter whether $r$ multiplies on the left or on the right, but in a noncommutative ring it does matter, and the notion of ideal splits into three.

## Three Kinds of Ideals

>[!definicion] Definition
> Let $R$ be a ring and let $I$ be a subgroup of $(R,+)$.
> 1. $I$ is a **left ideal** if $ra \in I$ for all $r \in R$ and $a \in I$.
> 2. $I$ is a **right ideal** if $ar \in I$ for all $r \in R$ and $a \in I$.
> 3. $I$ is a **two-sided ideal** if it is both a left ideal and a right ideal.

In a commutative ring the three notions coincide with that of an ideal. In $M_n(K)$ they are different, and to see this it helps to remember that in a product $AX$, each column of $AX$ is $A$ times the corresponding column of $X$.

**A left ideal that is not two-sided.** Let $L \subseteq M_2(K)$ be the set of matrices whose second column is $0$, of the form $\begin{pmatrix} * & 0 \\ * & 0 \end{pmatrix}$. It is a subgroup, and if $X \in L$, the second column of $AX$ is $A$ times the second column of $X$, which is $0$. So $L$ is a left ideal. But it is not a right ideal: $E_{11} \in L$ and $E_{11}E_{12}=E_{12} \notin L$, with the matrix units from [[Matrix Rings]].

![[anillos-ideal-izquierda-columnas.svg|Two products of two by two matrices drawn as boxes: at the top, an arbitrary gray matrix times one with the second column zero, which gives a blue matrix with the second column zero; at the bottom, the matrix with zero second column times an arbitrary one, which gives an orange matrix with no zeros|540]]

*The boxes with $*$ are arbitrary entries. Multiplying a matrix of $L$, in blue, on the left keeps the column of zeros, and the result is still in $L$. Multiplying it on the right mixes the columns, and in general the result, in orange, no longer has a zero second column.*

In the same way, the matrices whose second row is $0$ form a right ideal that is not a left ideal.

## Quotients

In [[Quotient Rings]] we saw that, if $I$ is an ideal of a commutative ring, the product $(a+I)(b+I)=ab+I$ is well defined. Without commutativity, the same computation shows that we need absorption on both sides.

>[!general] The quotient by a two-sided ideal
>>[!teorema] Theorem
>> If $I$ is a two-sided ideal of $R$, the product $(a+I)(b+I)=ab+I$ is well defined, and with it $R/I$ is a ring.
>
>>[!demostracion] Proof
>> Let $a'=a+x$ and $b'=b+y$ be other representatives, with $x,y \in I$. Then
>> $$
>> a'b'=ab+ay+xb+xy.
>> $$
>> The term $ay$ is in $I$ because $I$ is a left ideal, and $xb$ and $xy$ are in $I$ because it is a right ideal. So $a'b' \in ab+I$. The ring axioms for $R/I$ follow from those of $R$, just as in the commutative case.

With an ideal that is only a left ideal, the product is no longer well defined. In the example of $L$, the classes $0+L$ and $E_{11}+L$ are equal, because $E_{11} \in L$. But multiplying them by $E_{12}+L$,
$$
0·E_{12}=0 \in L, \qquad E_{11}E_{12}=E_{12} \notin L,
$$
so the product gives two different classes depending on the representative. That is why, in a noncommutative ring, "ideal" on its own means two-sided ideal, which is what lets us form the quotient.

## Ideals and Division Rings

In [[Subrings and Ideals]] we proved that a commutative ring is a field if and only if its only ideals are $\{0\}$ and $R$. Without commutativity, the correct version uses one-sided ideals.

>[!general] Division rings and left ideals
>>[!teorema] Theorem
>> A ring $R$ with $1 \neq 0$ is a division ring if and only if its only left ideals are $\{0\}$ and $R$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: Let $I \neq \{0\}$ be a left ideal and let $a \in I$ with $a \neq 0$. Then $1=a^{-1}a \in I$, and for all $r \in R$, $r=r·1 \in I$. So $I=R$.
>> - _Direction $\Leftarrow$_: Let $a \neq 0$. The set $Ra=\{ra \mid r \in R\}$ is a left ideal, because $ra-sa=(r-s)a$ and $s(ra)=(sr)a$, and it contains $a=1·a \neq 0$. So $Ra=R$, and there exists $b$ with $ba=1$. Thus every element other than $0$ has a left inverse. Since $b \neq 0$ (otherwise $ba=0 \neq 1$), there also exists $c$ with $cb=1$. Then $c=c(ba)=(cb)a=a$, so $ab=cb=1$, and $b$ is the inverse of $a$ on both sides.

## Simple Rings

>[!definicion] Definition
> A ring $R$ with $1 \neq 0$ is **simple** if its only two-sided ideals are $\{0\}$ and $R$.

Every division ring is simple, by the previous theorem. In the commutative case, simple and field are the same thing. But not in general: matrix rings are simple and yet they have zero divisors.

>[!general] Matrices form a simple ring
>>[!teorema] Theorem
>> Let $K$ be a field. Then $M_n(K)$ is a simple ring.
>
>>[!demostracion] Proof
>> Let $I \neq \{0\}$ be a two-sided ideal, and let $A \in I$ have some entry $a_{kl} \neq 0$. Writing $A=\sum_{r,s}a_{rs}E_{rs}$ and using the **rule for matrix units**, for any $i,j$,
>> $$
>> E_{ik}AE_{lj}=\sum_{r,s}a_{rs}E_{ik}E_{rs}E_{lj}=a_{kl}E_{ij},
>> $$
>> because $E_{ik}E_{rs}E_{lj}$ is $0$ except when $r=k$ and $s=l$. Since $I$ is two-sided, $a_{kl}E_{ij} \in I$, and multiplying by the scalar matrix $a_{kl}^{-1}I$, also $E_{ij} \in I$. So $I$ contains $E_{11}+E_{22}+\cdots+E_{nn}=I_n$, the identity, and then $I=M_n(K)$.

So in $M_n(K)$ there are many left ideals, such as $L$, but no proper two-sided ideal other than $\{0\}$. A theorem of Wedderburn and Artin says that, in a certain sense, these are all the examples: every simple ring that satisfies a finiteness condition, such as having finite dimension over a field, is isomorphic to some $M_n(D)$, with $D$ a division ring. We do not prove it here.

## Exercises

>[!ejercicio] Exercise
> Let $L_1 \subseteq M_2(K)$ be the set of matrices whose first column is $0$. Prove that it is a left ideal and that $L \cap L_1=\{0\}$ and $L+L_1=M_2(K)$, with $L$ the ideal of matrices whose second column is $0$.
>>[!demostracion]- Solution
>> It is a left ideal by the same argument as for $L$: the first column of $AX$ is $A$ times the first column of $X$. A matrix in $L \cap L_1$ has both its columns equal to $0$. And every matrix is the sum of its first column, with the second set to $0$, which is in $L$, and its second column, with the first set to $0$, which is in $L_1$.

>[!ejercicio] Exercise
> Prove that $Z(R)$ is a subring of $R$, and that if $R$ is a division ring, $Z(R)$ is a field.
>>[!demostracion]- Solution
>> $0$ and $1$ commute with everything. If $z,w \in Z(R)$, then $(z-w)r=zr-wr=rz-rw=r(z-w)$ and $(zw)r=z(rw)=r(zw)$, so $Z(R)$ is a subring, and it is commutative by definition. If $R$ is a division ring and $z \in Z(R)$ with $z \neq 0$, from $zr=rz$ we get, multiplying by $z^{-1}$ on both sides, $rz^{-1}=z^{-1}r$. So $z^{-1} \in Z(R)$, and $Z(R)$ is a field.

>[!ejercicio] Exercise
> Prove that the set of strictly upper triangular matrices $\begin{pmatrix} 0 & b \\ 0 & 0 \end{pmatrix}$ is a two-sided ideal of the ring of upper triangular matrices $\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}$. Why does this not contradict the fact that $M_2(K)$ is simple?
>>[!demostracion]- Solution
>> It is a subgroup, and multiplying,
>> $$
>> \begin{pmatrix} a & b \\ 0 & c \end{pmatrix}\begin{pmatrix} 0 & y \\ 0 & 0 \end{pmatrix}=\begin{pmatrix} 0 & ay \\ 0 & 0 \end{pmatrix}, \qquad \begin{pmatrix} 0 & y \\ 0 & 0 \end{pmatrix}\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}=\begin{pmatrix} 0 & yc \\ 0 & 0 \end{pmatrix},
>> $$
>> which again have that form. It contradicts nothing, because it is an ideal of the ring of upper triangular matrices, which is smaller than $M_2(K)$. Inside $M_2(K)$ it is not an ideal: $E_{21}E_{12}=E_{22}$ is not strictly triangular.
