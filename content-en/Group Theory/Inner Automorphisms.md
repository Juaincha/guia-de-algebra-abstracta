---
description: "The automorphisms of a group, the inner ones, which are the conjugations, the isomorphism between the inner automorphisms and the quotient by the center, and the automorphism groups of S_3, D_4 and the Klein group."
---
An automorphism of a group is a way of renaming its elements without changing the multiplication table. In [[Semidirect Products]] we will use the automorphisms of $\mathbb{Z}_n$ to build new groups. In this article we see that every group comes with some built-in automorphisms, the conjugations, how many there are, and how that compares with all the automorphisms in three examples.

Throughout the article, $(G,·)$ is a group with identity $e$.

## Review

- An **automorphism** of $G$ is an isomorphism $G \to G$. The automorphisms of $G$ form a group under composition, $\mathrm{Aut}(G)$.
- The **center** $Z(G)$ is the set of elements that commute with everything, and it is a normal subgroup.
- The **first isomorphism theorem**, from [[First Isomorphism Theorem]]: if $\varphi:G \to G'$ is a homomorphism, $G/\ker\varphi \cong \mathrm{Im}\,\varphi$.

## Conjugation is an automorphism

>[!definicion] Definition
> For $a \in G$, **conjugation by $a$** is the function $c_a:G \to G$, $c_a(x)=a·x·a^{-1}$.

>[!general] Conjugation is an automorphism
>>[!teorema] Theorem
>> For every $a \in G$, $c_a$ is an automorphism of $G$, and $c_a \circ c_b=c_{a·b}$ for all $a,b \in G$.
>
>>[!demostracion] Proof
>> It is a homomorphism: $c_a(x·y)=a·x·y·a^{-1}=(a·x·a^{-1})·(a·y·a^{-1})=c_a(x)·c_a(y)$, inserting $a^{-1}·a=e$. Moreover,
>> $$
>> c_a(c_b(x))=a·(b·x·b^{-1})·a^{-1}=(a·b)·x·(a·b)^{-1}=c_{a·b}(x).
>> $$
>> In particular, $c_a \circ c_{a^{-1}}=c_e=\mathrm{id}$ and $c_{a^{-1}} \circ c_a=\mathrm{id}$, so $c_a$ is bijective, with inverse $c_{a^{-1}}$.

>[!definicion] Definition
> The automorphisms of the form $c_a$ are called **inner**, and they form the set $\mathrm{Inn}(G)=\{c_a : a \in G\}$.

For example, in $D_4$, conjugation by $r$ fixes the rotations, because they commute with $r$, and moves the reflections: using $s·r^{-1}=r·s$,

$$
c_r(s)=r·s·r^{-1}=r·r·s=r^2s.
$$

Geometrically, $c_r$ turns the square a quarter turn and looks at where the reflection axes end up: the axis of $s$ becomes that of $r^2s$. Different elements can give the same conjugation. For example, $c_{r^3}=c_r \circ c_{r^2}$, and $c_{r^2}$ is the identity because $r^2$ commutes with everything, so $c_{r^3}=c_r$.

Conjugation has already appeared several times: in the definition of normal subgroup, in [[Normal Subgroups and Quotient Groups]], which says that $a·N·a^{-1}=N$ for all $a$, and in the conjugacy classes of [[Class Equation and Center of a Group]]. What's new is to look at each $c_a$ as an object in its own right.

## How many inner automorphisms there are

In an abelian group, $c_a(x)=a·x·a^{-1}=x$ for all $a$, so all the conjugations are the identity. The following theorem says exactly how many there are.

>[!general] Inner automorphisms and the center
>>[!teorema] Theorem
>> The function $c:G \to \mathrm{Aut}(G)$, $a \mapsto c_a$, is a homomorphism with kernel $Z(G)$ and image $\mathrm{Inn}(G)$. Consequently, $\mathrm{Inn}(G)$ is a subgroup of $\mathrm{Aut}(G)$, and
>> $$
>> \mathrm{Inn}(G) \cong G/Z(G).
>> $$
>
>>[!demostracion] Proof
>> By **conjugation is an automorphism**, $c_{a·b}=c_a \circ c_b$, so $c$ is a homomorphism. Its kernel consists of the $a$ with $c_a=\mathrm{id}$, that is, with $a·x·a^{-1}=x$ for all $x$, which are the elements of $Z(G)$. Its image is $\mathrm{Inn}(G)$, which is therefore a subgroup. By the **first isomorphism theorem**, $G/Z(G) \cong \mathrm{Inn}(G)$.

>[!general] The inner automorphisms form a normal subgroup
>>[!teorema] Theorem
>> For every $\varphi \in \mathrm{Aut}(G)$ and $a \in G$, $\varphi \circ c_a \circ \varphi^{-1}=c_{\varphi(a)}$. In particular, $\mathrm{Inn}(G)$ is normal in $\mathrm{Aut}(G)$.
>
>>[!demostracion] Proof
>> For $x \in G$, since $\varphi$ is a homomorphism,
>> $$
>> \varphi\big(c_a(\varphi^{-1}(x))\big)=\varphi(a)·\varphi(\varphi^{-1}(x))·\varphi(a^{-1})=\varphi(a)·x·\varphi(a)^{-1}=c_{\varphi(a)}(x).
>> $$
>> So conjugating an inner automorphism by any automorphism gives another inner automorphism.

The quotient $\mathrm{Out}(G)=\mathrm{Aut}(G)/\mathrm{Inn}(G)$ is called the group of **outer automorphisms**. It measures how many automorphisms there are "in addition to" the conjugations.

## Three examples

**The Klein group.** Let $V=\{e,a,b,c\}$, where each element other than $e$ has order $2$ and the product of two different ones is the third. For example, $\mathbb{Z}_2 \times \mathbb{Z}_2$, with $a=(1,0)$, $b=(0,1)$ and $c=(1,1)$. Since $V$ is abelian, $\mathrm{Inn}(V)$ is trivial. But there are many automorphisms:

>[!general] The automorphisms of the Klein group
>>[!teorema] Theorem
>> $\mathrm{Aut}(V) \cong S_3$: each permutation of $\{a,b,c\}$, fixing $e$, is an automorphism, and there are no others.
>
>>[!demostracion] Proof
>> An automorphism fixes $e$ and takes elements of order $2$ to elements of order $2$, so it permutes $\{a,b,c\}$. Moreover, it is determined by that permutation, so $\mathrm{Aut}(V)$ is at most $S_3$. Conversely, let $\sigma$ be a permutation of $\{a,b,c\}$, extended by $\sigma(e)=e$. To see that it is a homomorphism, we have to check $\sigma(x·y)=\sigma(x)·\sigma(y)$. If $x$ or $y$ is $e$, or if $x=y$, it is immediate, because $x·x=e$ and $\sigma(x)·\sigma(x)=e$. If $x$ and $y$ are different and different from $e$, $x·y$ is the third one, $z$, and $\sigma(x),\sigma(y)$ are two different ones, whose product is the third, which is $\sigma(z)$, because $\sigma$ is bijective. Hence every permutation is an automorphism, and the composition of automorphisms is the composition of permutations.

![[grupos-automorfismos-klein.svg|The Klein group drawn with e at the center and a, b and c at the vertices of a triangle; an orange arrow takes c to a, as in a rotation of the three vertices, and a double-headed blue arrow swaps a and b leaving c fixed|420]]

*The automorphisms of $V$ are the symmetries of the triangle $a,b,c$: three rotations and three reflections, which form $S_3$.*

So the Klein group, which is abelian and very small, has a nonabelian automorphism group, and $\mathrm{Out}(V) \cong S_3$.

**The symmetric group $S_3$.** Its center is trivial, because no permutation other than the identity commutes with all of them. By **inner automorphisms and the center**, $\mathrm{Inn}(S_3) \cong S_3$, with $6$ elements. An automorphism takes the three transpositions, which are the elements of order $2$, to themselves, and since they generate $S_3$, it is determined by how it permutes them. So $|\mathrm{Aut}(S_3)| \leq 3!=6$, and since there are already $6$ inner ones, $\mathrm{Aut}(S_3)=\mathrm{Inn}(S_3) \cong S_3$: all the automorphisms of $S_3$ are conjugations.

**The dihedral group $D_4$.** Its center is $\{e,r^2\}$: the half-turn rotation commutes with everything, and the other elements don't. By **inner automorphisms and the center**, $\mathrm{Inn}(D_4) \cong D_4/\{e,r^2\}$, which has order $4$. That quotient is not cyclic, because the square of each element of $D_4$ is in $\{e,r^2\}$, so it is the Klein group. In this case there are outer automorphisms: the function that fixes $r$ and sends $s$ to $s·r$ is an automorphism that is not inner, as shown in the exercises.

## Exercises

>[!ejercicio] Exercise
> Prove that if $G/Z(G)$ is cyclic, then $\mathrm{Inn}(G)$ is trivial, and deduce the result **if G/Z(G) is cyclic, G is abelian** from [[Class Equation and Center of a Group]].
>>[!demostracion]- Solution
>> $\mathrm{Inn}(G) \cong G/Z(G)$ is cyclic, generated by some $c_g$. For $a,b \in G$, $c_a=c_g^m=c_{g^m}$ and $c_b=c_{g^k}$, so $a=g^m·z$ and $b=g^k·w$ with $z,w \in Z(G)$, because the kernel of $c$ is $Z(G)$. Then $a$ and $b$ commute, because $g^m$ and $g^k$ commute and $z,w$ commute with everything. Hence $G$ is abelian, $Z(G)=G$, and $\mathrm{Inn}(G) \cong G/G$ is trivial.

>[!ejercicio] Exercise
> Prove that the function $\varphi:D_4 \to D_4$ with $\varphi(r^k)=r^k$ and $\varphi(s·r^k)=s·r^{k+1}$ is an automorphism that is not inner.
>>[!demostracion]- Solution
>> We use that $s·r^a·s=r^{-a}$ and that $r^a·s=s·r^{-a}$. We have to check $\varphi(x·y)=\varphi(x)·\varphi(y)$ according to whether $x$ and $y$ are rotations or reflections:
>> - $x=r^a$, $y=r^b$: both sides are $r^{a+b}$.
>> - $x=r^a$, $y=s·r^b$: $x·y=s·r^{b-a}$, whose image is $s·r^{b-a+1}$, and $\varphi(x)·\varphi(y)=r^a·s·r^{b+1}=s·r^{b+1-a}$.
>> - $x=s·r^a$, $y=r^b$: $x·y=s·r^{a+b}$, whose image is $s·r^{a+b+1}$, the same as $\varphi(x)·\varphi(y)=s·r^{a+1}·r^b$.
>> - $x=s·r^a$, $y=s·r^b$: $x·y=r^{-a}·r^b=r^{b-a}$, which $\varphi$ leaves unchanged, and $\varphi(x)·\varphi(y)=s·r^{a+1}·s·r^{b+1}=r^{-a-1}·r^{b+1}=r^{b-a}$.
>>
>> Hence $\varphi$ is a homomorphism, and it is bijective because it fixes the rotations and permutes the reflections. It is not inner: a conjugation takes each element to one in its same conjugacy class, and in $D_4$ the classes of $s$ and of $s·r$ are different, $\{s,s·r^2\}$ and $\{s·r,s·r^3\}$. But $\varphi(s)=s·r$.

>[!ejercicio] Exercise
> Compute $|\mathrm{Inn}(G)|$ for $G=Q_8$, the quaternion group, given that $Z(Q_8)=\{\pm 1\}$.
>>[!demostracion]- Solution
>> By **inner automorphisms and the center**, $|\mathrm{Inn}(Q_8)|=|Q_8|/|Z(Q_8)|=8/2=4$. Since the square of each element of $Q_8$ is $\pm 1$, all the elements of the quotient have order at most $2$, so $\mathrm{Inn}(Q_8)$ is the Klein group.
