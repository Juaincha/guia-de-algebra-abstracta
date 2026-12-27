---
description: "The classification of finitely generated abelian groups as Z^r plus cyclic groups, obtained from the structure theorem with R = Z, how to compute it with the Smith normal form, and how to go from invariant factors to elementary divisors."
---
Since $\mathbb{Z}$-modules are the same thing as abelian groups, by [[Definition of a Module]], the [[Structure Theorem for Modules]] with $R=\mathbb{Z}$ classifies all finitely generated abelian groups. For finite ones, this recovers the **fundamental theorem of finite abelian groups** from [[Finite Abelian Groups]], now with a different proof and with a method for computing.

## The classification

>[!general] Finitely generated abelian groups
>>[!teorema] Theorem
>> Every finitely generated abelian group $A$ is isomorphic to
>>
>> $$
>> \mathbb{Z}^r \oplus \mathbb{Z}_{d_1} \oplus \cdots \oplus \mathbb{Z}_{d_k},
>> $$
>>
>> with $r \geq 0$ and integers $d_i \geq 2$ such that $d_1 \mid d_2 \mid \cdots \mid d_k$. Moreover, $A$ is finite if and only if $r=0$, and in that case $|A|=d_1d_2\cdots d_k$.
>
>>[!demostracion] Proof
>> It is the **structure theorem** with $R=\mathbb{Z}$, which is a Euclidean domain, taking each $d_i$ positive, because $\mathbb{Z}/\langle d \rangle=\mathbb{Z}/\langle -d \rangle=\mathbb{Z}_{|d|}$. Since $\mathbb{Z}^r$ is infinite if $r \geq 1$ and each $\mathbb{Z}_{d_i}$ has $d_i$ elements, $A$ is finite if and only if $r=0$, and then $|A|=d_1\cdots d_k$.

For example, the abelian groups of order $12$ correspond to the lists $d_1 \mid d_2 \mid \cdots$ with product $12$ and $d_i \geq 2$: these are $(12)$ and $(2,6)$, so there are exactly two, $\mathbb{Z}_{12}$ and $\mathbb{Z}_2 \oplus \mathbb{Z}_6$.

That distinct lists give groups that are not isomorphic can be checked by counting. In $\mathbb{Z}_d$, the number of $x$ with $px=0$, for a prime $p$, is $\gcd(p,d)$: just one if $p \nmid d$, and $p$ if $p \mid d$, namely the multiples of $\frac{d}{p}$. In a direct sum, $p(x_1,\dots,x_k)=0$ asks for $px_i=0$ in each coordinate, so the counts multiply. For the three abelian groups of order $8$:

| group | $\mathbb{Z}_8$ | $\mathbb{Z}_2 \oplus \mathbb{Z}_4$ | $\mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_2$ |
| --- | --- | --- | --- |
| elements with $2x=0$ | $2$ | $2·2=4$ | $2·2·2=8$ |

An isomorphism respects the condition $2x=0$, so the three are distinct. By counting, for each prime $p$ and each $j \geq 1$, the $x$ with $p^jx=0$, any pair of distinct lists can be told apart, and that is the idea of the proof that the invariant factors are unique.

## Invariant factors and elementary divisors

In [[Finite Abelian Groups]] the groups appear written with cyclic groups of prime power order, such as $\mathbb{Z}_4 \times \mathbb{Z}_3$. That is the **elementary divisor** form. To go from one form to the other we use the Chinese remainder theorem: if $\gcd(m,n)=1$, then $\mathbb{Z}_{mn} \cong \mathbb{Z}_m \oplus \mathbb{Z}_n$, by the **product of cyclic groups** from [[Direct Product of Groups]].

>[!general] From invariant factors to elementary divisors
>>[!teorema] Theorem
>> If $d=p_1^{e_1}\cdots p_s^{e_s}$ with the $p_j$ distinct primes, then $\mathbb{Z}_d \cong \mathbb{Z}_{p_1^{e_1}} \oplus \cdots \oplus \mathbb{Z}_{p_s^{e_s}}$.
>
>>[!demostracion] Proof
>> By induction on $s$. If $s=1$ there is nothing to do. If $s>1$, $d=p_1^{e_1}·m$ with $\gcd(p_1^{e_1},m)=1$, so $\mathbb{Z}_d \cong \mathbb{Z}_{p_1^{e_1}} \oplus \mathbb{Z}_m$ by the **product of cyclic groups**, and by the induction hypothesis, $\mathbb{Z}_m$ splits into the remaining factors.

For example, $\mathbb{Z}_2 \oplus \mathbb{Z}_6 \cong \mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_3$, and $\mathbb{Z}_{12} \cong \mathbb{Z}_4 \oplus \mathbb{Z}_3$. Conversely, the invariant factors are obtained from the elementary divisors by gathering, for the last $d_k$, the highest power of each prime; for $d_{k-1}$, the next one; and so on. For example, with $\mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_4 \oplus \mathbb{Z}_3 \oplus \mathbb{Z}_9$, we order the powers of each prime from largest to smallest, $4,2,2$ and $9,3$, and multiply them by columns: $d_3=4·9=36$, $d_2=2·3=6$ and $d_1=2$. We get $\mathbb{Z}_2 \oplus \mathbb{Z}_6 \oplus \mathbb{Z}_{36}$, and indeed $2 \mid 6 \mid 36$.

![[abelianos-de-divisores-a-factores.svg|A table with three columns. The row for p equal to 2 has 4, 2 and 2 in blue; the row for p equal to 3 has 9 and 3 in green and a 1 in gray; below a line with a times sign, the orange row has the products 36, 6 and 2, labeled d sub 3, d sub 2 and d sub 1, and next to it 2 divides 6 divides 36|460]]

*The powers of $2$, in blue, and of $3$, in green, ordered from largest to smallest; where a power is missing we put a $1$, in gray. The product of each column, in orange, is an invariant factor, and since in each row the powers decrease from left to right, each product divides the one to its left.*

## How to compute

An abelian group given by generators and relations is computed with the Smith normal form.

**Example.** Let $A$ be the abelian group generated by $a,b,c$ with the relations $2a+4b=0$, $2a+2c=0$ and $4b+2c=0$. That is, $A=\mathbb{Z}^3/N$ with $N=\langle(2,4,0),(2,0,2),(0,4,2)\rangle$. The matrix with those columns is

$$
\begin{pmatrix} 2 & 2 & 0 \\ 4 & 0 & 4 \\ 0 & 2 & 2 \end{pmatrix}.
$$

Subtracting column $1$ from column $2$, and then $2$ times row $1$ from row $2$, the first row and column end up with $2$ in the corner and zeros elsewhere:

$$
\begin{pmatrix} 2 & 0 & 0 \\ 4 & -4 & 4 \\ 0 & 2 & 2 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 0 \\ 0 & -4 & 4 \\ 0 & 2 & 2 \end{pmatrix}.
$$

In the block $\begin{pmatrix} -4 & 4 \\ 2 & 2 \end{pmatrix}$, swapping rows gives $\begin{pmatrix} 2 & 2 \\ -4 & 4 \end{pmatrix}$; adding $2$ times row $1$ to row $2$ gives $\begin{pmatrix} 2 & 2 \\ 0 & 8 \end{pmatrix}$; and subtracting column $1$ from column $2$ gives $\begin{pmatrix} 2 & 0 \\ 0 & 8 \end{pmatrix}$. The normal form is $\mathrm{diag}(2,2,8)$, so

$$
A \cong \mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_8,
$$

a group with $32$ elements. As a check, the $|\det|$ of the original matrix is $|2(0-8)-2(8-0)+0|=32$.

## Exercises

>[!ejercicio] Exercise
> How many abelian groups of order $72=2^3·3^2$ are there? Write them with invariant factors.
>>[!demostracion]- Solution
>> With elementary divisors, the part for $2$ is $\mathbb{Z}_8$, $\mathbb{Z}_4 \oplus \mathbb{Z}_2$ or $\mathbb{Z}_2^3$, and the part for $3$ is $\mathbb{Z}_9$ or $\mathbb{Z}_3^2$: there are $3·2=6$ groups. With invariant factors: $\mathbb{Z}_{72}$; $\mathbb{Z}_3 \oplus \mathbb{Z}_{24}$; $\mathbb{Z}_2 \oplus \mathbb{Z}_{36}$; $\mathbb{Z}_6 \oplus \mathbb{Z}_{12}$; $\mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_{18}$; and $\mathbb{Z}_2 \oplus \mathbb{Z}_6 \oplus \mathbb{Z}_6$.

>[!ejercicio] Exercise
> Prove that a finite abelian group is cyclic if and only if it has a single invariant factor.
>>[!demostracion]- Solution
>> If it has a single invariant factor $d$, it is $\mathbb{Z}_d$, which is cyclic. If it has two or more, $d_1 \mid d_k$ with $d_1 \geq 2$, and every element $x$ satisfies $d_kx=0$, so the order of each element is at most $d_k<d_1\cdots d_k=|A|$, and $A$ is not cyclic.

>[!ejercicio] Exercise
> Describe the abelian group generated by $a,b$ with the relation $4a+6b=0$.
>>[!demostracion]- Solution
>> It is $\mathbb{Z}^2/\langle(4,6)\rangle$. The $2 \times 1$ matrix with column $(4,6)$ has normal form $(2,0)$, because $\gcd(4,6)=2$: subtracting row $1$ from row $2$ gives $(4,2)$, swapping gives $(2,4)$, and subtracting $2$ times gives $(2,0)$. Hence the group is $\mathbb{Z}_2 \oplus \mathbb{Z}$, which is infinite and has torsion.
