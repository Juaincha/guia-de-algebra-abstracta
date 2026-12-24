---
description: "The number of irreducible representations of a finite group is the number of conjugacy classes; the character table, with the tables of Z_3, S_3, D_4 and Q_8, and the observation that two different groups can have the same table."
---
We already know that the irreducible characters are orthonormal and that the sum of the squares of their degrees is $|G|$. What remains is to know how many there are. The answer is the number of conjugacy classes of the group, and with it the characters fit into a square table that summarizes a good part of the structure of the group. Throughout the article, $G$ is a finite group with conjugacy classes $C_1,\dots,C_k$, and representations are over $\mathbb{C}$.

## Review

A **class function** is a function $G \to \mathbb{C}$ that is constant on each conjugacy class, and characters are class functions, by [[Characters]]. Class functions form a vector space of dimension $k$: the functions $f_j$ that are $1$ on $C_j$ and $0$ outside it form a basis, because every class function is $\sum_j f(C_j)f_j$, in a unique way. By the **orthogonality of characters**, from [[Orthogonality Relations]], distinct irreducible characters $\chi_1,\dots,\chi_r$ satisfy $\langle \chi_i,\chi_j \rangle=0$ if $i \neq j$ and $\langle \chi_i,\chi_i \rangle=1$.

## How Many Irreducibles There Are

Since the irreducible characters are orthonormal, they are linearly independent, and there cannot be more of them than the dimension $k$. The hard part is to see that none are missing: that a class function perpendicular to all of them must be $0$. For that, we use its values as weights to add up the matrices $\rho(g)$. By Schur's lemma, this sum is $0$ on each irreducible, and therefore on every representation. In the regular representation, the matrices $\rho(g)$ are linearly independent, because they send $e_e$ to the vectors $e_g$, which are distinct basis elements, and this forces all the weights to be $0$.

>[!general] Irreducibles and conjugacy classes
>>[!teorema] Theorem
>> The number of irreducible representations of $G$, up to equivalence, is equal to the number $k$ of conjugacy classes of $G$, and their characters form a basis of the space of class functions.
>
>>[!demostracion] Proof
>> _They are independent._ If $\sum a_i\chi_i=0$, taking the product with $\chi_j$ leaves $a_j=0$. Hence $r \leq k$.
>>
>> _They span._ Let $f$ be a class function with $\langle f,\chi_i \rangle=0$ for all $i$; we will show that $f=0$. For each representation $\rho: G \to GL(V)$, let $T_\rho=\sum_{g \in G}\overline{f(g)}\,\rho(g)$. For $h \in G$,
>>
>> $$
>> \rho(h)\,T_\rho\,\rho(h)^{-1}=\sum_{g}\overline{f(g)}\,\rho(hgh^{-1})=\sum_{g'}\overline{f(h^{-1}g'h)}\,\rho(g')=T_\rho,
>> $$
>>
>> where $g'=hgh^{-1}$ runs through $G$ and $f(h^{-1}g'h)=f(g')$ because $f$ is a class function. Thus $T_\rho$ is a homomorphism of representations from $V$ to itself. If $\rho$ is irreducible of degree $d$ and character $\chi_i$, by **Schur's lemma** from [[Schur's Lemma]], $T_\rho=\lambda I$ with
>>
>> $$
>> \lambda=\frac{\mathrm{tr}\,T_\rho}{d}=\frac{1}{d}\sum_g\overline{f(g)}\chi_i(g)=\frac{|G|}{d}\,\overline{\langle f,\chi_i \rangle}=0.
>> $$
>>
>> By **Maschke's theorem**, from [[Subrepresentations and Maschke's Theorem]], every representation is a direct sum of irreducibles, and $T_\rho$ acts as $0$ on each summand, so $T_\rho=0$ for every $\rho$. In the regular representation, $0=T_{\mathrm{reg}}(e_e)=\sum_g\overline{f(g)}\,e_g$, and since the $e_g$ form a basis, $f(g)=0$ for all $g$.
>>
>> _Conclusion._ If the $\chi_i$ did not span all class functions, there would be a class function $f \neq 0$ orthogonal to all of them: the difference between any class function $\varphi$ and $\sum_i\langle \varphi,\chi_i \rangle\chi_i$ is orthogonal to each $\chi_j$. Hence the $\chi_i$ span, they form a basis, and $r=k$.

## The Character Table

>[!definicion] Definition
> The **character table** of $G$ is the $k \times k$ table whose rows are the irreducible characters and whose columns are the conjugacy classes, with the value $\chi_i(C_j)$ in each entry.

By convention, the first row is the trivial character and the first column is the class $\{e\}$, which gives the degrees. Above each column we write the size of the class, which is needed to compute inner products.

**$\mathbb{Z}_3$.** Three classes with one element each, and with $\omega=e^{2\pi i/3}$, by [[Schur's Lemma]]:

| | $0$ | $1$ | $2$ |
|---|---|---|---|
| $\chi_1$ | $1$ | $1$ | $1$ |
| $\chi_2$ | $1$ | $\omega$ | $\omega^2$ |
| $\chi_3$ | $1$ | $\omega^2$ | $\omega$ |

**$S_3$.** Three classes, of sizes $1$, $3$ and $2$, and three irreducibles, which we already know:

| size | $1$ | $3$ | $2$ |
|---|---|---|---|
| | $e$ | $(1\,2)$ | $(1\,2\,3)$ |
| trivial | $1$ | $1$ | $1$ |
| sign | $1$ | $-1$ | $1$ |
| triangle | $2$ | $0$ | $-1$ |

![[representaciones-tabla-s3.svg|The character table of S_3 drawn in color: three rows, chi 1, chi 2 and chi 3, and three columns, the identity, the transpositions and the 3-cycles; positive entries in shades of green, negative ones in shades of red and zeros in gray|420]]

*The character table of $S_3$. The rows $\chi_1$, $\chi_2$ and $\chi_3$ are the characters of the trivial representation, the sign, and the triangle. Two different rows are orthogonal when each column is weighted by the size of its class.*

## D_4 and Q_8

$D_4$, the symmetry group of the square from [[Dihedral Group]], has five classes: $\{e\}$, $\{r^2\}$, $\{r,r^3\}$, $\{s,sr^2\}$ and $\{sr,sr^3\}$. By [[The Regular Representation]], it has four irreducibles of degree $1$ and one of degree $2$.

- **The ones of degree 1.** A homomorphism $\lambda: D_4 \to \mathbb{C}^{\times}$ satisfies $\lambda(s)^2=1$ and, from $srs=r^{-1}$, $\lambda(r)=\lambda(r)^{-1}$, so $\lambda(r)=\pm 1$ and $\lambda(s)=\pm 1$. The four choices of signs give homomorphisms, because they respect the relations $r^4=s^2=e$ and $srs=r^{-1}$. All of them are $1$ at $r^2$.
- **The one of degree 2.** Its character $\chi_5$ comes from the regular representation: $\chi_{\mathrm{reg}}=\chi_1+\chi_2+\chi_3+\chi_4+2\chi_5$. At $e$, $8=4+2\chi_5(e)$, so $\chi_5(e)=2$. At $r^2$, $0=4+2\chi_5(r^2)$, so $\chi_5(r^2)=-2$. On the other three classes, the sum of the four characters of degree $1$ is $0$, so $\chi_5=0$.

| size | $1$ | $1$ | $2$ | $2$ | $2$ |
|---|---|---|---|---|---|
| | $e$ | $r^2$ | $r$ | $s$ | $sr$ |
| $\chi_1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_2$ | $1$ | $1$ | $1$ | $-1$ | $-1$ |
| $\chi_3$ | $1$ | $1$ | $-1$ | $1$ | $-1$ |
| $\chi_4$ | $1$ | $1$ | $-1$ | $-1$ | $1$ |
| $\chi_5$ | $2$ | $-2$ | $0$ | $0$ | $0$ |

The quaternion group $Q_8$ from [[Groups of Small Order]] has the five classes $\{1\}$, $\{-1\}$, $\{\pm I\}$, $\{\pm J\}$ and $\{\pm K\}$, and a similar argument gives **exactly the same table**, with $-1$ in place of $r^2$ and $I,J,K$ in place of $r,s,sr$. For a homomorphism $\lambda: Q_8 \to \mathbb{C}^{\times}$, from $JI=-IJ$ we get $\lambda(-1)=1$, and from $I^2=J^2=-1$, $\lambda(I)=\pm 1$ and $\lambda(J)=\pm 1$, which gives four characters of degree $1$; the one of degree $2$ comes from the regular representation as before. But $D_4$ and $Q_8$ are not isomorphic: $D_4$ has five elements of order $2$ and $Q_8$ has only one. The character table says a lot about a group, but not everything.

## How to Fill In a Table

Character tables are almost always put together with the same tools:
1. Count the conjugacy classes and their sizes. That is the number of rows.
2. Look for the representations of degree $1$, which are the homomorphisms $G \to \mathbb{C}^{\times}$. They are found with generators and relations, as in $D_4$: each generator goes to a number, and those numbers have to satisfy the relations.
3. Add known representations, such as permutation representations or those coming from geometry, subtract what is already known, and check irreducibility with $\langle \chi,\chi \rangle=1$.
4. Multiply the rows you already have by those of degree $1$, which gives irreducibles by the last exercise in [[Orthogonality Relations]].
5. Complete what is missing with $\sum d_i^2=|G|$ and with the column relations: the one in the second exercise below, and the following one.

>[!general] Norm of a column
>>[!teorema] Theorem
>> Let $\chi_1,\dots,\chi_k$ be the irreducible characters of $G$, and let $g \in G$ have conjugacy class $C$. Then
>> $$
>> \sum_{i=1}^k|\chi_i(g)|^2=\frac{|G|}{|C|}.
>> $$
>
>>[!demostracion] Proof
>> Let $f$ be the class function that is $1$ on $C$ and $0$ outside it. By the theorem **irreducibles and conjugacy classes**, $f=\sum_i\langle f,\chi_i \rangle\chi_i$, and in the sum that defines $\langle f,\chi_i \rangle$ only the $|C|$ elements of $C$ contribute, so $\langle f,\chi_i \rangle=\frac{|C|}{|G|}\overline{\chi_i(g)}$. Evaluating at $g$, $1=f(g)=\frac{|C|}{|G|}\sum_i\overline{\chi_i(g)}\chi_i(g)$, which is the formula.

In the table of $D_4$, the column of $r$ gives $1+1+1+1+0=4=\frac{8}{2}$, and that of $r^2$ gives $1+1+1+1+4=8=\frac{8}{1}$.

**Example: the table of $S_3$ without the triangle.** Suppose we only know the trivial representation and the sign. Since there are three classes, one row is missing, with values $d$, $x$ and $y$. The norm of each column gives
$$
1+1+d^2=\frac{6}{1}, \qquad 1+1+|x|^2=\frac{6}{3}, \qquad 1+1+|y|^2=\frac{6}{2},
$$
so $d=2$, $x=0$ and $|y|=1$. To know which number of absolute value $1$ is $y$, we use that the column of $e$ is orthogonal to that of the $3$-cycles, by the second exercise below: $1·1+1·1+2·\bar{y}=0$, so $y=-1$. We get the row $(2,0,-1)$ of the triangle, without having built the representation.

## Exercises

>[!ejercicio] Exercise
> Check that the rows $\chi_2$ and $\chi_5$ of the table of $D_4$ are orthogonal and that $\chi_5$ has norm $1$.
>>[!demostracion]- Solution
>> $\langle \chi_2,\chi_5 \rangle=\frac{1}{8}(1·1·2+1·1·(-2)+2·1·0+2·(-1)·0+2·(-1)·0)=0$. And $\langle \chi_5,\chi_5 \rangle=\frac{1}{8}(4+4+0+0+0)=1$.

>[!ejercicio] Exercise
> Prove that the columns of a character table are also orthogonal: if $g$ and $h$ are not conjugate, $\sum_i\chi_i(g)\overline{\chi_i(h)}=0$.
>>[!demostracion]- Solution
>> Let $f$ be the class function that is $1$ on the class $C$ of $h$ and $0$ outside it. By the theorem, $f=\sum_i\langle f,\chi_i \rangle\chi_i$, and $\langle f,\chi_i \rangle=\frac{|C|}{|G|}\overline{\chi_i(h)}$. Evaluating at $g$, which is not in $C$, we get $0=\frac{|C|}{|G|}\sum_i\overline{\chi_i(h)}\chi_i(g)$.

>[!ejercicio] Exercise
> Prove that $G$ is abelian if and only if all its irreducible representations have degree $1$.
>>[!demostracion]- Solution
>> If $G$ is abelian, [[Schur's Lemma]] says so. If they all have degree $1$, there are $\sum d_i^2=|G|$ of them, so there are $|G|$ conjugacy classes, and each class has a single element. By **the center is made of the one-element classes**, from [[Class Equation and Center of a Group]], every element is in the center, and $G$ is abelian.
