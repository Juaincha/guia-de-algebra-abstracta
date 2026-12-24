---
description: "The first isomorphism theorem, which says that the image of a homomorphism is isomorphic to the quotient by its kernel, with examples in Z_n, D_3 and the line wrapped around the circle."
---
A homomorphism $\varphi: G \to G'$ can send many elements to the same place. In [[Homomorphisms and Isomorphisms]] we saw that the kernel measures how much information is lost, and in [[Normal Subgroups and Quotient Groups]] we saw that the kernel is normal, so we can form the quotient $G/\ker \varphi$. The first isomorphism theorem brings these two ideas together: if in $G$ we identify the elements that $\varphi$ cannot tell apart, what remains is exactly the image of $\varphi$. Throughout the article, $(G,·)$ and $(G',*)$ are groups with identities $e$ and $e'$, and $\varphi: G \to G'$ is a homomorphism.

## When two elements have the same image

>[!general] Same image, same coset
>>[!teorema] Theorem
>> Let $K=\ker \varphi$. For all $a,b \in G$, $\varphi(a)=\varphi(b) \iff aK=bK$.
>
>>[!demostracion] Proof
>> By the **properties of homomorphisms**, $\varphi(a^{-1}·b)=\varphi(a)^{-1}*\varphi(b)$. So $\varphi(a)=\varphi(b) \iff \varphi(a)^{-1}*\varphi(b)=e' \iff \varphi(a^{-1}·b)=e' \iff a^{-1}·b \in K$. By the theorem that **cosets are equivalence classes** from [[Cosets and Lagrange's Theorem]], $a^{-1}·b \in K$ if and only if $a \sim b$, and by the same argument as the **equality of classes** from [[Additive Group of Integers mod n]], which only uses that $\sim$ is an equivalence relation, this happens if and only if $aK=bK$.

That is, the cosets of the kernel are exactly the sets of elements that $\varphi$ sends to the same place.

## The theorem

>[!general] First Isomorphism Theorem
>>[!teorema] Theorem
>> Let $K=\ker \varphi$. Then the function $\overline{\varphi}: G/K \to \mathrm{Im}\,\varphi$ defined by $\overline{\varphi}(aK)=\varphi(a)$ is an isomorphism. In particular, $G/\ker \varphi \cong \mathrm{Im}\,\varphi$.
>
>>[!demostracion] Proof
>> As we saw in [[Normal Subgroups and Quotient Groups]], $K \trianglelefteq G$, so $G/K$ is a group.
>>
>> 1. $\overline{\varphi}$ is **well defined**: if $aK=bK$, by the previous theorem, $\varphi(a)=\varphi(b)$, so $\overline{\varphi}(aK)$ does not depend on the representative.
>> 2. It is a **homomorphism**: $\overline{\varphi}(aK·bK)=\overline{\varphi}((a·b)K)=\varphi(a·b)=\varphi(a)*\varphi(b)=\overline{\varphi}(aK)*\overline{\varphi}(bK)$.
>> 3. It is **injective**: if $\overline{\varphi}(aK)=\overline{\varphi}(bK)$, then $\varphi(a)=\varphi(b)$, and by the previous theorem, $aK=bK$.
>> 4. It is **surjective**: every element of $\mathrm{Im}\,\varphi$ has the form $\varphi(a)=\overline{\varphi}(aK)$ for some $a \in G$.
>>
>> Therefore $\overline{\varphi}$ is an isomorphism, and $G/\ker \varphi \cong \mathrm{Im}\,\varphi$.

Notice that the previous theorem was used twice, in opposite directions: the direction $\Leftarrow$ says that $\overline{\varphi}$ is well defined, and the direction $\Rightarrow$ says that it is injective.

>[!general] Consequence for finite groups
>>[!teorema] Theorem
>> If $G$ is finite, $|G|=|\ker \varphi|·|\mathrm{Im}\,\varphi|$.
>
>>[!demostracion] Proof
>> By the **first isomorphism theorem**, $|G/\ker \varphi|=|\mathrm{Im}\,\varphi|$, and since **the quotient is a group**, $|G/\ker \varphi|=\frac{|G|}{|\ker \varphi|}$. Equating, $|G|=|\ker \varphi|·|\mathrm{Im}\,\varphi|$.

## How it is used

The theorem is useful above all for identifying quotients. If we want to show that $G/N$ is isomorphic to a known group $Q$, building by hand a function between the classes of $N$ and $Q$ forces us to check that it is well defined, that it is injective and that it is a homomorphism, which can be tedious. The theorem reduces the work to three steps:

1. Find a homomorphism $\varphi: G \to Q$, which is a function between elements, not between classes, so there is nothing to check about representatives.
2. Check that $\varphi$ is surjective, so that $\mathrm{Im}\,\varphi=Q$.
3. Check that $\ker \varphi=N$.

With this, the theorem gives $G/N \cong Q$. The hard part is choosing the homomorphism well, which is usually the function that "forgets" exactly what $N$ measures.

## Examples

**From $\mathbb{Z}$ to $\mathbb{Z}_n$.** The homomorphism $\pi: \mathbb{Z} \to \mathbb{Z}_n$, $\pi(k)=[k]$, is surjective and has kernel $n\mathbb{Z}$. The theorem says that $\mathbb{Z}/n\mathbb{Z} \cong \mathbb{Z}_n$, which we had already seen directly in [[Normal Subgroups and Quotient Groups]].

**Rotations and reflections.** Let $\varphi: D_3 \to \mathbb{Z}_2$ be the function that sends each rotation to $[0]$ and each reflection to $[1]$. By the table of $D_3$ in blocks from [[Normal Subgroups and Quotient Groups]], it is a homomorphism: two rotations or two reflections give a rotation, and $[0]+[0]=[1]+[1]=[0]$, while a rotation and a reflection give a reflection, and $[0]+[1]=[1]$. Its kernel is the rotations and its image is all of $\mathbb{Z}_2$, so $D_3/\langle r \rangle \cong \mathbb{Z}_2$, and $6=|D_3|=3·2=|\ker \varphi|·|\mathrm{Im}\,\varphi|$.

**The line wrapped around the circle.** Let $S^1=\{z \in \mathbb{C} \mid |z|=1\}$ be the unit circle, with multiplication of complex numbers. We define $\varphi: (\mathbb{R},+) \to (\mathbb{C} \setminus \{0\},·)$ by $\varphi(t)=e^{2\pi i t}$. It is a homomorphism, because $e^{2\pi i(s+t)}=e^{2\pi is}·e^{2\pi it}$. Its image is $S^1$, because every point on the circle has the form $e^{i\theta}=e^{2\pi i(\theta/2\pi)}$. Its kernel consists of the $t$ with $e^{2\pi it}=1$, that is, the integers. By the theorem, $\mathbb{R}/\mathbb{Z} \cong S^1$.

![[primer-teorema-recta-y-circunferencia.svg|On the left a line with the integers from zero to three in turquoise and the points one quarter, five quarters and nine quarters in orange; on the right a circle with the point one in turquoise and the point i in orange|620]]

*$\varphi(t)=e^{2\pi it}$ wraps the line around the circle, going once around for each unit. All the integers go to $1$, and all the $t$ that differ from $\frac{1}{4}$ by an integer go to $i$. The quotient $\mathbb{R}/\mathbb{Z}$ lumps exactly those points together.*

A coset $t+\mathbb{Z}$ is the set of real numbers that differ from $t$ by an integer, that is, the points that land in the same place when we wrap the line. That is why $\mathbb{R}/\mathbb{Z}$ can be thought of as "the reals modulo $1$", in the same way that $\mathbb{Z}_n$ is the integers modulo $n$.

In [[Second and Third Isomorphism Theorems]] we will use this theorem twice more, choosing the homomorphism carefully, to relate quotients to one another.

## Exercises

>[!ejercicio] Exercise
> Let $\psi: \mathbb{Z}_{12} \to \mathbb{Z}_4$ be defined by $\psi([k]_{12})=[k]_4$, where the subscripts indicate the modulus. Show that it is well defined, that it is a surjective homomorphism and that its kernel is $\langle [4]_{12} \rangle$. What does the first isomorphism theorem say?
>>[!demostracion]- Solution
>> If $[k]_{12}=[k']_{12}$, then $k'-k=12m$ for some $m \in \mathbb{Z}$, and $k'-k=4(3m)$, so $[k]_4=[k']_4$. So $\psi$ is well defined. It is a homomorphism because $\psi([a]_{12}+[b]_{12})=\psi([a+b]_{12})=[a+b]_4=[a]_4+[b]_4$. It is surjective because $[k]_4=\psi([k]_{12})$. Its kernel consists of the classes $[k]_{12}$ with $4 \mid k$, that is, $\{[0]_{12},[4]_{12},[8]_{12}\}=\langle [4]_{12} \rangle$.
>>
>> The first isomorphism theorem says that $\mathbb{Z}_{12}/\langle [4]_{12} \rangle \cong \mathbb{Z}_4$, which is the same thing we got in an exercise in [[Normal Subgroups and Quotient Groups]] by looking for a generator.

>[!ejercicio] Exercise
> Show that there is no surjective homomorphism from $\mathbb{Z}_6$ onto $\mathbb{Z}_4$.
>>[!demostracion]- Solution
>> Suppose that $\varphi: \mathbb{Z}_6 \to \mathbb{Z}_4$ is a surjective homomorphism. By the **consequence for finite groups**, $6=|\ker \varphi|·|\mathrm{Im}\,\varphi|=|\ker \varphi|·4$, so $4$ divides $6$, which is false. Therefore no such homomorphism exists.
