---
description: "The Tor functors, which measure how much exactness the tensor product loses: their definition through a projective resolution, the computation of Tor₁(Z_n,B) as the elements of B killed by n, which is where the name comes from, and flat modules."
---
The tensor product is right exact but not left exact, as we saw in [[Tensor Product]]. The functors $\mathrm{Tor}_n(A,B)$ measure that failure, in the same way that [[The Ext Functors]] measure that of $\mathrm{Hom}$: we take a projective resolution of $A$, apply $-\otimes B$ to it, and compute the homology. The name comes from **torsion**, and the main computation of this article explains why.

## Definition

Let $\cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} A \to 0$ be a projective resolution, as in [[Projective Resolutions]]. We delete $A$ and apply $-\otimes B$:
$$
\cdots \to P_2 \otimes B \xrightarrow{\ d_2 \otimes \mathrm{id}\ } P_1 \otimes B \xrightarrow{\ d_1 \otimes \mathrm{id}\ } P_0 \otimes B \to 0.
$$
Now the arrows keep the same direction as in the resolution. It is a complex, because $(d_n \otimes \mathrm{id}) \circ (d_{n+1} \otimes \mathrm{id})=(d_n \circ d_{n+1}) \otimes \mathrm{id}=0$.

>[!definicion] Definition
> The module $\mathrm{Tor}_n(A,B)$ is the homology of that complex at $P_n \otimes B$:
> $$
> \mathrm{Tor}_n(A,B)=\frac{\ker(d_n \otimes \mathrm{id})}{\mathrm{Im}\,(d_{n+1} \otimes \mathrm{id})},
> $$
> with $d_0 \otimes \mathrm{id}=0$.

As with $\mathrm{Ext}$, the result does not depend on the chosen resolution, although we do not prove it here.

>[!general] Tor₀ is the tensor product
>>[!teorema] Theorem
>> $\mathrm{Tor}_0(A,B) \cong A \otimes B$.
>
>>[!demostracion] Proof
>> The sequence $P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} A \to 0$ is exact. Since the tensor product is commutative, in the sense that $X \otimes B \cong B \otimes X$ via $x \otimes b \mapsto b \otimes x$, the theorem **the tensor product is right exact** also holds when tensoring on the right, and
>> $$
>> P_1 \otimes B \xrightarrow{\ d_1 \otimes \mathrm{id}\ } P_0 \otimes B \xrightarrow{\ \varepsilon \otimes \mathrm{id}\ } A \otimes B \to 0
>> $$
>> is exact. So $\varepsilon \otimes \mathrm{id}$ is surjective with kernel $\mathrm{Im}\,(d_1 \otimes \mathrm{id})$, and by the first isomorphism theorem, $A \otimes B \cong (P_0 \otimes B)/\mathrm{Im}\,(d_1 \otimes \mathrm{id})$, which is $\mathrm{Tor}_0(A,B)$.

## Torsion

>[!general] Tor of a cyclic group
>>[!teorema] Theorem
>> Let $B$ be an abelian group and let $n \geq 1$. Then $\mathrm{Tor}_1(\mathbb{Z}_n,B) \cong \{b \in B \mid nb=0\}$, and $\mathrm{Tor}_k(\mathbb{Z}_n,B)=0$ for $k \geq 2$.
>
>>[!demostracion] Proof
>> We use the resolution $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z} \to \mathbb{Z}_n \to 0$. Applying $-\otimes B$ gives
>> $$
>> 0 \to \mathbb{Z} \otimes B \xrightarrow{\ (\cdot n) \otimes \mathrm{id}\ } \mathbb{Z} \otimes B \to 0.
>> $$
>> By the theorem **product with the ring**, $\mathbb{Z} \otimes B \cong B$ via $k \otimes b \mapsto kb$, and with that identification the arrow sends $1 \otimes b \mapsto n \otimes b=1 \otimes nb$, that is, it is multiplication by $n$ on $B$. The homology at the first place is its kernel, $\{b \in B \mid nb=0\}$, and the following places are $0$.

The elements $b$ with $nb=0$ are the **torsion** elements of $B$ whose order divides $n$. Hence the name: $\mathrm{Tor}_1(\mathbb{Z}_n,B)$ is the part of the torsion of $B$ that $\mathbb{Z}_n$ "sees". Some cases:
- $\mathrm{Tor}_1(\mathbb{Z}_n,\mathbb{Z})=0$ and $\mathrm{Tor}_1(\mathbb{Z}_n,\mathbb{Q})=0$, because these groups are torsion-free.
- $\mathrm{Tor}_1(\mathbb{Z}_m,\mathbb{Z}_n) \cong \mathbb{Z}_{\gcd(m,n)}$, because the $b \in \mathbb{Z}_n$ with $mb=0$ form the cyclic subgroup of order $\gcd(m,n)$.
- $\mathrm{Tor}_1(\mathbb{Z}_n,\mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}_n$, because the elements of $\mathbb{Q}/\mathbb{Z}$ with $nb=0$ are the classes of $0,\frac{1}{n},\dots,\frac{n-1}{n}$.

The connection with the example at the end of [[Tensor Product]] is direct: when we tensor $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z}$ with $B$, the remaining arrow is multiplication by $n$ on $B$, and what keeps it from being injective is exactly its kernel, $\mathrm{Tor}_1(\mathbb{Z}_n,B)$.

## Flat modules

>[!definicion] Definition
> A module $M$ is **flat** if $M \otimes -$ preserves injectivity: if $f: A \to B$ is injective, then $\mathrm{id} \otimes f: M \otimes A \to M \otimes B$ is also injective.

For a flat module, the tensor product preserves all exact sequences, and the $\mathrm{Tor}_n(A,M)$ with $n \geq 1$ are $0$. For example:
- **$R$ is flat**, because $R \otimes A \cong A$, and with that identification $\mathrm{id} \otimes f$ is $f$ itself.
- **$\mathbb{Z}_n$ is not flat** over $\mathbb{Z}$, for $n \geq 2$: the example at the end of [[Tensor Product]] shows that $\mathbb{Z}_2 \otimes -$ turns the injection $\cdot 2: \mathbb{Z} \to \mathbb{Z}$ into the map $0$.
- **$\mathbb{Q}$ is flat** over $\mathbb{Z}$. We do not prove it, but it is consistent with $\mathrm{Tor}_1(\mathbb{Z}_n,\mathbb{Q})=0$.

Every projective module is flat, but not the other way around: $\mathbb{Q}$ is flat and is not projective. To see that it is not projective, suppose that $\mathbb{Q} \oplus Q$ is free, as in the characterization in [[Projective Modules]], with basis $\{e_i\}$. Each coordinate $\pi_i$ in that basis, restricted to $\mathbb{Q}$, is a homomorphism $\mathbb{Q} \to \mathbb{Z}$. But the only homomorphism $\varphi: \mathbb{Q} \to \mathbb{Z}$ is $0$: if $\varphi(q)=k \neq 0$, let $x=\varphi\left(\frac{q}{2k}\right) \in \mathbb{Z}$. Then $2k·x=\varphi(q)=k$, so $2x=1$, which is impossible for an integer. So all the coordinates of each $(q,0)$ are $0$, hence $(q,0)=0$ for every $q \in \mathbb{Q}$, a contradiction.

## Exercises

>[!ejercicio] Exercise
> Compute $\mathrm{Tor}_1(\mathbb{Z}_6,\mathbb{Z}_4)$ and $\mathrm{Tor}_1(\mathbb{Z}_6,\mathbb{Z}_2 \oplus \mathbb{Z}_3 \oplus \mathbb{Z})$.
>>[!demostracion]- Solution
>> The $b \in \mathbb{Z}_4$ with $6b=0$ are those with $2b=0$, that is, $\{0,2\}$, so the first one is $\mathbb{Z}_2$. In the second, $6b=0$ in each coordinate: in $\mathbb{Z}_2$ and in $\mathbb{Z}_3$ it always holds, and in $\mathbb{Z}$ only for $0$. So it is $\mathbb{Z}_2 \oplus \mathbb{Z}_3 \cong \mathbb{Z}_6$.

>[!ejercicio] Exercise
> Prove that $\mathrm{Tor}_1(\mathbb{Z}_m,\mathbb{Z}_n)$ and $\mathbb{Z}_m \otimes \mathbb{Z}_n$ are isomorphic.
>>[!demostracion]- Solution
>> By the theorem **product of cyclic groups**, $\mathbb{Z}_m \otimes \mathbb{Z}_n \cong \mathbb{Z}_d$ with $d=\gcd(m,n)$. By the computation in this article, $\mathrm{Tor}_1(\mathbb{Z}_m,\mathbb{Z}_n)$ consists of the $b \in \mathbb{Z}_n$ with $mb \equiv 0 \pmod n$, that is, the multiples of $n/d$, which form a cyclic group of order $d$. Both are $\mathbb{Z}_d$.

>[!ejercicio] Exercise
> Prove that if $M$ is flat and $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ is short exact, then $0 \to M \otimes A \to M \otimes B \to M \otimes C \to 0$ is too.
>>[!demostracion]- Solution
>> By the theorem **the tensor product is right exact**, the sequence is exact at $M \otimes B$ and at $M \otimes C$. It remains for $\mathrm{id} \otimes f$ to be injective, and that is exactly what $M$ being flat says, because $f$ is injective.
