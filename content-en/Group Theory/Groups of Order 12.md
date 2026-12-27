---
description: "The classification of the five groups of order 12: the abelian groups Z_12 and Z_6×Z_2, and the nonabelian groups A_4, D_6 and the semidirect product Z_3⋊Z_4, using the Sylow theorems and semidirect products."
---
In [[Groups of Small Order]] we classified the groups of order $1$ to $10$. Order $11$ is prime, so the next interesting case is $12=2^2·3$. We already know several groups of order $12$: $\mathbb{Z}_{12}$, $\mathbb{Z}_6 \times \mathbb{Z}_2$, the alternating group $A_4$ and the dihedral group $D_6$. The theorem in this article says that there is exactly one more, and that these five are all of them.

## The statement

>[!general] Groups of order 12
>>[!teorema] Theorem
>> Every group of order $12$ is isomorphic to exactly one of
>> $$
>> \mathbb{Z}_{12}, \qquad \mathbb{Z}_6 \times \mathbb{Z}_2, \qquad A_4, \qquad D_6, \qquad \mathbb{Z}_3 \rtimes \mathbb{Z}_4,
>> $$
>> where in the last one the generator of $\mathbb{Z}_4$ acts on $\mathbb{Z}_3$ as $k \mapsto -k$.

The proof splits into two cases according to how many Sylow $3$-subgroups $G$ has. By the [[Sylow Theorems]], that number $n_3$ divides $4$ and is $\equiv 1 \pmod 3$, so $n_3 \in \{1,4\}$.

## The case with four Sylow 3-subgroups

>[!general] The case n₃=4
>>[!teorema] Theorem
>> If $|G|=12$ and $n_3=4$, then $G \cong A_4$.
>
>>[!demostracion] Proof
>> $G$ acts by conjugation on the set of its four Sylow $3$-subgroups $P_1,\dots,P_4$, because conjugating a Sylow $3$-subgroup gives another one. So each $g \in G$ permutes the four subgroups, and $\psi(g)$ is the permutation of $\{1,2,3,4\}$ that sends $i$ to $j$ when $gP_ig^{-1}=P_j$. Since conjugating by $gh$ is conjugating by $h$ and then by $g$, $\psi$ is a homomorphism $G \to S_4$, as in [[Group Actions and the Orbit-Stabilizer Theorem]]. An element is in the kernel if it fixes each $P_i$ under conjugation, that is, if it is in each normalizer $N_G(P_i)=\{g \mid gP_ig^{-1}=P_i\}$. By the orbit-stabilizer theorem, $|N_G(P_i)|=12/4=3$, and since $P_i \subseteq N_G(P_i)$, $N_G(P_i)=P_i$. Hence the kernel is in $P_1 \cap P_2=\{e\}$, and $\psi$ is injective: $G$ is isomorphic to a subgroup $H$ of $S_4$ of order $12$.
>>
>> It remains to see that $H=A_4$. Since $H$ has index $2$ in $S_4$, the quotient $S_4/H$ has order $2$, so $g^2 \in H$ for all $g$. Every $3$-cycle $c$ satisfies $c=c^4=(c^2)^2$, so it is in $H$. Then $H \cap A_4$ contains the eight $3$-cycles and the identity, so it has at least $9$ elements. Since it is a subgroup of $H$, its order divides $12$, and it must be $12$: $H=A_4$.

## The case with one Sylow 3-subgroup

If $n_3=1$, the Sylow $3$-subgroup $P \cong \mathbb{Z}_3$ is normal. Let $Q$ be a Sylow $2$-subgroup, of order $4$, so $Q \cong \mathbb{Z}_4$ or $Q \cong \mathbb{Z}_2 \times \mathbb{Z}_2$. Since $|P \cap Q|$ divides $3$ and $4$, $P \cap Q=\{e\}$, and $|PQ|=12$. Hence $G \cong \mathbb{Z}_3 \rtimes_\varphi Q$, with $\varphi: Q \to \mathrm{Aut}(\mathbb{Z}_3) \cong \mathbb{Z}_2$, by [[Semidirect Products]]. It's enough to go through the possible homomorphisms.

**If $Q \cong \mathbb{Z}_4$.** A homomorphism $\mathbb{Z}_4 \to \mathbb{Z}_2$ is determined by the image of $1$, so there are two:
- The trivial one gives $\mathbb{Z}_3 \times \mathbb{Z}_4 \cong \mathbb{Z}_{12}$.
- The one that sends $1$ to $k \mapsto -k$ gives $\mathbb{Z}_3 \rtimes \mathbb{Z}_4$, which is not abelian.

**If $Q \cong \mathbb{Z}_2 \times \mathbb{Z}_2$.** The trivial one gives $\mathbb{Z}_3 \times \mathbb{Z}_2 \times \mathbb{Z}_2 \cong \mathbb{Z}_6 \times \mathbb{Z}_2$. A nontrivial one has as its kernel one of the three subgroups of order $2$ of $Q$, and there is one for each. But any permutation of the three nonzero elements of $\mathbb{Z}_2 \times \mathbb{Z}_2$ is an automorphism, because the sum of two different ones is always the third. So two nontrivial homomorphisms are obtained from each other by composing with an automorphism of $Q$, and by **changing the action by an automorphism**, from [[Groups of Order pq]], they give isomorphic groups. A single group remains, which is $D_6$: in $D_6$, the subgroup $\langle r^2 \rangle \cong \mathbb{Z}_3$ is normal, $\{e,r^3,s,r^3s\} \cong \mathbb{Z}_2 \times \mathbb{Z}_2$ complements it, and $s$ acts by inverting $r^2$.

![[grupos-orden-12-arbol.svg|A tree that starts from a group of order 12 and splits according to whether there are four Sylow 3-subgroups or one; the first branch ends at A4 and the second splits according to the Sylow 2-subgroup and according to whether the action is trivial, ending at Z12, Z3 semidirect Z4, Z6 times Z2 and D6|680]]

*The path of the proof. Each branch ends at one of the five groups: the green ones are abelian, because they come from the trivial action, and the orange ones are not.*

## They are different

The five groups are not isomorphic to each other:
- $\mathbb{Z}_{12}$ and $\mathbb{Z}_6 \times \mathbb{Z}_2$ are abelian, and only the first has an element of order $12$.
- $A_4$ has four Sylow $3$-subgroups, and the other two nonabelian groups have one.
- $\mathbb{Z}_3 \rtimes \mathbb{Z}_4$ has elements of order $4$, the generator of $\mathbb{Z}_4$, and $D_6$ doesn't, because its rotations have order $1$, $2$, $3$ or $6$ and its reflections have order $2$.

One way to have the five groups in view is to count how many elements of each order each one has. Since an isomorphism preserves the order of elements, two groups with different rows are not isomorphic.

| Group | order $1$ | order $2$ | order $3$ | order $4$ | order $6$ | order $12$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| $\mathbb{Z}_{12}$ | $1$ | $1$ | $2$ | $2$ | $2$ | $4$ |
| $\mathbb{Z}_6 \times \mathbb{Z}_2$ | $1$ | $3$ | $2$ | $0$ | $6$ | $0$ |
| $A_4$ | $1$ | $3$ | $8$ | $0$ | $0$ | $0$ |
| $D_6$ | $1$ | $7$ | $2$ | $0$ | $2$ | $0$ |
| $\mathbb{Z}_3 \rtimes \mathbb{Z}_4$ | $1$ | $1$ | $2$ | $6$ | $2$ | $0$ |

In $\mathbb{Z}_3 \rtimes \mathbb{Z}_4$, with $a=(1,0)$ and $b=(0,1)$, the elements are the $a^ib^j$ with $0 \leq i<3$ and $0 \leq j<4$, and $bab^{-1}=a^{-1}$. The six with $j$ odd have order $4$: their square is $a^ib^j·a^ib^j=a^i·a^{-i}·b^{2j}=b^2$, which has order $2$. The only element of order $2$ is $b^2$, and those of order $6$ are $ab^2$ and $a^2b^2$.

## Exercises

>[!ejercicio] Exercise
> Prove that $A_4$ has no subgroup of order $6$, even though $6$ divides $12$.
>>[!demostracion]- Solution
>> A subgroup $H$ of order $6$ would have index $2$, so, as in the proof of the case $n_3=4$, it would contain the square of every element of $A_4$, and in particular the eight $3$-cycles. But $8>6$. This is the classic example showing that the converse of Lagrange's theorem is false.

>[!ejercicio] Exercise
> In $\mathbb{Z}_3 \rtimes \mathbb{Z}_4$, let $a=(1,0)$ and $b=(0,1)$. Compute the order of $b^2$ and prove that $b^2$ commutes with $a$.
>>[!demostracion]- Solution
>> $b$ has order $4$, so $b^2$ has order $2$. The action of $b^2$ is that of $b$ applied twice, $k \mapsto -(-k)=k$, which is the identity. Hence $b^2ab^{-2}=a$, that is, $b^2$ commutes with $a$. In fact $b^2$ is in the center of the group.

>[!ejercicio] Exercise
> Which of the five groups of order $12$ is the rotation group of the regular tetrahedron?
>>[!demostracion]- Solution
>> The rotations of the tetrahedron include eight rotations of order $3$, about the axes passing through a vertex, as in the figure in [[Group Theory/index|Group Theory]]. Each axis gives a subgroup of order $3$, and there are four axes, so there are four Sylow $3$-subgroups. By the case $n_3=4$, it is $A_4$.
