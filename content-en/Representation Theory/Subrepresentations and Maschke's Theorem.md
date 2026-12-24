---
description: "Subrepresentations, irreducible representations and the direct sum of representations, with Maschke's theorem: every representation of a finite group over the complex numbers is a direct sum of irreducibles."
---
In linear algebra, we understand a matrix by splitting the space into pieces that it respects. The same happens with a representation, but the pieces have to be respected by all the matrices $\rho(g)$ at once. Maschke's theorem says that these pieces are always enough to split the whole representation into pieces that cannot be split any further. Throughout the article, $G$ is a finite group and $\rho: G \to GL(V)$ is a representation, as in [[Definition of a Representation]].

## Subrepresentations

>[!definicion] Definition
> A subspace $W$ of $V$ is **invariant** if $\rho(g)(w) \in W$ for all $g \in G$ and all $w \in W$. In that case, restricting each $\rho(g)$ to $W$ gives a representation of $G$ on $W$, which is called a **subrepresentation**.
>
> The representation $V$ is **irreducible** if $V \neq \{0\}$ and its only invariant subspaces are $\{0\}$ and $V$.

Every representation of degree $1$ is irreducible, because a space of dimension $1$ has no subspaces other than $\{0\}$ and itself.

**Example.** In the permutation representation of $S_3$ on $\mathbb{C}^3$, each $\sigma$ permutes the coordinates.
- The line $L$ spanned by $(1,1,1)$ is invariant, because permuting the coordinates of $(c,c,c)$ does not change it. On it, $S_3$ acts trivially.
- The plane $W=\{(x,y,z) \mid x+y+z=0\}$ is invariant, because permuting the coordinates does not change their sum.

Thus the permutation representation is not irreducible. On the plane $W$, $S_3$ acts as the symmetries of the triangle with vertices $e_1-\frac{1}{3}(1,1,1)$, $e_2-\frac{1}{3}(1,1,1)$ and $e_3-\frac{1}{3}(1,1,1)$, which is the representation of degree $2$ of $D_3$. That representation is irreducible, as we will see in [[Orthogonality Relations]] with a short computation.

## Direct Sum of Representations

>[!definicion] Definition
> If $\rho: G \to GL(V)$ and $\sigma: G \to GL(W)$ are representations, their **direct sum** is the representation on $V \oplus W$ given by $g·(v,w)=(\rho(g)v,\sigma(g)w)$. In terms of matrices, $g$ acts by the block matrix $\begin{pmatrix} \rho(g) & 0 \\ 0 & \sigma(g) \end{pmatrix}$.

If $V=W_1 \oplus W_2$ as a vector space, that is, every $v$ can be written in a unique way as $w_1+w_2$ with $w_i \in W_i$, and both $W_i$ are invariant, then $V$ is equivalent to the direct sum of the subrepresentations $W_1$ and $W_2$: in a basis made of a basis of $W_1$ followed by one of $W_2$, all the matrices $\rho(g)$ are block diagonal. In the example of $S_3$, $\mathbb{C}^3=L \oplus W$, because $(x,y,z)=c(1,1,1)+(x-c,y-c,z-c)$ with $c=\frac{x+y+z}{3}$ is the only possible way of writing it.

## Maschke's Theorem

The idea is that every invariant subspace has an invariant complement. To build it, we choose any complement and **average** it over the group. Here we use that $G$ is finite and that in $\mathbb{C}$ we can divide by $|G|$.

Let us see the averaging in a small case before the proof. Let $\mathbb{Z}_2=\{0,1\}$ act on $\mathbb{C}^2$ by $\rho(1)(x,y)=(y,x)$, which swaps the coordinates, and let $W$ be the line spanned by $(1,1)$, which is invariant. One complement is the $y$-axis, and the projection onto $W$ along it is $P(x,y)=(x,x)$, because $(x,y)=x(1,1)+(0,y-x)$. But the $y$-axis is not invariant, because the swap sends it to the $x$-axis. Averaging $P$ with its swapped version, $\rho(1)P\rho(1)^{-1}(x,y)=\rho(1)P(y,x)=(y,y)$, we get

$$
Q(x,y)=\tfrac{1}{2}\big((x,x)+(y,y)\big)=\left(\tfrac{x+y}{2},\tfrac{x+y}{2}\right),
$$

whose kernel is the line spanned by $(1,-1)$, which is invariant. The averaging corrected the bad choice of complement.

![[representaciones-maschke-promedio.svg|A plane with the diagonal spanned by 1,1 in turquoise, the vertical axis in dashed gray, a curved purple arrow, labeled rho of 1, that takes it to the horizontal axis, also in dashed gray, and the antidiagonal spanned by 1,-1 in orange|420]]

*The invariant line $W$, in turquoise. The first complement, the vertical axis in gray, is not invariant: the coordinate swap $\rho(1)$, the purple arrow, sends it to the horizontal axis. The average of the two projections has as kernel the line $W'$ of $(1,-1)$, in orange, which the swap leaves in place.*

The new complement is invariant because the average no longer prefers either of the two axes: the swap sends $Q$ to itself, so it sends its kernel to itself. The general proof does exactly this, with $|G|$ terms instead of two.

>[!general] Invariant complement
>>[!teorema] Theorem
>> Let $W$ be an invariant subspace of $V$. Then there is an invariant subspace $W'$ with $V=W \oplus W'$.
>
>>[!demostracion] Proof
>> _Any complement._ Let $w_1,\dots,w_k$ be a basis of $W$. Adding vectors of $V$ that are not in the span of the list, one at a time, the list stays independent: if $\sum a_iw_i+bv=0$ with $b \neq 0$, then $v$ would be in the span. By the **exchange lemma**, from [[Vector Spaces over a Field]], this process ends, and we reach a basis $w_1,\dots,w_k,u_1,\dots,u_l$ of $V$. Let $P: V \to V$ be the linear map with $P(w_i)=w_i$ and $P(u_j)=0$. Thus $P(V) \subseteq W$ and $P(w)=w$ for all $w \in W$.
>>
>> _The average._ Let
>>
>> $$
>> Q=\frac{1}{|G|}\sum_{g \in G} \rho(g)\,P\,\rho(g)^{-1}.
>> $$
>>
>> Since $W$ is invariant, $\rho(g)^{-1}=\rho(g^{-1})$ sends $W$ into $W$, $P$ fixes it, and $\rho(g)$ puts it back in place, so each term sends $V$ into $W$ and fixes the $w \in W$. Hence $Q(V) \subseteq W$ and $Q(w)=\frac{1}{|G|}\sum_g w=w$ for $w \in W$. Moreover, $Q$ commutes with the action: for $h \in G$,
>>
>> $$
>> \rho(h)\,Q\,\rho(h)^{-1}=\frac{1}{|G|}\sum_{g \in G} \rho(hg)\,P\,\rho(hg)^{-1}=Q,
>> $$
>>
>> because $g \mapsto hg$ runs through all of $G$ exactly once.
>>
>> _The complement._ Let $W'=\ker Q$. It is invariant: if $Q(v)=0$, then $Q(\rho(h)v)=\rho(h)Q(v)=0$. Every $v$ can be written as $v=Q(v)+(v-Q(v))$, with $Q(v) \in W$ and $Q(v-Q(v))=Q(v)-Q(v)=0$, because $Q$ fixes $Q(v) \in W$. This way of writing it is unique: if $v \in W \cap W'$, then $v=Q(v)=0$. Therefore $V=W \oplus W'$.

>[!general] Maschke's Theorem
>>[!teorema] Theorem
>> Every representation $V \neq \{0\}$ of a finite group is a direct sum of irreducible subrepresentations.
>
>>[!demostracion] Proof
>> By induction on $\dim V$. If $V$ is irreducible, we are done; this includes the case $\dim V=1$. If not, it has an invariant subspace $W$ with $W \neq \{0\}$ and $W \neq V$. By the **invariant complement**, $V=W \oplus W'$ with $W'$ invariant, and both have dimension smaller than that of $V$. By the induction hypothesis, each one is a direct sum of irreducibles, and putting the two sums together we get the one for $V$.

Without the finiteness of the group, the theorem fails. For example, $\mathbb{Z}$ acts on $\mathbb{C}^2$ by $\rho(n)=\begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$. The line spanned by $e_1$ is invariant, but it has no invariant complement, because no vector outside it is an eigenvector of $\rho(1)$. Here there is no way to average: the sum over $\mathbb{Z}$ has infinitely many terms.

It also fails if we cannot divide by $|G|$. Over the field $\mathbb{F}_2=\mathbb{Z}_2$ with two elements, from [[Integral Domains and Fields]], let the group $\mathbb{Z}_2$ act on $\mathbb{F}_2^2$ by swapping coordinates. The line $\{(0,0),(1,1)\}$ is invariant. The only other lines of $\mathbb{F}_2^2$ are those spanned by $(1,0)$ and by $(0,1)$, and the swap sends each one to the other, so neither is an invariant complement. In the proof, the averaging required dividing by $|G|=2$, which in $\mathbb{F}_2$ is $0$.

In the language of [[Semisimple Modules]], Maschke's theorem says that the representations of a finite group are semisimple modules.

## Exercises

>[!ejercicio] Exercise
> Let $\mathbb{Z}_2=\{0,1\}$ act on $\mathbb{C}^2$ by swapping the coordinates. Decompose this representation into irreducibles.
>>[!demostracion]- Solution
>> The lines spanned by $(1,1)$ and $(1,-1)$ are invariant: the swap fixes $(1,1)$ and sends $(1,-1)$ to $-(1,-1)$. Since $(x,y)=\frac{x+y}{2}(1,1)+\frac{x-y}{2}(1,-1)$, in a unique way, $\mathbb{C}^2$ is their direct sum. The first is the trivial representation, and the second is the one of degree $1$ with $\rho(1)=-1$.

>[!ejercicio] Exercise
> Prove that if $V$ is irreducible, then for every $v \neq 0$, the vectors $\rho(g)(v)$ with $g \in G$ span $V$.
>>[!demostracion]- Solution
>> The subspace spanned by the $\rho(g)(v)$ is invariant, because $\rho(h)\rho(g)(v)=\rho(hg)(v)$, and it is not $\{0\}$, because it contains $\rho(e)(v)=v$. Since $V$ is irreducible, it is all of $V$. In particular, the degree of an irreducible is at most $|G|$.

>[!ejercicio] Exercise
> In the proof of the **invariant complement**, check that $Q \circ Q=Q$.
>>[!demostracion]- Solution
>> For all $v$, $Q(v) \in W$, and $Q$ fixes the elements of $W$, so $Q(Q(v))=Q(v)$. A linear map with $Q \circ Q=Q$ is called a **projection**: here it projects onto $W$ along $W'$.
