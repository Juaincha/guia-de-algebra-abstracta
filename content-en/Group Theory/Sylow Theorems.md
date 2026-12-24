---
description: "The three Sylow theorems, which guarantee subgroups whose order is the largest power of a prime dividing the order of the group, say that they are all conjugate and restrict how many there are, with applications to A_4 and to the groups of order 15."
---
The Sylow theorems are the most important partial converse of **Lagrange's theorem**. Lagrange says that the order of a subgroup divides the order of the group, and in [[Sign of a Permutation and the Alternating Group]] we saw that the converse is false. [[Cauchy's Theorem]] gives a converse for primes, and the Sylow theorems extend it to the largest power of a prime that divides the order of the group. They also say how many of those subgroups there are, which is often enough to know whether one of them is normal. Throughout the article, $(G,·)$ is a finite group with identity $e$, $p$ is a prime number and $|G|=p^k·m$, with $k \geq 0$ and $p$ not dividing $m$.

## Sylow subgroups

>[!definicion] Definition
> 1. A **$p$-subgroup** of $G$ is a subgroup of $G$ whose order is a power of $p$.
> 2. A **Sylow $p$-subgroup** of $G$ is a subgroup of order $p^k$, that is, of the largest power of $p$ that divides $|G|$.
>
> We denote by $\mathrm{Syl}_p(G)$ the set of Sylow $p$-subgroups of $G$, and by $n_p$ their number.

For example, $|A_4|=12=2^2·3$. Its Sylow $2$-subgroups are those of order $4$, and its Sylow $3$-subgroups are those of order $3$.

Before the theorems we need two tools. The first lets us lift a subgroup of a quotient to the original group.

>[!general] Subgroups of a quotient
>>[!teorema] Theorem
>> Let $N \trianglelefteq G$ and let $\overline{H} \leq G/N$. Let $H=\{g \in G \mid gN \in \overline{H}\}$. Then $H \leq G$ and $|H|=|\overline{H}|·|N|$.
>
>>[!demostracion] Proof
>> Since $eN$ is the identity of $G/N$ and $\overline{H}$ is a subgroup, $eN \in \overline{H}$, so $e \in H$. Let $g,h \in H$. Then $(g·h^{-1})N=gN·(hN)^{-1} \in \overline{H}$, because $\overline{H}$ is a subgroup, so $g·h^{-1} \in H$. By the **one-step test** from [[Subgroups]], $H \leq G$.
>>
>> Moreover, $H$ is the union of the cosets $gN$ that belong to $\overline{H}$, because $g \in H$ if and only if the coset containing $g$ is in $\overline{H}$. There are $|\overline{H}|$ of those cosets, they are disjoint and, by **all cosets have the same size**, each one has $|N|$ elements. Therefore $|H|=|\overline{H}|·|N|$.

The second is that conjugating a subgroup gives another subgroup of the same size.

>[!general] Conjugating a subgroup
>>[!teorema] Theorem
>> Let $H \leq G$ and $g \in G$. Then $gHg^{-1}=\{g·h·g^{-1} \mid h \in H\}$ is a subgroup of $G$ with $|gHg^{-1}|=|H|$.
>
>>[!demostracion] Proof
>> Let $c_g: G \to G$ be defined by $c_g(x)=g·x·g^{-1}$. It is a homomorphism, because $c_g(x·y)=g·x·y·g^{-1}=g·x·g^{-1}·g·y·g^{-1}=c_g(x)·c_g(y)$. It is injective, because $g·x·g^{-1}=g·y·g^{-1}$ implies $x=y$ by multiplying by $g^{-1}$ on the left and by $g$ on the right. Since $gHg^{-1}=c_g(H)$ is the image of $H$ under a homomorphism, by the same argument as in **the kernel and the image are subgroups** from [[Homomorphisms and Isomorphisms]], applied to $c_g$ restricted to $H$, it is a subgroup. Since $c_g$ is injective, $|gHg^{-1}|=|H|$.

In particular, if $P$ is a Sylow $p$-subgroup, all its conjugates $gPg^{-1}$ are too.

## First Sylow theorem: existence

>[!general] First Sylow Theorem
>>[!teorema] Theorem
>> $G$ has a Sylow $p$-subgroup. That is, there exists $P \leq G$ with $|P|=p^k$.
>
>>[!demostracion] Proof
>> We prove it by strong induction on $|G|$. If $k=0$, $\{e\}$ has order $p^0=1$, and there is nothing to prove. This covers the case $|G|=1$. Let $k \geq 1$, and suppose that the theorem holds for all groups of order less than $|G|$. We split into two cases.
>>
>> _Case 1: $p$ divides $|Z(G)|$._ By **Cauchy's theorem**, there exists $z \in Z(G)$ of order $p$. Let $N=\langle z \rangle$. Since $z$ commutes with everything, $g·z^i·g^{-1}=z^i$ for all $g \in G$ and $i \in \mathbb{Z}$, so $N \trianglelefteq G$. By **the quotient is a group**, $|G/N|=\frac{p^k·m}{p}=p^{k-1}·m<|G|$, and the largest power of $p$ that divides $|G/N|$ is $p^{k-1}$. By the induction hypothesis, there exists $\overline{H} \leq G/N$ with $|\overline{H}|=p^{k-1}$. By the **subgroups of a quotient**, there exists $H \leq G$ with $|H|=p^{k-1}·p=p^k$.
>>
>> _Case 2: $p$ does not divide $|Z(G)|$._ By the **class equation** from [[Class Equation and Center of a Group]], $|G|=|Z(G)|+\sum_{i=1}^{r} [G:C_G(x_i)]$. Since $p$ divides $|G|$ and does not divide $|Z(G)|$, it cannot divide all the $[G:C_G(x_i)]$. Let $C=C_G(x_i)$ with $p$ not dividing $[G:C]$. Since $[G:C]>1$, $|C|=\frac{|G|}{[G:C]}<|G|$. Moreover, $p^k·m=|G|=[G:C]·|C|$, and since $p$ does not divide $[G:C]$, by unique prime factorization, $p^k$ divides $|C|$. Since $|C|$ divides $|G|$, $p^k$ is the largest power of $p$ that divides $|C|$. By the induction hypothesis, there exists $P \leq C$ with $|P|=p^k$, and since $C \leq G$, also $P \leq G$.
>>
>> In both cases $G$ has a subgroup of order $p^k$. Therefore the theorem holds for every finite group.

## Second Sylow theorem: conjugation

For the second theorem we use an action on cosets. If $Q \leq G$ and $P \leq G$, $Q$ acts on the set of left cosets of $P$ by $q \star gP=(q·g)P$. It is well defined because if $gP=g'P$, then $g^{-1}·g' \in P$, and $(q·g)^{-1}·(q·g')=g^{-1}·g' \in P$, so $(q·g)P=(q·g')P$. The two conditions for an action hold because $e·g=g$ and by associativity.

>[!general] Second Sylow Theorem
>>[!teorema] Theorem
>> Let $P \in \mathrm{Syl}_p(G)$ and let $Q$ be a $p$-subgroup of $G$. Then there exists $g \in G$ with $Q \subseteq gPg^{-1}$. In particular, if $Q$ is also a Sylow $p$-subgroup, then $Q=gPg^{-1}$, that is, all the Sylow $p$-subgroups are conjugate.
>
>>[!demostracion] Proof
>> Let $X$ be the set of left cosets of $P$, and consider the action of $Q$ on $X$ on the left. By **Lagrange's theorem**, $|X|=[G:P]=\frac{p^k·m}{p^k}=m$, which is not a multiple of $p$. Since $Q$ is a $p$-group, by the **fixed points of a p-group**, the number of fixed points is congruent to $m$ modulo $p$, so it is not $0$. Let $gP$ be a fixed point.
>>
>> Then, for all $q \in Q$, $(q·g)P=gP$, that is, $g^{-1}·q·g \in P$, and so $q=g·(g^{-1}·q·g)·g^{-1} \in gPg^{-1}$. Therefore $Q \subseteq gPg^{-1}$.
>>
>> If moreover $|Q|=p^k$, by **conjugating a subgroup**, $|gPg^{-1}|=|P|=p^k=|Q|$. Since $Q \subseteq gPg^{-1}$ and both have the same number of elements, therefore $Q=gPg^{-1}$.

>[!general] A Sylow subgroup is normal if and only if it is the only one
>>[!teorema] Theorem
>> Let $P \in \mathrm{Syl}_p(G)$. Then $P \trianglelefteq G$ if and only if $n_p=1$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: If $P \trianglelefteq G$, then $gPg^{-1}=P$ for all $g \in G$. By the **second Sylow theorem**, every $Q \in \mathrm{Syl}_p(G)$ is of the form $gPg^{-1}=P$. Hence $n_p=1$.
>> - _Direction $\Leftarrow$_: If $n_p=1$, since each $gPg^{-1}$ is a Sylow $p$-subgroup by **conjugating a subgroup**, $gPg^{-1}=P$ for all $g \in G$. By the **normality criterion**, $P \trianglelefteq G$.

## Third Sylow theorem: how many there are

To count the Sylow subgroups we use that $G$ moves them around by conjugation, and we look at which elements leave one of them in place. Those elements form a subgroup that has a name of its own.

>[!definicion] Definition
> Let $H \leq G$. The **normalizer** of $H$ is $N_G(H)=\{g \in G \mid gHg^{-1}=H\}$.

$G$ acts by conjugation on the set $\mathrm{Syl}_p(G)$, with $g \star Q=gQg^{-1}$, by **conjugating a subgroup** and by the same computations as for the action by conjugation on $G$. The normalizer of $Q$ is its stabilizer, so, by **the stabilizer is a subgroup**, $N_G(Q) \leq G$. Moreover, $Q \subseteq N_G(Q)$, because $q·Q·q^{-1}=Q$ for all $q \in Q$, and by the definition, $Q \trianglelefteq N_G(Q)$.

>[!general] Third Sylow Theorem
>>[!teorema] Theorem
>> $n_p$ divides $m$ and $n_p \equiv 1 \pmod p$.
>
>>[!demostracion] Proof
>> By the **first Sylow theorem**, there exists $P \in \mathrm{Syl}_p(G)$.
>>
>> For the first part, consider the action of $G$ on $\mathrm{Syl}_p(G)$ by conjugation. By the **second Sylow theorem**, the orbit of $P$ is all of $\mathrm{Syl}_p(G)$, and by the **orbit-stabilizer theorem**, $n_p=[G:N_G(P)]$. Since $P \leq N_G(P)$, by **Lagrange's theorem**, $p^k$ divides $|N_G(P)|$. Hence $n_p=\frac{p^k·m}{|N_G(P)|}$ divides $\frac{p^k·m}{p^k}=m$.
>>
>> For the second part, we restrict the action to $P$, which acts by conjugation on $\mathrm{Syl}_p(G)$. $P$ is a fixed point, because $x·P·x^{-1}=P$ for all $x \in P$. Let $Q$ be another fixed point. Then $x·Q·x^{-1}=Q$ for all $x \in P$, that is, $P \subseteq N_G(Q)$. Let $N=N_G(Q)$. Since $|N|$ divides $|G|$ and $Q \leq N$ has order $p^k$, $P$ and $Q$ are Sylow $p$-subgroups of $N$. By the **second Sylow theorem** applied to $N$, there exists $n \in N$ with $P=n·Q·n^{-1}$, and since $n \in N_G(Q)$, $n·Q·n^{-1}=Q$. Hence $P=Q$, and the only fixed point is $P$. By the **fixed points of a p-group**, $n_p \equiv 1 \pmod p$.

## Applications

In summary, if $|G|=p^k·m$ with $p$ prime not dividing $m$:
1. There are subgroups of order $p^k$.
2. All of them are conjugate to each other. In particular, they are isomorphic, because the conjugation $c_g$ is an isomorphism from each one onto the other.
3. Their number $n_p$ is $[G:N_G(P)]$, divides $m$, and leaves remainder $1$ when divided by $p$.

The third part is the one used most in practice, because it confines $n_p$ to a short list of possibilities that depends only on $|G|$. When that list is $\{1\}$, the Sylow subgroup is normal without needing to know the group.

**The Sylow subgroups of $S_4$.** Since $|S_4|=24=2^3·3$, the third theorem says that $n_3$ divides $8$ and $n_3 \equiv 1 \pmod 3$, so $n_3 \in \{1,4\}$, and that $n_2$ divides $3$ and is odd, so $n_2 \in \{1,3\}$. The subgroups of order $3$ are generated by $3$-cycles. There are eight $3$-cycles and each subgroup of order $3$ contains two, so $n_3=4$. The Sylow $2$-subgroups have order $8$. One of them is the group of symmetries of a square with the vertices $1,2,3,4$ in that order:

$$
\{\mathrm{id},\ (1\,2\,3\,4),\ (1\,3)(2\,4),\ (1\,4\,3\,2),\ (1\,3),\ (2\,4),\ (1\,2)(3\,4),\ (1\,4)(2\,3)\},
$$

which is a copy of $D_4$: three rotations, two reflections across the diagonals and two across the axes through the midpoints of the sides. Placing the numbers on the square in another order gives other copies. Depending on which number ends up opposite $1$, there are three copies, which are distinct because they contain different $4$-cycles, like $(1\,2\,3\,4)$ and $(1\,3\,2\,4)$. Since $n_2 \in \{1,3\}$ and there are already three, $n_2=3$.

**The Sylow subgroups of $A_4$.** Since $|A_4|=4·3$, the third theorem says that $n_3$ divides $4$ and $n_3 \equiv 1 \pmod 3$, so $n_3 \in \{1,4\}$, and that $n_2$ divides $3$ and is odd, so $n_2 \in \{1,3\}$. The subgroups $\langle(123)\rangle$, $\langle(124)\rangle$, $\langle(134)\rangle$ and $\langle(234)\rangle$ are distinct and have order $3$, so $n_3=4$. On the other hand, a subgroup of order $4$ can only have elements of order $1$, $2$ or $4$. In $A_4$ there are no elements of order $4$, and those of order $2$ are the three products of two disjoint transpositions. Hence every subgroup of order $4$ is contained in $V=\{\mathrm{id},(12)(34),(13)(24),(14)(23)\}$, which has $4$ elements, so it is $V$. Therefore $n_2=1$, and $V \trianglelefteq A_4$.

![[sylow-subgrupos-a4.svg|Subgroup diagram of A4: A4 at the top, the identity at the bottom; on the left V in orange above three blue subgroups of order 2, and on the right four green subgroups of order 3|680]]

*The subgroups of $A_4$ ordered by inclusion. $V$, in orange, is the only Sylow $2$-subgroup, and the four green subgroups are the Sylow $3$-subgroups, one for each vertex of the tetrahedron. There is no subgroup between those of order $3$ and $A_4$, which shows once again that $A_4$ has no subgroups of order $6$.*

For the next application we need a lemma about normal subgroups that share only the identity.

>[!general] Disjoint normal subgroups commute
>>[!teorema] Theorem
>> Let $H,K \trianglelefteq G$ with $H \cap K=\{e\}$. Then $h·k=k·h$ for all $h \in H$ and $k \in K$.
>
>>[!demostracion] Proof
>> Let $h \in H$ and $k \in K$, and let $c=h·k·h^{-1}·k^{-1}$. Since $K$ is normal, $h·k·h^{-1} \in K$, and by closure, $c=(h·k·h^{-1})·k^{-1} \in K$. Since $H$ is normal, $k·h^{-1}·k^{-1} \in H$, and by closure, $c=h·(k·h^{-1}·k^{-1}) \in H$. Hence $c \in H \cap K=\{e\}$, so $h·k·h^{-1}·k^{-1}=e$. Multiplying by $k·h$ on the right, therefore $h·k=k·h$.

>[!general] Groups of order 15 are cyclic
>>[!teorema] Theorem
>> If $|G|=15$, then $G \cong \mathbb{Z}_{15}$.
>
>>[!demostracion] Proof
>> Since $15=3·5$, by the **third Sylow theorem**, $n_3$ divides $5$ and $n_3 \equiv 1 \pmod 3$, so $n_3=1$, because $5 \not\equiv 1 \pmod 3$. Likewise, $n_5$ divides $3$ and $n_5 \equiv 1 \pmod 5$, so $n_5=1$. Let $P$ and $Q$ be the Sylow $3$-subgroup and the Sylow $5$-subgroup. Since **a Sylow subgroup is normal if and only if it is the only one**, $P,Q \trianglelefteq G$. By **Lagrange's theorem**, the order of $P \cap Q$ divides $3$ and $5$, so $P \cap Q=\{e\}$.
>>
>> Let $\varphi: P \times Q \to G$ be defined by $\varphi(x,y)=x·y$. Since **disjoint normal subgroups commute**, $\varphi((x,y)·(x',y'))=x·x'·y·y'=x·y·x'·y'=\varphi(x,y)·\varphi(x',y')$, so $\varphi$ is a homomorphism. If $x·y=e$, then $x=y^{-1} \in P \cap Q$, so $x=y=e$, and by **injectivity and kernel**, $\varphi$ is injective. Since $|P \times Q|=15=|G|$, $\varphi$ is also surjective, and $G \cong P \times Q$.
>>
>> By **groups of prime order**, $P \cong \mathbb{Z}_3$ and $Q \cong \mathbb{Z}_5$, so $G \cong \mathbb{Z}_3 \times \mathbb{Z}_5$. Since $\gcd(3,5)=1$, by the **product of cyclic groups** from [[Direct Product of Groups]], therefore $G \cong \mathbb{Z}_{15}$.

That is, up to isomorphism, there is only one group of order $15$. The same argument works for any order $p·q$ with $p<q$ primes and $q \not\equiv 1 \pmod p$, such as $33=3·11$ or $35=5·7$. In [[Simple Groups]] we will use these same computations to rule out that a group of a certain order is simple, and in [[Groups of Small Order]] we will list all the groups of order up to $10$.

## Exercises

>[!ejercicio] Exercise
> Prove that every group of order $20$ has a normal subgroup of order $5$.
>>[!demostracion]- Solution
>> Since $20=2^2·5$, by the **third Sylow theorem**, $n_5$ divides $4$ and $n_5 \equiv 1 \pmod 5$. The divisors of $4$ are $1$, $2$ and $4$, and of these only $1$ is congruent to $1$ modulo $5$. Hence $n_5=1$, and since **a Sylow subgroup is normal if and only if it is the only one**, the Sylow $5$-subgroup, which has order $5$, is normal.

>[!ejercicio] Exercise
> Let $G$ be a group of order $12$. Prove that $n_3=1$ or $n_2=1$, that is, that $G$ has a normal Sylow subgroup.
>>[!demostracion]- Solution
>> By the **third Sylow theorem**, $n_3 \in \{1,4\}$. If $n_3=1$, we are done. Suppose that $n_3=4$. Two distinct Sylow $3$-subgroups have order $3$, so, by **Lagrange's theorem**, their intersection has order $1$ or $3$, and since they are distinct, it is $\{e\}$. Each one has $2$ elements of order $3$, and by the above it doesn't share them with another. Hence $G$ has $4·2=8$ elements of order $3$. That leaves $12-8=4$ elements that don't have order $3$. A Sylow $2$-subgroup has $4$ elements and none of them has order $3$, because their orders divide $4$. Hence every Sylow $2$-subgroup is made up of exactly those $4$ elements, so there is only one and $n_2=1$.

>[!ejercicio] Exercise
> Find the Sylow $3$-subgroups of $S_3$ and its Sylow $2$-subgroups, and verify the third Sylow theorem.
>>[!demostracion]- Solution
>> Since $|S_3|=6=2·3$, the Sylow $3$-subgroups have order $3$ and the Sylow $2$-subgroups have order $2$. The only elements of order $3$ are $(123)$ and $(132)$, which generate the same subgroup $A_3=\{\mathrm{id},(123),(132)\}$, so $n_3=1$, which divides $2$ and is congruent to $1$ modulo $3$. The subgroups of order $2$ are $\langle(12)\rangle$, $\langle(13)\rangle$ and $\langle(23)\rangle$, so $n_2=3$, which divides $3$ and is odd. Since $n_3=1$, $A_3 \trianglelefteq S_3$, which we already knew because it has index $2$. Since $n_2=3$, no Sylow $2$-subgroup is normal.
