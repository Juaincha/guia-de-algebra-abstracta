---
description: "The regular representation contains each irreducible representation as many times as its degree; that is why a finite group has finitely many irreducibles, and the sum of the squares of their degrees is the order of the group."
---
The regular representation looks uninteresting, because it only permutes the elements of the group. But its character is so simple that the orthogonality relations decompose it immediately, and the answer says that it contains all the irreducible representations of the group at once. Throughout the article, $G$ is a finite group and representations are over $\mathbb{C}$.

## Review

The **regular representation** is that of $G$ acting on itself from the left: its space has a basis $\{e_x \mid x \in G\}$ and $\rho_{\mathrm{reg}}(g)e_x=e_{gx}$, as in [[Definition of a Representation]]. Its character, computed in [[Characters]], is $\chi_{\mathrm{reg}}(e)=|G|$ and $\chi_{\mathrm{reg}}(g)=0$ for $g \neq e$. By the **multiplicities** theorem, from [[Orthogonality Relations]], an irreducible $U$ with character $\psi$ appears $\langle \chi,\psi \rangle$ times in a representation with character $\chi$.

## The Theorem

>[!general] Decomposition of the regular representation
>>[!teorema] Theorem
>> Let $U$ be an irreducible representation of degree $d$. Then $U$ appears exactly $d$ times in the regular representation. Consequently:
>> 1. $G$ has finitely many irreducible representations, up to equivalence.
>> 2. If $U_1,\dots,U_k$ are all of them, without repeating equivalent ones, and $d_i$ is the degree of $U_i$, then
>>
>> $$
>> d_1^2+d_2^2+\cdots+d_k^2=|G|.
>> $$
>
>>[!demostracion] Proof
>> Let $\psi$ be the character of $U$. Since $\chi_{\mathrm{reg}}$ is $0$ away from $e$,
>>
>> $$
>> \langle \chi_{\mathrm{reg}},\psi \rangle=\frac{1}{|G|}\,\chi_{\mathrm{reg}}(e)\,\overline{\psi(e)}=\frac{1}{|G|}·|G|·d=d,
>> $$
>>
>> because $\psi(e)=d$ is real. By the **multiplicities** theorem, $U$ appears $d \geq 1$ times in the regular representation.
>> 1. The regular representation has degree $|G|$, so it is a sum of at most $|G|$ irreducibles, and every irreducible is equivalent to one of them.
>> 2. The regular representation is equivalent to $d_1U_1 \oplus \cdots \oplus d_kU_k$. Comparing degrees, $|G|=d_1·d_1+\cdots+d_k·d_k$.

One of the $U_i$ is always the trivial representation, of degree $1$, so the sum has a term $1$.

That every irreducible appears at least once can also be seen without characters. Let $U$ be irreducible and $u \in U$ with $u \neq 0$. The linear map $T$ from the regular representation to $U$ given by $T(e_x)=x·u$ is a homomorphism of representations, because $T(g·e_x)=T(e_{gx})=(gx)·u=g·T(e_x)$. Its image is the subspace spanned by the $x·u$, which is all of $U$ by an exercise in [[Subrepresentations and Maschke's Theorem]]. Its kernel is invariant, and by the **invariant complement** it has an invariant complement $W'$. On $W'$, $T$ is injective and still reaches all of $U$, so $W'$ is a copy of $U$ inside the regular representation. What characters add is the exact number of copies, $d$.

## Examples

- **$S_3$.** We already know three irreducibles: the trivial one and the sign, of degree $1$, and the one of the triangle, of degree $2$, which is irreducible by an example in [[Orthogonality Relations]]. Since $1^2+1^2+2^2=6=|S_3|$, there are no more. The theorem also says that the regular character is $\chi_{\mathrm{triv}}+\chi_{\mathrm{sgn}}+2\chi_3$, and this can be checked class by class: at $e$ it gives $1+1+2·2=6$, at the transpositions $1-1+2·0=0$, and at the $3$-cycles $1+1+2·(-1)=0$, which are the values of $\chi_{\mathrm{reg}}$.
- **Abelian groups.** By [[Schur's Lemma]], all irreducibles have degree $1$, so there are exactly $|G|$ of them.
- **Non-abelian groups of order $8$.** If $G$ is $D_4$ or $Q_8$, the degrees satisfy $\sum d_i^2=8$ with some $d_i=1$ and not all equal to $1$, because if they were all $1$, the matrices $\rho(g)$ of each irreducible would commute with each other, and since the regular representation is faithful and is equivalent to a sum of them, $G$ would be abelian. The only possibility is $1+1+1+1+4=8$: four irreducibles of degree $1$ and one of degree $2$.

![[representaciones-regular-por-bloques.svg|Two grid matrices with colored blocks on the diagonal. The one for S sub 3, 6 by 6, has a turquoise 1 by 1 block, a blue 1 by 1 block and two orange 2 by 2 blocks. The one for D sub 4, 8 by 8, has four 1 by 1 blocks in turquoise, blue, green and purple, and two orange 2 by 2 blocks. Below, 1 squared plus 1 squared plus 2 squared equals 6, and 1 squared plus 1 squared plus 1 squared plus 1 squared plus 2 squared equals 8|640]]

*In a suitable basis, each matrix of the regular representation is block diagonal. Each irreducible of degree $1$ occupies a $1 \times 1$ block, in turquoise, blue, green and purple, and the one of degree $2$ appears twice, in the two orange blocks. An irreducible of degree $d$ appears in $d$ blocks of size $d \times d$, which take up $d·d=d^2$ rows; since the matrix has $|G|$ rows, the squares of the degrees add up to $|G|$.*

## Exercises

>[!ejercicio] Exercise
> Can a group of order $6$ have an irreducible representation of degree $3$?
>>[!demostracion]- Solution
>> No: $3^2=9>6$, and the sum of the squares of the degrees of the irreducibles is $6$. More generally, every degree $d$ of an irreducible satisfies $d^2 \leq |G|$, that is, $d \leq \sqrt{|G|}$.

>[!ejercicio] Exercise
> Prove that the regular representation of $\mathbb{Z}_n$ is the direct sum of its $n$ irreducibles, each one once, and find a vector that spans the copy of $\rho_j$.
>>[!demostracion]- Solution
>> All irreducibles have degree $1$, so each one appears once. For $\rho_j(k)=\omega^{jk}$, let $v_j=\sum_{x=0}^{n-1}\omega^{-jx}e_x$. Then $\rho_{\mathrm{reg}}(k)v_j=\sum_x\omega^{-jx}e_{x+k}=\sum_y\omega^{-j(y-k)}e_y=\omega^{jk}v_j$, so the line spanned by $v_j$ is a copy of $\rho_j$. These vectors are the basis of the discrete Fourier transform.

>[!ejercicio] Exercise
> Let $G$ be a group of order $12$ with exactly three representations of degree $1$. What are the degrees of the others?
>>[!demostracion]- Solution
>> The missing degrees satisfy $\sum d_i^2=12-3=9$ with $d_i \geq 2$. The options are $9=3^2$ or sums of squares of numbers at least $2$, such as $4+4=8$ or $4+4+4=12$, which do not give $9$. Hence there is exactly one more, of degree $3$. This is the case of $A_4$.
