---
description: "Normal subgroups, in which left and right cosets coincide, and how with them the cosets form a new group, the quotient group, with Z_n as the first example."
---
In [[Cosets and Lagrange's Theorem]] we saw that, in $D_3$, the left and right cosets of $\langle s \rangle$ are different. With the subgroup of rotations $\langle r \rangle$ something else happens: its left cosets are $\langle r \rangle=\{e,r,r^2\}$ and $s\langle r \rangle=\{s,sr,sr^2\}$, the rotations and the reflections, and its right cosets are exactly the same. Subgroups with this property are called normal, and they are the ones that let us build new groups out of cosets. In fact, we already built one like this without saying so: $\mathbb{Z}_n$. Throughout the article, $(G,·)$ is a group with identity $e$.

## Normal subgroups

>[!definicion] Definition
> Let $N \leq G$. We say that $N$ is a **normal subgroup** of $G$, and write $N \trianglelefteq G$, if for all $g \in G$, $gN=Ng$.

Careful: $gN=Ng$ is an equality of sets. It does not say that $g·n=n·g$ for each $n \in N$, but rather that for each $n \in N$ there exists some $n' \in N$ such that $g·n=n'·g$. To check that a subgroup is normal, the following criterion is usually more convenient:

>[!general] Normality criterion
>>[!teorema] Theorem
>> Let $N \leq G$. Then $N \trianglelefteq G$ if and only if, for all $g \in G$ and $n \in N$, $g·n·g^{-1} \in N$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: Let $g \in G$ and $n \in N$. Since $g·n \in gN=Ng$, there exists an $n' \in N$ such that $g·n=n'·g$. Multiplying by $g^{-1}$ on the right, $g·n·g^{-1}=n' \in N$.
>> - _Direction $\Leftarrow$_: Let $g \in G$. For all $n \in N$, $g·n=(g·n·g^{-1})·g$, and since $g·n·g^{-1} \in N$, $g·n \in Ng$. So $gN \subseteq Ng$. On the other hand, $n·g=g·(g^{-1}·n·g)$, and applying the hypothesis to $g^{-1}$, by the **inverse of the inverse**, $g^{-1}·n·(g^{-1})^{-1}=g^{-1}·n·g \in N$. So $n·g \in gN$, and $Ng \subseteq gN$. By both inclusions, $gN=Ng$.

The element $g·n·g^{-1}$ is called the **conjugate** of $n$ by $g$. The criterion says that a subgroup is normal if it is closed under conjugation.

## Examples

- In an abelian group, every subgroup is normal, because $g·n·g^{-1}=n·g·g^{-1}=n \in N$.
- In any group, $\{e\}$ and $G$ are normal.
- The center $Z(G)$ from [[Subgroups]] is normal: if $z \in Z(G)$, then $g·z·g^{-1}=z·g·g^{-1}=z \in Z(G)$.
- The kernel of a homomorphism $\varphi: G \to G'$ is normal: if $k \in \ker \varphi$, then $\varphi(g·k·g^{-1})=\varphi(g)*e'*\varphi(g)^{-1}=e'$, so $g·k·g^{-1} \in \ker \varphi$.
- In $D_n$, the rotations $\langle r \rangle$ form a normal subgroup. If $g=r^j$, then $r^j·r^k·r^{-j}=r^k$. If $g=sr^j$, which is its own inverse, then $(sr^j)·r^k·(sr^j)=sr^{j+k}sr^j=r^{-(j+k)}r^j=r^{-k}$, using that $sr^ms=r^{-m}$, as we saw in [[Dihedral Group]]. In both cases the conjugate is a rotation.
- In $D_3$, $\langle s \rangle$ is **not** normal: $r·s·r^{-1}=r·s·r^2=r·(rs)=r^2s \notin \{e,s\}$, using that $sr^2=r^{-2}s=rs$.

What happens with the rotations is a special case of a general fact:

>[!general] Subgroups of index 2 are normal
>>[!teorema] Theorem
>> Let $N \leq G$ with $[G:N]=2$. Then $N \trianglelefteq G$.
>
>>[!demostracion] Proof
>> Since $[G:N]=2$, there are exactly two left cosets. One is $eN=N$, and since the cosets form a partition of $G$, the other is $G \setminus N$. By the same argument with the right cosets, which also form a partition, the right cosets are $N$ and $G \setminus N$. Let $g \in G$. If $g \in N$, since $N$ is a subgroup, $gN=N=Ng$. If $g \notin N$, then $gN$ is the left coset containing $g$, which is not $N$, so $gN=G \setminus N$, and likewise $Ng=G \setminus N$. In both cases, $gN=Ng$.

## The quotient group

If $N$ is normal, we can operate on cosets by multiplying their representatives, in the same way we added classes in [[Additive Group of Integers mod n]].

>[!definicion] Definition
> Let $N \trianglelefteq G$. The **quotient group** $G/N$ is the set of cosets $\{aN \mid a \in G\}$ with the operation $aN·bN \coloneqq (a·b)N$.

As in $\mathbb{Z}_n$, a class has many names, so we have to check that the result does not depend on the representative. This is exactly where we use that $N$ is normal. To see that without this hypothesis the idea fails, take $H=\langle s \rangle=\{e,s\}$ in $D_3$, which is not normal. The elements $r$ and $rs$ name the same coset, $rH=\{r,rs\}$. If we multiply that coset by $rH$ using the name $r$, we get $(r·r)H=r^2H=\{r^2,r^2s\}$. Using the name $rs$, we get $(rs·r)H$, and since $sr=r^{-1}s$, we have $rs·r=r·r^{-1}s=s$, so the result is $sH=\{e,s\}$. Two names for the same coset give different results, so this "multiplication of cosets" makes no sense. The theorem that follows shows that with a normal subgroup this never happens.

>[!general] The operation of the quotient is well defined
>>[!teorema] Theorem
>> Let $N \trianglelefteq G$ and let $a,a',b,b' \in G$ with $aN=a'N$ and $bN=b'N$. Then $(a·b)N=(a'·b')N$.
>
>>[!demostracion] Proof
>> Since $a' \in a'N=aN$, there exists an $n_1 \in N$ such that $a'=a·n_1$. Likewise, $b'=b·n_2$ with $n_2 \in N$. Then $a'·b'=a·n_1·b·n_2=a·b·(b^{-1}·n_1·b)·n_2$. By the **normality criterion**, applied to $g=b^{-1}$, $b^{-1}·n_1·b \in N$, and by closure, $(b^{-1}·n_1·b)·n_2 \in N$. So $a'·b' \in (a·b)N$. Since the cosets form a partition and $(a'·b')N$ is the coset containing $a'·b'$, $(a'·b')N=(a·b)N$.

>[!general] The quotient is a group
>>[!teorema] Theorem
>> Let $N \trianglelefteq G$. Then $G/N$ is a group, with identity $eN=N$ and with $(aN)^{-1}=a^{-1}N$. If $G$ is finite, $|G/N|=[G:N]=\frac{|G|}{|N|}$.
>
>>[!demostracion] Proof
>> Let $aN,bN,cN \in G/N$. By the previous theorem, the operation is well defined, and $aN·bN=(a·b)N \in G/N$, so there is **closure**. By associativity in $G$, $(aN·bN)·cN=((a·b)·c)N=(a·(b·c))N=aN·(bN·cN)$, so there is **associativity**. Since $eN·aN=(e·a)N=aN$, $eN$ is the **identity**. Since $a^{-1}N·aN=(a^{-1}·a)N=eN$, $a^{-1}N$ is the **inverse** of $aN$. Finally, $G/N$ has one element for each distinct coset, so $|G/N|=[G:N]$, and by **Lagrange's theorem**, $[G:N]=\frac{|G|}{|N|}$.

## The projection onto the quotient

In $G/N$, the elements $a$ and $a·n$, with $n \in N$, name the same class. That is, computing in $G/N$ is computing in $G$ while pretending that the elements of $N$ are the identity. This idea is formalized by the function that sends each element to its class, which shows up again and again when working with quotients.

>[!general] The projection onto the quotient
>>[!teorema] Theorem
>> Let $N \trianglelefteq G$. The function $\pi: G \to G/N$ defined by $\pi(a)=aN$, called the **projection**, is a surjective homomorphism with $\ker \pi=N$. In particular, the normal subgroups of $G$ are exactly the kernels of the homomorphisms out of $G$.
>
>>[!demostracion] Proof
>> By the definition of the operation of the quotient, $\pi(a·b)=(a·b)N=aN·bN=\pi(a)·\pi(b)$, so $\pi$ is a homomorphism. Every element of $G/N$ is of the form $aN=\pi(a)$, so it is surjective. The identity of $G/N$ is $eN=N$, and by the theorem that **cosets are equivalence classes** from [[Cosets and Lagrange's Theorem]], $aN=eN$ if and only if $e^{-1}·a=a \in N$. Hence $\ker \pi=N$.
>>
>> Thus every normal subgroup is the kernel of a homomorphism, namely $\pi$. Conversely, in the examples we saw that the kernel of any homomorphism is normal.

## Examples of quotients

**$\mathbb{Z}/n\mathbb{Z}$.** In $(\mathbb{Z},+)$, which is abelian, $n\mathbb{Z}$ is normal. Its cosets $a+n\mathbb{Z}$ are exactly the classes $[a]$ of congruence modulo $n$, and the operation of the quotient, $(a+n\mathbb{Z})+(b+n\mathbb{Z})=(a+b)+n\mathbb{Z}$, is the addition $[a]+[b]=[a+b]$. That is, the group $\mathbb{Z}_n$ we built in [[Additive Group of Integers mod n]] is the quotient $\mathbb{Z}/n\mathbb{Z}$, and the proof that addition is well defined was a special case of the theorem above.

**$D_3/\langle r \rangle$.** Since $\langle r \rangle$ has index $2$, it is normal, and the quotient has two elements: $\langle r \rangle$, the rotations, and $s\langle r \rangle$, the reflections. The table of $D_3$, ordered as on the home page, splits into blocks that show how they combine:

![[cociente-tabla-d3-por-bloques.svg|The Cayley table of D3 divided into four three-by-three blocks: the top-left and bottom-right blocks in blue, with rotations, and the other two in orange, with reflections|430]]

*In the table of $D_3$, the rotations are in blue and the reflections in orange. Rotation times rotation gives a rotation, rotation times reflection gives a reflection, and reflection times reflection gives a rotation, just like addition in $\mathbb{Z}_2$.*

The quotient group forgets which rotation or which reflection each element is, and only remembers whether it is a rotation or a reflection. Since it has $2$ elements, which is prime, by **groups of prime order** from [[Cosets and Lagrange's Theorem]] it is cyclic, and by the **classification of cyclic groups**, $D_3/\langle r \rangle \cong \mathbb{Z}_2$.

## Exercises

>[!ejercicio] Exercise
> Let $H=\langle [4] \rangle$ in $\mathbb{Z}_{12}$. Show that $\mathbb{Z}_{12}/H \cong \mathbb{Z}_4$.
>>[!demostracion]- Solution
>> Since $\mathbb{Z}_{12}$ is abelian, $H$ is normal, and since $|H|=3$, the quotient has $\frac{12}{3}=4$ elements, which are the four cosets from the exercise in [[Cosets and Lagrange's Theorem]]. Let's look at the order of $[1]+H$. Adding it to itself, $k([1]+H)=[k]+H$, which equals $H$ if and only if $[k] \in H$, that is, if $4 \mid k$. The smallest natural number $k$ that satisfies this is $4$, so $\mathrm{ord}([1]+H)=4=|\mathbb{Z}_{12}/H|$. By **finite cyclic groups**, the quotient is cyclic, and by the **classification of cyclic groups**, $\mathbb{Z}_{12}/H \cong \mathbb{Z}_4$.

>[!ejercicio] Exercise
> Let $N \trianglelefteq G$. Show that if $G$ is abelian, then $G/N$ is abelian.
>>[!demostracion]- Solution
>> Let $aN,bN \in G/N$. Since $G$ is abelian, $aN·bN=(a·b)N=(b·a)N=bN·aN$. Therefore $G/N$ is abelian.

>[!ejercicio] Exercise
> Show that the normality criterion cannot be weakened to "for all $n \in N$, $n$ commutes with every $g \in G$". That is, find a normal subgroup with elements that do not commute with the whole group.
>>[!demostracion]- Solution
>> In $D_3$, $\langle r \rangle$ is normal, as we saw. But $r·s=rs$, while $s·r=r^2s \neq rs$, so $r \in \langle r \rangle$ does not commute with $s$. What does happen is that $r·s=s·r^2$, that is, $r$ "passes" to the other side of $s$ turned into another element of $\langle r \rangle$. That is exactly what $s\langle r \rangle=\langle r \rangle s$ requires.
