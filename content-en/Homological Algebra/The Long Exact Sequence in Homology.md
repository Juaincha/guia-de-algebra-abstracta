---
description: "How a short exact sequence of complexes gives a long exact sequence joining their homologies, proved with two uses of the snake lemma, with the example of a complex cut in two and the connection with the long sequences of Ext and Tor."
---
In [[Projective Resolutions]] we saw that the homology of a complex measures how far it is from being exact. Now we want to compare the homology of different complexes. If a complex is built from a subcomplex and a quotient, like a module built from a submodule and a quotient in [[Exact Sequences]], its three homologies are joined into a single exact sequence, which goes on downward forever. In this article we see that sequence, its proof with the [[The Snake Lemma|snake lemma]], and an example.

Throughout the article, modules are over a ring $R$.

## Review

- A **complex** $C$ is a sequence $\cdots \to C_{n+1} \xrightarrow{d_{n+1}} C_n \xrightarrow{d_n} C_{n-1} \to \cdots$ with $d_n \circ d_{n+1}=0$.
- Its **homology** is $H_n(C)=\ker d_n/\mathrm{Im}\,d_{n+1}$. The elements of $\ker d_n$ are called **cycles**, and those of $\mathrm{Im}\,d_{n+1}$, **boundaries**.
- The **snake lemma**: given a commutative diagram with exact rows $A \to B \to C \to 0$ and $0 \to A' \to B' \to C'$ and vertical arrows $\alpha,\beta,\gamma$, there is an exact sequence
$$
\ker \alpha \to \ker \beta \to \ker \gamma \xrightarrow{\ \delta\ } \mathrm{coker}\,\alpha \to \mathrm{coker}\,\beta \to \mathrm{coker}\,\gamma.
$$

## Homomorphisms of complexes

>[!definicion] Definition
> A **homomorphism of complexes** $\varphi:A \to B$ is a family of homomorphisms $\varphi_n:A_n \to B_n$ that commute with the differentials: $d_n^B \circ \varphi_n=\varphi_{n-1} \circ d_n^A$ for all $n$.

A homomorphism of complexes sends cycles to cycles and boundaries to boundaries: if $d\,a=0$, then $d\,\varphi(a)=\varphi(d\,a)=0$, and $\varphi(d\,a)=d\,\varphi(a)$. That is why it induces a homomorphism on homology,
$$
\varphi_*:H_n(A) \to H_n(B), \qquad \varphi_*(a+\mathrm{Im}\,d)=\varphi(a)+\mathrm{Im}\,d.
$$
To keep the notation light, we write $d$ for all the differentials when there is no risk of confusion.

>[!definicion] Definition
> A **short exact sequence of complexes** $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ is a pair of homomorphisms of complexes such that, for each $n$, the sequence of modules $0 \to A_n \xrightarrow{f_n} B_n \xrightarrow{g_n} C_n \to 0$ is exact.

The model example is that of a subcomplex: if $A \subseteq B$ is a subcomplex, that is, $A_n \subseteq B_n$ and $d(A_n) \subseteq A_{n-1}$, the quotient $C_n=B_n/A_n$ inherits a differential, and $0 \to A \to B \to C \to 0$ is a short exact sequence of complexes.

## The statement

>[!general] Long exact sequence in homology
>>[!teorema] Theorem
>> Every short exact sequence of complexes $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ gives an exact sequence
>> $$
>> \cdots \to H_n(A) \xrightarrow{\ f_*\ } H_n(B) \xrightarrow{\ g_*\ } H_n(C) \xrightarrow{\ \partial\ } H_{n-1}(A) \xrightarrow{\ f_*\ } H_{n-1}(B) \xrightarrow{\ g_*\ } H_{n-1}(C) \xrightarrow{\ \partial\ } H_{n-2}(A) \to \cdots
>> $$
>> where $\partial$, the **connecting homomorphism**, is computed as follows: given a cycle $c \in C_n$, choose $b \in B_n$ with $g(b)=c$; then $d\,b=f(a)$ for a unique $a \in A_{n-1}$, which is a cycle, and $\partial(c+\mathrm{Im}\,d)=a+\mathrm{Im}\,d$.

![[homologica-sucesion-larga.svg|A grid with three columns, labeled H of A, H of B and H of C, and three rows, for the indices n, n minus 1 and n minus 2; gray horizontal arrows join each row from left to right, and orange diagonal arrows go down from the end of each row to the start of the next|520]]

*The long sequence runs through each row from left to right, and the connecting map $\partial$, in orange, goes down from one index to the next.*

The sequence says, for example, that if two of the three complexes are exact, so is the third: if $H_n(A)=0$ and $H_n(C)=0$ for all $n$, exactness at $H_n(B)$ forces $H_n(B)=0$.

## The proof

The idea is to use the snake lemma twice. The first time gives two half short exact sequences, one of cycles and one of quotients by the boundaries. The second time joins them.

Let us write $Z_n(A)=\ker d_n$ for the cycles of $A$, and $A_n/\mathrm{Im}\,d_{n+1}$ for the quotient of $A_n$ by the boundaries, and likewise for $B$ and $C$.

>[!general] Cycles and quotients by boundaries
>>[!teorema] Theorem
>> For every $n$, the sequences
>> $$
>> 0 \to Z_n(A) \to Z_n(B) \to Z_n(C)
>> \qquad\text{and}\qquad
>> A_n/\mathrm{Im}\,d \to B_n/\mathrm{Im}\,d \to C_n/\mathrm{Im}\,d \to 0
>> $$
>> are exact.
>
>>[!demostracion] Proof
>> Apply the snake lemma to the diagram whose rows are $0 \to A_n \to B_n \to C_n \to 0$ and $0 \to A_{n-1} \to B_{n-1} \to C_{n-1} \to 0$, with the differentials $d_n$ as vertical arrows. The diagram commutes because $f$ and $g$ are homomorphisms of complexes. The kernels of the vertical arrows are the $Z_n$, and since $f_n$ is injective, the sequence of kernels starts with $0$. That gives the first sequence. The cokernels are the $A_{n-1}/\mathrm{Im}\,d_n$, and since $g_{n-1}$ is surjective, the sequence of cokernels ends with $0$. That gives the second one, with $n-1$ instead of $n$, and since $n$ is arbitrary, it holds for every $n$.

>[!general] The long sequence is exact
>>[!teorema] Theorem
>> The sequence in the theorem **long exact sequence in homology** is exact, and the connecting map is computed with the recipe in the statement.
>
>>[!demostracion] Proof
>> The differential $d_n:A_n \to A_{n-1}$ sends the boundaries $\mathrm{Im}\,d_{n+1}$ to $0$ and lands inside the cycles $Z_{n-1}(A)$, because $d \circ d=0$. So it induces a homomorphism
>> $$
>> \bar{d}:A_n/\mathrm{Im}\,d \to Z_{n-1}(A).
>> $$
>> Its kernel consists of the classes of the $a$ with $d\,a=0$, that is, $Z_n(A)/\mathrm{Im}\,d=H_n(A)$. Its cokernel is $Z_{n-1}(A)/\mathrm{Im}\,d=H_{n-1}(A)$.
>>
>> The same holds for $B$ and $C$, and we assemble the diagram
>> $$
>> \begin{array}{ccccccc}
>> & A_n/\mathrm{Im}\,d & \to & B_n/\mathrm{Im}\,d & \to & C_n/\mathrm{Im}\,d & \to 0 \\
>> & \big\downarrow{\scriptstyle \bar{d}} & & \big\downarrow{\scriptstyle \bar{d}} & & \big\downarrow{\scriptstyle \bar{d}} & \\
>> 0 \to & Z_{n-1}(A) & \to & Z_{n-1}(B) & \to & Z_{n-1}(C) &
>> \end{array}
>> $$
>> which commutes and has exact rows, by **cycles and quotients by boundaries**. The snake lemma gives the exact sequence
>> $$
>> H_n(A) \to H_n(B) \to H_n(C) \xrightarrow{\ \partial\ } H_{n-1}(A) \to H_{n-1}(B) \to H_{n-1}(C).
>> $$
>> The arrows between kernels and between cokernels are the ones induced by $f$ and $g$, that is, $f_*$ and $g_*$. Gluing these sequences together for all $n$, each one overlaps the next in $H_{n-1}(A) \to H_{n-1}(B) \to H_{n-1}(C)$, and we obtain the long sequence.
>>
>> Finally, the connecting map $\delta$ of the snake lemma is computed as in the statement: we lift $c$ to $b$, go down with $\bar{d}$ to $d\,b$, and step back to $a$ with $f(a)=d\,b$. That $a$ is a cycle because $f(d\,a)=d\,f(a)=d\,d\,b=0$ and $f$ is injective.

## An example

Let $B$ be the complex $0 \to \mathbb{Z} \xrightarrow{\ \mathrm{id}\ } \mathbb{Z} \to 0$, with the copies of $\mathbb{Z}$ in positions $1$ and $0$. It is exact, so all its homology is $0$. Let $A$ be the subcomplex that keeps only position $0$: $A_1=0$ and $A_0=\mathbb{Z}$. The quotient $C=B/A$ has $C_1=\mathbb{Z}$ and $C_0=0$.

The homologies are $H_0(A)=\mathbb{Z}$, $H_1(C)=\mathbb{Z}$, and all the others are $0$. The long sequence becomes
$$
0 \to H_1(B)=0 \to H_1(C)=\mathbb{Z} \xrightarrow{\ \partial\ } H_0(A)=\mathbb{Z} \to H_0(B)=0,
$$
so $\partial$ is an isomorphism. With the recipe: take $1 \in C_1$, lift it to $1 \in B_1$, apply $d$ to get $1 \in B_0$, which comes from $1 \in A_0$. So $\partial(1)=1$.

The name "boundary" for the elements of $\mathrm{Im}\,d$ comes from topology, where the differential sends a segment to its endpoints, and a triangle to its three sides. In this example, $\partial$ does the same: it sends the generator in position $1$ to the one in position $0$.

## Ext and Tor

The projective resolutions of [[The Ext Functors]] and [[The Tor Functors]] give complexes, and a short exact sequence of modules $0 \to M' \to M \to M'' \to 0$ gives, with a bit more work, a short exact sequence of those complexes. By the theorem of this article, we obtain long exact sequences, for example
$$
\cdots \to \mathrm{Tor}_1(M',N) \to \mathrm{Tor}_1(M,N) \to \mathrm{Tor}_1(M'',N) \to M' \otimes N \to M \otimes N \to M'' \otimes N \to 0.
$$
We use that intermediate step, building the short exact sequence of complexes, here without proof. The sequence says how far the tensor product is from being exact: the kernel of $M' \otimes N \to M \otimes N$ is the image of $\mathrm{Tor}_1(M'',N)$.

**An example.** With $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z} \to \mathbb{Z}_n \to 0$ and an abelian group $N$, the term $\mathrm{Tor}_1(\mathbb{Z},N)$ is $0$, because $\mathbb{Z}$ is free and we can use the resolution $0 \to \mathbb{Z} \xrightarrow{\mathrm{id}} \mathbb{Z} \to 0$, which has $P_1=0$. Using $\mathbb{Z} \otimes N \cong N$, the arrow $\mathbb{Z} \otimes N \to \mathbb{Z} \otimes N$ is multiplication by $n$ on $N$, and the long sequence becomes
$$
0 \to \mathrm{Tor}_1(\mathbb{Z}_n,N) \to N \xrightarrow{\ \cdot n\ } N \to \mathbb{Z}_n \otimes N \to 0.
$$
Reading the exactness place by place, $\mathrm{Tor}_1(\mathbb{Z}_n,N)$ is the kernel of multiplication by $n$, that is, $\{x \in N \mid nx=0\}$, and $\mathbb{Z}_n \otimes N$ is its cokernel, $N/nN$. It is the same result as the direct computation in [[The Tor Functors]], now read off the long sequence.

## Exercises

>[!ejercicio] Exercise
> Prove that if $0 \to A \to B \to C \to 0$ is a short exact sequence of complexes and $A$ is exact, then $g_*:H_n(B) \to H_n(C)$ is an isomorphism for every $n$.
>>[!demostracion]- Solution
>> In the long sequence, $H_n(A) \to H_n(B) \to H_n(C) \to H_{n-1}(A)$ is exact with $H_n(A)=0$ and $H_{n-1}(A)=0$. Exactness at $H_n(B)$ says that $g_*$ is injective, because its kernel is the image of $0$. Exactness at $H_n(C)$ says that $g_*$ is surjective, because its image is the kernel of $H_n(C) \to 0$, which is everything.

>[!ejercicio] Exercise
> Let $B$ be the complex $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \to 0$, in positions $1$ and $0$, and let $A$ be the subcomplex with $A_1=0$ and $A_0=\mathbb{Z}$. Compute the homologies of $A$, $B$ and $C=B/A$ and check the long sequence.
>>[!demostracion]- Solution
>> $H_1(B)=\ker(\cdot 2)=0$ and $H_0(B)=\mathbb{Z}/2\mathbb{Z} \cong \mathbb{Z}_2$. For $A$: $H_0(A)=\mathbb{Z}$ and the rest is $0$. For $C$: $C_1=\mathbb{Z}$, $C_0=0$, so $H_1(C)=\mathbb{Z}$. The long sequence is
>> $$
>> 0 \to 0 \to \mathbb{Z} \xrightarrow{\ \partial\ } \mathbb{Z} \to \mathbb{Z}_2 \to 0.
>> $$
>> With the recipe, $\partial(1)$: lift $1$ to $1 \in B_1$, apply $d$ to get $2 \in B_0$, which comes from $2 \in A_0$. So $\partial$ is multiplication by $2$, which is injective, with cokernel $\mathbb{Z}_2$, and the sequence is exact.

>[!ejercicio] Exercise
> Prove directly, without using the snake lemma, that $\partial$ does not depend on the chosen $b$.
>>[!demostracion]- Solution
>> If $b_1$ and $b_2$ satisfy $g(b_1)=g(b_2)=c$, by exactness of $0 \to A_n \to B_n \to C_n \to 0$, there is an $x \in A_n$ with $b_1-b_2=f(x)$. Then $d\,b_1-d\,b_2=d\,f(x)=f(d\,x)$, and since $f$ is injective, the resulting $a$'s differ by $d\,x$, which is a boundary. So they give the same class in $H_{n-1}(A)$.
