---
description: "What it means to solve an equation by radicals, Galois's theorem that the Galois group is then solvable, and the proof that x⁵-6x+3 cannot be solved with radicals, because its Galois group is S_5."
---
Equations of degree $2$ are solved with the formula $\frac{-b \pm \sqrt{b^2-4ac}}{2a}$, and in the sixteenth century similar formulas, with cube and fourth roots, were found for degrees $3$ and $4$. For almost three hundred years people looked for one for degree $5$, until Ruffini and Abel proved that none exists. Galois explained why: an equation can be solved with radicals if and only if its Galois group is solvable, and the group of many equations of degree $5$ is $S_5$, which is not. In this article we prove the half of Galois's theorem that is needed for that. All fields are subfields of $\mathbb{C}$.

## Radical extensions

>[!definicion] Definition
> An extension $F/K$ is **radical** if there is a chain $K=F_0 \subseteq F_1 \subseteq \cdots \subseteq F_r=F$ with $F_i=F_{i-1}(a_i)$, where $a_i^{n_i} \in F_{i-1}$ for some $n_i \geq 1$. A polynomial $f \in K[x]$ is **solvable by radicals** if all its roots lie in some radical extension of $K$.

That is, the roots of $f$ can be written starting from elements of $K$ using sums, differences, products, quotients and $n$-th roots, possibly nested. For example, the roots of $x^2+bx+c$ lie in $K(\sqrt{b^2-4c})$, and those of $x^3-2$ in $\mathbb{Q}(\sqrt[3]{2},\omega)$, where $\omega=\frac{-1+\sqrt{-3}}{2}$, which is radical: $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt{-3}) \subseteq \mathbb{Q}(\sqrt{-3},\sqrt[3]{2})$.

## Two kinds of abelian steps

Let $\zeta_n=e^{2\pi i/n}$. The roots of $x^n-1$ are the powers $\zeta_n^k$, the **$n$-th roots of unity**.

>[!general] Adjoining roots of unity
>>[!teorema] Theorem
>> For every field $K$ and every $n \geq 1$, the extension $K(\zeta_n)/K$ is Galois with abelian group.
>
>>[!demostracion] Proof
>> $K(\zeta_n)$ contains all the powers of $\zeta_n$, so it is the splitting field of $x^n-1$, and it is Galois by the **characterization of Galois extensions** of [[Galois Extensions]]. Each automorphism $\sigma$ sends $\zeta_n$ to a root of $x^n-1$, that is, $\sigma(\zeta_n)=\zeta_n^{a}$ for some integer $a$. If $\sigma(\zeta_n)=\zeta_n^a$ and $\tau(\zeta_n)=\zeta_n^b$, then $\sigma\tau(\zeta_n)=\sigma(\zeta_n^b)=\zeta_n^{ab}=\tau\sigma(\zeta_n)$. Since an automorphism of $K(\zeta_n)/K$ is determined by the image of $\zeta_n$, $\sigma\tau=\tau\sigma$.

>[!general] Adjoining a root when the roots of unity are already there
>>[!teorema] Theorem
>> Let $K$ be a field containing $\zeta_n$, let $a \in K$ and let $b \neq 0$ with $b^n=a$. Then $K(b)/K$ is Galois with abelian group.
>
>>[!demostracion] Proof
>> The roots of $x^n-a$ are $b\zeta_n^k$, because $(b\zeta_n^k)^n=a$, and since $\zeta_n \in K$, all of them lie in $K(b)$. Hence $K(b)$ is the splitting field of $x^n-a$ and is Galois. Each automorphism sends $b$ to $b\zeta_n^{k}$ for some $k$. If $\sigma(b)=b\zeta_n^k$ and $\tau(b)=b\zeta_n^l$, since $\zeta_n \in K$ is fixed, $\sigma\tau(b)=\sigma(b)\zeta_n^l=b\zeta_n^{k+l}=\tau\sigma(b)$. Hence $\sigma\tau=\tau\sigma$.

## Galois's theorem

The idea of the proof is simple: each radical we adjoin is an abelian step, by the two previous theorems, and by the [[Fundamental Theorem of Galois Theory]], abelian steps of fields turn into abelian steps of groups. But there are two obstacles, and the proof is devoted to getting around them.

1. **Roots of unity are missing.** The step $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt[3]{2})$ is not Galois, because it is missing the roots $\sqrt[3]{2}\,\omega$ and $\sqrt[3]{2}\,\omega^2$. We fix this by first adjoining the roots of unity that will be needed: that way every later radical is a step of the second kind.
2. **The tower is not Galois over $K$.** The fundamental theorem requires us to work inside a Galois extension of $K$. We fix this by adjoining, together with each radical $a_i$, all its images $\sigma(a_i)$ under the automorphisms, which are also radicals.

Recall, from [[Solvable Groups]], that a group $G$ is **solvable** if it has a chain of subgroups $\{e\}=G_t \trianglelefteq \cdots \trianglelefteq G_1 \trianglelefteq G_0=G$, each one normal in the previous one, with all the quotients $G_k/G_{k+1}$ abelian. (Here we number the chain from the top, because that way it matches a tower of fields that grows.)

Before the proof, let us look at the case of $x^3-2$, where neither of the two obstacles appears if the radicals are adjoined in the right order. The tower
$$
\mathbb{Q} \subseteq \mathbb{Q}(\omega) \subseteq \mathbb{Q}(\omega,\sqrt[3]{2})=L
$$
first adjoins the root of unity $\omega$, with $\omega^3=1$, and then $\sqrt[3]{2}$, with $(\sqrt[3]{2})^3=2$. By the [[Fundamental Theorem of Galois Theory]], this tower corresponds to the chain of subgroups
$$
S_3=\mathrm{Gal}(L/\mathbb{Q}) \ \trianglerighteq\ \mathrm{Gal}(L/\mathbb{Q}(\omega))=A_3 \ \trianglerighteq\ \mathrm{Gal}(L/L)=\{\mathrm{id}\},
$$
as we saw in [[The Galois Group of x³-2]], and the quotients are $S_3/A_3 \cong \mathbb{Z}_2 \cong \mathrm{Gal}(\mathbb{Q}(\omega)/\mathbb{Q})$ and $A_3 \cong \mathbb{Z}_3 \cong \mathrm{Gal}(L/\mathbb{Q}(\omega))$, both abelian. Each floor of the tower of radicals became an abelian floor of the chain of subgroups. The proof does exactly this in general, after fixing the two obstacles.

>[!general] Galois's Theorem on Solvability
>>[!teorema] Theorem
>> If $f \in K[x]$ is solvable by radicals, then the Galois group of $f$ over $K$ is solvable.
>
>>[!demostracion] Proof
>> Let the roots of $f$ be elements of $F_r$, with a chain $F_i=F_{i-1}(a_i)$ and $a_i^{n_i} \in F_{i-1}$ as in the definition. Let $N=n_1n_2\cdots n_r$ and $\zeta=\zeta_N$.
>>
>> _A Galois field that contains everything._ Let $m_i$ be the minimal polynomial of $a_i$ over $K$, and let $E$ be the splitting field over $K$ of $h=(x^N-1)\,m_1\cdots m_r$. Then $E/K$ is Galois, and it contains $\zeta$ and all the $a_i$, so it contains $F_r$ and the roots of $f$. Let $G=\mathrm{Gal}(E/K)=\{\sigma_1,\dots,\sigma_s\}$. Every root $\beta$ of $m_i$ is $\sigma_j(a_i)$ for some $j$: by **extensions to $K(\alpha)$**, there is a $K$-homomorphism from $K(a_i)$ into $\mathbb{C}$ that sends $a_i$ to $\beta$; by the **number of homomorphisms** it extends to $E$, and since $E/K$ is Galois, that extension is an element of $G$.
>>
>> _A chain of abelian steps._ We build a chain of fields $K=E_0 \subseteq E_1 \subseteq \cdots \subseteq E_t$: first $E_1=K(\zeta)$, and then we adjoin, one by one, the elements $\sigma_1(a_1),\dots,\sigma_s(a_1)$, then $\sigma_1(a_2),\dots,\sigma_s(a_2)$, and so on up to $\sigma_s(a_r)$. The first step is abelian by **adjoining roots of unity**. In the others, the element $c=\sigma_j(a_i)$ satisfies
>>
>> $$
>> c^{n_i}=\sigma_j(a_i^{n_i}) \in \sigma_j(F_{i-1})=K\big(\sigma_j(a_1),\dots,\sigma_j(a_{i-1})\big),
>> $$
>>
>> which is already contained in the previous field of the chain. Since that field contains $\zeta$, it contains $\zeta_{n_i}=\zeta^{N/n_i}$, and by **adjoining a root when the roots of unity are already there**, the step is Galois with abelian group. The last field $E_t$ contains $\zeta$, whose powers are the roots of $x^N-1$, and all the $\sigma_j(a_i)$, which are the roots of the $m_i$. Hence $E_t=E$.
>>
>> _The group is solvable._ Let $G_k=\mathrm{Gal}(E/E_k)$, so that $G_0=G$ and $G_t=\{\mathrm{id}\}$. Since $E/E_k$ is Galois, by **Galois over an intermediate field**, and $E_{k+1}/E_k$ is Galois, the [[Fundamental Theorem of Galois Theory]] applied to $E/E_k$ says that $G_{k+1} \trianglelefteq G_k$ and $G_k/G_{k+1} \cong \mathrm{Gal}(E_{k+1}/E_k)$, which is abelian. Hence $G$ is solvable.
>>
>> _The group of $f$._ Let $L \subseteq E$ be the splitting field of $f$. Since $L/K$ is Galois, by the fundamental theorem, $\mathrm{Gal}(L/K) \cong G/\mathrm{Gal}(E/L)$, which is a quotient of a solvable group, and by **quotients of a solvable group are solvable**, from [[Solvable Groups]], it is solvable.

The converse is also true: if the Galois group of $f$ is solvable, $f$ is solvable by radicals. Its proof is longer and we do not need it here. Since every subgroup of $S_4$ is solvable, by [[Solvable Groups]], this explains why there are formulas for degrees $2$, $3$ and $4$.

## A quintic that cannot be solved with radicals

Let $f=x^5-6x+3 \in \mathbb{Q}[x]$.

**It is irreducible.** By **Eisenstein's criterion** from [[Irreducible Polynomials]], with $p=3$: $3 \nmid 1$, $3$ divides $-6$ and $3$, and $9 \nmid 3$.

**It has exactly three real roots.** Since $f(-2)=-17$, $f(-1)=8$, $f(1)=-2$ and $f(2)=23$, by the intermediate value theorem there is a root in each of the intervals $(-2,-1)$, $(-1,1)$ and $(1,2)$. There are no more: between two real roots there is a zero of the derivative, by Rolle's theorem, and $f'=5x^4-6$ has only two real zeros, so $f$ has at most three real roots. The other two roots are non-real complex numbers, and they are conjugate to each other, because $f$ has real coefficients.

![[galois-quintica.svg|The graph of x to the fifth minus 6x plus 3 between minus 2 and 2, which crosses the horizontal axis three times, with the three real roots marked|460]]

*The graph of $x^5-6x+3$ crosses the axis three times: it has three real roots and two complex conjugate ones.*

**Its Galois group is $S_5$.** Let $L$ be the splitting field and $G=\mathrm{Gal}(L/\mathbb{Q})$, which acts on the five roots as a subgroup of $S_5$, by [[Galois Extensions]].
- If $\alpha$ is a root, $[\mathbb{Q}(\alpha):\mathbb{Q}]=5$, and by the **tower law**, $5$ divides $[L:\mathbb{Q}]=|G|$. By **Cauchy's theorem** from [[Cauchy's Theorem]], $G$ has an element of order $5$. In $S_5$, the order of a permutation is the least common multiple of the lengths of its cycles, so an element of order $5$ is a cycle of length $5$.
- Complex conjugation sends $L$ to $L$, because $L/\mathbb{Q}$ is Galois, so it restricts to an element of $G$. It fixes the three real roots and swaps the two non-real ones: it is a transposition.

>[!general] A 5-cycle and a transposition generate S_5
>>[!teorema] Theorem
>> A subgroup $G \leq S_5$ that contains a cycle of length $5$ and a transposition is all of $S_5$.
>
>>[!demostracion] Proof
>> Let $(a\ b)$ be the transposition and $c$ the $5$-cycle. Since $c$ is a cycle of length $5$, it runs through the five numbers: $a,c(a),c^2(a),c^3(a),c^4(a)$ are all distinct. Hence some power $d=c^k$, with $1 \leq k \leq 4$, sends $a$ to $b$, and since $5$ is prime, $d$ is also a $5$-cycle: it has order $5/\gcd(k,5)=5$. Renaming the numbers, we may assume that $a=1$, $b=2$ and $d=(1\,2\,3\,4\,5)$. By **conjugating a cycle renames its elements**, from [[Simple Groups]], $d^k(1\,2)d^{-k}=(k+1\ \ k+2)$, so $G$ contains $(1\,2)$, $(2\,3)$, $(3\,4)$ and $(4\,5)$. Conjugating, $(j\ \ j+1)(i\ \ j)(j\ \ j+1)=(i\ \ j+1)$, so, by induction, $G$ contains all the transpositions $(i\ j)$. Since every cycle is a product of transpositions, by [[Sign of a Permutation and the Alternating Group]], and every permutation is a product of cycles, by [[Symmetric Group]], $G=S_5$.

Therefore $G=S_5$, which is not solvable, by **$S_n$ is not solvable for $n \geq 5$**, from [[Solvable Groups]]. By **Galois's theorem on solvability**, $x^5-6x+3$ is not solvable by radicals: there is no formula with sums, products, quotients and roots that gives its roots starting from rational numbers. In particular, there cannot be a general formula for equations of degree $5$.

## Exercises

>[!ejercicio] Exercise
> Prove that every polynomial of degree at most $4$ has a solvable Galois group.
>>[!demostracion]- Solution
>> If $f$ has degree $n \leq 4$, its Galois group is isomorphic to a subgroup of $S_n$, which is a subgroup of $S_4$, by copying $S_n$ inside $S_4$ as the permutations that fix the remaining numbers. Since $S_4$ is solvable, by **subgroups of a solvable group are solvable**, the Galois group is solvable.

>[!ejercicio] Exercise
> Prove that $x^5-4x+2$ is not solvable by radicals.
>>[!demostracion]- Solution
>> It is irreducible by Eisenstein's criterion with $p=2$. Since $f(-2)=-22$, $f(-1)=5$, $f(1)=-1$ and $f(2)=26$, it has at least three real roots, and since $f'=5x^4-4$ has two real zeros, by Rolle's theorem it has exactly three. The same argument as for $x^5-6x+3$ shows that its Galois group is $S_5$, which is not solvable.

>[!ejercicio] Exercise
> Prove that the Galois group of $x^5-1$ over $\mathbb{Q}$ is solvable, and write its roots with radicals.
>>[!demostracion]- Solution
>> Its splitting field is $\mathbb{Q}(\zeta_5)$, which by **adjoining roots of unity** has an abelian Galois group, and therefore a solvable one. To write them, let $\eta=\zeta_5+\zeta_5^4=2\cos 72°$, which by an exercise of [[Fundamental Theorem of Galois Theory]] is $\frac{-1+\sqrt{5}}{2}$. Since $\zeta_5$ is a root of $x^2-\eta x+1$, because $\zeta_5+\zeta_5^{-1}=\eta$ and $\zeta_5·\zeta_5^{-1}=1$, we have $\zeta_5=\frac{\eta+\sqrt{\eta^2-4}}{2}$, an expression with nested square roots.
