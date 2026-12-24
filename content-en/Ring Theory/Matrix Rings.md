---
description: "Square matrices as the main example of a noncommutative ring: the matrix units E_ij and their multiplication rule, zero divisors and nilpotents, the center of M_n(K), and a ring of functions where an element has an inverse on one side but not on the other."
---
In [[Definition of a Ring]] we saw that $M_2(\mathbb{R})$ is a ring and that in it $AB$ and $BA$ can be different. This example is not an oddity: matrices are the most important noncommutative ring, and almost all the new phenomena of this section can be seen in them.

## The Matrix Ring

Let $R$ be a ring. The set $M_n(R)$ of $n \times n$ matrices with entries in $R$ is a ring with entrywise addition and the product
$$
(AB)_{ik}=\sum_{j=1}^n a_{ij}b_{jk}.
$$
The addition is that of $R^{n^2}$, so it forms an abelian group. The identity matrix $I$, with $1$ on the diagonal and $0$ elsewhere, is the multiplicative identity. Associativity comes from rearranging a double sum, using the associativity and distributivity of $R$:
$$
((AB)C)_{il}=\sum_k\Big(\sum_j a_{ij}b_{jk}\Big)c_{kl}=\sum_j\sum_k a_{ij}b_{jk}c_{kl}=\sum_j a_{ij}\Big(\sum_k b_{jk}c_{kl}\Big)=(A(BC))_{il},
$$
and distributivity is proved in the same way. When $R=K$ is a field, $M_n(K)$ is the ring of linear maps $K^n \to K^n$, and the matrix product is the composition of those maps.

## The Matrix Units

To compute in $M_n(R)$ it is convenient to use some very simple matrices.

>[!definicion] Definition
> For $1 \leq i,j \leq n$, the **matrix unit** $E_{ij}$ is the matrix with a $1$ in row $i$ and column $j$, and $0$ in all other entries.

Every matrix is a combination of them: $A=\sum_{i,j}a_{ij}E_{ij}$. And their product follows a rule that is very easy to remember.

>[!general] Rule for matrix units
>>[!teorema] Theorem
>> $E_{ij}E_{kl}=E_{il}$ if $j=k$, and $E_{ij}E_{kl}=0$ if $j \neq k$.
>
>>[!demostracion] Proof
>> The $(r,t)$ entry of the product is $\sum_s (E_{ij})_{rs}(E_{kl})_{st}$. The first factor is $1$ only if $r=i$ and $s=j$, and the second only if $s=k$ and $t=l$. So the sum has a nonzero term, equal to $1$, only when $r=i$, $t=l$ and $j=k$.

![[no-conmutativos-unidades-matriciales.svg|Three three-by-three matrices of zeros, each with a one in a colored cell: E12 with the one in row 1 and column 2, times E23 with the one in row 2 and column 3, equals E13 with the one in row 1 and column 3|500]]

*The indices "chain together": from $1$ to $2$ and from $2$ to $3$ gives from $1$ to $3$. If the middle indices do not match, the product is $0$.*

With this rule, the differences from commutative rings are immediately visible:
- **It does not commute.** $E_{12}E_{21}=E_{11}$, but $E_{21}E_{12}=E_{22}$.
- **Zero divisors.** $E_{11}E_{22}=0$, even though neither of them is $0$.
- **Nilpotents.** $E_{12}^2=E_{12}E_{12}=0$, because $2 \neq 1$. An element $a \neq 0$ with $a^m=0$ for some $m$ is called **nilpotent**. In an integral domain, such as $\mathbb{Z}$, there are no nilpotents.

## The Units of M_n(K)

The units of $M_n(K)$, with $K$ a field, are the invertible matrices, and they form a group under multiplication, the **general linear group** $GL_n(K)$. From linear algebra we know that a matrix is invertible if and only if its determinant is not $0$, and that if $AB=I$ then also $BA=I$. This last property seems obvious, but it depends on the matrices being finite: in more general noncommutative rings an element can have an inverse on one side and not on the other.

The matrices that are not invertible, on the other hand, are zero divisors. If $A \neq 0$ has determinant $0$, from linear algebra we know that there is a column vector $v \neq 0$ with $Av=0$. Let $B$ be the matrix whose $n$ columns are all equal to $v$. Then $B \neq 0$, and each column of $AB$ is $Av=0$, so $AB=0$. For example,
$$
\begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}\begin{pmatrix} 2 & 2 \\ -1 & -1 \end{pmatrix}=\begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}.
$$
So in $M_n(K)$ every matrix other than $0$ is either a unit or a zero divisor, just as in the finite commutative rings of [[Integral Domains and Fields]]. The difference is that in $M_n(K)$ the element $B$ that annihilates $A$ may have to go on a specific side: $E_{12}E_{11}=0$, but $E_{11}E_{12}=E_{12} \neq 0$.

**An inverse on only one side.** Let $V$ be the vector space of real sequences $(x_1,x_2,x_3,\dots)$, and let $\mathrm{End}(V)$ be the set of linear maps $V \to V$, with the sum of functions and composition as the product. It is a ring, by the same computation as for matrices. Let
$$
D(x_1,x_2,x_3,\dots)=(0,x_1,x_2,\dots), \qquad T(x_1,x_2,x_3,\dots)=(x_2,x_3,x_4,\dots),
$$
which shift the sequence to the right and to the left. Then $T \circ D$ is the identity: shifting right and then left gives back the original sequence. But $D \circ T(x_1,x_2,\dots)=(0,x_2,x_3,\dots)$, which erases $x_1$, so $D \circ T$ is not the identity. So $T$ is a left inverse of $D$, but $D$ has no right inverse: if $D \circ S$ were the identity, every sequence would start with $0$.

## The Center

The **center** of a ring $R$ is $Z(R)=\{z \in R \mid zr=rz \text{ for all } r \in R\}$, the elements that commute with everything. A ring is commutative if and only if $Z(R)=R$. For matrices, the center is as small as possible.

>[!general] The center of M_n(K)
>>[!teorema] Theorem
>> Let $K$ be a field. Then $Z(M_n(K))=\{\lambda I \mid \lambda \in K\}$, the scalar matrices.
>
>>[!demostracion] Proof
>> Scalar matrices commute with everything, because $(\lambda I)A=\lambda A=A(\lambda I)$. Now let $A$ be in the center. For each $i,j$, the matrix $A$ commutes with $E_{ij}$. The $(k,l)$ entry of $AE_{ij}$ is $a_{ki}$ if $l=j$ and $0$ otherwise, and that of $E_{ij}A$ is $a_{jl}$ if $k=i$ and $0$ otherwise. Comparing the $(k,j)$ entries:
>> $$
>> a_{ki}=\begin{cases} a_{jj} & \text{if } k=i, \\ 0 & \text{if } k \neq i. \end{cases}
>> $$
>> With $k \neq i$, all the entries off the diagonal are $0$. With $k=i$, $a_{ii}=a_{jj}$ for all $i,j$, so all the diagonal entries are equal to the same $\lambda$, and $A=\lambda I$.

## Exercises

>[!ejercicio] Exercise
> Compute $E_{23}E_{31}E_{12}$ and $E_{12}E_{31}E_{23}$ in $M_3(\mathbb{R})$.
>>[!demostracion]- Solution
>> Chaining the indices, $E_{23}E_{31}=E_{21}$ and $E_{21}E_{12}=E_{22}$. On the other hand, $E_{12}E_{31}=0$, because $2 \neq 3$, so the second product is $0$.

>[!ejercicio] Exercise
> Prove that the upper triangular matrices $\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}$, with $a,b,c \in \mathbb{R}$, form a subring of $M_2(\mathbb{R})$ that is not commutative.
>>[!demostracion]- Solution
>> They contain $I$, and the difference of two of them is upper triangular. So is the product:
>> $$
>> \begin{pmatrix} a & b \\ 0 & c \end{pmatrix}\begin{pmatrix} a' & b' \\ 0 & c' \end{pmatrix}=\begin{pmatrix} aa' & ab'+bc' \\ 0 & cc' \end{pmatrix}.
>> $$
>> It is not commutative because $E_{11}$ and $E_{12}$ are upper triangular, and $E_{11}E_{12}=E_{12}$ while $E_{12}E_{11}=0$.

>[!ejercicio] Exercise
> Let $N$ be a nilpotent element of a ring, with $N^m=0$. Prove that $1-N$ is a unit.
>>[!demostracion]- Solution
>> As with the geometric sum, $(1-N)(1+N+N^2+\cdots+N^{m-1})=1-N^m=1$, because the intermediate terms cancel in pairs. The same happens when multiplying in the other order, so $1+N+\cdots+N^{m-1}$ is the inverse of $1-N$. For example, $I-E_{12}$ has inverse $I+E_{12}$.
