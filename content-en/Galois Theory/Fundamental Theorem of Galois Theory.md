---
description: "The fundamental theorem of Galois theory, which matches the intermediate fields of a Galois extension with the subgroups of its Galois group, with its proof and the example Q(√2, √3), whose group is the Klein group."
---
This is the theorem that gives the section its name. It says that, in a Galois extension, the intermediate fields and the subgroups of the Galois group are the same thing seen from two sides: each intermediate field corresponds to a subgroup, and vice versa. In this way a question about fields, which are infinite, becomes a question about a finite group. All fields are subfields of $\mathbb{C}$.

The idea can be understood through a question: how many symmetries of $L$ fix an intermediate field $F$? If $F=K$, all of them, the whole group $G$. If $F=L$, only the identity. In between, the bigger $F$ is, the more things have to stay put and the fewer symmetries survive. So each intermediate field gets a subgroup, the subgroup of symmetries that fix it, and the order is reversed: big fields, small groups. The theorem says that this assignment loses no information.

## The statement

>[!general] Fundamental Theorem of Galois Theory
>>[!teorema] Theorem
>> Let $L/K$ be a Galois extension with group $G=\mathrm{Gal}(L/K)$. The functions
>>
>> $$
>> F \longmapsto \mathrm{Gal}(L/F), \qquad H \longmapsto L^H
>> $$
>>
>> between the intermediate fields $K \subseteq F \subseteq L$ and the subgroups $H \leq G$ are bijections, each the inverse of the other, and they satisfy:
>> 1. **They reverse inclusions:** $F_1 \subseteq F_2$ if and only if $\mathrm{Gal}(L/F_2) \leq \mathrm{Gal}(L/F_1)$.
>> 2. **Degrees and indices:** $[L:F]=|\mathrm{Gal}(L/F)|$ and $[F:K]=[G:\mathrm{Gal}(L/F)]$.
>> 3. **Normality:** $F/K$ is Galois if and only if $\mathrm{Gal}(L/F)$ is normal in $G$, and in that case $\mathrm{Gal}(F/K) \cong G/\mathrm{Gal}(L/F)$.
>
>>[!demostracion] Proof
>> _Bijection._ Let $F$ be an intermediate field. By **Galois over an intermediate field**, $L/F$ is Galois, and by **the fixed field of the Galois group**, $L^{\mathrm{Gal}(L/F)}=F$. Conversely, if $H \leq G$, by **Artin's theorem**, $\mathrm{Gal}(L/L^H)=H$. Hence the two functions are inverses of each other.
>>
>> _Inclusions._ If $F_1 \subseteq F_2$, every automorphism that fixes $F_2$ fixes $F_1$, so $\mathrm{Gal}(L/F_2) \leq \mathrm{Gal}(L/F_1)$. If $H_2 \leq H_1$, every element fixed by $H_1$ is fixed by $H_2$, so $L^{H_1} \subseteq L^{H_2}$. Applying this to $H_i=\mathrm{Gal}(L/F_i)$ and using the bijection, we get the equivalence.
>>
>> _Degrees._ Since $L/F$ is Galois, $[L:F]=|\mathrm{Gal}(L/F)|$. By the **tower law** and **Lagrange's theorem**, $[F:K]=\frac{[L:K]}{[L:F]}=\frac{|G|}{|\mathrm{Gal}(L/F)|}=[G:\mathrm{Gal}(L/F)]$.
>>
>> _Normality._ Let $H=\mathrm{Gal}(L/F)$. For $\sigma \in G$, the field $\sigma(F)$ is intermediate and $\mathrm{Gal}(L/\sigma(F))=\sigma H\sigma^{-1}$: if $\tau \in H$ and $a \in F$, then $\sigma\tau\sigma^{-1}(\sigma(a))=\sigma(\tau(a))=\sigma(a)$, so $\sigma H\sigma^{-1} \subseteq \mathrm{Gal}(L/\sigma(F))$, and both have $[L:F]=[L:\sigma(F)]$ elements. By the bijection, $\sigma(F)=F$ if and only if $\sigma H\sigma^{-1}=H$.
>>
>> Now, every $K$-homomorphism $\varphi: F \to \mathbb{C}$ is the restriction of some $\sigma \in G$: by the **number of homomorphisms**, $\varphi$ extends to $L$, and that extension is a $K$-homomorphism of $L$, which has image $L$ because $L/K$ is Galois, so it lies in $G$. By the **characterization of Galois extensions**, $F/K$ is Galois if and only if every $\varphi$ has image $F$, if and only if $\sigma(F)=F$ for all $\sigma \in G$, if and only if $\sigma H\sigma^{-1}=H$ for all $\sigma$, that is, if and only if $H$ is normal, by the **normality criterion** of [[Normal Subgroups and Quotient Groups]].
>>
>> In that case, the restriction $\rho: G \to \mathrm{Gal}(F/K)$, $\rho(\sigma)=\sigma|_F$, is well defined because $\sigma(F)=F$, it is a homomorphism, it is surjective by what we just saw, and its kernel consists of the $\sigma$ that fix $F$, that is, $H$. By the [[First Isomorphism Theorem]], $G/H \cong \mathrm{Gal}(F/K)$.

The third part is the most surprising, because it connects two ideas that seem to have nothing to do with each other: an intermediate field being Galois and a subgroup being normal. The bridge is that $F/K$ is Galois when no symmetry of $L$ moves $F$ out of its place, and moving $F$ by $\sigma$ corresponds to conjugating its subgroup by $\sigma$. In [[The Galois Group of x³-2]] we see a case where it fails: $\mathbb{Q}(\sqrt[3]{2})$ is not Galois, and its subgroup is not normal in $S_3$.

## The example of Q(√2, √3)

Let $L=\mathbb{Q}(\sqrt{2},\sqrt{3})$, of degree $4$ and Galois over $\mathbb{Q}$, since it is the splitting field of $(x^2-2)(x^2-3)$. Its Galois group has $4$ elements, which by an exercise of [[Field Automorphisms]] can only be the four combinations of signs:

| | $\sqrt{2}$ | $\sqrt{3}$ | $\sqrt{6}$ |
| --- | :---: | :---: | :---: |
| $\mathrm{id}$ | $\sqrt{2}$ | $\sqrt{3}$ | $\sqrt{6}$ |
| $\sigma$ | $-\sqrt{2}$ | $\sqrt{3}$ | $-\sqrt{6}$ |
| $\tau$ | $\sqrt{2}$ | $-\sqrt{3}$ | $-\sqrt{6}$ |
| $\sigma\tau$ | $-\sqrt{2}$ | $-\sqrt{3}$ | $\sqrt{6}$ |

Every element other than the identity has order $2$, so $G$ is the Klein group $V \cong \mathbb{Z}_2 \times \mathbb{Z}_2$ from [[Direct Product of Groups]]. Its subgroups are $\{\mathrm{id}\}$, the three of order $2$, and $G$. By the theorem, there are exactly five intermediate fields, and they can be read off the table: $\sigma$ fixes $\sqrt{3}$, so $L^{\langle\sigma\rangle}=\mathbb{Q}(\sqrt{3})$, which has degree $[G:\langle\sigma\rangle]=2$; in the same way $L^{\langle\tau\rangle}=\mathbb{Q}(\sqrt{2})$ and $L^{\langle\sigma\tau\rangle}=\mathbb{Q}(\sqrt{6})$.

![[galois-correspondencia-klein.svg|Two diagrams side by side: on the left, the five fields between Q and Q of root 2 and root 3, and on the right, the five subgroups of the Klein group, drawn upside down, so that each field sits in the same position as its subgroup|660]]

*The Galois correspondence for $\mathbb{Q}(\sqrt{2},\sqrt{3})$, with the fields on the left and the subgroups on the right: each field is in the same position as its subgroup. The subgroup diagram is upside down, with $\{\mathrm{id}\}$ at the top, because the correspondence reverses inclusions: the largest field corresponds to the smallest subgroup.*

Since $G$ is abelian, all its subgroups are normal, and by the theorem, the three intermediate fields of degree $2$ are Galois over $\mathbb{Q}$, which also follows from the fact that every extension of degree $2$ is.

## Exercises

>[!ejercicio] Exercise
> Prove that $\mathbb{Q}(\sqrt{2},\sqrt{3})$ has no intermediate fields other than the five in the diagram. In particular, $\mathbb{Q}(\sqrt{2}+\sqrt{3})$ must be one of them: which one?
>>[!demostracion]- Solution
>> By the theorem, the intermediate fields are in bijection with the subgroups of the Klein group, of which there are five. Since $\sqrt{2}+\sqrt{3}$ is fixed only by the identity, because the other three automorphisms send it to $-\sqrt{2}+\sqrt{3}$, $\sqrt{2}-\sqrt{3}$ and $-\sqrt{2}-\sqrt{3}$, we have $\mathrm{Gal}(L/\mathbb{Q}(\sqrt{2}+\sqrt{3}))=\{\mathrm{id}\}$, and by the bijection, $\mathbb{Q}(\sqrt{2}+\sqrt{3})=L$, the one at the top.

>[!ejercicio] Exercise
> Let $L/K$ be Galois with cyclic group $G$ of order $n$. Prove that for each divisor $d$ of $n$ there is exactly one intermediate field $F$ with $[F:K]=d$.
>>[!demostracion]- Solution
>> By the theorem, the intermediate fields with $[F:K]=d$ correspond to the subgroups of index $d$, that is, of order $\frac{n}{d}$. By **subgroups of a finite cyclic group**, from [[Cyclic Groups]], there is exactly one of each order dividing $n$.

>[!ejercicio] Exercise
> With $\zeta=e^{2\pi i/5}$, the group $\mathrm{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$ is cyclic of order $4$, by an exercise of [[Galois Extensions]]. Find the unique intermediate field of degree $2$.
>>[!demostracion]- Solution
>> The automorphism $\sigma(\zeta)=\zeta^4=\overline{\zeta}$ has order $2$, so the subgroup of order $2$ is $\{\mathrm{id},\sigma\}$, and its fixed field has degree $2$. The number $\eta=\zeta+\zeta^4=2\cos 72°$ is fixed by $\sigma$, and it is not rational. Since $\zeta+\zeta^2+\zeta^3+\zeta^4=-1$, we have $\eta^2=\zeta^2+2+\zeta^3$, so $\eta^2+\eta=(\zeta+\zeta^2+\zeta^3+\zeta^4)+2=1$, that is, $\eta=\frac{-1+\sqrt{5}}{2}$. The intermediate field is $\mathbb{Q}(\sqrt{5})$.
