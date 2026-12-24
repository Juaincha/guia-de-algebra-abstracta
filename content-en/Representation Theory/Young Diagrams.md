---
description: "How Young diagrams organize the irreducible representations of S_n: one for each partition of n, with the hook length formula for its degree, checked on S_4 and S_5, and the product with the sign as the transpose of the diagram."
---
In [[Conjugacy Classes of the Symmetric Group]] we saw that the classes of $S_n$ correspond to the partitions of $n$, and in [[The Character Table of S4]] we built the five irreducibles of $S_4$ by hand. For $S_n$ in general, the irreducibles can also be indexed by partitions, in a natural way and not just by counting them. This article presents that correspondence and a surprising formula for the degree of each irreducible. We do not prove these results, because the construction of the representations, the **Specht modules**, requires quite a bit more machinery, but we do check them against the examples we already know.

## One Irreducible per Partition

Recall that the **Young diagram** of a partition $\lambda$ of $n$ has one row of boxes for each part, from the longest at the top to the shortest at the bottom, aligned to the left.

That the counts agree we already know: by [[Conjugacy Classes of the Symmetric Group]], the classes of $S_n$ are the cycle types, which are the partitions of $n$, and by **irreducibles and conjugacy classes**, from [[Character Tables]], there are as many irreducibles as classes. But that only says there is a bijection, without saying which one. For example, the class of $4$-cycles in $S_4$, with partition $(4)$, has nothing to do with the irreducible $V_{(4)}$, which is the trivial one. What the following theorem says is that there is a way to build, from each diagram, a concrete irreducible. The correspondence is:

>[!general] Irreducibles of the symmetric group
>>[!teorema] Theorem
>> For each partition $\lambda$ of $n$ there is an irreducible representation $V_\lambda$ of $S_n$, different for different partitions, and every irreducible of $S_n$ is equivalent to one of them. Moreover:
>> 1. $V_{(n)}$, the diagram with a single row, is the trivial representation, and $V_{(1,\dots,1)}$, the one with a single column, is the sign.
>> 2. $V_{(n-1,1)}$ is the standard representation: the permutation representation on $\mathbb{C}^n$ without the copy of the trivial one.
>> 3. If $\lambda'$ is the **transpose** diagram of $\lambda$, the one obtained by swapping rows and columns, then $V_{\lambda'}$ is $V_\lambda$ multiplied by the sign.

For $S_4$, this matches the table: $(4)$ is the trivial one, $(1,1,1,1)$ is the sign, $(3,1)$ is the standard one, its transpose $(2,1,1)$ is the standard one times the sign, and $(2,2)$, which is its own transpose, is the one of degree $2$, which indeed does not change when multiplied by the sign.

## The Hook Length Formula

>[!definicion] Definition
> The **hook** of a box in a Young diagram consists of the box, all the boxes to its right in the same row, and all the boxes below it in the same column. The **hook length** is the number of boxes it has.

![[representaciones-ganchos.svg|The Young diagram of the partition 4+2+1, with the hook length written in each box: 6, 4, 2, 1 in the first row, 3, 1 in the second and 1 in the third; the corner box is in orange and its hook, the first row and the first column, in turquoise|300]]

*The diagram of $4+2+1$, with the hook length of each box. The hook of the corner, in orange, includes the first row and the first column, in turquoise, and has $6$ boxes.*

>[!general] Hook Length Formula
>>[!teorema] Theorem
>> The degree of $V_\lambda$ is
>> $$
>> \dim V_\lambda=\frac{n!}{\prod h(c)},
>> $$
>> where the product runs over all the boxes $c$ of the diagram and $h(c)$ is the length of its hook.

In the diagram of the figure, the product of the hook lengths is $6·4·2·1·3·1·1=144$, so the irreducible $V_{(4,2,1)}$ of $S_7$ has degree $\frac{5040}{144}=35$.

![[representaciones-ganchos-s4.svg|The five Young diagrams of the partitions of 4, each box with its hook length, and under each one the quotient of 24 by the product of the hook lengths: 1, 3, 2, 3 and 1. The row of four and the column of four are in turquoise, the diagrams 3+1 and 2+1+1 in blue, and the square 2+2 in orange|720]]

*The five diagrams of $S_4$ with the hook length in each box and the degree given by the formula. Diagrams of the same color are transposes of each other and have the same degree: in turquoise, the trivial and the sign; in blue, the standard and the standard times the sign. The square $2+2$, in orange, is its own transpose.*

**Checking it on $S_4$.** The hook lengths of $(3,1)$ are $4,2,1$ in the first row and $1$ in the second, with product $8$, and $\frac{24}{8}=3$. Those of $(2,2)$ are $3,2$ and $2,1$, with product $12$, and $\frac{24}{12}=2$. For $(4)$ the hook lengths are $4,3,2,1$ and the degree is $\frac{24}{24}=1$. The degrees $1,3,2,3,1$ are those of the table.

**A prediction for $S_5$.** The seven partitions of $5$ give the degrees
$$
(5) \to 1, \quad (4,1) \to 4, \quad (3,2) \to 5, \quad (3,1,1) \to 6, \quad (2,2,1) \to 5, \quad (2,1,1,1) \to 4, \quad (1,1,1,1,1) \to 1.
$$
For example, the hook lengths of $(3,1,1)$ are $5,2,1$ in the first row and $2$ and $1$ below, with product $20$, and $\frac{120}{20}=6$. As a check, $1+16+25+36+25+16+1=120=|S_5|$, as the **decomposition of the regular representation** from [[The Regular Representation]] requires. Moreover, transpose partitions have the same degree, as they should, because multiplying by the sign does not change the degree.

## Exercises

>[!ejercicio] Exercise
> Compute the degree of $V_{(2,2,1)}$ and of $V_{(3,2)}$ with the hook length formula, and explain why they agree.
>>[!demostracion]- Solution
>> For $(3,2)$, the hook lengths are $4,3,1$ in the first row and $2,1$ in the second: product $24$, degree $\frac{120}{24}=5$. For $(2,2,1)$, they are $4,2$, then $3,1$, then $1$: product $24$, degree $5$. They agree because $(2,2,1)$ is the transpose of $(3,2)$, so their representations differ by the product with the sign, which does not change the degree.

>[!ejercicio] Exercise
> Prove with the hook length formula that $V_{(n-1,1)}$ has degree $n-1$.
>>[!demostracion]- Solution
>> In the first row, the corner box has hook length $n$: the $n-2$ boxes to its right, the one below, and itself. The other boxes of the first row have hook lengths $n-2,n-3,\dots,1$, and the box in the second row has hook length $1$. The product is $n·(n-2)!$, and $\frac{n!}{n·(n-2)!}=n-1$, which is the degree of the standard representation.

>[!ejercicio] Exercise
> Use the hook length formula to compute the degrees of the irreducibles of $S_3$, and compare them with the character table of $S_3$ from [[Character Tables]].
>>[!demostracion]- Solution
>> The partitions of $3$ are $(3)$, $(2,1)$ and $(1,1,1)$. For $(3)$ and $(1,1,1)$ the hook lengths are $3,2,1$, with product $6$, and the degree is $1$. For $(2,1)$ they are $3,1$ in the first row and $1$ in the second, with product $3$, and the degree is $\frac{6}{3}=2$. They are the trivial representation, the sign, and the triangle, which is the standard representation $V_{(2,1)}$ of $S_3$.
