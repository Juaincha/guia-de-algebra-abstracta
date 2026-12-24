---
description: "The conjugacy classes of S_n: conjugating a permutation renames the numbers in its cycles, so two permutations are conjugate if and only if they have the same cycle type, which corresponds to a partition of n, with a formula for the size of each class."
---
In [[Class Equation and Center of a Group]] we saw that every group splits into conjugacy classes. For the symmetric group $S_n$, from [[Symmetric Group]], those classes have a very clean description: they correspond to the ways of writing $n$ as a sum of positive integers. This count is also the first step in studying the representations of $S_n$, in [[The Character Table of S4]].

## Conjugating is renaming

>[!general] Conjugate of a cycle
>>[!teorema] Theorem
>> Let $\sigma \in S_n$ and let $(a_1\,a_2\,\dots\,a_k)$ be a cycle. Then
>> $$
>> \sigma(a_1\,a_2\,\dots\,a_k)\sigma^{-1}=(\sigma(a_1)\,\sigma(a_2)\,\dots\,\sigma(a_k)).
>> $$
>
>>[!demostracion] Proof
>> Let $\tau=\sigma(a_1\,\dots\,a_k)\sigma^{-1}$. Applied to $\sigma(a_i)$, first $\sigma^{-1}$ sends it back to $a_i$, the cycle sends it to $a_{i+1}$ (or to $a_1$ if $i=k$), and $\sigma$ sends it to $\sigma(a_{i+1})$. If $b$ is none of the $\sigma(a_i)$, then $\sigma^{-1}(b)$ is none of the $a_i$, the cycle fixes it, and $\tau(b)=b$. So $\tau$ is the cycle $(\sigma(a_1)\,\dots\,\sigma(a_k))$.

For example, with $\sigma=(1\,2\,3)$, we have $\sigma(1\,4)(2\,3)\sigma^{-1}=\sigma(1\,4)\sigma^{-1}·\sigma(2\,3)\sigma^{-1}=(2\,4)(3\,1)$: it's enough to replace each number by its image. Conjugating doesn't change the shape of the cycles, only the names of the numbers.

## Cycle types and partitions

By the decomposition theorem from [[Symmetric Group]], every permutation is a product of disjoint cycles, uniquely up to order. Counting the fixed points as cycles of length $1$ too, the lengths of those cycles add up to $n$.

>[!definicion] Definition
> A **partition** of $n$ is a way of writing $n$ as a sum of positive integers, regardless of order, such as $4=2+1+1$. The **cycle type** of a permutation in $S_n$ is the partition formed by the lengths of its disjoint cycles, including those of length $1$.

For example, in $S_4$, the permutation $(1\,3)$ has type $2+1+1$, because besides the cycle $(1\,3)$ it fixes $2$ and $4$. And $(1\,2)(3\,4)$ has type $2+2$.

>[!general] The conjugacy classes of S_n
>>[!teorema] Theorem
>> Two permutations in $S_n$ are conjugate if and only if they have the same cycle type. Therefore, the number of conjugacy classes of $S_n$ is the number of partitions of $n$.
>
>>[!demostracion] Proof
>> **Conjugate implies same type.** If $\alpha=c_1c_2 \cdots c_r$ with disjoint cycles, then $\sigma\alpha\sigma^{-1}=(\sigma c_1\sigma^{-1}) \cdots (\sigma c_r\sigma^{-1})$, and by the previous theorem each $\sigma c_i\sigma^{-1}$ is a cycle of the same length as $c_i$. They are still disjoint, because $\sigma$ is bijective.
>>
>> **Same type implies conjugate.** Let's write $\alpha$ and $\beta$ as products of disjoint cycles, including those of length $1$, ordered by length, one below the other:
>> $$
>> \alpha=(a_1\,\dots\,a_k)(a_{k+1}\,\dots) \cdots, \qquad \beta=(b_1\,\dots\,b_k)(b_{k+1}\,\dots) \cdots.
>> $$
>> Since they have the same type, each number from $1$ to $n$ appears exactly once in each list, in the same position as its counterpart in the other list. The function $\sigma(a_i)=b_i$ is then a permutation, and by the previous theorem $\sigma\alpha\sigma^{-1}=\beta$.

Let's see the second part with an example in $S_5$. Let $\alpha=(1\,2\,3)(4\,5)$ and $\beta=(2\,5\,4)(1\,3)$, which have type $3+2$. Writing the numbers in the cycles of $\alpha$ on top and those of $\beta$ below, in the same order,

$$
\begin{array}{ccccc} 1 & 2 & 3 & 4 & 5 \\ 2 & 5 & 4 & 1 & 3 \end{array}
$$

the permutation that sends each number on top to the one below it is $\sigma=(1\,2\,5\,3\,4)$. By the **conjugate of a cycle**, $\sigma\alpha\sigma^{-1}=(\sigma(1)\,\sigma(2)\,\sigma(3))(\sigma(4)\,\sigma(5))=(2\,5\,4)(1\,3)=\beta$. This $\sigma$ is not unique: writing $\beta$ as $(5\,4\,2)(3\,1)$, with the cycles starting at another number, the same recipe gives another permutation that also works.

![[representaciones-young-4.svg|Five diagrams of boxes: a row of four, a row of three with one box below, two rows of two, a row of two with two boxes below, and a column of four, labeled 4, 3+1, 2+2, 2+1+1 and 1+1+1+1|560]]

*The five partitions of $4$, drawn as **Young diagrams**: one row of boxes for each summand, from the longest to the shortest.*

So $S_4$ has $5$ classes, and $S_5$ has $7$, because $5$ has seven partitions: $5$, $4+1$, $3+2$, $3+1+1$, $2+2+1$, $2+1+1+1$ and $1+1+1+1+1$.

## The size of each class

>[!general] Size of a class
>>[!teorema] Theorem
>> If a partition of $n$ has $m_k$ summands equal to $k$, for each $k$, the class of permutations of that type has
>> $$
>> \frac{n!}{\prod_k k^{m_k}\,m_k!}
>> $$
>> elements.
>
>>[!demostracion] Proof
>> We write the type as a template of empty parentheses, like $(\ \ )(\ \ )$ for $2+2$, and fill it with the numbers from $1$ to $n$ in some order. There are $n!$ ways to fill it, and each one gives a permutation of that type. But each permutation appears several times: a cycle of length $k$ can start with any of its $k$ numbers, as in $(1\,2\,3)=(2\,3\,1)=(3\,1\,2)$, which gives $k^{m_k}$ repetitions, and the $m_k$ cycles of the same length can be written in any order, which gives $m_k!$. Dividing by those repetitions gives the formula.

For $S_4$:

| Type | Example | Size |
| --- | --- | :---: |
| $1+1+1+1$ | $e$ | $\frac{24}{1·4!}=1$ |
| $2+1+1$ | $(1\,2)$ | $\frac{24}{2·2!}=6$ |
| $2+2$ | $(1\,2)(3\,4)$ | $\frac{24}{2^2·2!}=3$ |
| $3+1$ | $(1\,2\,3)$ | $\frac{24}{3}=8$ |
| $4$ | $(1\,2\,3\,4)$ | $\frac{24}{4}=6$ |

The sizes add up to $1+6+3+8+6=24$, as they should.

The denominator of the formula has a meaning of its own. By the **size of a conjugacy class** from [[Class Equation and Center of a Group]], $|\mathrm{cl}(\alpha)|=\frac{n!}{|C_{S_n}(\alpha)|}$, so $\prod_k k^{m_k}m_k!$ is the order of the centralizer of a permutation of that type: the number of permutations that commute with it. For example, for $\alpha=(1\,2\,3)(4\,5)$ in $S_5$ it gives $3·2=6$, and indeed $\alpha$ commutes with the six permutations $\gamma\delta$ with $\gamma \in \langle(1\,2\,3)\rangle$ and $\delta \in \langle(4\,5)\rangle$: rotating the cycle of length $3$ and swapping or not the two numbers of the other cycle. They are the same repetitions that we divide by in the proof.

## Exercises

>[!ejercicio] Exercise
> Compute $\sigma(1\,2\,3\,4)\sigma^{-1}$ with $\sigma=(1\,3)(2\,5)$, in $S_5$.
>>[!demostracion]- Solution
>> Replace each number by its image: $1 \mapsto 3$, $2 \mapsto 5$, $3 \mapsto 1$ and $4 \mapsto 4$. This gives $(3\,5\,1\,4)$.

>[!ejercicio] Exercise
> Compute the sizes of the seven classes of $S_5$ and check that they add up to $120$.
>>[!demostracion]- Solution
>> With the formula: $5$ gives $\frac{120}{5}=24$; $4+1$ gives $\frac{120}{4}=30$; $3+2$ gives $\frac{120}{3·2}=20$; $3+1+1$ gives $\frac{120}{3·2!}=20$; $2+2+1$ gives $\frac{120}{2^2·2!}=15$; $2+1+1+1$ gives $\frac{120}{2·3!}=10$; and $1+1+1+1+1$ gives $1$. The sum is $24+30+20+20+15+10+1=120$.

>[!ejercicio] Exercise
> Prove that in $S_n$ every element is conjugate to its inverse.
>>[!demostracion]- Solution
>> The inverse of a cycle $(a_1\,\dots\,a_k)$ is $(a_k\,\dots\,a_1)$, which has the same length. Hence $\alpha$ and $\alpha^{-1}$ have the same cycle type, and by the theorem they are conjugate. One consequence is that all the characters of $S_n$ are real numbers, because $\chi(g^{-1})=\overline{\chi(g)}$.
