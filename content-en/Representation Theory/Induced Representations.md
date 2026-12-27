---
description: "How to build representations of a group from those of a subgroup: the induced representation, the formula for its character and Frobenius reciprocity, with the examples of the permutation representation on the cosets and of the degree 2 representation of S_3 induced from Z_3."
---
A representation of $G$ can be **restricted** to a subgroup $H$: we just look only at the matrices $\rho(h)$ with $h \in H$. The opposite direction is less obvious and much more useful: from a representation of a subgroup $H$, which is usually easier to understand, we build one of all of $G$. This construction, **induction**, together with Frobenius reciprocity, is one of the main tools for finding the irreducible representations of a group.

All groups are finite, and representations are over $\mathbb{C}$, as in the rest of the section. Let $H \leq G$ with index $k=[G:H]$, and let $g_1,\dots,g_k$ be representatives of the left cosets $g_iH$, as in [[Cosets and Lagrange's Theorem]].

## The Construction

Let $\sigma: H \to GL(W)$ be a representation of $H$. The idea is to take one copy of $W$ for each coset, and to have $G$ permute the copies the way it permutes the cosets.

>[!definicion] Definition
> The **induced representation** $\mathrm{Ind}_H^G W$ is the space $V=W_1 \oplus \cdots \oplus W_k$, with $k$ copies of $W$, where we write $g_iw$ for the vector $w$ in the copy $W_i$. For $g \in G$ and each $i$, we write $gg_i=g_jh$ with $h \in H$ and $j$ unique, and we define
> $$
> g·(g_iw)=g_j\big(\sigma(h)w\big).
> $$

The index $j$ is that of the coset containing $gg_i$, and $h=g_j^{-1}gg_i$. Thus $g$ sends the copy $W_i$ to the copy $W_j$, applying the matrix $\sigma(h)$ along the way. We check that it is a representation: if $g'g_j=g_lh'$, then $(g'g)g_i=g_l(h'h)$, and applying $g$ and then $g'$ gives $g_l(\sigma(h')\sigma(h)w)=g_l(\sigma(h'h)w)$, which is the same as applying $g'g$. Its degree is $k·\dim W$.

**The permutation representation on the cosets.** If $W=\mathbb{C}$ is the trivial representation of $H$, each copy is a line, and $g$ sends the line of $g_iH$ to that of $gg_iH$ without multiplying by anything. It is the representation of $G$ that permutes the cosets of $H$. For example, with $H=\{e\}$ we get the [[The Regular Representation|regular representation]].

## The Induced Character

>[!general] Induced Character Formula
>>[!teorema] Theorem
>> If $\psi$ is the character of $\sigma$, the character of $\mathrm{Ind}_H^G W$ is
>> $$
>> \mathrm{Ind}\,\psi(g)=\sum_{\substack{i=1 \\ g_i^{-1}gg_i \in H}}^k \psi(g_i^{-1}gg_i)=\frac{1}{|H|}\sum_{\substack{x \in G \\ x^{-1}gx \in H}} \psi(x^{-1}gx).
>> $$
>
>>[!demostracion] Proof
>> In a basis made of bases of each copy $W_i$, the matrix of $g$ is made of blocks: $g$ sends $W_i$ to $W_j$. The trace only gets contributions from the diagonal blocks, that is, from the $i$ with $j=i$. This happens when $gg_i=g_ih$, that is, when $h=g_i^{-1}gg_i \in H$, and in that case the block is $\sigma(h)$, with trace $\psi(g_i^{-1}gg_i)$. This gives the first formula.
>>
>> For the second, each $x \in G$ can be written as $x=g_ih'$ with $h' \in H$. Then $x^{-1}gx=h'^{-1}(g_i^{-1}gg_i)h'$, which is in $H$ if and only if $g_i^{-1}gg_i$ is, and in that case $\psi(x^{-1}gx)=\psi(g_i^{-1}gg_i)$, because a character is constant on the conjugacy classes of $H$. Thus each $i$ appears $|H|$ times in the sum over $x$.

The construction uses representatives $g_1,\dots,g_k$ chosen in some way, and another choice gives different matrices. But the second formula does not mention the $g_i$, so the character is the same, and by the **multiplicities** from [[Orthogonality Relations]], two representations with the same character are equivalent. That is why we speak of **the** induced representation.

## Frobenius Reciprocity

>[!general] Frobenius Reciprocity
>>[!teorema] Theorem
>> Let $\psi$ be a character of $H$ and $\chi$ a character of $G$. Then
>> $$
>> \langle \mathrm{Ind}\,\psi,\chi \rangle_G=\langle \psi,\chi|_H \rangle_H,
>> $$
>> where $\chi|_H$ is the restriction of $\chi$ to $H$.
>
>>[!demostracion] Proof
>> By the second formula for the induced character,
>> $$
>> \langle \mathrm{Ind}\,\psi,\chi \rangle_G=\frac{1}{|G|}\sum_{g \in G}\frac{1}{|H|}\sum_{\substack{x \in G \\ x^{-1}gx \in H}}\psi(x^{-1}gx)\overline{\chi(g)}.
>> $$
>> We change the order of summation: for each fixed $x$, we write $h=x^{-1}gx$, which runs through $H$ as $g=xhx^{-1}$ runs through the elements with $x^{-1}gx \in H$. Since $\chi$ is constant on the conjugacy classes of $G$, $\chi(g)=\chi(h)$. Hence
>> $$
>> \langle \mathrm{Ind}\,\psi,\chi \rangle_G=\frac{1}{|G||H|}\sum_{x \in G}\sum_{h \in H}\psi(h)\overline{\chi(h)}=\frac{1}{|H|}\sum_{h \in H}\psi(h)\overline{\chi(h)}=\langle \psi,\chi|_H \rangle_H.
>> $$

With the **multiplicities** theorem from [[Orthogonality Relations]], this says: if $\chi$ is irreducible, the number of times it appears in the representation induced from $\psi$ is the same as the number of times $\psi$ appears in the restriction of $\chi$.

## An Example: S_3 from Z_3

Let $G=S_3$ and $H=A_3=\{e,c,c^2\}$, with $c=(1\,2\,3)$, which is cyclic of order $3$. Let $\omega=e^{2\pi i/3}$ and let $\psi$ be the degree $1$ character of $H$ with $\psi(c)=\omega$ and $\psi(c^2)=\omega^2$. The index is $2$, with representatives $e$ and $(1\,2)$.

- At $e$, the induced character is $2·\psi(e)=2$.
- At a transposition $t$, no conjugate of $t$ lies in $A_3$, so it is $0$.
- At $c$, the two conjugates are $c$ and $(1\,2)c(1\,2)=c^2$, so it is $\omega+\omega^2=-1$.

This is the character $(2,0,-1)$ of the triangle, from the table of $S_3$ in [[Character Tables]].

We can also write down the matrices. Let $t=(1\,2)$, with $g_1=e$ and $g_2=t$, and let $w=1 \in W=\mathbb{C}$, so that the basis of $V$ consists of $e\,w$ and $t\,w$, the vector $w$ in each of the two copies. Since $tct=c^{-1}=c^2$, we have $ct=t(tct)=tc^2$. With the rule from the definition:
- $c·(e\,w)$: $ce=e\,c$, so $c$ sends the first copy to itself, multiplying by $\psi(c)=\omega$.
- $c·(t\,w)$: $ct=t\,c^2$, so $c$ sends the second copy to itself, multiplying by $\psi(c^2)=\omega^2$.
- $t·(e\,w)$: $te=t\,e$, so $t$ sends the first copy to the second, multiplying by $\psi(e)=1$.
- $t·(t\,w)$: $tt=e\,e$, so $t$ sends the second copy to the first, multiplying by $1$.

Thus
$$
c \mapsto \begin{pmatrix} \omega & 0 \\ 0 & \omega^2 \end{pmatrix}, \qquad t \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix},
$$
with traces $\omega+\omega^2=-1$ and $0$, as the formula says. These are the matrices of $\rho_1$ in [[Representations of the Dihedral Groups]], with $n=3$: the triangle written in a basis in which the rotation is diagonal. Thus the irreducible representation of degree $2$ of $S_3$ is obtained by inducing a degree $1$ character of the subgroup of rotations. By Frobenius reciprocity, this also says that the restriction of the triangle representation to $A_3$ contains $\psi$ once, and the same holds for its conjugate $\overline{\psi}$.

![[representaciones-inducida-s3.svg|Two boxes, e W over A sub 3 and t W over t A sub 3. Above each box there is a blue loop: c times omega on the first and c times omega squared on the second. Two orange arrows, labeled t times 1, go from one box to the other in both directions|520]]

*One copy of $W$ for each coset, $A_3$ and $tA_3$, in gray. The rotation $c$, in blue, leaves each copy in its place and multiplies it by $\omega$ or by $\omega^2$; the transposition $t$, in orange, swaps the copies without multiplying by anything. These are the two matrices above.*

## Exercises

>[!ejercicio] Exercise
> Compute the character induced from the trivial character of $A_3$ to $S_3$ and decompose it.
>>[!demostracion]- Solution
>> With the first formula: at $e$ it is $2$, on the transpositions $0$, and on the $3$-cycles $1+1=2$. The character $(2,0,2)$ is the sum of the trivial one $(1,1,1)$ and the sign $(1,-1,1)$. It is the representation of $S_3$ that permutes the two cosets of $A_3$.

>[!ejercicio] Exercise
> Use Frobenius reciprocity to prove that every irreducible representation of $G$ appears in the representation induced from some irreducible of $H$.
>>[!demostracion]- Solution
>> Let $\chi$ be an irreducible of $G$. Its restriction to $H$ is a representation of $H$ other than $0$, so by Maschke it contains some irreducible $\psi$ of $H$, with $\langle \psi,\chi|_H \rangle_H \geq 1$. By reciprocity, $\langle \mathrm{Ind}\,\psi,\chi \rangle_G \geq 1$, so $\chi$ appears in $\mathrm{Ind}\,\psi$.

>[!ejercicio] Exercise
> Prove that the degree of an irreducible representation of $G$ is at most $[G:H]$ if $H$ is abelian.
>>[!demostracion]- Solution
>> The irreducibles of an abelian group have degree $1$, by [[Schur's Lemma]]. By the previous exercise, every irreducible $\chi$ of $G$ appears in $\mathrm{Ind}\,\psi$ for some $\psi$ of degree $1$, whose degree is $[G:H]·1$. Hence $\chi(e) \leq [G:H]$.
