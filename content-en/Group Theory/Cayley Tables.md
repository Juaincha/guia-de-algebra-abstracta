---
description: "How to build the Cayley table of a finite group, what can be read from it (identity, inverses, commutativity) and why each element appears only once in each row and column."
---
A finite group is completely described if we know the result of operating on each pair of its elements. The tidiest way to write down all these results is a table, like the addition and multiplication tables from school. These tables are called **Cayley tables**, in honor of Arthur Cayley, who used them in 1854 in one of the first papers on abstract groups. We already saw one on the home page, the one for $D_3$, and another in [[Additive Group of Integers mod n]], the one for $\mathbb{Z}_5$.

## Construction

>[!definicion] Definition
> Let $(G,·)$ be a finite group with elements $g_1,g_2,\dots,g_n$. The **Cayley table** of $G$ is the $n \times n$ table that has the product $g_i·g_j$ in row $i$ and column $j$.

It is important to respect the convention: the row element goes on the left and the column element on the right. In an abelian group it makes no difference, but in one that is not abelian, changing the convention changes the table. For example, here is the table of $D_3$, with the elements $e,r,r^2,s,rs,r^2s$:

![[portada-tabla-de-cayley-d3.svg|A six-by-six table with the elements e, r, r squared, s, rs and r squared s in cells of six colors|410]]

*The Cayley table of $D_3$. For example, in the row of $r$ and the column of $s$ we have $r·s=rs$, while in the row of $s$ and the column of $r$ we have $s·r=r^2s$.*

To fill it in, the three properties from [[Dihedral Group]] are enough: $r^3=e$, $s^2=e$ and $srs=r^{-1}$, from which $sr^k=r^{-k}s$ follows. For example, $s·rs=(sr)s=(r^{-1}s)s=r^{-1}s^2=r^{-1}=r^2$, which is what appears in the row of $s$ and the column of $rs$.

## What a table tells us

Once the table is built, several properties of the group can be seen at a glance:

1. **The identity.** The row of $e$ repeats the column headers, because $e·g_j=g_j$, and the column of $e$ repeats the row headers.
2. **The inverses.** If $e$ is in the row of $a$ and the column of $b$, then $a·b=e$, and by the **two-sidedness of the inverse** and the **uniqueness of the inverse** from [[Basic Properties]], $b=a^{-1}$. In the table of $D_3$, the $e$ in the row of $r$ is in the column of $r^2$, so $r^{-1}=r^2$. The $e$'s on the diagonal mark the elements that are their own inverse: in $D_3$, the three reflections.
3. **Commutativity.** The group is abelian if and only if the table is symmetric about the main diagonal, that is, if what is in row $i$ and column $j$ equals what is in row $j$ and column $i$. This is because those two cells contain $g_i·g_j$ and $g_j·g_i$. The table of $\mathbb{Z}_5$ is symmetric and that of $D_3$ is not, since $r·s=rs$ but $s·r=r^2s$.

## Latin squares

In every table we have seen, each element appears exactly once in each row and in each column, as in a sudoku. A table with this property is called a **Latin square**.

>[!general] Cayley tables are Latin squares
>>[!teorema] Theorem
>> In the Cayley table of a finite group, each element of the group appears exactly once in each row and exactly once in each column.
>
>>[!demostracion] Proof
>> Let $G=\{g_1,\dots,g_n\}$ and let $a=g_i$. The row of $a$ contains $a·g_1,a·g_2,\dots,a·g_n$, that is, $L_a(g_1),L_a(g_2),\dots,L_a(g_n)$, where $L_a$ is left multiplication by $a$. By the **bijectivity of the product** from [[Bijectivity of the Product and Order]], $L_a$ is a bijection. Since it is injective, the $n$ results in the row are distinct, so no element appears twice. Since it is surjective, every element of $G$ is one of them, so every element appears. Therefore each element appears exactly once in the row of $a$.
>>
>> For the column of $a$, which contains $g_1·a,\dots,g_n·a$, the argument is the same, using right multiplication $R_a$.

Thanks to this, a partially filled table can be completed like a sudoku, as we will do in the exercise at the end. But we must be careful: not every Latin square is the table of a group. For example, subtraction in $\mathbb{Z}_3$, defined as $[a]-[b] \coloneqq [a-b]$, has the following table:

$$
\begin{array}{c|ccc}
- & [0] & [1] & [2] \\
\hline
[0] & [0] & [2] & [1] \\
[1] & [1] & [0] & [2] \\
[2] & [2] & [1] & [0]
\end{array}
$$

It is a Latin square, but it is not a group. For one thing, subtraction is not associative: $([0]-[1])-[1]=[2]-[1]=[1]$, while $[0]-([1]-[1])=[0]-[0]=[0]$. For another, there is no left identity: the column of $[0]$ shows that $[e]-[0]=[0]$ only if $[e]=[0]$, but $[0]-[1]=[2] \neq [1]$. The table of a group is always a Latin square, but it must also satisfy associativity, which cannot be seen at a glance in the table.

## Two groups of order 4

With tables we can compare groups easily. Let's look at two groups of order $4$, with elements that we will call $e,a,b,c$:

![[tablas-de-cayley-z4-y-klein.svg|Two four-by-four tables with the elements e, a, b and c in colored cells; in the one on the left each row is the previous one shifted one place, and in the one on the right the diagonal has only e|600]]

*On the left, $\mathbb{Z}_4$, with $e=[0]$, $a=[1]$, $b=[2]$ and $c=[3]$. On the right, the Klein group $V$, in which every element is its own inverse.*

The table on the left is that of $(\mathbb{Z}_4,+)$ with its elements renamed. In it, $a$ has order $4$, because $a^2=b$, $a^3=c$ and $a^4=e$. The one on the right is that of the **Klein group** $V$, in which $a^2=b^2=c^2=e$ and the product of two distinct elements other than $e$ is the third one. This group appears, for example, as the symmetry group of a rectangle that is not a square: doing nothing, the horizontal reflection, the vertical reflection and the rotation by 180°.

Both groups are abelian, since their tables are symmetric, but they are not the same group with different names: in $V$ all the elements have order $1$ or $2$, while $\mathbb{Z}_4$ has elements of order $4$. Every group of order $4$ is one of these two, up to the names of its elements, as we prove in an exercise in [[Cosets and Lagrange's Theorem]].

## Exercises

>[!ejercicio] Exercise
> Can the Cayley table of a group have two equal rows?
>>[!demostracion]- Solution
>> No. If the rows of $a$ and $b$ were equal, in particular they would agree in the column of $e$, so $a·e=b·e$, that is, $a=b$. So two rows of distinct elements are always different. The same holds for columns.

>[!ejercicio] Exercise
> Let $G=\{e,a,b,c\}$ be a group of order $4$ with identity $e$ such that $a·a=e$ and $b·b=e$. Complete its Cayley table.
>>[!demostracion]- Solution
>> The row and column of $e$ are already filled in. In the row of $a$ we have $a·e=a$ and $a·a=e$, so $a·b$ and $a·c$ are $b$ and $c$ in some order. If $a·b=b$, then $a·b=e·b$, and by **right cancellation**, $a=e$, which is false. So $a·b=c$ and $a·c=b$.
>>
>> In the row of $b$ we have $b·e=b$ and $b·b=e$, so $b·a$ and $b·c$ are $a$ and $c$ in some order. If $b·a=a$, then $b·a=e·a$, and by **right cancellation**, $b=e$, which is false. So $b·a=c$ and $b·c=a$.
>>
>> Finally, the row of $c$ starts with $c·e=c$, and the rest follows from each column being a Latin square. The column of $a$ already contains $a$, $e$ and $c$, so $c·a=b$. The column of $b$ already contains $b$, $c$ and $e$, so $c·b=a$. The column of $c$ already contains $c$, $b$ and $a$, so $c·c=e$.
>>
>> The resulting table is exactly that of the Klein group $V$. Notice that we didn't have to choose anything: the data $a·a=e$ and $b·b=e$ force the table to be this one.
