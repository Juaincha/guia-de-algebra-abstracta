---
description: "How two groups are combined into one by operating coordinate by coordinate, the order of its elements and when the product of two cyclic groups is again cyclic, with Z_2 × Z_2 and Z_2 × Z_3 as examples."
---
So far we have obtained new groups by taking parts of others, like [[Subgroups]], or by lumping elements together, like [[Normal Subgroups and Quotient Groups|quotient groups]]. The direct product does the opposite: it builds a bigger group out of two groups by placing them side by side. With it, the Klein group and $\mathbb{Z}_6$ show up again, this time built from smaller groups. Throughout the article, $(G,·)$ and $(H,*)$ are groups with identities $e_G$ and $e_H$.

## Definition

>[!definicion] Definition
> The **direct product** of $G$ and $H$ is the set $G \times H=\{(g,h) \mid g \in G, h \in H\}$ with the coordinatewise operation $(g_1,h_1)(g_2,h_2) \coloneqq (g_1·g_2,\ h_1*h_2)$.

That is, each coordinate is operated on with the operation of its own group, without mixing with the other. If both groups are additive, we write $(g_1,h_1)+(g_2,h_2)=(g_1+g_2,\ h_1+h_2)$.

>[!general] The direct product is a group
>>[!teorema] Theorem
>> $G \times H$ is a group, with identity $(e_G,e_H)$ and with $(g,h)^{-1}=(g^{-1},h^{-1})$. Moreover, $G \times H$ is abelian if and only if $G$ and $H$ are abelian, and if both are finite, $|G \times H|=|G|·|H|$.
>
>>[!demostracion] Proof
>> Let $(g_1,h_1),(g_2,h_2),(g_3,h_3) \in G \times H$.
>>
>> 1. By closure in $G$ and in $H$, $(g_1·g_2,\ h_1*h_2) \in G \times H$, so there is **closure**.
>> 2. By associativity in each coordinate, $((g_1,h_1)(g_2,h_2))(g_3,h_3)=((g_1·g_2)·g_3,\ (h_1*h_2)*h_3)=(g_1·(g_2·g_3),\ h_1*(h_2*h_3))=(g_1,h_1)((g_2,h_2)(g_3,h_3))$, so there is **associativity**.
>> 3. $(e_G,e_H)(g_1,h_1)=(e_G·g_1,\ e_H*h_1)=(g_1,h_1)$, so $(e_G,e_H)$ is the **identity**.
>> 4. $(g_1^{-1},h_1^{-1})(g_1,h_1)=(e_G,e_H)$, so there are **inverses**.
>>
>> If $G$ and $H$ are abelian, $(g_1,h_1)(g_2,h_2)=(g_1·g_2,\ h_1*h_2)=(g_2·g_1,\ h_2*h_1)=(g_2,h_2)(g_1,h_1)$. Conversely, if $G \times H$ is abelian, comparing the first coordinates of $(g_1,e_H)(g_2,e_H)=(g_2,e_H)(g_1,e_H)$, we get $g_1·g_2=g_2·g_1$, so $G$ is abelian, and likewise $H$. Finally, there are $|G|$ choices for the first coordinate and $|H|$ for the second, so $|G \times H|=|G|·|H|$.

## The order of a pair

To compute the order of a pair, we will use the **least common multiple** from [[Greatest Common Divisor]]: $\operatorname{lcm}(m,n)$ is the smallest natural number that is a multiple of both $m$ and $n$. We need two facts about it. The first is that an integer $k$ is a multiple of both $m$ and $n$ if and only if it is a multiple of $L=\operatorname{lcm}(m,n)$. If $k$ is a multiple of $L$, it is a multiple of $m$ and $n$, because $L$ is. Conversely, if $k$ is a multiple of $m$ and $n$, by the division algorithm, $k=qL+r$ with $0 \leq r<L$. Since $k$ and $qL$ are multiples of $m$ and $n$, so is their difference $r$, and since $L$ is the smallest natural number with that property, $r$ cannot be a natural number, so $r=0$. The second fact is that $\operatorname{lcm}(m,n)·\gcd(m,n)=mn$, which is proved in an exercise in [[Greatest Common Divisor]].

>[!general] Order of a pair
>>[!teorema] Theorem
>> Let $g \in G$ and $h \in H$ have finite order. Then $\mathrm{ord}((g,h))=\operatorname{lcm}(\mathrm{ord}(g),\mathrm{ord}(h))$.
>
>>[!demostracion] Proof
>> Let $m=\mathrm{ord}(g)$ and $n=\mathrm{ord}(h)$. By induction, since we operate coordinatewise, $(g,h)^k=(g^k,h^k)$ for all $k \in \mathbb{N}$. So $(g,h)^k=(e_G,e_H) \iff g^k=e_G$ and $h^k=e_H$. By **powers that give the identity** from [[Bijectivity of the Product and Order]], this happens if and only if $m \mid k$ and $n \mid k$, that is, if and only if $\operatorname{lcm}(m,n) \mid k$. The smallest natural number that satisfies this is $\operatorname{lcm}(m,n)$.

## The Klein group again

In $\mathbb{Z}_2 \times \mathbb{Z}_2$ there are four elements: $([0],[0])$, $([1],[0])$, $([0],[1])$ and $([1],[1])$. Each one added to itself gives $([0],[0])$, and the sum of two distinct non-identity elements is the third; for example, $([1],[0])+([0],[1])=([1],[1])$. That is exactly the table of the Klein group $V$ from [[Cayley Tables]], replacing $e,a,b,c$ by $([0],[0]),([1],[0]),([0],[1]),([1],[1])$. Therefore $\mathbb{Z}_2 \times \mathbb{Z}_2 \cong V$. Since $V$ is not cyclic, this shows that the product of two cyclic groups is not always cyclic. The next theorem says exactly when it is.

## When a product of cyclic groups is cyclic

>[!general] Product of cyclic groups
>>[!teorema] Theorem
>> Let $m,n \in \mathbb{N}$. Then $\mathbb{Z}_m \times \mathbb{Z}_n \cong \mathbb{Z}_{mn}$ if and only if $\gcd(m,n)=1$.
>
>>[!demostracion] Proof
>> The group $\mathbb{Z}_m \times \mathbb{Z}_n$ has $mn$ elements. By **finite cyclic groups** and the **classification of cyclic groups**, it is isomorphic to $\mathbb{Z}_{mn}$ if and only if it has an element of order $mn$.
>>
>> - _Direction $\Leftarrow$_: If $\gcd(m,n)=1$, by the **order of a pair**, $\mathrm{ord}(([1],[1]))=\operatorname{lcm}(m,n)=\frac{mn}{\gcd(m,n)}=mn$. So $\mathbb{Z}_m \times \mathbb{Z}_n \cong \mathbb{Z}_{mn}$.
>> - _Direction $\Rightarrow$_: Suppose that $d=\gcd(m,n)>1$. Let $([a],[b]) \in \mathbb{Z}_m \times \mathbb{Z}_n$. By the exercise in [[Additive Group of Integers mod n]], $m[a]=[0]$ and $n[b]=[0]$, so $\mathrm{ord}([a]) \mid m$ and $\mathrm{ord}([b]) \mid n$. Then $\operatorname{lcm}(m,n)$ is a multiple of both orders, and by the **order of a pair**, $\mathrm{ord}(([a],[b]))$ divides $\operatorname{lcm}(m,n)=\frac{mn}{d}<mn$. So no element has order $mn$, and $\mathbb{Z}_m \times \mathbb{Z}_n \not\cong \mathbb{Z}_{mn}$.

For example, $\mathbb{Z}_2 \times \mathbb{Z}_3 \cong \mathbb{Z}_6$, because $\gcd(2,3)=1$, while $\mathbb{Z}_2 \times \mathbb{Z}_2 \not\cong \mathbb{Z}_4$ and $\mathbb{Z}_2 \times \mathbb{Z}_4 \not\cong \mathbb{Z}_8$.

![[producto-directo-z2-por-z3.svg|The six pairs of Z2 times Z3 on a circle of colored nodes, joined by orange arrows that go through all six before returning to the pair of zeros|440]]

*In $\mathbb{Z}_2 \times \mathbb{Z}_3$, adding $([1],[1])$ over and over passes through all six elements before returning to $([0],[0])$. Since $([1],[1])$ has order $6$, the group is cyclic and isomorphic to $\mathbb{Z}_6$.*

Inside $G \times H$ there are copies of the two factors: $\{(g,e_H) \mid g \in G\}$, which behaves like $G$, and $\{(e_G,h) \mid h \in H\}$, which behaves like $H$. An element of one copy commutes with one of the other, and every pair can be written in a unique way as a product of one element from each: $(g,h)=(g,e_H)(e_G,h)$. In $\mathbb{Z}_6 \cong \mathbb{Z}_2 \times \mathbb{Z}_3$, those copies correspond to the subgroups $\langle [3] \rangle=\{[0],[3]\}$ and $\langle [2] \rangle=\{[0],[2],[4]\}$, and indeed every element of $\mathbb{Z}_6$ is, in a unique way, the sum of one from each. For example, $[1]=[3]+[4]$ and $[5]=[3]+[2]$. In [[Finite Abelian Groups]] we use this idea to recognize direct products inside an abelian group, and we prove that every finite abelian group is a product of cyclic groups like these. And in [[Chinese Remainder Theorem]] we will see that, when $\gcd(m,n)=1$, the isomorphism $\mathbb{Z}_{mn} \cong \mathbb{Z}_m \times \mathbb{Z}_n$ also respects multiplication.

## Exercises

>[!ejercicio] Exercise
> Find the order of each element of $\mathbb{Z}_2 \times \mathbb{Z}_4$ and explain why it is not isomorphic to $\mathbb{Z}_8$.
>>[!demostracion]- Solution
>> By the **order of a pair**, $\mathrm{ord}(([a],[b]))=\operatorname{lcm}(\mathrm{ord}([a]),\mathrm{ord}([b]))$. In $\mathbb{Z}_2$, $\mathrm{ord}([0])=1$ and $\mathrm{ord}([1])=2$. In $\mathbb{Z}_4$, $\mathrm{ord}([0])=1$, $\mathrm{ord}([2])=2$ and $\mathrm{ord}([1])=\mathrm{ord}([3])=4$. So:
>> - $([0],[0])$ has order $1$.
>> - $([1],[0])$, $([0],[2])$ and $([1],[2])$ have order $2$.
>> - $([0],[1])$, $([0],[3])$, $([1],[1])$ and $([1],[3])$ have order $4$.
>>
>> No element has order $8$, so the group is not cyclic, and it is not isomorphic to $\mathbb{Z}_8$.

>[!ejercicio] Exercise
> Let $N=\{(g,e_H) \mid g \in G\}$. Show that $N \trianglelefteq G \times H$ and that $(G \times H)/N \cong H$.
>>[!demostracion]- Solution
>> Let $p: G \times H \to H$ be the projection $p((g,h))=h$. It is a homomorphism, because $p((g_1,h_1)(g_2,h_2))=h_1*h_2=p((g_1,h_1))*p((g_2,h_2))$. It is surjective, because $h=p((e_G,h))$. Its kernel consists of the pairs whose second coordinate is $e_H$, that is, $N$. Since the kernel of a homomorphism is normal, $N \trianglelefteq G \times H$, and by the **first isomorphism theorem**, $(G \times H)/N \cong \mathrm{Im}\,p=H$.
