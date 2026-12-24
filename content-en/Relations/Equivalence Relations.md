---
description: "What an equivalence relation is (reflexive, symmetric and transitive), with equality, similarity of triangles and congruence modulo n as examples."
---
## Definition

>[!definicion] Equivalence relation
>An equivalence relation on a nonempty set $A$ is a binary relation $\sim$ that satisfies:
>1. For all $a \in A$, $a \sim a$. This property is known as **reflexivity**.
>2. For all $a,b \in A$, $a \sim b \implies b \sim a$. This property is known as **symmetry**.
>3. For all $a,b,c \in A$, $(a \sim b$ and $b \sim c) \implies a \sim c$. This property is known as **transitivity**.

![[relaciones-de-equivalencia-transitividad.svg|Three points a, b and c in a triangle: a is joined to b, b to c, and a dotted line joins a to c|360]]

*Transitivity: if $a \sim b$ and $b \sim c$, then also $a \sim c$ (dotted line).*

## Examples

An equivalence relation lets us say that two things are equivalent in certain contexts. The most obvious one is equality, since if $x=2$ then $x$ is equivalent to 2. Another example is similarity of triangles:

![[relaciones-de-equivalencia-triangulos-semejantes.svg|Three triangles of different size and orientation that have the same angles, marked with colored arcs, and a fourth one with different angles|600]]

*Three similar triangles and one that is **not**. Arcs of the same color mark equal angles.*

Even though the first three triangles are different, whether in orientation or in size, they have the same angles. Therefore, they are similar. The fourth one, on the other hand, is not. In this case, asking $X \sim \triangle ABC$ for a given triangle $\triangle ABC$ has infinitely many answers for $X$, and all of them are equivalent to $\triangle ABC$. One last example has to do with modular arithmetic: if $x \equiv 2 \pmod{3}$ then $x$ can be $\dots, -4, -1, 2, 5, 8, 11, \dots$. All three are equivalence relations, and we prove it below!

![[relaciones-de-equivalencia-modulo-3.svg|A number line on which minus 4, minus 1, 2, 5, 8 and 11 are highlighted, each one a jump of 3 from the previous one|640]]

*The integers $x$ with $x \equiv 2 \pmod{3}$ are separated by jumps of $3$.*

## Relations that are not equivalence relations

To understand a definition it helps to see what happens when each of its conditions fails. In $\mathbb{Z}$:
- **"$a \leq b$"** is reflexive and transitive, but not symmetric: $1 \leq 2$ but not $2 \leq 1$. Relations like this are the [[Order Relations]].
- **"$|a-b| \leq 1$"**, that is, "they are at distance at most $1$", is reflexive and symmetric, but not transitive: $0$ is close to $1$ and $1$ is close to $2$, but $0$ is not close to $2$. Relations like this are the [[Tolerance Relations]].
- **"$a<b$"** is not reflexive, because no number is less than itself.

It is the three conditions together that let us group the elements into blocks that don't mix, as we see in [[Partitions]].

## Proof of the examples

>[!general] Equality $=$
>
>>[!teorema] Theorem
>>Equality $=$ on $\mathbb{R}$ is an equivalence relation.
>
>>[!demostracion] Proof
>>Let $a,b,c \in \mathbb{R}$. By the defining properties of equality, we directly get $a= a$, $a=b \implies b=a$, and $(a=b$ and $b=c) \implies a=c$. There isn't much more work to do.


>[!general] Similarity of triangles $\sim$
>
>>[!teorema] Theorem
>>Similarity of triangles $\sim$ on the set of triangles in the plane is an equivalence relation.
>
>>[!demostracion] Proof
>>Let us define similarity of triangles by $\triangle ABC \sim \triangle A'B'C' \Longleftrightarrow \alpha = \alpha', \beta = \beta', \gamma = \gamma'$ as shown in the picture.
>>
>>![[relaciones-de-equivalencia-angulos-correspondientes.svg|Two similar triangles of different size, ABC and A'B'C', with each pair of corresponding angles marked in the same color|520]]
>>
>>*Corresponding angles of $\triangle ABC$ and $\triangle A'B'C'$.*
>>
>>1. Let $\triangle ABC$ be a triangle in the plane. Let $\alpha$ be the angle at $A$, $\beta$ the angle at $B$ and $\gamma$ the angle at $C$. By **reflexivity** of equality, $\alpha = \alpha, \beta = \beta, \gamma = \gamma$. Hence, by the definition of the relation, $\triangle ABC \sim \triangle ABC$.
>>
>>2. Let $\triangle ABC$, $\triangle DEF$ be triangles in the plane. Let $\alpha, \beta, \gamma$ be the angles at $A, B, C$ and $\delta, \varepsilon, \eta$ the angles at $D, E, F$, respectively. Suppose that $\triangle ABC \sim \triangle DEF$. Then by definition: $\alpha = \delta, \beta = \varepsilon, \gamma = \eta$. By **symmetry** of equality, which is justified because equality is an equivalence relation, we have: $\delta =\alpha, \varepsilon=\beta, \eta=\gamma$. Finally, again by definition we get $\triangle DEF \sim \triangle ABC$. Hence $\triangle ABC \sim \triangle DEF \implies \triangle DEF \sim \triangle ABC$.
>>
>>3. Let $\triangle ABC$, $\triangle DEF$, $\triangle GHI$ be triangles in the plane. Let $\alpha, \beta, \gamma$ be the angles at $A, B, C$; $\delta, \varepsilon, \eta$ the angles at $D, E, F$; and $\theta, \lambda, \iota$ the angles at $G, H, I$, respectively. Suppose that $\triangle ABC \sim \triangle DEF$ and $\triangle DEF \sim \triangle GHI$. Then by definition: $\alpha = \delta, \beta = \varepsilon, \gamma = \eta$, $\delta =\theta, \varepsilon=\lambda, \eta=\iota$. By **transitivity** of equality, which is justified because equality is an equivalence relation, we have: $(\alpha = \delta, \delta =\theta) \implies \alpha=\theta$, $(\beta = \varepsilon, \varepsilon=\lambda) \implies \beta=\lambda$, $(\gamma = \eta, \eta=\iota) \implies \gamma=\iota$. Hence we have $\alpha=\theta, \beta=\lambda$ and $\gamma=\iota$. By definition, $\triangle ABC \sim \triangle GHI$. Hence ($\triangle ABC \sim \triangle DEF$, $\triangle DEF \sim \triangle GHI$)$\implies \triangle ABC \sim \triangle GHI$.
>>
>>With all three conditions in place, similarity of triangles in the plane is an equivalence relation.

>[!general] Congruence modulo $n$ $\equiv \pmod{n}$
>
>>[!teorema] Theorem
>>Congruence modulo $n$, $\equiv \pmod{n}$, on $\mathbb{Z}$ is an equivalence relation.
>
>>[!demostracion] Proof
>>Let $n \in \mathbb{Z}$ be fixed. We define $a \equiv b \pmod{n} \iff$ there exists $k \in \mathbb{Z}$ such that $b-a=kn$. Then:
>>1. Let $a\in \mathbb{Z}$. Since $a-a=0=0 \cdot n$ and $0 \in \mathbb{Z}$, by definition $a \equiv a \pmod{n}$.
>>
>>2. Let $a,b\in \mathbb{Z}$. Suppose that $a \equiv b \pmod{n}$. Then there exists a $k \in \mathbb{Z}$ such that $b-a=kn$. Let $c=-k$. Since $k \in \mathbb{Z}$, $c \in \mathbb{Z}$. Substituting $k=-c$ in $b-a=kn$, we get $b-a=-cn$. Multiplying both sides by $-1$ we get $a-b=cn$, with $c \in \mathbb{Z}$. By definition, $b \equiv a \pmod{n}$. Hence $a \equiv b \pmod{n} \implies b \equiv a \pmod{n}$.
>>
>>3. Let $a,b,c\in \mathbb{Z}$. Suppose that $a \equiv b \pmod{n}$ and $b \equiv c \pmod{n}$. By definition, there exist $p,q \in \mathbb{Z}$ such that $b-a=pn$ and $c-b=qn$. Solving for $b$ in the first equation, we get $b=a+pn$. Substituting in the second equation, we get $c-a-pn=qn$. Adding $pn$ to both sides and factoring out $n$, we get $c-a=(p+q)n$. Let $k=p+q$. Since $p,q \in \mathbb{Z}$, $k \in \mathbb{Z}$. Substituting, we get $c-a=kn$. Hence by definition $a \equiv c \pmod{n}$. That is, ($a \equiv b \pmod{n}, b \equiv c \pmod{n}$) $\implies a \equiv c \pmod{n}$.
>>
>>With all three conditions in place, congruence modulo $n$ is an equivalence relation.

## Exercises

There are many other equivalence relations. Here are a few for you to prove on your own!

>[!ejercicio] Exercise
>Prove that parity is an equivalence relation. That is, if for all $a,b \in \mathbb{Z}$ we define $a \sim b \iff$ ($a$ is even and $b$ is even) or ($a$ is odd and $b$ is odd), then $\sim$ is an equivalence relation.

>[!ejercicio] Exercise
>Prove that the relation $\sim$ on $\mathbb{R}^2$, defined for every pair of points $P=(p_1,p_2)$, $Q=(q_1,q_2)$ by $P \sim Q \iff \sqrt{p_1^2+p_2^2}= \sqrt{q_1^2+q_2^2}$, is an equivalence relation. Hint: $P \sim Q$ means that $P$ and $Q$ are at the same distance from the origin.
