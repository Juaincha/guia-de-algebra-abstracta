---
description: "Injective modules, the arrows-reversed version of projective modules: every homomorphism into them extends, Hom(-,I) is exact, sequences that start with them split, and over Z they are exactly the divisible groups."
---
A projective module is one from which every homomorphism can be **lifted** through a surjection. If we reverse all the arrows in that definition, surjections become injections and lifting becomes **extending**. The result is the injective modules. Many things from [[Projective Modules]] have an injective version, with the same proof and the arrows reversed, but the examples are very different.

## Definition

>[!definicion] Definition
> A module $I$ is **injective** if, for every injective homomorphism $f: A \to B$ and every homomorphism $\varphi: A \to I$, there is a homomorphism $\psi: B \to I$ with $\psi \circ f=\varphi$.

![[homologica-extension-inyectivo.svg|A triangle with I at the top left, A at the bottom left and B at the bottom right; an arrow from 0 to A, an orange arrow f from A to B, a blue arrow phi from A up to I, and a dotted arrow psi from B to I|330]]

*Given the orange injection $f$ and the blue homomorphism $\varphi$, the dotted arrow $\psi$ exists and closes the triangle: $\psi \circ f=\varphi$. It is the lifting triangle of projective modules, with the arrows reversed.*

Thinking of $A$ as a submodule of $B$, via $f$, the definition says that every homomorphism defined on the submodule $A$ can be **extended** to all of $B$. For example, in linear algebra, every linear map defined on a subspace extends to the whole space: we complete a basis of the subspace to a basis of the space and send the rest of the basis to $0$. So **every vector space is injective** over its field. Over $\mathbb{Z}$ something very different happens.

**$\mathbb{Z}$ is not injective.** Let $f: \mathbb{Z} \to \mathbb{Z}$ be multiplication by $2$, which is injective, and let $\varphi=\mathrm{id}: \mathbb{Z} \to \mathbb{Z}$. An extension $\psi$ would satisfy $\psi(2)=\psi(f(1))=\varphi(1)=1$, but $\psi(2)=2\psi(1)$ is even. In words: the identity homomorphism of the subgroup $2\mathbb{Z} \cong \mathbb{Z}$, which sends $2$ to $1$, does not extend to $\mathbb{Z}$, because that would require "dividing $1$ by $2$" inside $\mathbb{Z}$.

## Properties

Comparing with the theorem **Hom(-,N) is left exact** from [[Hom Functors]], saying that $I$ is injective is saying that, for every short exact sequence $0 \to A \xrightarrow{f} B \to C \to 0$, the arrow $f^*: \mathrm{Hom}(B,I) \to \mathrm{Hom}(A,I)$ is surjective. That is, $\mathrm{Hom}(-,I)$ preserves short exact sequences.

>[!general] Sequences that start with an injective split
>>[!teorema] Theorem
>> If $I$ is injective, every short exact sequence $0 \to I \xrightarrow{f} B \xrightarrow{g} C \to 0$ splits.
>
>>[!demostracion] Proof
>> Since $f$ is injective and $I$ is injective, the identity $\mathrm{id}_I: I \to I$ extends: there is $r: B \to I$ with $r \circ f=\mathrm{id}_I$. It is a retraction, so the sequence splits by the **splitting lemma** from [[Split Exact Sequences]].

For projectives, the section came from lifting the identity of the module at the end. For injectives, the retraction comes from extending the identity of the module at the beginning. It is the same proof, with the arrows reversed.

>[!general] Injectives over Z are divisible
>>[!teorema] Theorem
>> Every injective abelian group is divisible: for every $x$ and every $n \geq 1$ there is $y$ with $ny=x$.
>
>>[!demostracion] Proof
>> Let $I$ be injective, $x \in I$ and $n \geq 1$. Let $f: \mathbb{Z} \to \mathbb{Z}$ be multiplication by $n$, which is injective, and let $\varphi: \mathbb{Z} \to I$ be the homomorphism with $\varphi(1)=x$. By injectivity, there is $\psi: \mathbb{Z} \to I$ with $\psi(n)=\psi(f(1))=\varphi(1)=x$. With $y=\psi(1)$ we have $ny=\psi(n)=x$.

The converse is also true: every divisible abelian group is injective. The problem is that the definition asks to extend homomorphisms from **any** submodule of **any** module, and that is a lot to check. **Baer's criterion** says that a very particular case is enough: the submodules of $R$, that is, its ideals.

## Baer's criterion

>[!general] Baer's criterion
>>[!teorema] Theorem
>> A module $I$ is injective if and only if, for every ideal $J$ of $R$, every homomorphism $J \to I$ extends to a homomorphism $R \to I$.
>
>>[!demostracion] Proof
>> **$\Rightarrow$.** It is the definition applied to the inclusion $J \to R$, which is injective.
>>
>> **$\Leftarrow$.** Let $f: A \to B$ be injective and let $\varphi: A \to I$. Identifying $A$ with its image $f(A)$, we may assume that $A$ is a submodule of $B$ and that $f$ is the inclusion. The idea is to extend $\varphi$ one element at a time, and to use [[Zorn's Lemma]] to reach all of $B$.
>>
>> Let $\mathcal{E}$ be the set of pairs $(A',\varphi')$, with $A'$ a submodule of $B$ that contains $A$ and $\varphi': A' \to I$ a homomorphism that extends $\varphi$. We order it by saying that $(A',\varphi') \preceq (A'',\varphi'')$ if $A' \subseteq A''$ and $\varphi''$ extends $\varphi'$. It is nonempty, because it contains $(A,\varphi)$. If $\mathcal{C}$ is a nonempty chain, the union $U$ of its submodules is a submodule, because any two elements of $U$ lie in the same $A'$ of the chain, and on $U$ we define $\varphi_U(x)=\varphi'(x)$ for any $(A',\varphi')$ in the chain with $x \in A'$. It does not depend on which one, because of any two pairs in the chain one extends the other. So $(U,\varphi_U)$ is an upper bound. By Zorn's lemma, there is a maximal pair $(A_0,\varphi_0)$.
>>
>> It remains to see that $A_0=B$. Suppose not, and let $b \in B$ with $b \notin A_0$. Let
>> $$
>> J=\{r \in R \mid rb \in A_0\},
>> $$
>> which is an ideal of $R$, and let $h: J \to I$, $h(r)=\varphi_0(rb)$, which is a homomorphism. By the hypothesis, $h$ extends to $H: R \to I$. Let $x=H(1)$, so that $h(r)=H(r·1)=rx$ for every $r \in J$. On the submodule $A_0+Rb$ we define
>> $$
>> \varphi_1(a+rb)=\varphi_0(a)+rx.
>> $$
>> It is well defined: if $a+rb=a'+r'b$, then $(r-r')b=a'-a \in A_0$, so $r-r' \in J$, and
>> $$
>> \varphi_0(a')-\varphi_0(a)=\varphi_0((r-r')b)=h(r-r')=(r-r')x,
>> $$
>> that is, $\varphi_0(a)+rx=\varphi_0(a')+r'x$. It is a homomorphism and it extends $\varphi_0$, but $A_0+Rb$ is bigger than $A_0$, which contradicts the maximality of $(A_0,\varphi_0)$. So $A_0=B$, and $\psi=\varphi_0$ is the extension we were looking for.

The key step is the last one: to extend $\varphi_0$ to a new element $b$, we have to decide where $b$ goes, and the only constraint is that the multiples $rb$ that were already in $A_0$ go where they already went. That constraint is a homomorphism defined on the ideal $J$, and Baer's hypothesis is exactly what lets us meet it.

Over $\mathbb{Z}$, the ideals are the $n\mathbb{Z}$, and extending a homomorphism $n\mathbb{Z} \to I$ is exactly dividing by $n$ in $I$. That gives the complete characterization.

>[!general] Injectives over the integers
>>[!teorema] Theorem
>> An abelian group is injective if and only if it is divisible.
>
>>[!demostracion] Proof
>> That injectives are divisible is the theorem **injectives over Z are divisible**. Conversely, let $I$ be divisible. By Baer's criterion, it is enough to extend each homomorphism $h: n\mathbb{Z} \to I$ to $\mathbb{Z}$. If $n=0$, the homomorphism $0$ works. If $n \geq 1$, let $x=h(n)$ and, since $I$ is divisible, let $y$ be such that $ny=x$. Then $H(k)=ky$ is a homomorphism $\mathbb{Z} \to I$, and $H(nk)=nky=kx=k\,h(n)=h(nk)$, so $H$ extends $h$.

The examples in [[Divisible Groups]], such as $\mathbb{Q}$ and $\mathbb{Q}/\mathbb{Z}$, are then injective groups. Finite groups other than $0$ never are: in $\mathbb{Z}_n$, $1$ is not $n$ times anything, because $n·y=0$ for every $y$.

## Exercises

>[!ejercicio] Exercise
> Prove that if $I_1$ and $I_2$ are injective, then $I_1 \oplus I_2$ is injective.
>>[!demostracion]- Solution
>> Let $f: A \to B$ be injective and $\varphi: A \to I_1 \oplus I_2$, with coordinates $\varphi_1$ and $\varphi_2$. Each $\varphi_k$ extends to $\psi_k: B \to I_k$ with $\psi_k \circ f=\varphi_k$. Then $\psi(b)=(\psi_1(b),\psi_2(b))$ satisfies $\psi \circ f=\varphi$.

>[!ejercicio] Exercise
> Prove that if $I$ is injective and $I \subseteq B$, then $B \cong I \oplus B/I$.
>>[!demostracion]- Solution
>> The sequence $0 \to I \to B \to B/I \to 0$, with the inclusion and the projection, is short exact and starts with an injective, so it splits by the previous theorem, and the splitting lemma gives $B \cong I \oplus B/I$. Put another way: an injective module is always a direct summand of any module that contains it.

>[!ejercicio] Exercise
> Prove that $\mathrm{Ext}^1(C,I)=0$ for every $C$ if $I$ is injective.
>>[!demostracion]- Solution
>> Let $\cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \to C \to 0$ be a projective resolution, and let $\beta: P_1 \to I$ with $\beta \circ d_2=0$. Then $\beta$ vanishes on $\mathrm{Im}\,d_2=\ker d_1$, so it defines $\bar{\beta}: P_1/\ker d_1 \to I$. By the first isomorphism theorem, $P_1/\ker d_1 \cong \mathrm{Im}\,d_1 \subseteq P_0$, so $\bar{\beta}$ is a homomorphism defined on a submodule of $P_0$. Since $I$ is injective, it extends to $h: P_0 \to I$, and then $h \circ d_1=\beta$. So $\beta \in \mathrm{Im}\,d_1^*$, and the homology at that place, $\mathrm{Ext}^1(C,I)$, is $0$.
