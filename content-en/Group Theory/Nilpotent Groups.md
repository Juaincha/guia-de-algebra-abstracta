---
description: "Nilpotent groups, defined by the upper central series, which is obtained by taking out the center again and again: p-groups and products of p-groups are nilpotent, every nilpotent group is solvable, and S_3 shows that the converse is false."
---
Abelian groups are the easiest to understand. [[Solvable Groups]] are built from abelian pieces, but glued together in any way at all. In between are the nilpotent groups: those that become abelian "in layers," by taking out the center again and again. They are exactly the groups that resemble $p$-groups.

## The upper central series

Recall from [[Class Equation and Center of a Group]] that the center $Z(G)$ consists of the elements that commute with everything, and that it is a normal subgroup. The idea is to take the quotient by the center and look at the center of the quotient.

>[!definicion] Definition
> The **upper central series** of $G$ is the chain $Z_0 \subseteq Z_1 \subseteq Z_2 \subseteq \cdots$ defined by $Z_0=\{e\}$ and, for each $i$,
> $$
> Z_{i+1}=\{g \in G \mid gZ_i \in Z(G/Z_i)\}.
> $$
> That is, $Z_{i+1}/Z_i$ is the center of $G/Z_i$. The group $G$ is **nilpotent** if $Z_c=G$ for some $c$.

In particular, $Z_1=Z(G)$. Each $Z_i$ is normal in $G$, by induction: $Z_{i+1}$ is the preimage of the center of $G/Z_i$, which is normal, under the projection $G \to G/Z_i$.

To understand which elements are in $Z_{i+1}$, note that $gZ_i$ commutes with $xZ_i$ if and only if $gxZ_i=xgZ_i$, that is, if $gx=xg·z$ for some $z \in Z_i$. So $Z_{i+1}$ consists of the $g$ that commute with all the elements of $G$ **up to an error that lies in $Z_i$**. The center $Z_1$ consists of those that commute with everything with no error; $Z_2$ of those that commute with everything up to a central error, and so on. For example, in $D_4$, with $Z_1=\{e,r^2\}$, the rotation $r$ does not commute with $s$, but

$$
r·s=s·r^{-1}=(s·r)·r^2,
$$

and the error $r^2$ is in $Z_1$. In $D_4$ the same happens with any pair of elements, because $D_4/Z_1$ has order $4$ and is abelian, and that is why $Z_2=D_4$.

**Examples.**
- An abelian group is nilpotent with $c=1$, because $Z_1=Z(G)=G$.
- In $D_4$, the center is $\{e,r^2\}$, and the quotient $D_4/\{e,r^2\}$ has order $4$, so it is abelian and its center is everything. Hence $Z_2=D_4$, and $D_4$ is nilpotent.
- In $S_3$, the center is $\{e\}$, so $Z_1=Z_0$, and the series stays at $\{e\}$ forever. Hence $S_3$ is not nilpotent.

![[estructura-serie-central-d4.svg|A column with D4 at the top, the center of D4 made up of e and r squared in the middle, and the identity at the bottom; next to the first segment, D4 over its center isomorphic to Z2 times Z2, and next to the second, the center isomorphic to Z2|380]]

*The upper central series of $D_4$ reaches the whole group in two steps. Next to each segment is the quotient, and both are abelian.*

## p-groups

>[!general] p-groups are nilpotent
>>[!teorema] Theorem
>> Every group of order $p^k$, with $p$ prime, is nilpotent.
>
>>[!demostracion] Proof
>> As long as $Z_i \neq G$, the quotient $G/Z_i$ is a nontrivial $p$-group, and by [[Class Equation and Center of a Group]] its center is nontrivial. Hence $Z_{i+1}/Z_i \neq \{e\}$, that is, $Z_{i+1}$ is strictly larger than $Z_i$. Since $G$ is finite, the chain can't grow forever, and it reaches $G$.

>[!general] Products of nilpotent groups
>>[!teorema] Theorem
>> If $G$ and $H$ are nilpotent, so is $G \times H$. In particular, every direct product of $p$-groups, even for different primes, is nilpotent.
>
>>[!demostracion] Proof
>> The center of $G \times H$ is $Z(G) \times Z(H)$, because $(g,h)$ commutes with everything if and only if $g$ commutes with all of $G$ and $h$ with all of $H$. Applying this to the quotients, by induction we get $Z_i(G \times H)=Z_i(G) \times Z_i(H)$, using that $(G \times H)/(A \times B) \cong G/A \times H/B$. If $Z_c(G)=G$ and $Z_d(H)=H$, with $m$ the larger of $c$ and $d$, we have $Z_m(G \times H)=G \times H$.

A theorem that we don't prove here says that the converse holds: **a finite group is nilpotent if and only if it is the direct product of its Sylow subgroups**. So the finite nilpotent groups are exactly those built from $p$-groups without gluing them together in any twisted way.

## Nilpotent implies solvable

>[!general] Every nilpotent group is solvable
>>[!teorema] Theorem
>> Every nilpotent group is solvable.
>
>>[!demostracion] Proof
>> If $Z_c=G$, the chain $\{e\}=Z_0 \trianglelefteq Z_1 \trianglelefteq \cdots \trianglelefteq Z_c=G$ has each $Z_i$ normal in $G$, and therefore in $Z_{i+1}$, and its quotients $Z_{i+1}/Z_i=Z(G/Z_i)$ are abelian, since they are centers. That is the definition of solvable.

The converse is false: $S_3$ is solvable, with the chain $\{e\} \trianglelefteq A_3 \trianglelefteq S_3$ with quotients $\mathbb{Z}_3$ and $\mathbb{Z}_2$, but it is not nilpotent. Among the groups of order $12$ in [[Groups of Order 12]], all are solvable, but only the two abelian ones are nilpotent.

## Exercises

>[!ejercicio] Exercise
> Compute the upper central series of $Q_8$, the quaternion group from [[Groups of Small Order]].
>>[!demostracion]- Solution
>> The center of $Q_8$ is $\{\pm\mathbf{1}\}$. The quotient has order $4$, so it is abelian, and $Z_2=Q_8$. As in $D_4$, the series is $\{\mathbf{1}\} \subseteq \{\pm\mathbf{1}\} \subseteq Q_8$. It also follows from the fact that $Q_8$ is a $2$-group.

>[!ejercicio] Exercise
> Prove that every nilpotent group $G \neq \{e\}$ has a nontrivial center.
>>[!demostracion]- Solution
>> If $Z(G)=\{e\}$, then $Z_1=Z_0$, and by definition $Z_2$ depends only on $Z_1$, so $Z_2=Z_1=\{e\}$, and so on forever. We never reach $G \neq \{e\}$, so $G$ would not be nilpotent.

>[!ejercicio] Exercise
> Prove that $D_6$, of order $12$, is not nilpotent.
>>[!demostracion]- Solution
>> The center of $D_6$ is $\{e,r^3\}$, because $r^3$ is the only nontrivial rotation that commutes with the reflections, $sr^3s^{-1}=r^{-3}=r^3$, and no reflection commutes with $r$. The quotient $D_6/\{e,r^3\}$ has order $6$ and is generated by the classes of $r$, of order $3$, and of $s$, which don't commute, so it is isomorphic to $S_3$, whose center is trivial. Hence $Z_2=Z_1 \neq D_6$, and the series stops.
