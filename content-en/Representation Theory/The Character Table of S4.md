---
description: "The five irreducible representations of S_4, built from the sign, the permutation representation, a homomorphism from S_4 onto S_3 and the product with the sign, and its character table."
---
The group $S_4$ has $24$ elements and, by [[Conjugacy Classes of the Symmetric Group]], five conjugacy classes. By the theorem **irreducibles and conjugacy classes** from [[Character Tables]], it therefore has exactly five irreducible representations, and by the **decomposition of the regular representation**, from [[The Regular Representation]], the sum of the squares of their degrees is $24$. The only way to write $24$ as a sum of five positive squares is $1+1+4+9+9$: the degrees are $1$, $1$, $2$, $3$ and $3$. This article builds all five.

To see that there is no other way, note that no degree is $4$ or more: if one were, $24-16=8$ would be left for the other four squares, and four positive squares adding up to $8$ would all have to be less than $8$, that is, $1$ or $4$, but $1+1+1+1=4$, $4+1+1+1=7$, and with two $4$'s we already go past $8$. So there are $a$ degrees equal to $1$, $b$ equal to $2$ and $c$ equal to $3$, with
$$
a+b+c=5, \qquad a+4b+9c=24.
$$
Subtracting, $3b+8c=19$. With $c=0$ or $c=1$, $3b$ would be $19$ or $11$, which are not multiples of $3$, so $c=2$, $b=1$ and $a=2$.

The columns of the table are the five classes, with the sizes from [[Conjugacy Classes of the Symmetric Group]]:

| Class | $e$ | $(1\,2)$ | $(1\,2)(3\,4)$ | $(1\,2\,3)$ | $(1\,2\,3\,4)$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| Size | $1$ | $6$ | $3$ | $8$ | $6$ |

## The Two of Degree One

The **trivial** representation sends everything to $1$, and the **sign** sends each permutation to its sign, from [[Sign of a Permutation and the Alternating Group]]. The sign of a cycle of length $k$ is $(-1)^{k-1}$, so its character takes the values $1,-1,1,1,-1$ on the five classes. Both are irreducible because they have degree $1$.

## The Standard Representation

The **permutation representation** of $S_4$ on $\mathbb{C}^4$ sends each $\sigma$ to the matrix that permutes the basis vectors: $\sigma(e_i)=e_{\sigma(i)}$. On the diagonal of that matrix there is a $1$ for each $i$ with $\sigma(i)=i$, so its character is the number of **fixed points**: $4,2,0,1,0$ on the five classes.

The vector $e_1+e_2+e_3+e_4$ is fixed by all permutations, so it spans a copy of the trivial representation, and the character of what is left is $\chi_{\text{std}}=\chi_{\text{perm}}-1$, which takes the values $3,1,-1,0,-1$. With the irreducibility criterion from [[Orthogonality Relations]], weighting each column by the size of its class,
$$
\langle \chi_{\text{std}},\chi_{\text{std}} \rangle=\frac{1}{24}\left(1·9+6·1+3·1+8·0+6·1\right)=\frac{24}{24}=1,
$$
so it is irreducible. It is called the **standard** representation.

## Product with the Sign

By the third exercise of [[Orthogonality Relations]], multiplying an irreducible character by a character of degree $1$ gives another irreducible one. Thus $\chi_{\text{std}}·\mathrm{sgn}$ is irreducible, with values $3,-1,-1,0,1$. It is different from the standard one, because the characters differ on the transpositions.

## The One of Degree Two, from S_3

The one of degree $2$ is still missing, and it comes from a special fact about $S_4$: it has a surjective homomorphism onto $S_3$.

There are exactly three ways of splitting $\{1,2,3,4\}$ into two pairs:
$$
P_1=\{12 \mid 34\}, \qquad P_2=\{13 \mid 24\}, \qquad P_3=\{14 \mid 23\}.
$$
A permutation of $\{1,2,3,4\}$ sends each partition into pairs to another one, so it permutes $P_1$, $P_2$ and $P_3$. This is an action of $S_4$ on a set of three elements, and it gives a homomorphism $\pi: S_4 \to S_3$, as in [[Group Actions and the Orbit-Stabilizer Theorem]]. For example:
- $(1\,2)$ fixes $P_1$ and swaps $P_2$ and $P_3$, because $\{13 \mid 24\} \mapsto \{23 \mid 14\}$.
- $(1\,2\,3)$ sends $P_1 \mapsto P_3$, $P_3 \mapsto P_2$ and $P_2 \mapsto P_1$: it is a $3$-cycle.
- $(1\,2)(3\,4)$ fixes all three.

Since the image contains a transposition and a $3$-cycle, which generate $S_3$, $\pi$ is surjective. Its kernel has $24/6=4$ elements: the identity and the three permutations of the form $(1\,2)(3\,4)$.

Now let $\rho$ be the triangle representation of $S_3$, of degree $2$, from [[Character Tables]]. The composition $\rho \circ \pi$ is a representation of $S_4$. It is irreducible: since $\pi$ is surjective, the matrices $\rho(\pi(g))$ are all the matrices $\rho(h)$ with $h \in S_3$, and a subspace invariant under them would be invariant for $\rho$, which is irreducible. Its character is the triangle character evaluated at $\pi(g)$:
- At $e$ and at $(1\,2)(3\,4)$, $\pi(g)=e$, and it is $2$.
- At $(1\,2)$, $\pi(g)$ is a transposition, and it is $0$.
- At $(1\,2\,3)$, $\pi(g)$ is a $3$-cycle, and it is $-1$.
- At $(1\,2\,3\,4)$, which sends $P_1 \mapsto P_3$, $P_3 \mapsto P_1$ and fixes $P_2$, $\pi(g)$ is a transposition, and it is $0$.

## The Table

![[representaciones-tabla-s4.svg|The character table of S_4 in color: five rows, chi 1 to chi 5, and five columns, the identity, the transpositions, the pairs of transpositions, the 3-cycles and the 4-cycles, with the sizes of the classes underneath|600]]

*The character table of $S_4$. The rows are the characters of the trivial representation ($\chi_1$), the sign ($\chi_2$), the triangle ($\chi_3$), the standard one ($\chi_4$) and the standard one times the sign ($\chi_5$). Below each column, in the row $|C|$, is the size of its class.*

The five rows are distinct and irreducible, and there are as many of them as there are classes, so they are all of them. We can check orthogonality: for example, the triangle row with the standard one gives $\frac{1}{24}(2·3+0+3·2·(-1)+8·(-1)·0+0)=\frac{1}{24}(6-6)=0$.

## Exercises

>[!ejercicio] Exercise
> Check that the triangle row is orthogonal to the sign row, and that it has norm $1$.
>>[!demostracion]- Solution
>> With the sign: $\frac{1}{24}(1·2·1+6·0·(-1)+3·2·1+8·(-1)·1+6·0·(-1))=\frac{1}{24}(2+6-8)=0$. Its norm: $\frac{1}{24}(4+0+3·4+8·1+0)=\frac{24}{24}=1$.

>[!ejercicio] Exercise
> Decompose the permutation representation of $S_4$ on $\mathbb{C}^4$, and the representation of $S_4$ that permutes the three partitions into pairs.
>>[!demostracion]- Solution
>> The first is trivial plus standard, by construction. The second has character equal to the number of fixed partitions: $3,1,3,0,1$. Its product with the trivial character is $\frac{1}{24}(3+6+9+0+6)=1$ and with the triangle one it is $\frac{1}{24}(6+0+18+0+0)=1$, and $1+2=3$ is the degree. Hence it is trivial plus triangle, just like the permutation representation of $S_3$.

>[!ejercicio] Exercise
> The rotation group of the cube is isomorphic to $S_4$. Using the table, which representation of degree $3$ of $S_4$ is the one given by the rotations of the cube, knowing that a rotation by $180°$ about an axis through the centers of two opposite faces has trace $-1$ and corresponds to a pair of transpositions, and a rotation by $90°$ has trace $1$ and corresponds to a $4$-cycle?
>>[!demostracion]- Solution
>> The two of degree $3$ are $-1$ on the pairs of transpositions, but on the $4$-cycles the standard one is $-1$ and the standard one times the sign is $1$. Since the rotation by $90°$ has trace $1$, the representation of the cube is the standard one times the sign.
