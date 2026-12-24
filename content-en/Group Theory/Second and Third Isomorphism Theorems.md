---
description: "The second isomorphism theorem, or diamond theorem, and the third isomorphism theorem, which simplifies a quotient of quotients, both derived from the first, with examples in Z, Z_n and D_3."
---
The [[First Isomorphism Theorem]] is a tool for producing isomorphisms: all we need is to find a surjective homomorphism and compute its kernel. In this article we use it twice more, choosing the homomorphism carefully, to obtain two other theorems that relate quotients to one another. Throughout the article, $(G,·)$ is a group with identity $e$.

Before we start, let's recall a fact that we will use several times. If $N \trianglelefteq G$ and $a \in G$, then $aN=N$ if and only if $a \in N$. Indeed, by the theorem that **cosets are equivalence classes** from [[Cosets and Lagrange's Theorem]], $aN=eN$ if and only if $e^{-1}·a=a \in N$.

## The product of a subgroup and a normal subgroup

>[!definicion] Definition
> Let $H,N \leq G$. The **product** of $H$ and $N$ is the set $HN=\{h·n \mid h \in H,\ n \in N\}$. In additive notation it is written $H+N=\{h+n \mid h \in H,\ n \in N\}$.

In general $HN$ is not a subgroup. For example, in $S_3$, with $H=\{\mathrm{id},(12)\}$ and $N=\{\mathrm{id},(13)\}$, the product $HN$ has $4$ elements, and by **Lagrange's theorem** it cannot be a subgroup of a group of order $6$. But if one of the two is normal, then it is.

>[!general] The product with a normal subgroup is a subgroup
>>[!teorema] Theorem
>> Let $H \leq G$ and $N \trianglelefteq G$. Then $HN \leq G$, and $N \trianglelefteq HN$.
>
>>[!demostracion] Proof
>> Since $e=e·e$, $e \in HN$, so $HN$ is nonempty. Let $h_1·n_1, h_2·n_2 \in HN$. Then:
>>
>> $$
>> (h_1·n_1)·(h_2·n_2)^{-1}=h_1·n_1·n_2^{-1}·h_2^{-1}=(h_1·h_2^{-1})·\big(h_2·(n_1·n_2^{-1})·h_2^{-1}\big).
>> $$
>> Since $H$ is a subgroup, $h_1·h_2^{-1} \in H$. Since $N$ is a subgroup, $n_1·n_2^{-1} \in N$, and by the **normality criterion** from [[Normal Subgroups and Quotient Groups]], $h_2·(n_1·n_2^{-1})·h_2^{-1} \in N$. So the product is in $HN$, and by the **one-step test** from [[Subgroups]], $HN \leq G$.
>>
>> Moreover, every $n \in N$ can be written as $n=e·n$ with $e \in H$, so $N \subseteq HN$, and since $N$ is a group, $N \leq HN$. Finally, since $g·n·g^{-1} \in N$ for all $g \in G$ and $n \in N$, in particular this holds for all $g \in HN$. Therefore $N \trianglelefteq HN$.

## The second isomorphism theorem

>[!general] Second Isomorphism Theorem
>>[!teorema] Theorem
>> Let $H \leq G$ and $N \trianglelefteq G$. Then $H \cap N \trianglelefteq H$ and $HN/N \cong H/(H \cap N)$.
>
>>[!demostracion] Proof
>> By the previous theorem, $N \trianglelefteq HN$, so $HN/N$ is a group. We define $\varphi: H \to HN/N$ by $\varphi(h)=hN$, which lies in $HN/N$ because $h=h·e \in HN$.
>>
>> 1. It is a **homomorphism**: by the definition of the operation of the quotient, $\varphi(h_1·h_2)=(h_1·h_2)N=h_1N·h_2N=\varphi(h_1)·\varphi(h_2)$.
>> 2. It is **surjective**: every element of $HN/N$ has the form $(h·n)N$ with $h \in H$ and $n \in N$. Since $n \in N$, $nN=N$, so $(h·n)N=hN·nN=hN·N=hN=\varphi(h)$.
>> 3. Its **kernel** is $H \cap N$: the identity of $HN/N$ is $N$, and $\varphi(h)=hN=N$ if and only if $h \in N$. So $\ker \varphi=\{h \in H \mid h \in N\}=H \cap N$.
>>
>> Since the kernel of a homomorphism is normal, $H \cap N \trianglelefteq H$. By the **first isomorphism theorem**, $H/\ker \varphi \cong \mathrm{Im}\,\varphi$. Therefore $H/(H \cap N) \cong HN/N$.

One way to read the theorem is to think of the quotient by $N$ as "forgetting $N$". The group $HN$ is obtained by adding the elements of $H$ to $N$, so $HN/N$ measures what $H$ contributes that is new once $N$ is forgotten. On the other hand, $H/(H \cap N)$ is what remains of $H$ when we forget the part of $H$ that was already inside $N$. The theorem says that these two things are the same, and the proof makes it precise: the function $\varphi(h)=hN$ covers all of $HN/N$, and the only thing it loses from $H$ is $H \cap N$.

This theorem is also called the **diamond theorem**, because of the shape of the picture of the four subgroups involved. If we arrange the subgroups from bottom to top by inclusion, as in the lattices in [[Subgroups]], $H \cap N$ ends up at the bottom, $HN$ at the top, and $H$ and $N$ at the sides. The theorem says that the two parallel sides of the diamond marked in orange give isomorphic quotients.

![[isomorfia-diamante.svg|Two diamonds of subgroups; the first with HN on top, H and N at the sides and the intersection at the bottom, and the second with 2Z on top, 4Z and 6Z at the sides and 12Z at the bottom; in both, the side from N to HN and the side from the intersection to H are marked in orange|560]]

*On the left, the diamond of the second theorem. On the right, the case $G=\mathbb{Z}$, $H=4\mathbb{Z}$ and $N=6\mathbb{Z}$. The two quotients on the orange sides are isomorphic, and in this case both have $3$ elements.*

>[!general] Size of the product
>>[!teorema] Theorem
>> Let $H \leq G$ and $N \trianglelefteq G$, both finite. Then $|HN|=\frac{|H|·|N|}{|H \cap N|}$.
>
>>[!demostracion] Proof
>> By the **second isomorphism theorem**, $|HN/N|=|H/(H \cap N)|$. Since **the quotient is a group**, $|HN/N|=\frac{|HN|}{|N|}$ and $|H/(H \cap N)|=\frac{|H|}{|H \cap N|}$. Equating and solving, $|HN|=\frac{|H|·|N|}{|H \cap N|}$.

## Examples of the second theorem

**Multiples of 4 and of 6.** Let $G=\mathbb{Z}$, $H=4\mathbb{Z}$ and $N=6\mathbb{Z}$. Since $\mathbb{Z}$ is abelian, every subgroup is normal. The sum $4\mathbb{Z}+6\mathbb{Z}$ is made up of even numbers, and it contains $6-4=2$, so it contains all multiples of $2$. So $H+N=2\mathbb{Z}$. The intersection consists of the numbers that are multiples of both $4$ and $6$, which are the multiples of $12$, so $H \cap N=12\mathbb{Z}$. The theorem says that $2\mathbb{Z}/6\mathbb{Z} \cong 4\mathbb{Z}/12\mathbb{Z}$. Indeed, both have $3$ elements: $\{6\mathbb{Z},\ 2+6\mathbb{Z},\ 4+6\mathbb{Z}\}$ and $\{12\mathbb{Z},\ 4+12\mathbb{Z},\ 8+12\mathbb{Z}\}$, and by **groups of prime order** from [[Cosets and Lagrange's Theorem]], both are isomorphic to $\mathbb{Z}_3$.

**Rotations and a reflection.** Let $G=D_3$, $H=\langle s \rangle=\{e,s\}$ and $N=\langle r \rangle=\{e,r,r^2\}$, which is normal because it has index $2$. By the **size of the product**, since $H \cap N=\{e\}$, $|HN|=\frac{2·3}{1}=6$, so $HN=D_3$. The theorem says that $D_3/\langle r \rangle \cong \langle s \rangle/\{e\} \cong \langle s \rangle$, which has $2$ elements, as we had already seen in [[First Isomorphism Theorem]].

## The third isomorphism theorem

The third theorem says that a quotient of quotients simplifies like a fraction: dividing first by $N$ and then by $K/N$ is the same as dividing by $K$.

>[!general] Third Isomorphism Theorem
>>[!teorema] Theorem
>> Let $N,K \trianglelefteq G$ with $N \subseteq K$. Then $K/N=\{kN \mid k \in K\}$ is a normal subgroup of $G/N$, and $(G/N)/(K/N) \cong G/K$.
>
>>[!demostracion] Proof
>> We define $\psi: G/N \to G/K$ by $\psi(aN)=aK$.
>>
>> 1. It is **well defined**: if $aN=bN$, then $a^{-1}·b \in N$, and since $N \subseteq K$, $a^{-1}·b \in K$, so $aK=bK$. So $\psi(aN)$ does not depend on the representative.
>> 2. It is a **homomorphism**: $\psi(aN·bN)=\psi((a·b)N)=(a·b)K=aK·bK=\psi(aN)·\psi(bN)$.
>> 3. It is **surjective**: every element of $G/K$ has the form $aK=\psi(aN)$.
>> 4. Its **kernel** is $K/N$: the identity of $G/K$ is $K$, and $\psi(aN)=aK=K$ if and only if $a \in K$. So $\ker \psi=\{aN \mid a \in K\}=K/N$.
>>
>> Since the kernel of a homomorphism is a normal subgroup, $K/N \trianglelefteq G/N$. By the **first isomorphism theorem**, $(G/N)/\ker \psi \cong \mathrm{Im}\,\psi$. Therefore $(G/N)/(K/N) \cong G/K$.

Notice that $K/N$ is also the quotient of the group $K$ by its subgroup $N$, which is normal in $K$ because it is normal in all of $G$. That is why the notation is not ambiguous.

**An example with $\mathbb{Z}_{12}$.** Let $G=\mathbb{Z}$, $N=12\mathbb{Z}$ and $K=4\mathbb{Z}$. Since $12$ is a multiple of $4$, $N \subseteq K$. The quotient $\mathbb{Z}/12\mathbb{Z}$ is $\mathbb{Z}_{12}$, and $4\mathbb{Z}/12\mathbb{Z}$ consists of the classes of the multiples of $4$, that is, $\{[0],[4],[8]\}=\langle [4] \rangle$. The theorem says that $\mathbb{Z}_{12}/\langle [4] \rangle \cong \mathbb{Z}/4\mathbb{Z}=\mathbb{Z}_4$. It is the same result given by the exercise in [[First Isomorphism Theorem]] with the function $\psi([k]_{12})=[k]_4$, which is exactly the function in the proof.

## Exercises

>[!ejercicio] Exercise
> In $D_4$, let $H=\{e,s\}$ and $N=\{e,r^2\}$. Using that $r^2$ commutes with all the elements of $D_4$, as we saw in an exercise in [[Dihedral Group]], show that $N \trianglelefteq D_4$. Then compute $HN$ and check the second isomorphism theorem.
>>[!demostracion]- Solution
>> Let $g \in D_4$. Since $g·e·g^{-1}=e$ and $g·r^2·g^{-1}=r^2·g·g^{-1}=r^2$, the **normality criterion** gives $N \trianglelefteq D_4$. Since $H \cap N=\{e\}$, by the **size of the product**, $|HN|=\frac{2·2}{1}=4$. Its elements are $e·e=e$, $e·r^2=r^2$, $s·e=s$ and $s·r^2=r^2s$, using that $s$ and $r^2$ commute. So $HN=\{e,r^2,s,r^2s\}$. The theorem says that $HN/N \cong H/\{e\} \cong H$. Indeed, $HN/N$ has $\frac{4}{2}=2$ elements, $N$ and $sN=\{s,r^2s\}$, just like $H=\{e,s\}$, and both are isomorphic to $\mathbb{Z}_2$.

>[!ejercicio] Exercise
> Let $a,b \in \mathbb{N}$, let $d$ be their greatest common divisor and let $m$ be their least common multiple. Using that $a\mathbb{Z}+b\mathbb{Z}=d\mathbb{Z}$ and that $a\mathbb{Z} \cap b\mathbb{Z}=m\mathbb{Z}$, show with the second isomorphism theorem that $a·b=d·m$.
>>[!demostracion]- Solution
>> First, if $k$ divides $n$, the quotient $k\mathbb{Z}/n\mathbb{Z}$ has $\frac{n}{k}$ elements. Indeed, its elements are the cosets $kj+n\mathbb{Z}$ with $j \in \mathbb{Z}$, and two of them are equal if and only if $kj-kj'$ is a multiple of $n$, that is, if $j-j'$ is a multiple of $\frac{n}{k}$. So there is exactly one coset for each $j \in \{0,1,\dots,\frac{n}{k}-1\}$.
>>
>> Let $H=a\mathbb{Z}$ and $N=b\mathbb{Z}$, which is normal because $\mathbb{Z}$ is abelian. By the **second isomorphism theorem**, $d\mathbb{Z}/b\mathbb{Z} \cong a\mathbb{Z}/m\mathbb{Z}$, so both have the same number of elements. Since $d$ divides $b$ and $a$ divides $m$, by the above, $\frac{b}{d}=\frac{m}{a}$. Therefore $a·b=d·m$.

>[!ejercicio] Exercise
> Use the third isomorphism theorem to show that, if $k$ divides $n$, then $\mathbb{Z}_n/\langle [k] \rangle \cong \mathbb{Z}_k$.
>>[!demostracion]- Solution
>> Let $G=\mathbb{Z}$, $N=n\mathbb{Z}$ and $K=k\mathbb{Z}$. Since $\mathbb{Z}$ is abelian, both are normal, and since $k$ divides $n$, every multiple of $n$ is a multiple of $k$, so $N \subseteq K$. By the **third isomorphism theorem**, $(\mathbb{Z}/n\mathbb{Z})/(k\mathbb{Z}/n\mathbb{Z}) \cong \mathbb{Z}/k\mathbb{Z}$. As we saw in [[Normal Subgroups and Quotient Groups]], $\mathbb{Z}/n\mathbb{Z} \cong \mathbb{Z}_n$, and under that isomorphism $k\mathbb{Z}/n\mathbb{Z}$ corresponds to the classes of the multiples of $k$, which form $\langle [k] \rangle$. Likewise, $\mathbb{Z}/k\mathbb{Z} \cong \mathbb{Z}_k$. Therefore $\mathbb{Z}_n/\langle [k] \rangle \cong \mathbb{Z}_k$.
