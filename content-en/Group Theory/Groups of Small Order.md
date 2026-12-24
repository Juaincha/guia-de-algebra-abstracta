---
description: "The complete list of the groups of order 1 to 10 up to isomorphism, with the quaternion group Q_8 and the proof that the groups of order 2p are Z_2p or D_p and that the nonabelian groups of order 8 are D_4 or Q_8."
---
With all the tools from this part of the guide we can answer a concrete question: how many different groups are there of each order? In this article we make the complete list of the groups of order $1$ to $10$, up to isomorphism. The abelian ones come from the theorem in [[Finite Abelian Groups]], and for the nonabelian ones we use [[Cauchy's Theorem]] and a criterion for recognizing a group from a few rules. Throughout the article, $(G,·)$ is a finite group with identity $e$.

## Recognizing a group by its rules

In [[Dihedral Group]] we saw that every $D_n$ is determined by $r$ and $s$ with the rules $r^n=e$, $s^2=e$ and $s·r·s^{-1}=r^{-1}$. The following theorem says that any group with rules of that kind is determined by them.

>[!general] Groups with the same rules
>>[!teorema] Theorem
>> Let $|G|=2n$, and let $a,b \in G$ be such that $a$ has order $n$, $b \notin \langle a \rangle$, $b·a·b^{-1}=a^u$ and $b^2=a^t$, with $u,t \in \mathbb{Z}$. Then every element of $G$ can be written uniquely as $a^i·b^j$ with $0 \leq i<n$ and $j \in \{0,1\}$, and the product of two of them is determined by $n$, $u$ and $t$. In particular, if $G'$ is another group of order $2n$ with elements $a',b'$ that satisfy the same rules with the same $u$ and $t$, then $G \cong G'$.
>
>>[!demostracion] Proof
>> The subgroup $\langle a \rangle$ has $n$ elements. The right cosets $\langle a \rangle$ and $\langle a \rangle b$ are different, because $b \notin \langle a \rangle$, and since each one has $n$ elements and $|G|=2n$, they are the only ones. Hence each element of $G$ is exactly one of the $a^i$ or of the $a^i·b$ with $0 \leq i<n$.
>>
>> For the product, first, from $b·a·b^{-1}=a^u$ we get $b·a^k·b^{-1}=(b·a·b^{-1})^k=a^{uk}$, that is, $b·a^k=a^{uk}·b$. Then:
>> - $a^i·a^k·b^l=a^{i+k}·b^l$.
>> - $a^i·b·a^k=a^{i+uk}·b$.
>> - $a^i·b·a^k·b=a^{i+uk}·b^2=a^{i+uk+t}$.
>>
>> In all three cases, the result is written in the form $a^{i'}·b^{j'}$ by reducing the exponent of $a$ modulo $n$, and it depends only on $n$, $u$ and $t$. Therefore, the function $\varphi(a^i·b^j)=a'^i·b'^j$ is well defined, bijective and preserves products, so it is an isomorphism.

## The quaternion group

For the groups of order $8$ a new group appears. Consider the complex matrices

$$
\mathbf{1}=\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix},\quad I=\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix},\quad J=\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix},\quad K=\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}.
$$

Multiplying matrices we get $I^2=J^2=K^2=-\mathbf{1}$, and also $IJ=K$, $JK=I$, $KI=J$, while $JI=-K$, $KJ=-I$ and $IK=-J$. For example,

$$
IJ=\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}=\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}=K, \qquad JI=\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}=\begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix}=-K.
$$

The six products are easy to remember with a picture.

![[grupos-cuaterniones-ciclo.svg|The letters I, J and K at the vertices of a triangle, joined by curved orange arrows going from I to J, from J to K and from K to I|300]]

*Multiplying two of $I$, $J$ and $K$ in the direction of the orange arrows gives the third, and against them gives the third with a minus sign: $IJ=K$ and $JI=-K$, $JK=I$ and $KJ=-I$, $KI=J$ and $IK=-J$.*

>[!definicion] Definition
> The **quaternion group** is $Q_8=\{\pm\mathbf{1},\pm I,\pm J,\pm K\}$ with matrix multiplication.

By the rules above, the product of two elements of $Q_8$ is in $Q_8$, so there is closure. Matrix multiplication is associative, $\mathbf{1}$ is the identity, and each element has an inverse in $Q_8$: $(-\mathbf{1})(-\mathbf{1})=\mathbf{1}$, $I·(-I)=-I^2=\mathbf{1}$, and likewise for $J$ and $K$. Hence $Q_8$ is a group of order $8$. It is not abelian, because $IJ=K \neq -K=JI$.

In $Q_8$, the only element of order $2$ is $-\mathbf{1}$, because the six elements $\pm I,\pm J,\pm K$ have square $-\mathbf{1}$ and so have order $4$. In contrast, $D_4$ has five elements of order $2$: $r^2$ and the four reflections. Since isomorphisms preserve the order of elements, $Q_8 \not\cong D_4$.

## Groups of order 2p

>[!general] Groups of order 2p
>>[!teorema] Theorem
>> Let $p$ be an odd prime and let $|G|=2p$. Then $G \cong \mathbb{Z}_{2p}$ or $G \cong D_p$.
>
>>[!demostracion] Proof
>> By the theorem on **groups of order 2p** from [[Cauchy's Theorem]], there exist $a \in G$ of order $p$ and $b \in G$ of order $2$, with $N=\langle a \rangle \trianglelefteq G$ and $b \notin N$. Since $N$ is normal, $b·a·b^{-1} \in N$. Moreover, it has the same order as $a$, because conjugating by $b$ is an isomorphism, so it is not $e$ and it is $a^u$ with $1 \leq u \leq p-1$. Since $b^2=e$, $a=b^2·a·b^{-2}=b·a^u·b^{-1}=(b·a·b^{-1})^u=a^{u^2}$. Hence $a^{u^2-1}=e$, and $p$ divides $u^2-1=(u-1)(u+1)$. Since $p$ is prime, it divides $u-1$ or $u+1$, and since $1 \leq u \leq p-1$, $u=1$ or $u=p-1$.
>>
>> If $u=1$, $a$ and $b$ commute. Since every element of $G$ is of the form $a^i·b^j$, $G$ is abelian, and since $2p$ has no repeated factors, by what we saw in [[Finite Abelian Groups]], $G \cong \mathbb{Z}_{2p}$.
>>
>> If $u=p-1$, then $b·a·b^{-1}=a^{-1}$ and $b^2=e$, which are the rules of $D_p$ with $a=r$ and $b=s$. By **groups with the same rules**, $G \cong D_p$.

For $p=3$, this says that the groups of order $6$ are $\mathbb{Z}_6$ and $D_3$. Since $S_3$ is not abelian, $S_3 \cong D_3$, something we had already suspected when comparing their class equations in [[Class Equation and Center of a Group]].

## Groups of order 8

The abelian ones are, by [[Finite Abelian Groups]], $\mathbb{Z}_8$, $\mathbb{Z}_4 \times \mathbb{Z}_2$ and $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$. For the nonabelian ones we need a lemma.

>[!general] If every element is its own inverse, the group is abelian
>>[!teorema] Theorem
>> If $x^2=e$ for all $x \in G$, then $G$ is abelian.
>
>>[!demostracion] Proof
>> If $x^2=e$, then $x=x^{-1}$. Let $a,b \in G$. Then $a·b=(a·b)^{-1}=b^{-1}·a^{-1}=b·a$, using the **inverse of a product** from [[Basic Properties]]. Therefore $G$ is abelian.

>[!general] Nonabelian groups of order 8
>>[!teorema] Theorem
>> If $|G|=8$ and $G$ is not abelian, then $G \cong D_4$ or $G \cong Q_8$.
>
>>[!demostracion] Proof
>> If $G$ had an element of order $8$, it would be cyclic and abelian. If all its elements satisfied $x^2=e$, it would be abelian by the previous theorem. Hence there is an $a \in G$ of order $4$. Let $N=\langle a \rangle$, which has index $2$, so it is normal. Let $b \notin N$.
>>
>> Since $N$ is normal, $b·a·b^{-1} \in N$ has order $4$, so it is $a$ or $a^3$. If it were $a$, $a$ and $b$ would commute, and since every element is of the form $a^i·b^j$, $G$ would be abelian. Hence $b·a·b^{-1}=a^3=a^{-1}$.
>>
>> Since $G/N$ has order $2$, $(bN)^2=N$, so $b^2 \in N$. Moreover, $b^2$ commutes with $b$, so $b^2=b·b^2·b^{-1}$. If $b^2=a^k$, this says that $a^k=b·a^k·b^{-1}=a^{-k}$, that is, $a^{2k}=e$, so $k$ is $0$ or $2$. Hence $b^2=e$ or $b^2=a^2$.
>>
>> If $b^2=e$, $G$ satisfies the rules of $D_4$ with $u=-1$ and $t=0$. If $b^2=a^2$, $G$ satisfies the rules of $Q_8$ with $a=I$, $b=J$, $u=-1$ and $t=2$: indeed, $J^2=-\mathbf{1}=I^2$, and $JIJ^{-1}=(-K)(-J)=KJ=-I=I^{-1}$. By **groups with the same rules**, therefore $G \cong D_4$ or $G \cong Q_8$.

## The list up to order 10

Putting together everything above:

- **Order 1:** only the trivial group.
- **Orders 2, 3, 5 and 7:** by **groups of prime order** from [[Cosets and Lagrange's Theorem]], only $\mathbb{Z}_p$.
- **Orders 4 and 9:** they are of the form $p^2$, so, by **groups of order p²** from [[Class Equation and Center of a Group]], they are abelian, and by [[Finite Abelian Groups]], they are $\mathbb{Z}_{p^2}$ or $\mathbb{Z}_p \times \mathbb{Z}_p$.
- **Orders 6 and 10:** they are of the form $2p$, so they are $\mathbb{Z}_{2p}$ or $D_p$.
- **Order 8:** the three abelian ones, $D_4$ and $Q_8$.

![[orden-pequeno-grupos-hasta-10.svg|Ten columns numbered 1 to 10 with the groups of each order in boxes: the abelian ones in blue and the nonabelian ones D3, D4, Q8 and D5 in orange|680]]

*The groups of order $1$ to $10$, up to isomorphism. The blue boxes are abelian and the orange ones are not. $\mathbb{Z}_2^2$ abbreviates $\mathbb{Z}_2 \times \mathbb{Z}_2$, and likewise $\mathbb{Z}_2^3$ and $\mathbb{Z}_3^2$.*

Note that the smallest nonabelian group has order $6$, and that order $8$ is the first one with more than two groups. Continuing with these techniques one can go further: for example, there are $5$ groups of order $12$ and $14$ of order $16$.

## Exercises

>[!ejercicio] Exercise
> Prove that every group of order $14$ is isomorphic to $\mathbb{Z}_{14}$ or to $D_7$.
>>[!demostracion]- Solution
>> Since $14=2·7$ and $7$ is an odd prime, by **groups of order 2p**, $G \cong \mathbb{Z}_{14}$ or $G \cong D_7$.

>[!ejercicio] Exercise
> Prove that every subgroup of $Q_8$ is normal, even though $Q_8$ is not abelian.
>>[!demostracion]- Solution
>> By **Lagrange's theorem**, the subgroups of $Q_8$ have order $1$, $2$, $4$ or $8$. Those of order $1$ and $8$ are $\{\mathbf{1}\}$ and $Q_8$, which are normal. Since $-\mathbf{1}$ is the only element of order $2$, the only subgroup of order $2$ is $\{\pm\mathbf{1}\}$, and it is normal because $-\mathbf{1}=(-1)·\mathbf{1}$ commutes with all matrices. A subgroup of order $4$ has index $2$, so it is normal because **subgroups of index 2 are normal**. Therefore every subgroup of $Q_8$ is normal.

>[!ejercicio] Exercise
> Compute the center of $Q_8$ and check that its class equation is $8=2+2+2+2$, the same as that of $D_4$.
>>[!demostracion]- Solution
>> $\pm\mathbf{1}$ commute with everything. In contrast, $I$ doesn't commute with $J$, because $IJ=K$ and $JI=-K$, and likewise none of $\pm I,\pm J,\pm K$ commutes with all elements. Hence $Z(Q_8)=\{\pm\mathbf{1}\}$. Conjugating $I$ by $J$ gives $JIJ^{-1}=-I$, so $\{I,-I\}$ is in one class, and since the centralizer of $I$ contains $\langle I \rangle$, which has $4$ elements, the class of $I$ has at most $\frac{8}{4}=2$ elements. Hence $\mathrm{cl}(I)=\{\pm I\}$, and likewise $\mathrm{cl}(J)=\{\pm J\}$ and $\mathrm{cl}(K)=\{\pm K\}$. The class equation is $8=2+2+2+2$. This shows that two non-isomorphic groups can have the same class equation.
