---
description: "Conjugacy classes, the centralizer and the class equation, with their consequences for p-groups, whose center is never trivial, and the proof that every group of order p² is abelian."
---
In [[Group Actions and the Orbit-Stabilizer Theorem]] we saw that every group acts on itself by conjugation, with $a \star x=a·x·a^{-1}$. In this article we study that action in detail. Its orbits divide the group into classes, and counting the elements class by class gives an equation that says a lot about groups whose order is a power of a prime. Throughout the article, $(G,·)$ is a finite group with identity $e$, and $p$ is a prime number.

## Conjugacy classes and centralizer

>[!definicion] Definition
> Let $x \in G$.
> 1. The **conjugacy class** of $x$ is its orbit under conjugation: $\mathrm{cl}(x)=\{a·x·a^{-1} \mid a \in G\}$. Two elements of the same class are called **conjugate**.
> 2. The **centralizer** of $x$ is its stabilizer under conjugation: $C_G(x)=\{a \in G \mid a·x·a^{-1}=x\}$.

Since $a·x·a^{-1}=x$ if and only if $a·x=x·a$, the centralizer of $x$ is the set of elements that commute with $x$. By **the orbits form a partition** and **the stabilizer is a subgroup**, the conjugacy classes form a partition of $G$, and $C_G(x) \leq G$. Moreover, by the **orbit-stabilizer theorem**:

>[!general] Size of a conjugacy class
>>[!teorema] Theorem
>> For every $x \in G$, $|\mathrm{cl}(x)|=[G:C_G(x)]$. In particular, $|\mathrm{cl}(x)|$ divides $|G|$.
>
>>[!demostracion] Proof
>> The class of $x$ is its orbit and $C_G(x)$ is its stabilizer under conjugation. By the **orbit-stabilizer theorem**, $|\mathrm{cl}(x)|=[G:C_G(x)]$, and by **Lagrange's theorem**, $[G:C_G(x)]=\frac{|G|}{|C_G(x)|}$, which divides $|G|$.

The center $Z(G)$, which we defined in an exercise in [[Subgroups]], is the set of elements that commute with everything. These are exactly the elements that are alone in their class.

>[!general] The center is made of the one-element classes
>>[!teorema] Theorem
>> Let $x \in G$. Then $x \in Z(G)$ if and only if $\mathrm{cl}(x)=\{x\}$.
>
>>[!demostracion] Proof
>> We have $x \in Z(G)$ if and only if $a·x=x·a$ for all $a \in G$, that is, if and only if $a·x·a^{-1}=x$ for all $a \in G$. The latter says that all the conjugates of $x$ are $x$. Therefore $x \in Z(G)$ if and only if $\mathrm{cl}(x)=\{x\}$.

## The class equation

>[!general] Class Equation
>>[!teorema] Theorem
>> Let $\mathrm{cl}(x_1),\dots,\mathrm{cl}(x_k)$ be the distinct conjugacy classes of $G$ that have more than one element. Then:
>>
>> $$
>> |G|=|Z(G)|+\sum_{i=1}^{k} [G:C_G(x_i)],
>> $$
>>
>> and each $[G:C_G(x_i)]$ is a divisor of $|G|$ greater than $1$.
>
>>[!demostracion] Proof
>> Since the conjugacy classes form a partition of $G$, $|G|$ is the sum of the sizes of all the classes. By **the center is made of the one-element classes**, the one-element classes are the $\{z\}$ with $z \in Z(G)$, and in total they contribute $|Z(G)|$. The other classes are $\mathrm{cl}(x_1),\dots,\mathrm{cl}(x_k)$, and by the **size of a conjugacy class**, each one contributes $[G:C_G(x_i)]$, which divides $|G|$ and is greater than $1$ because the class has more than one element. Therefore $|G|=|Z(G)|+\sum_{i=1}^{k} [G:C_G(x_i)]$.

**Example.** In $D_4$ we use that $s·r^k·s=r^{-k}$, from which $s·r^k=r^{-k}·s$, and that each reflection $r^ks$ is its own inverse, as we saw in [[Dihedral Group]]. Let's compute the class of each element by conjugating it by the rotations $r^k$ and by the reflections $r^ks$.
- **Rotations.** Conjugating $r$ by a rotation gives $r$, because rotations commute with each other. Conjugating it by a reflection gives $(r^ks)·r·(r^ks)=r^k·(s·r^{k+1}·s)=r^k·r^{-k-1}=r^{-1}=r^3$. Hence $\mathrm{cl}(r)=\{r,r^3\}$. The same computation with $r^2$ gives $r^{-2}=r^2$, so $\mathrm{cl}(r^2)=\{r^2\}$, and of course $\mathrm{cl}(e)=\{e\}$.
- **Reflections.** Conjugating $s$ by $r^k$ gives $r^k·s·r^{-k}=r^k·r^k·s=r^{2k}s$, and conjugating it by $r^ks$ gives $(r^ks)·s·(r^ks)=r^k·r^k·s=r^{2k}s$. Since $r^{2k}$ is $e$ or $r^2$, $\mathrm{cl}(s)=\{s,r^2s\}$. In the same way, the conjugates of $rs$ are of the form $r^{2k+1}s$ or $r^{2k-1}s$, so $\mathrm{cl}(rs)=\{rs,r^3s\}$.

So the classes are $\{e\}$, $\{r^2\}$, $\{r,r^3\}$, $\{s,r^2s\}$ and $\{rs,r^3s\}$. We can check this with the **size of a conjugacy class**: $s$ commutes with $e$, $r^2$, $s$ and $r^2s$, so $|C_{D_4}(s)| \geq 4$ and the class of $s$ has at most $\frac{8}{4}=2$ elements. The center is $Z(D_4)=\{e,r^2\}$, and the class equation reads $8=2+2+2+2$.

![[ecuacion-de-clases-d4.svg|The eight elements of D4 in five colored boxes: e and r squared in turquoise boxes marked as the center, and then r with r cubed, s with r squared s, and rs with r cubed s, with their sizes 1, 1, 2, 2 and 2 below|620]]

*The conjugacy classes of $D_4$. The two one-element classes form the center, and the other three have $2$ elements each, which is a divisor of $8$.*

## The center of a p-group

>[!definicion] Definition
> A **$p$-group** is a group whose order is $p^n$ for some $n \in \mathbb{N}$.

For example, $D_4$, $\mathbb{Z}_8$ and $\mathbb{Z}_2 \times \mathbb{Z}_2$ are $2$-groups, and $\mathbb{Z}_9$ is a $3$-group. For them, the class equation has a strong consequence. Before seeing it, let's prove a result about actions that we will use several times in this part of the guide.

The idea can be seen in a small example. The group $\mathbb{Z}_2$ acts on the five vertices of a pentagon through the reflection $s_A$, which fixes $A$ and swaps the others in pairs. The orbits are $\{A\}$, $\{B,E\}$ and $\{C,D\}$. Those that are not fixed points have $2$ elements, because, by the **orbit-stabilizer theorem**, their size divides $|\mathbb{Z}_2|=2$ and is not $1$. So, when counting the $5$ vertices, those that are not fixed come in twos, and $5 \equiv 1 \pmod 2$, where $1$ is the number of fixed points. With a $p$-group the same thing happens: every orbit that is not a fixed point has a size that is a power of $p$ greater than $1$, that is, a multiple of $p$.

>[!general] Fixed points of a p-group
>>[!teorema] Theorem
>> Let $P$ be a $p$-group acting on a finite set $X$, and let $X^P=\{x \in X \mid g \star x=x \text{ for all } g \in P\}$ be the set of fixed points of the action. Then $|X| \equiv |X^P| \pmod p$.
>
>>[!demostracion] Proof
>> Since **the orbits form a partition**, $|X|$ is the sum of the sizes of the orbits. A point $x$ is in $X^P$ if and only if its orbit is $\{x\}$, so the one-element orbits contribute $|X^P|$. Now take an orbit with more than one element. Since **the size of an orbit divides the order of the group**, its size divides $p^n$, and by unique prime factorization, it is of the form $p^j$ with $j \geq 1$, because it is greater than $1$. Hence each of those orbits contributes a multiple of $p$. Therefore $|X|-|X^P|$ is a multiple of $p$, that is, $|X| \equiv |X^P| \pmod p$.

>[!general] The center of a p-group is nontrivial
>>[!teorema] Theorem
>> If $G$ is a $p$-group, then $Z(G) \neq \{e\}$.
>
>>[!demostracion] Proof
>> Let $|G|=p^n$ with $n \geq 1$. Consider the action of $G$ on itself by conjugation. By **the center is made of the one-element classes**, its fixed points are the elements of the center. By the **fixed points of a p-group**, $|G| \equiv |Z(G)| \pmod p$, and since $p$ divides $|G|=p^n$, it also divides $|Z(G)|$. Since $e \in Z(G)$, $|Z(G)| \geq 1$, and since it is a multiple of $p$, $|Z(G)| \geq p \geq 2$. Therefore $Z(G) \neq \{e\}$.

In the example of $D_4$, which is a $2$-group, the center has $2$ elements, which is a multiple of $2$, as the proof says. In contrast, in $D_3$, which has order $6$ and is not a $p$-group, the center is $\{e\}$, since the class equation is $6=1+2+3$.

## Groups of order p² are abelian

For the best-known consequence we need a lemma about the quotient by the center.

>[!general] If G/Z(G) is cyclic, G is abelian
>>[!teorema] Theorem
>> Let $Z=Z(G)$. If $G/Z$ is cyclic, then $G$ is abelian.
>
>>[!demostracion] Proof
>> As we saw in [[Normal Subgroups and Quotient Groups]], $Z \trianglelefteq G$, so $G/Z$ is a group. Suppose that $G/Z=\langle gZ \rangle$ for some $g \in G$. Let $a,b \in G$. Since $aZ \in \langle gZ \rangle$, there exists $i \in \mathbb{Z}$ with $aZ=(gZ)^i=g^iZ$, so $a \in g^iZ$ and $a=g^i·z_1$ for some $z_1 \in Z$. Likewise, $b=g^j·z_2$ with $j \in \mathbb{Z}$ and $z_2 \in Z$. Then, using that $z_1$ and $z_2$ commute with everything and that the powers of $g$ commute with each other:
>>
>> $$
>> a·b=g^i·z_1·g^j·z_2=g^i·g^j·z_1·z_2=g^{i+j}·z_1·z_2=g^j·g^i·z_2·z_1=g^j·z_2·g^i·z_1=b·a.
>> $$
>>
>> Therefore $G$ is abelian.

>[!general] Groups of order p²
>>[!teorema] Theorem
>> If $|G|=p^2$, then $G$ is abelian.
>
>>[!demostracion] Proof
>> Let $Z=Z(G)$. Since **the center of a p-group is nontrivial**, $|Z|>1$, and by **Lagrange's theorem**, $|Z|$ divides $p^2$. Hence $|Z|=p$ or $|Z|=p^2$. If $|Z|=p^2$, then $Z=G$, so all elements commute and $G$ is abelian. If $|Z|=p$, by **the quotient is a group**, $|G/Z|=\frac{p^2}{p}=p$, and by **groups of prime order** from [[Cosets and Lagrange's Theorem]], $G/Z$ is cyclic. By the previous theorem, $G$ is abelian, and then $Z=G$, which contradicts $|Z|=p$. So this case cannot occur. Therefore $G$ is abelian.

For example, the groups of order $4$ and of order $9$ are abelian. For order $p^3$ this is no longer true: $D_4$ has order $8=2^3$ and is not abelian.

## Exercises

>[!ejercicio] Exercise
> Find the conjugacy classes of $S_3$ and write its class equation.
>>[!demostracion]- Solution
>> The identity commutes with everything, so $\mathrm{cl}(\mathrm{id})=\{\mathrm{id}\}$. Conjugating $(12)$ by $(13)$, following each element from right to left, $1 \mapsto 3 \mapsto 3 \mapsto 1$, $2 \mapsto 2 \mapsto 1 \mapsto 3$ and $3 \mapsto 1 \mapsto 2 \mapsto 2$, so $(13)(12)(13)^{-1}=(23)$. Likewise, $(23)(12)(23)^{-1}=(13)$, so the three transpositions form a class. Conjugating $(123)$ by $(12)$ gives $(12)(123)(12)=(132)$, so $\{(123),(132)\}$ is another class. Since these classes add up to $1+3+2=6$ elements, they are all of them, and the class equation is $6=1+2+3$. Note that it is the same as that of $D_3$, which is to be expected if the two groups are isomorphic.

>[!ejercicio] Exercise
> Prove that in an abelian group each conjugacy class has a single element, and that in that case the class equation simply says $|G|=|G|$.
>>[!demostracion]- Solution
>> If $G$ is abelian, for all $a,x \in G$, $a·x·a^{-1}=x·a·a^{-1}=x$. Hence $\mathrm{cl}(x)=\{x\}$ for all $x$, and by **the center is made of the one-element classes**, $Z(G)=G$. Since there are no classes with more than one element, the sum in the class equation is empty, and the equation reads $|G|=|Z(G)|=|G|$.

>[!ejercicio] Exercise
> Let $G$ be a group of order $p^n$ with $n \geq 1$. Prove that $G$ has an element of order $p$.
>>[!demostracion]- Solution
>> Since $n \geq 1$, there exists $x \in G$ with $x \neq e$. By **the order of an element divides the order of the group**, the order of $x$ is $p^j$ for some $j$ with $1 \leq j \leq n$. Let $y=x^{p^{j-1}}$. Then $y^p=x^{p^j}=e$, and $y \neq e$ because $p^{j-1}<p^j$, which is the order of $x$. Since the order of $y$ divides $p$ and is not $1$, it is $p$. Therefore $y$ is an element of order $p$. In [[Cauchy's Theorem]] we will see that this holds for any group whose order is a multiple of $p$.
