---
description: "The first orthogonality relation for irreducible characters, proved with Schur's lemma, and its consequences: the multiplicities in a decomposition are computed with an inner product, the character determines the representation, and there is a criterion for irreducibility."
---
This is the theorem that makes characters useful. It says that the characters of the irreducible representations behave like orthonormal vectors, and from this we get a way of computing how any representation decomposes, without choosing bases or searching for subspaces. Throughout the article, $G$ is a finite group and representations are over $\mathbb{C}$.

## The Inner Product of Functions

>[!definicion] Definition
> For functions $\varphi,\psi: G \to \mathbb{C}$, let
>
> $$
> \langle \varphi,\psi \rangle=\frac{1}{|G|}\sum_{g \in G}\varphi(g)\,\overline{\psi(g)}.
> $$

It satisfies $\langle \varphi,\varphi \rangle=\frac{1}{|G|}\sum|\varphi(g)|^2 \geq 0$, with equality only if $\varphi=0$; it is linear in the first function, and $\langle \psi,\varphi \rangle=\overline{\langle \varphi,\psi \rangle}$. For characters, since $\overline{\chi'(g)}=\chi'(g^{-1})$, we have $\langle \chi,\chi' \rangle=\frac{1}{|G|}\sum_g\chi(g)\chi'(g^{-1})$. If $\varphi$ and $\psi$ are class functions, the sum can be grouped by conjugacy classes: $\langle \varphi,\psi \rangle=\frac{1}{|G|}\sum_{C}|C|\,\varphi(C)\overline{\psi(C)}$.

Before the theorem, let us look at it in the table of $S_3$ from [[Characters]]. The trivial and sign characters take the values $1,1,1$ and $1,-1,1$ on classes of sizes $1,3,2$, so

$$
\langle \chi_{\mathrm{triv}},\chi_{\mathrm{sgn}} \rangle=\frac{1}{6}\big(1·1·1+3·1·(-1)+2·1·1\big)=0, \qquad \langle \chi_{\mathrm{sgn}},\chi_{\mathrm{sgn}} \rangle=\frac{1}{6}(1+3+2)=1.
$$

In $\mathbb{Z}_3$, with $\omega=e^{2\pi i/3}$, the trivial character $(1,1,1)$ and the character $(1,\omega,\omega^2)$ give $\frac{1}{3}(1+\overline{\omega}+\overline{\omega^2})=0$, because the three cube roots of unity add up to $0$. The theorem says that this is no coincidence: distinct irreducible characters are always perpendicular.

The idea of the proof is the averaging from [[Subrepresentations and Maschke's Theorem]]. If we take any linear map $A$ between the spaces of two representations and average it over the group, we get a homomorphism of representations. By [[Schur's Lemma]], between non-equivalent irreducibles the only homomorphism is $0$, and from an irreducible to itself there are only multiples of the identity. When we write these two statements entry by entry, sums over $G$ of products of matrix entries appear, and adding up the diagonal ones we get the traces, that is, the characters.

## The Theorem

>[!general] Orthogonality of characters
>>[!teorema] Theorem
>> Let $\chi$ and $\chi'$ be the characters of two irreducible representations $\rho$ and $\sigma$. Then $\langle \chi,\chi' \rangle=1$ if $\rho$ and $\sigma$ are equivalent, and $\langle \chi,\chi' \rangle=0$ if they are not.
>
>>[!demostracion] Proof
>> Let $V$ and $W$ be the spaces of $\rho$ and $\sigma$, of degrees $n$ and $m$, with fixed bases, so that each $\rho(g)$ and $\sigma(g)$ is a matrix. For any $n \times m$ matrix $A$, let
>>
>> $$
>> \tilde{A}=\frac{1}{|G|}\sum_{g \in G}\rho(g)\,A\,\sigma(g)^{-1}.
>> $$
>>
>> _$\tilde{A}$ is a homomorphism of representations from $W$ to $V$._ For $h \in G$, $\rho(h)\tilde{A}\sigma(h)^{-1}=\frac{1}{|G|}\sum_g\rho(hg)A\sigma(hg)^{-1}=\tilde{A}$, because $g \mapsto hg$ runs through $G$. That is, $\rho(h)\tilde{A}=\tilde{A}\sigma(h)$.
>>
>> _The entries of $\tilde{A}$._ Take $A=E_{jk}$, the matrix with a $1$ in position $(j,k)$ and zeros elsewhere. Then the $(i,l)$ entry of $\tilde{A}$ is
>>
>> $$
>> \tilde{A}_{il}=\frac{1}{|G|}\sum_{g \in G}\rho(g)_{ij}\,\sigma(g^{-1})_{kl}.
>> $$
>>
>> Taking $j=i$ and $l=k$ and summing over all $i$ and $k$, the right-hand side is $\frac{1}{|G|}\sum_g\chi(g)\chi'(g^{-1})=\langle \chi,\chi' \rangle$. That is,
>>
>> $$
>> \langle \chi,\chi' \rangle=\sum_{i,k}\left(\widetilde{E_{ik}}\right)_{ik}.
>> $$
>>
>> _If they are not equivalent._ By **Schur's lemma**, each $\widetilde{E_{ik}}$ is $0$, and $\langle \chi,\chi' \rangle=0$.
>>
>> _If they are equivalent._ They have the same character, so we may assume $\sigma=\rho$ and $m=n$. By **Schur's lemma**, $\widetilde{E_{ik}}=\lambda I$, and taking traces, $n\lambda=\mathrm{tr}\,\widetilde{E_{ik}}=\frac{1}{|G|}\sum_g\mathrm{tr}(\rho(g)E_{ik}\rho(g)^{-1})=\mathrm{tr}\,E_{ik}$, which is $1$ if $i=k$ and $0$ otherwise. Hence the $(i,k)$ entry of $\widetilde{E_{ik}}$ is $\frac{1}{n}$ if $i=k$, and $0$ if $i \neq k$, because $\lambda=0$ in that case. Adding up, $\langle \chi,\chi \rangle=n·\frac{1}{n}=1$.

## Consequences

By **Maschke's theorem** from [[Subrepresentations and Maschke's Theorem]], every representation $V$ is a direct sum of irreducibles. Grouping together the equivalent ones, $V$ is equivalent to $m_1V_1 \oplus \cdots \oplus m_kV_k$, where $V_1,\dots,V_k$ are pairwise non-equivalent irreducibles and $m_iV_i$ means $V_i$ repeated $m_i$ times. If $\chi_i$ is the character of $V_i$, that of $V$ is $\chi=m_1\chi_1+\cdots+m_k\chi_k$.

>[!general] Multiplicities
>>[!teorema] Theorem
>> Let $V$ be a representation with character $\chi$, and let $U$ be irreducible with character $\psi$. Then, in any decomposition of $V$ into irreducibles, the number of summands equivalent to $U$ is $\langle \chi,\psi \rangle$. In particular:
>> 1. Two representations with the same character are equivalent.
>> 2. $\langle \chi,\chi \rangle=m_1^2+\cdots+m_k^2$, so $V$ is irreducible if and only if $\langle \chi,\chi \rangle=1$.
>
>>[!demostracion] Proof
>> If $\chi=\sum m_i\chi_i$, by the **orthogonality of characters**, $\langle \chi,\psi \rangle=\sum m_i\langle \chi_i,\psi \rangle$, and the only term that is not $0$ is the one of the $V_i$ equivalent to $U$, if there is one, which equals $m_i$. This number depends only on $\chi$, not on the decomposition.
>> 1. If $V$ and $V'$ have the same character, each irreducible appears the same number of times in both, so they are equivalent to the same direct sum.
>> 2. $\langle \chi,\chi \rangle=\sum_{i,j}m_im_j\langle \chi_i,\chi_j \rangle=\sum m_i^2$. This sum is $1$ if and only if there is a single summand, that is, if $V$ is irreducible.

**Example.** The triangle character of $S_3$ takes the values $2$, $0$ and $-1$ on the classes of sizes $1$, $3$ and $2$. Hence

$$
\langle \chi_3,\chi_3 \rangle=\frac{1}{6}\left(1·4+3·0+2·1\right)=1,
$$

and the representation of the triangle is irreducible. The permutation character takes the values $3,1,0$, so its product with the trivial one is $\frac{1}{6}(3+3+0)=1$ and with the triangle one it is $\frac{1}{6}(6+0+0)=1$: it contains each of them once, as we already knew.

**An example without knowing the answer.** $S_3$ permutes the variables of polynomials in $x_1,x_2,x_3$, and in particular it acts on the space of dimension $6$ with basis $x_1^2,x_2^2,x_3^2,x_1x_2,x_1x_3,x_2x_3$, sending each monomial to another monomial. It is a permutation representation, so its character counts the fixed monomials:
- The identity fixes all $6$.
- $(1\,2)$ fixes $x_3^2$ and $x_1x_2$, and swaps $x_1^2$ with $x_2^2$ and $x_1x_3$ with $x_2x_3$: its value is $2$.
- $(1\,2\,3)$ fixes no monomial: its value is $0$.

With the character $(6,2,0)$, on classes of sizes $1,3,2$,
$$
\langle \chi,\chi_{\mathrm{triv}} \rangle=\tfrac{1}{6}(6+6+0)=2, \qquad \langle \chi,\chi_{\mathrm{sgn}} \rangle=\tfrac{1}{6}(6-6+0)=0, \qquad \langle \chi,\chi_3 \rangle=\tfrac{1}{6}(12+0+0)=2.
$$
Thus the space is two copies of the trivial representation plus two copies of the triangle one, and the degrees match: $2·1+2·2=6$. The two copies of the trivial one can be taken to be the lines spanned by $x_1^2+x_2^2+x_3^2$ and by $x_1x_2+x_1x_3+x_2x_3$, which do not change when the variables are permuted, but the computation gave the number of copies without having to find them.

## Exercises

>[!ejercicio] Exercise
> Use the irreducibility criterion to prove that the permutation representation of $S_3$ is not irreducible.
>>[!demostracion]- Solution
>> Its character takes the values $3,1,0$ on the classes of sizes $1,3,2$, so $\langle \chi,\chi \rangle=\frac{1}{6}(9+3+0)=2 \neq 1$. It is the sum of two distinct irreducibles, $1^2+1^2=2$.

>[!ejercicio] Exercise
> Let $V$ be the representation of $\mathbb{Z}_4$ on $\mathbb{C}^2$ by rotations, with character $(2,0,-2,0)$. Compute its decomposition with inner products.
>>[!demostracion]- Solution
>> The irreducible characters are $\psi_j(k)=i^{jk}$. With $\chi=(2,0,-2,0)$: $\langle \chi,\psi_0 \rangle=\frac{1}{4}(2-2)=0$, $\langle \chi,\psi_1 \rangle=\frac{1}{4}(2+(-2)\overline{(-1)})=\frac{1}{4}(2+2)=1$, $\langle \chi,\psi_2 \rangle=\frac{1}{4}(2-2)=0$ and $\langle \chi,\psi_3 \rangle=1$. Hence $V \cong \psi_1 \oplus \psi_3$.

>[!ejercicio] Exercise
> Prove that if $\chi$ is an irreducible character and $\lambda$ is a character of degree $1$, then $\chi\lambda$ is an irreducible character.
>>[!demostracion]- Solution
>> If $\rho$ has character $\chi$, the function $g \mapsto \lambda(g)\rho(g)$ is a representation, because $\lambda$ is a homomorphism to $\mathbb{C}^{\times}$ that commutes with everything, and its character is $\chi\lambda$. Since $|\lambda(g)|=1$, $\langle \chi\lambda,\chi\lambda \rangle=\frac{1}{|G|}\sum|\chi(g)|^2|\lambda(g)|^2=\langle \chi,\chi \rangle=1$.
