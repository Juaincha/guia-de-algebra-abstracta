---
description: "Cauchy's theorem, which says that if a prime p divides the order of a finite group then the group has an element of order p, proved with necklaces and an action of Z_p."
---
**Lagrange's theorem** from [[Cosets and Lagrange's Theorem]] says that the order of an element divides the order of the group. In [[Sign of a Permutation and the Alternating Group]] we saw that the converse is false for subgroups: $A_4$ has order $12$ and has no subgroups of order $6$. But for prime divisors the converse is true, and that is what Cauchy's theorem says. The proof we will see is due to James McKay and uses a very simple group action: rotating a necklace. Throughout the article, $(G,·)$ is a finite group with identity $e$, and $p$ is a prime number.

## Necklaces whose product is the identity

Let $X$ be the set of lists of $p$ elements of $G$ whose product, in order, is the identity:

$$
X=\{(a_1,a_2,\dots,a_p) \in G^p \mid a_1·a_2 \cdots a_p=e\}.
$$

We can think of each list as a necklace of $p$ beads, read in order starting from an initial bead.

>[!general] Size of X
>>[!teorema] Theorem
>> $|X|=|G|^{p-1}$.
>
>>[!demostracion] Proof
>> Let $a_1,\dots,a_{p-1} \in G$ be arbitrary. Then $a_1 \cdots a_{p-1}·a_p=e$ if and only if $a_p=(a_1 \cdots a_{p-1})^{-1}$, by the **uniqueness of the inverse** from [[Basic Properties]]. That is, for each choice of the first $p-1$ beads there is exactly one last bead that completes a list in $X$. Since there are $|G|^{p-1}$ ways to choose the first $p-1$ beads, therefore $|X|=|G|^{p-1}$.

Rotating a necklace takes a list in $X$ to another list in $X$:

>[!general] Rotating a necklace does not change its product
>>[!teorema] Theorem
>> If $(a_1,a_2,\dots,a_p) \in X$, then $(a_2,\dots,a_p,a_1) \in X$.
>
>>[!demostracion] Proof
>> Let $(a_1,\dots,a_p) \in X$. Multiplying $a_1·a_2 \cdots a_p=e$ by $a_1^{-1}$ on the left and by $a_1$ on the right, we get $a_2 \cdots a_p·a_1=a_1^{-1}·e·a_1=e$. Therefore $(a_2,\dots,a_p,a_1) \in X$.

Let $\gamma$ be the function that rotates a necklace by one position, $\gamma(a_1,a_2,\dots,a_p)=(a_2,\dots,a_p,a_1)$. By the previous theorem, $\gamma$ goes from $X$ to $X$, and rotating $p$ times leaves each necklace as it was, so $\gamma^p=\mathrm{id}$. Hence the group $\mathbb{Z}_p$ acts on $X$ by $[k] \star x=\gamma^k(x)$. This action is well defined, because if $[k]=[k']$, then $k'-k$ is a multiple of $p$ and $\gamma^{k'}=\gamma^k$. Moreover, $[0] \star x=x$ and $([j]+[k]) \star x=\gamma^{j+k}(x)=\gamma^j(\gamma^k(x))=[j] \star ([k] \star x)$, so both conditions for an action hold.

>[!general] Fixed necklaces
>>[!teorema] Theorem
>> A list $x \in X$ is a fixed point of the action of $\mathbb{Z}_p$ if and only if $x=(a,a,\dots,a)$ for some $a \in G$ with $a^p=e$.
>
>>[!demostracion] Proof
>> If $x=(a,\dots,a)$, rotating it doesn't change it, so it is a fixed point. Conversely, let $x=(a_1,\dots,a_p)$ be a fixed point. In particular $\gamma(x)=x$, that is, $(a_2,\dots,a_p,a_1)=(a_1,a_2,\dots,a_p)$. Comparing position by position, $a_2=a_1$, $a_3=a_2$, and so on up to $a_1=a_p$. Hence all the beads are equal to $a=a_1$, and since $x \in X$, $a^p=e$.

![[cauchy-collares-z3.svg|Nine necklaces of three beads with the numbers 0, 1 and 2; on the left three single-colored necklaces, and on the right two rows of three necklaces joined by arrows, each one equal to the previous one rotated|680]]

*With $G=\mathbb{Z}_3$ and $p=3$, $X$ has $3^2=9$ necklaces. The three on the left don't change when rotated; they correspond to $[0]$, $[1]$ and $[2]$, which satisfy $[a]+[a]+[a]=[0]$. The other six form two orbits of $3$ necklaces, where each necklace is the previous one rotated.*

## The theorem

The idea of the proof is the following. We are looking for an $a \neq e$ with $a^p=e$, and by the **fixed necklaces**, that is the same as finding a fixed necklace other than $(e,\dots,e)$. The necklaces that are not fixed come grouped in orbits of exactly $p$ necklaces, like the two groups of three in the figure, so when counting modulo $p$ they contribute nothing. Since $|X|$ is a multiple of $p$, so is the number of fixed necklaces, and then it can't be just one.

>[!general] Cauchy's Theorem
>>[!teorema] Theorem
>> If $p$ divides $|G|$, then $G$ has an element of order $p$.
>
>>[!demostracion] Proof
>> Consider the action of $\mathbb{Z}_p$ on $X$ that we just defined, and let $X^{\mathbb{Z}_p}$ be its set of fixed points. Since $\mathbb{Z}_p$ has order $p$, it is a $p$-group, and by the **fixed points of a p-group** from [[Class Equation and Center of a Group]], $|X^{\mathbb{Z}_p}| \equiv |X| \pmod p$. By the **size of X**, $|X|=|G|^{p-1}$, and since $p$ divides $|G|$ and $p-1 \geq 1$, $p$ divides $|X|$. Hence $p$ divides $|X^{\mathbb{Z}_p}|$.
>>
>> By the **fixed necklaces**, $(e,\dots,e) \in X^{\mathbb{Z}_p}$, so $|X^{\mathbb{Z}_p}| \geq 1$, and since it is a multiple of $p$, $|X^{\mathbb{Z}_p}| \geq p \geq 2$. Hence there is another fixed point, which by the **fixed necklaces** is of the form $(a,\dots,a)$ with $a \neq e$ and $a^p=e$. The order of $a$ divides $p$ and is not $1$, so it is $p$. Therefore $G$ has an element of order $p$.

In the example in the figure, there are $3$ fixed points, which is a multiple of $3$, and the two that are not the identity give the elements $[1]$ and $[2]$, which are exactly the elements of order $3$ in $\mathbb{Z}_3$. In general, the proof gives more than existence: the number of elements $a$ with $a^p=e$ is a multiple of $p$.

That $p$ is prime is essential. The group $\mathbb{Z}_2 \times \mathbb{Z}_2$ has order $4$, but all its elements other than the identity have order $2$, so there are no elements of order $4$. In the proof, primality is used in the **fixed points of a p-group**: if we rotated necklaces of $4$ beads, an orbit could have $2$ necklaces, like that of $(a,b,a,b)$, which is unchanged after rotating twice, and $2$ is not a multiple of $4$.

## Consequences

>[!general] Characterization of p-groups
>>[!teorema] Theorem
>> $G$ is a $p$-group, or is trivial, if and only if the order of each of its elements is a power of $p$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: If $|G|=p^n$, by **the order of an element divides the order of the group**, the order of each element divides $p^n$, and by unique prime factorization, it is a power of $p$.
>> - _Direction $\Leftarrow$_: Suppose that $|G|$ is not a power of $p$. Then some prime $q \neq p$ divides $|G|$. By **Cauchy's theorem**, $G$ has an element of order $q$, which is not a power of $p$. By [[Proof Methods#By contrapositive|contrapositive]], if all the orders are powers of $p$, then $|G|$ is a power of $p$.

>[!general] Groups of order 2p
>>[!teorema] Theorem
>> Let $p$ be an odd prime and let $|G|=2p$. Then $G$ has a normal subgroup $N$ of order $p$ and an element $b$ of order $2$, and $G=N \cup bN$.
>
>>[!demostracion] Proof
>> By **Cauchy's theorem**, there exist $a \in G$ of order $p$ and $b \in G$ of order $2$. Let $N=\langle a \rangle$, which has $p$ elements. Since $[G:N]=\frac{2p}{p}=2$ and **subgroups of index 2 are normal**, $N \trianglelefteq G$. Since $b$ has order $2$ and the elements of $N$ have order $1$ or $p$, which is odd, $b \notin N$. Since there are exactly two cosets and $bN \neq N$, therefore $G=N \cup bN$.

This is the same pattern as that of $D_p$: $N$ plays the role of the rotations and $bN$ that of the reflections. For example, for $p=3$, in $D_3$ we have $N=\langle r \rangle$ and $b=s$.

## Exercises

>[!ejercicio] Exercise
> Verify Cauchy's theorem in $D_5$: find all its elements of order $2$ and of order $5$, and check that the number of elements $a$ with $a^p=e$ is a multiple of $p$ for $p=2$ and $p=5$.
>>[!demostracion]- Solution
>> $D_5$ has order $10=2·5$. The reflections $s,rs,r^2s,r^3s,r^4s$ have order $2$, because $(r^ks)^2=r^k·s·r^k·s=r^k·r^{-k}·s·s=e$, using that $s·r^k=r^{-k}·s$. The rotations $r,r^2,r^3,r^4$ have order $5$, because $5$ is prime and none of them is $e$. Hence the elements $a$ with $a^2=e$ are $e$ and the five reflections, which are $6$ elements, a multiple of $2$. The elements $a$ with $a^5=e$ are $e$ and the four rotations, which are $5$ elements, a multiple of $5$.

>[!ejercicio] Exercise
> Prove that a group of order $35$ has an element of order $5$ and another of order $7$, but that Lagrange's theorem alone does not guarantee this.
>>[!demostracion]- Solution
>> Since $5$ and $7$ are primes that divide $35$, by **Cauchy's theorem** there is an element of order $5$ and another of order $7$. Lagrange's theorem only says that the possible orders of the elements are $1$, $5$, $7$ and $35$. On its own, it doesn't rule out that, for example, all the elements other than the identity have order $7$.

>[!ejercicio] Exercise
> Let $G$ be abelian and finite. Prove that, if $p$ divides $|G|$, the number of elements of order $p$ in $G$ is $m-1$, where $m$ is the number of $a \in G$ with $a^p=e$, and conclude that $m$ is a multiple of $p$ using that those elements form a subgroup.
>>[!demostracion]- Solution
>> Let $H=\{a \in G \mid a^p=e\}$. An element of $H$ other than $e$ has an order that divides $p$ and is not $1$, so it has order $p$. Conversely, every element of order $p$ is in $H$. Hence the number of elements of order $p$ is $|H|-1=m-1$.
>>
>> Let's see that $H \leq G$. Since $e^p=e$, $e \in H$. Let $a,b \in H$. Since $G$ is abelian, $(a·b^{-1})^p=a^p·(b^p)^{-1}=e·e=e$, so $a·b^{-1} \in H$, and by the **one-step test**, $H \leq G$. By **Cauchy's theorem**, there is an $a \in H$ of order $p$, and by **Lagrange's theorem**, the order of $\langle a \rangle$, which is $p$, divides $|H|=m$. Therefore $m$ is a multiple of $p$.
