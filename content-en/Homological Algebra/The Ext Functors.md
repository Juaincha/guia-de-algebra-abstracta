---
description: "The Ext functors, which measure how much exactness Hom loses: their definition through a projective resolution, the computation Ext¹(Z_n,B)=B/nB, and the proof that if Ext¹(C,A)=0, every exact sequence 0→A→B→C→0 splits."
---
In [[Hom Functors]] we saw that $\mathrm{Hom}(-,B)$ is left exact but not right exact. The functors $\mathrm{Ext}^n(A,B)$ measure that failure: they are the homology of the complex obtained by applying $\mathrm{Hom}(-,B)$ to a projective resolution of $A$. The first one, $\mathrm{Ext}^0$, is $\mathrm{Hom}$ itself, and the next one, $\mathrm{Ext}^1$, answers the question from [[Exact Sequences]]: in how many ways can a module be built from two given pieces.

## Definition

Let $\cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} A \to 0$ be a projective resolution, as in [[Projective Resolutions]]. We delete $A$, as in [[Projective Resolutions#Why we delete the module]], and apply $\mathrm{Hom}(-,B)$, which reverses the arrows:
$$
0 \to \mathrm{Hom}(P_0,B) \xrightarrow{\ d_1^*\ } \mathrm{Hom}(P_1,B) \xrightarrow{\ d_2^*\ } \mathrm{Hom}(P_2,B) \to \cdots
$$
where $d_n^*(\varphi)=\varphi \circ d_n$. It is a complex, because $d_{n+1}^*(d_n^*(\varphi))=\varphi \circ d_n \circ d_{n+1}=0$.

>[!definicion] Definition
> The module $\mathrm{Ext}^n(A,B)$ is the homology of that complex at $\mathrm{Hom}(P_n,B)$:
> $$
> \mathrm{Ext}^n(A,B)=\frac{\ker d_{n+1}^*}{\mathrm{Im}\,d_n^*},
> $$
> with $d_0^*=0$, so that $\mathrm{Ext}^0(A,B)=\ker d_1^*$.

A theorem that we do not prove here guarantees that, if we use another projective resolution of $A$, we get isomorphic modules. That is why we can compute $\mathrm{Ext}$ with whichever resolution is most convenient.

>[!general] Ext⁰ is Hom
>>[!teorema] Theorem
>> $\mathrm{Ext}^0(A,B) \cong \mathrm{Hom}(A,B)$.
>
>>[!demostracion] Proof
>> The sequence $P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} A \to 0$ is exact. By the theorem **Hom(-,N) is left exact**,
>> $$
>> 0 \to \mathrm{Hom}(A,B) \xrightarrow{\ \varepsilon^*\ } \mathrm{Hom}(P_0,B) \xrightarrow{\ d_1^*\ } \mathrm{Hom}(P_1,B)
>> $$
>> is exact. So $\varepsilon^*$ is an isomorphism from $\mathrm{Hom}(A,B)$ onto its image, which is $\ker d_1^*=\mathrm{Ext}^0(A,B)$.

If $A$ is projective, the resolution $0 \to A \xrightarrow{\mathrm{id}} A \to 0$ has $P_n=0$ for $n \geq 1$, so $\mathrm{Ext}^n(A,B)=0$ for all $n \geq 1$. The functors $\mathrm{Ext}^n$ with $n \geq 1$ only see what is non-projective about $A$.

## The computation over the integers

>[!general] Ext of a cyclic group
>>[!teorema] Theorem
>> Let $B$ be an abelian group and let $n \geq 1$. Then $\mathrm{Ext}^1(\mathbb{Z}_n,B) \cong B/nB$, where $nB=\{nb \mid b \in B\}$, and $\mathrm{Ext}^k(\mathbb{Z}_n,B)=0$ for $k \geq 2$.
>
>>[!demostracion] Proof
>> We use the resolution $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z} \to \mathbb{Z}_n \to 0$. Applying $\mathrm{Hom}(-,B)$ gives
>> $$
>> 0 \to \mathrm{Hom}(\mathbb{Z},B) \xrightarrow{\ d_1^*\ } \mathrm{Hom}(\mathbb{Z},B) \to 0 \to 0 \to \cdots
>> $$
>> As in [[Hom Functors]], $\mathrm{Hom}(\mathbb{Z},B) \cong B$ by sending $\varphi$ to $\varphi(1)$. With that identification, $d_1^*(\varphi)=\varphi \circ (\cdot n)$ takes the value $\varphi(n)=n\varphi(1)$ at $1$, so $d_1^*$ is multiplication by $n$ on $B$. The homology at the second place is $B/\mathrm{Im}(\cdot n)=B/nB$, and from the third place on everything is $0$.

Some cases:
- $\mathrm{Ext}^1(\mathbb{Z}_n,\mathbb{Z}) \cong \mathbb{Z}/n\mathbb{Z}=\mathbb{Z}_n$. So, even though $\mathrm{Hom}(\mathbb{Z}_n,\mathbb{Z})=0$, the group $\mathrm{Ext}^1$ detects $\mathbb{Z}_n$.
- $\mathrm{Ext}^1(\mathbb{Z}_n,\mathbb{Q})=\mathbb{Q}/n\mathbb{Q}=0$, because every rational number is $n$ times another rational number.
- $\mathrm{Ext}^1(\mathbb{Z}_2,\mathbb{Z}_2) \cong \mathbb{Z}_2/2\mathbb{Z}_2=\mathbb{Z}_2$, which has two elements.

## Ext¹ and extensions

The name $\mathrm{Ext}$ comes from **extension**. The next theorem is the most direct connection with [[Split Exact Sequences]].

>[!general] If Ext¹ vanishes, everything splits
>>[!teorema] Theorem
>> If $\mathrm{Ext}^1(C,A)=0$, then every short exact sequence $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ splits.
>
>>[!demostracion] Proof
>> Let $\cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} C \to 0$ be a projective resolution of $C$.
>>
>> **A lift.** Since $P_0$ is projective and $g$ is surjective, there is $\alpha: P_0 \to B$ with $g \circ \alpha=\varepsilon$. Then $g \circ \alpha \circ d_1=\varepsilon \circ d_1=0$, so the image of $\alpha \circ d_1$ lies in $\ker g=\mathrm{Im}\,f$. Since $f$ is injective, there is a unique $\beta: P_1 \to A$ with $f \circ \beta=\alpha \circ d_1$.
>>
>> **An element of Ext¹.** $f \circ \beta \circ d_2=\alpha \circ d_1 \circ d_2=0$, and since $f$ is injective, $\beta \circ d_2=0$. That is, $\beta \in \ker d_2^*$. Since $\mathrm{Ext}^1(C,A)=0$, $\beta$ is in the image of $d_1^*$: there is $h: P_0 \to A$ with $\beta=h \circ d_1$.
>>
>> **The section.** Let $\alpha'=\alpha-f \circ h: P_0 \to B$. Then $\alpha' \circ d_1=\alpha \circ d_1-f \circ \beta=0$, so $\alpha'$ vanishes on $\mathrm{Im}\,d_1=\ker \varepsilon$. Since $\varepsilon$ is surjective, we can define $s: C \to B$ by $s(\varepsilon(p))=\alpha'(p)$: this is well defined, because if $\varepsilon(p)=\varepsilon(p')$, then $p-p' \in \ker \varepsilon$ and $\alpha'(p)=\alpha'(p')$. Finally,
>> $$
>> g(s(\varepsilon(p)))=g(\alpha(p))-g(f(h(p)))=\varepsilon(p)-0,
>> $$
>> so $g \circ s=\mathrm{id}_C$, and $s$ is a section.

![[homologica-ext-escalera.svg|A diagram with two rows. On top, P2, P1, P0, C and 0 joined by d2, d1 and epsilon; below, 0, A, B, C and 0 joined by f and g. A blue arrow beta goes down from P1 to A, an orange arrow alpha goes down from P0 to B, and the two copies of C are joined by a double line. A dotted purple arrow h goes diagonally from P0 to A, and a dotted green arrow s goes back from C to B underneath|640]]

*On top, the projective resolution of $C$; below, the given sequence. The orange arrow $\alpha$ lifts $\varepsilon$, the blue $\beta$ is what $\alpha$ induces on $P_1$, and the squares commute. If the class of $\beta$ in $\mathrm{Ext}^1(C,A)$ is $0$, there is the purple arrow $h$ with $\beta=h \circ d_1$, and correcting $\alpha$ by $f \circ h$ gives the green section $s$.*

The proof shows something more: each short exact sequence corresponds to an element of $\mathrm{Ext}^1(C,A)$, the class of $\beta$, and the sequence splits if and only if that class is $0$. If it is $0$, the argument above builds a section. Conversely, if there is a section $s$, we can choose $\alpha=s \circ \varepsilon$, and then $\alpha \circ d_1=s \circ \varepsilon \circ d_1=0$, so $\beta=0$.

The class of $\beta$ does not depend on the chosen lift $\alpha$. If $\alpha'$ is another one, $g \circ (\alpha-\alpha')=\varepsilon-\varepsilon=0$, so $\alpha-\alpha'$ lands in $\ker g=\mathrm{Im}\,f$, and since $f$ is injective, $\alpha-\alpha'=f \circ h$ for a homomorphism $h: P_0 \to A$. Then $f \circ (\beta-\beta')=(\alpha-\alpha') \circ d_1=f \circ h \circ d_1$, and since $f$ is injective, $\beta-\beta'=h \circ d_1=d_1^*(h)$, which is in the image of $d_1^*$. That is, $\beta$ and $\beta'$ give the same class in $\mathrm{Ext}^1(C,A)$.

**The two extensions of $\mathbb{Z}_2$ by $\mathbb{Z}_2$.** Let us do the computation with $C=A=\mathbb{Z}_2$ and the resolution $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \xrightarrow{\varepsilon} \mathbb{Z}_2 \to 0$, with $\varepsilon$ the reduction modulo $2$. As in the computation of the previous section, $\mathrm{Hom}(P_1,\mathbb{Z}_2)=\mathrm{Hom}(\mathbb{Z},\mathbb{Z}_2) \cong \mathbb{Z}_2$, identifying each $\beta$ with $\beta(1)$, and $\mathrm{Ext}^1(\mathbb{Z}_2,\mathbb{Z}_2) \cong \mathbb{Z}_2/2\mathbb{Z}_2=\mathbb{Z}_2$, so the class of $\beta$ is simply $\beta(1)$.
- For $0 \to \mathbb{Z}_2 \xrightarrow{1 \mapsto 2} \mathbb{Z}_4 \xrightarrow{g} \mathbb{Z}_2 \to 0$, with $g$ the reduction modulo $2$: the lift $\alpha: \mathbb{Z} \to \mathbb{Z}_4$ must satisfy $g(\alpha(1))=1$, and $\alpha(1)=1$ works. Then $\alpha(d_1(1))=\alpha(2)=2$, which is $f(1)$. So $\beta(1)=1$, and the class is $1 \neq 0$.
- For $0 \to \mathbb{Z}_2 \xrightarrow{1 \mapsto (1,0)} \mathbb{Z}_2 \times \mathbb{Z}_2 \xrightarrow{(a,b) \mapsto b} \mathbb{Z}_2 \to 0$: $\alpha(1)=(0,1)$ works, and $\alpha(2)=(0,0)=f(0)$. So $\beta(1)=0$, and the class is $0$.

With $\alpha(1)=3$ in the first case, or $\alpha(1)=(1,1)$ in the second, we get the same thing, as we should. The number $\beta(1)$ answers the question "does twice an element that projects to $1$ land in the copy of $A$ as $0$ or as $1$?": in $\mathbb{Z}_4$, twice $1$ is $2$, which is the nonzero element of the copy of $\mathbb{Z}_2$, and that is why the pieces stay glued together.

With more work one proves that this correspondence is a bijection between $\mathrm{Ext}^1(C,A)$ and the ways of building a module with $A$ inside and $C$ as the quotient, counted in a suitable way. So the two elements of $\mathrm{Ext}^1(\mathbb{Z}_2,\mathbb{Z}_2)$ correspond to the two extensions from [[Exact Sequences]], as we have just computed: $\mathbb{Z}_2 \times \mathbb{Z}_2$, which is the $0$, and $\mathbb{Z}_4$.

## Exercises

>[!ejercicio] Exercise
> Compute $\mathrm{Ext}^1(\mathbb{Z}_4,\mathbb{Z}_6)$.
>>[!demostracion]- Solution
>> By the theorem, it is $\mathbb{Z}_6/4\mathbb{Z}_6$. The multiples of $4$ in $\mathbb{Z}_6$ are $0,4,8=2,12=0,\dots$, that is, $\{0,2,4\}$. So $\mathrm{Ext}^1(\mathbb{Z}_4,\mathbb{Z}_6) \cong \mathbb{Z}_6/\{0,2,4\} \cong \mathbb{Z}_2$. In general, $\mathrm{Ext}^1(\mathbb{Z}_m,\mathbb{Z}_n) \cong \mathbb{Z}_{\gcd(m,n)}$.

>[!ejercicio] Exercise
> Use the theorem **if Ext¹ vanishes, everything splits** to prove that every short exact sequence $0 \to \mathbb{Z}_3 \to B \to \mathbb{Z}_2 \to 0$ splits.
>>[!demostracion]- Solution
>> $\mathrm{Ext}^1(\mathbb{Z}_2,\mathbb{Z}_3) \cong \mathbb{Z}_3/2\mathbb{Z}_3$. Since $2$ is invertible modulo $3$, $2\mathbb{Z}_3=\mathbb{Z}_3$, and the quotient is $0$. So every sequence of that form splits, and $B \cong \mathbb{Z}_3 \oplus \mathbb{Z}_2 \cong \mathbb{Z}_6$.

>[!ejercicio] Exercise
> Prove that $\mathrm{Ext}^1(\mathbb{Z}_n,B)=0$ for all $n \geq 1$ if and only if $B$ is **divisible**, that is, if for every $b \in B$ and every $n \geq 1$ there is $c \in B$ with $nc=b$.
>>[!demostracion]- Solution
>> By the theorem, $\mathrm{Ext}^1(\mathbb{Z}_n,B) \cong B/nB$, which is $0$ if and only if $nB=B$, that is, if every $b$ is $nc$ for some $c$. Requiring this for every $n$ is the definition of divisible. For example, $\mathbb{Q}$ is divisible and $\mathbb{Z}$ is not.
