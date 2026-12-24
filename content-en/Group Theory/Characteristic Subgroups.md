---
description: "Characteristic subgroups, which no automorphism moves, why every characteristic subgroup is normal but not the other way around, the example of D_4 where a normal subgroup of a normal subgroup is not normal, and why a characteristic subgroup of a normal subgroup is."
---
A normal subgroup is one that conjugations don't move. In [[Inner Automorphisms]] we saw that conjugations are only some of the automorphisms of a group. If we require that **no** automorphism move the subgroup, we get a stronger condition, that of being characteristic. In this article we look at that condition, its examples, and why it fixes a problem with normal subgroups: that a normal subgroup inside a normal subgroup may fail to be normal.

Throughout the article, $(G,·)$ is a group with identity $e$.

## Review

- $N \leq G$ is **normal**, written $N \trianglelefteq G$, if $a·N·a^{-1}=N$ for all $a \in G$. By the **normality criterion** from [[Normal Subgroups and Quotient Groups]], $a·N·a^{-1} \subseteq N$ is enough.
- **Conjugation** by $a$ is the automorphism $c_a(x)=a·x·a^{-1}$. So $N$ is normal if and only if $c_a(N)=N$ for all $a$.
- $\mathrm{Aut}(G)$ is the group of all automorphisms of $G$.

## The definition

>[!definicion] Definition
> $H \leq G$ is **characteristic** in $G$ if $\varphi(H)=H$ for all $\varphi \in \mathrm{Aut}(G)$.

As in the normal case, $\varphi(H) \subseteq H$ for all $\varphi$ is enough: applying that to $\varphi^{-1}$, which is also an automorphism, gives $\varphi^{-1}(H) \subseteq H$, that is, $H \subseteq \varphi(H)$.

>[!general] Every characteristic subgroup is normal
>>[!teorema] Theorem
>> If $H$ is characteristic in $G$, then $H \trianglelefteq G$.
>
>>[!demostracion] Proof
>> Each conjugation $c_a$ is an automorphism, so $a·H·a^{-1}=c_a(H)=H$.

The converse is false. In the Klein group $V=\{e,a,b,c\}$, which is abelian, every subgroup is normal, in particular $\{e,a\}$. But in [[Inner Automorphisms]] we saw that every permutation of $\{a,b,c\}$ is an automorphism, and the one that swaps $a$ with $b$ takes $\{e,a\}$ to $\{e,b\}$. So $\{e,a\}$ is normal and not characteristic.

## Examples of characteristic subgroups

>[!general] Examples of characteristic subgroups
>>[!teorema] Theorem
>> 1. $\{e\}$ and $G$ are characteristic in $G$.
>> 2. The center $Z(G)$ is characteristic in $G$.
>> 3. If $H$ is the only subgroup of $G$ of its order, then $H$ is characteristic.
>
>>[!demostracion] Proof
>> 1. An automorphism sends $e$ to $e$ and is surjective.
>> 2. Let $z \in Z(G)$ and $\varphi \in \mathrm{Aut}(G)$. For $y \in G$, write $y=\varphi(x)$, which we can do because $\varphi$ is surjective. Then $\varphi(z)·y=\varphi(z·x)=\varphi(x·z)=y·\varphi(z)$, so $\varphi(z) \in Z(G)$.
>> 3. An automorphism $\varphi$ is bijective, so $\varphi(H)$ is a subgroup of the same order as $H$. By uniqueness, $\varphi(H)=H$.

The third point gives many examples:
- In a cyclic group, there is a unique subgroup of each order that divides the order of the group, by [[Cyclic Groups]], so **all** the subgroups of a cyclic group are characteristic.
- If a Sylow $p$-subgroup $P$ is normal, it is the only one, by **a Sylow subgroup is normal if and only if it is the only one** from [[Sylow Theorems]], and so it is characteristic.
- In $S_3$, the subgroup $A_3=\{\mathrm{id},(123),(132)\}$ is the only one of order $3$, so it is characteristic.

## Normal in normal is not normal

Being normal is not transitive: it can happen that $K \trianglelefteq H$ and $H \trianglelefteq G$, but $K$ is not normal in $G$. The smallest example is in $D_4$, the symmetry group of the square from [[Dihedral Group]], with the rotation $r$ and the reflection $s$, which satisfy $s·r·s=r^{-1}$.

Let $H=\{e,r^2,s,s·r^2\}$ and $K=\{e,s\}$.
- $H \trianglelefteq D_4$, because it has index $2$, by **subgroups of index 2 are normal**.
- $K \trianglelefteq H$, because $H$ is abelian, since $r^2$ commutes with everything.
- $K$ is not normal in $D_4$: from $s·r·s=r^{-1}$ we get $r·s=s·r^{-1}$, and
$$
r·s·r^{-1}=s·r^{-1}·r^{-1}=s·r^{-2}=s·r^2 \notin K.
$$

![[grupos-normal-de-normal.svg|A square with its two diagonals and its two axes; the vertical axis, which is the reflection s, is highlighted, and a curved arrow representing the rotation r takes it to the horizontal axis, which is the reflection s times r squared|420]]

*Conjugating by the quarter-turn rotation takes the axis of the reflection $s$ to the axis of $s·r^2$. Inside $H$ there is no element that makes that turn, and that is why $K$ is normal in $H$ but not in $D_4$.*

What happens is that conjugating by $r$ is an automorphism of $H$, because $H$ is normal, but it is not a conjugation **of** $H$: $r$ is not in $H$. Since $K$ is not characteristic in $H$, that automorphism can move it.

## Characteristic in normal is normal

That suggests the fix: require $K$ to be characteristic in $H$.

>[!general] Characteristic in normal is normal
>>[!teorema] Theorem
>> If $K$ is characteristic in $H$ and $H \trianglelefteq G$, then $K \trianglelefteq G$. If moreover $H$ is characteristic in $G$, then $K$ is characteristic in $G$.
>
>>[!demostracion] Proof
>> Let $a \in G$. Since $H$ is normal, $c_a(H)=H$, so $c_a$ restricted to $H$ is an isomorphism $H \to H$, that is, an automorphism of $H$. Since $K$ is characteristic in $H$, $c_a(K)=K$. Hence $K \trianglelefteq G$.
>>
>> If $H$ is characteristic, for every $\varphi \in \mathrm{Aut}(G)$ we have $\varphi(H)=H$, and the restriction of $\varphi$ to $H$ is an automorphism of $H$. By the same argument, $\varphi(K)=K$.

**Application.** If $N \trianglelefteq G$ is cyclic, every subgroup of $N$ is normal in $G$, because it is characteristic in $N$. For example, in $D_n$, the rotations form a cyclic subgroup of index $2$, which is normal, and therefore **every** subgroup of rotations is normal in $D_n$.

## Exercises

>[!ejercicio] Exercise
> Prove that in $\mathbb{Z}_2 \times \mathbb{Z}_4$, the subgroup $\{0\} \times \{0,2\}$ is characteristic, and that $\{0\} \times \mathbb{Z}_4$ is not.
>>[!demostracion]- Solution
>> $\{0\} \times \{0,2\}=\{2x : x \in \mathbb{Z}_2 \times \mathbb{Z}_4\}$, the doubles. An automorphism satisfies $\varphi(2x)=2\varphi(x)$, so it takes doubles to doubles. For the second, the function $\varphi(a,b)=(a+b \bmod 2,\ b)$ is a homomorphism, bijective because its inverse is $(a,b) \mapsto (a-b \bmod 2,\ b)$, and it takes $(0,1)$ to $(1,1) \notin \{0\}\times\mathbb{Z}_4$.

>[!ejercicio] Exercise
> Prove that $\{e,r^2\}$ is characteristic in $D_4$, and that every subgroup of $\langle r \rangle$ is normal in $D_4$.
>>[!demostracion]- Solution
>> $\{e,r^2\}=Z(D_4)$, which is characteristic by **examples of characteristic subgroups**. For the second part, $\langle r \rangle$ is cyclic and normal, because it has index $2$, and by the application of **characteristic in normal is normal**, its subgroups are normal in $D_4$.

>[!ejercicio] Exercise
> Let $G=\mathbb{Z}_p \times \mathbb{Z}_p$ with $p$ prime. Prove that no subgroup of order $p$ is characteristic.
>>[!demostracion]- Solution
>> We write $G$ additively. A subgroup $H$ of order $p$ is cyclic, $H=\langle v \rangle$ with $v \neq 0$. We choose $w \notin H$, which exists because $|G|=p^2>p$, and let $K=\langle w \rangle$, also of order $p$. Since $H \cap K$ is a subgroup of $K$ that does not contain $w$, it is not all of $K$, and by **Lagrange's theorem** it is $\{0\}$.
>>
>> Let's see that every element of $G$ can be written uniquely as $iv+jw$ with $0 \leq i,j<p$. If $iv+jw=i'v+j'w$, then $(i-i')v=(j'-j)w \in H \cap K=\{0\}$, so $i=i'$ and $j=j'$, because $v$ and $w$ have order $p$. Hence there are $p^2$ elements of that form, which are all of them.
>>
>> Let $\varphi(iv+jw)=jv+iw$, which swaps the coefficients. Since sums are computed coefficient by coefficient, modulo $p$, $\varphi$ is a homomorphism, and it is bijective because $\varphi \circ \varphi$ is the identity. But $\varphi(v)=w \notin H$, so $\varphi(H) \neq H$. In the language of linear algebra, $G$ is a plane over $\mathbb{Z}_p$, $H$ is a line and $\varphi$ is an invertible linear map that moves it.
