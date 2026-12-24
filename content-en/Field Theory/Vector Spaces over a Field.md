---
description: "The minimum of linear algebra that field theory uses, over an arbitrary field, with linear combinations, independence, bases, the exchange lemma and the proof that all bases have the same size."
---
The main tool of field theory is to look at a large field as a vector space over a smaller one. For example, every complex number can be written as $a·1+b·i$ with $a,b \in \mathbb{R}$, just as a vector in the plane is written with two coordinates. Throughout the article, $K$ is a field, as in [[Definition of a Field]].

## Definition

>[!definicion] Definition
> A **vector space** over $K$ is an abelian group $(V,+)$ together with a scalar multiplication $K \times V \to V$, $(\lambda,v) \mapsto \lambda v$, such that, for all $\lambda,\mu \in K$ and $u,v \in V$:
> 1. $\lambda(u+v)=\lambda u+\lambda v$.
> 2. $(\lambda+\mu)v=\lambda v+\mu v$.
> 3. $(\lambda\mu)v=\lambda(\mu v)$.
> 4. $1v=v$.
>
> The elements of $V$ are called **vectors** and those of $K$, **scalars**.

**Examples.**
- $K^n$, the lists $(a_1,\dots,a_n)$ with $a_i \in K$, with addition and scalar multiplication done componentwise.
- The polynomials with coefficients in $K$, adding coefficient by coefficient and multiplying each coefficient by the scalar.
- **The example that matters here:** if $K$ is a subfield of a field $L$, then $L$ is a vector space over $K$, with its own addition and with the multiplication of $L$ as scalar multiplication. The four axioms are distributivity, associativity and the identity of the multiplication of $L$. Thus $\mathbb{C}$ is a vector space over $\mathbb{R}$, and $\mathbb{R}$ is a vector space over $\mathbb{Q}$.

As in a field, the axioms imply that $0v=0$ and $(-1)v=-v$: for example, $0v=(0+0)v=0v+0v$, and subtracting $0v$ gives $0v=0$.

A **subspace** of $V$ is a subset $W \subseteq V$ that contains $0$ and is closed under addition and under scalar multiplication: if $u,w \in W$ and $\lambda \in K$, then $u+w \in W$ and $\lambda w \in W$. With the same operations, $W$ is a vector space over $K$, because the axioms are inherited from $V$. For example, if $K \subseteq F \subseteq L$ are fields, $F$ is a subspace of $L$ viewed as a vector space over $K$: the sum of two elements of $F$ and the product of an element of $K$ by one of $F$ stay in $F$. Thus $\mathbb{Q}(\sqrt{2})$ is a subspace of $\mathbb{R}$ over $\mathbb{Q}$.

## Linear combinations and bases

>[!definicion] Definition
> Let $v_1,\dots,v_n \in V$.
> 1. A **linear combination** of them is a vector $\lambda_1v_1+\cdots+\lambda_nv_n$ with $\lambda_i \in K$.
> 2. The $v_i$ **span** $V$ if every vector of $V$ is a linear combination of them.
> 3. The $v_i$ are **linearly independent** if $\lambda_1v_1+\cdots+\lambda_nv_n=0$ implies $\lambda_1=\cdots=\lambda_n=0$.
> 4. A **basis** of $V$ is a list of linearly independent vectors that span $V$.

For example, $1$ and $i$ form a basis of $\mathbb{C}$ over $\mathbb{R}$: every $z$ is $a·1+b·i$, and if $a·1+b·i=0$ with $a,b$ real, then $a=b=0$.

In words, independence says that **no vector in the list is redundant**: the $v_i$ are linearly dependent if and only if one of them is a linear combination of the others. Indeed, if $\lambda_1v_1+\cdots+\lambda_nv_n=0$ with $\lambda_j \neq 0$, solving for that vector,

$$
v_j=-\lambda_j^{-1}\sum_{i \neq j}\lambda_iv_i,
$$

and conversely, if $v_j=\sum_{i \neq j}\mu_iv_i$, then $\sum_{i \neq j}\mu_iv_i-1·v_j=0$ is a combination with a coefficient $-1 \neq 0$. Here we use that $\lambda_j$ has an inverse, that is, that $K$ is a field. For example, in $\mathbb{R}$ over $\mathbb{Q}$, the numbers $1$, $\sqrt{2}$ and $\sqrt{8}$ are dependent, because $\sqrt{8}=2\sqrt{2}$, that is, $0·1+2·\sqrt{2}-1·\sqrt{8}=0$. Over $\mathbb{Q}$, the vector $\sqrt{8}$ contributes nothing that $\sqrt{2}$ did not already have.

![[cuerpos-c-como-plano.svg|The complex plane with the vectors 1 on the real axis and i on the imaginary axis drawn in blue, and the number 3 plus 2i drawn as the sum of 3 times 1 and 2 times i, in orange|420]]

*$\mathbb{C}$ as a vector space over $\mathbb{R}$, with the basis $1,i$. The coordinates of $3+2i$ in that basis are $(3,2)$.*

>[!general] Coordinates in a basis
>>[!teorema] Theorem
>> Let $v_1,\dots,v_n$ be a basis of $V$. Then every $v \in V$ can be written in a unique way as $v=\lambda_1v_1+\cdots+\lambda_nv_n$. In particular, if $K$ is finite, $V$ has exactly $|K|^n$ elements.
>
>>[!demostracion] Proof
>> Since the $v_i$ span, every $v$ is a linear combination of them. If $v=\sum \lambda_iv_i=\sum \mu_iv_i$, subtracting, $\sum (\lambda_i-\mu_i)v_i=0$, and by independence, $\lambda_i=\mu_i$ for all $i$. So the function $K^n \to V$, $(\lambda_1,\dots,\lambda_n) \mapsto \sum \lambda_iv_i$, is bijective, and if $K$ is finite, $|V|=|K^n|=|K|^n$.

The scalars $\lambda_i$ are called the **coordinates** of $v$ in the basis.

## All bases have the same size

The central result is that an independent set never has more vectors than a spanning one.

>[!general] Exchange Lemma
>>[!teorema] Theorem
>> If $v_1,\dots,v_m$ span $V$ and $w_1,\dots,w_n \in V$ are linearly independent, then $n \leq m$.
>
>>[!demostracion] Proof
>> We prove by induction on $k$, for $0 \leq k \leq \min(n,m)$, that after reordering the $v_i$, the list $w_1,\dots,w_k,v_{k+1},\dots,v_m$ spans $V$. For $k=0$ this is the hypothesis.
>>
>> Suppose it holds for $k<\min(n,m)$. Since that list spans, $w_{k+1}=\mu_1w_1+\cdots+\mu_kw_k+\lambda_{k+1}v_{k+1}+\cdots+\lambda_mv_m$. Some $\lambda_j$ is not $0$, because otherwise $w_{k+1}-\mu_1w_1-\cdots-\mu_kw_k=0$ would be a combination with a coefficient $1 \neq 0$, contradicting the independence of the $w$'s. After reordering, $\lambda_{k+1} \neq 0$, and solving,
>>
>> $$
>> v_{k+1}=\lambda_{k+1}^{-1}\left(w_{k+1}-\mu_1w_1-\cdots-\mu_kw_k-\lambda_{k+2}v_{k+2}-\cdots-\lambda_mv_m\right).
>> $$
>>
>> So $v_{k+1}$ is a combination of $w_1,\dots,w_{k+1},v_{k+2},\dots,v_m$, and since the previous list spanned $V$, the new list $w_1,\dots,w_{k+1},v_{k+2},\dots,v_m$ spans it too.
>>
>> If $n>m$, with $k=m$ we would get that $w_1,\dots,w_m$ span $V$. Then $w_{m+1}$ would be a combination of $w_1,\dots,w_m$, which contradicts independence. Therefore $n \leq m$.

The proof swaps the $v$'s for the $w$'s one at a time, without losing the spanning property. Let us watch it in $\mathbb{R}^2$, with the spanning vectors $v_1=(1,0)$, $v_2=(0,1)$ and the independent vectors $w_1=(1,1)$, $w_2=(1,-1)$. Since $w_1=1·v_1+1·v_2$ has a coefficient other than $0$ on $v_1$, we solve $v_1=w_1-v_2$, and the list $w_1,v_2$ spans. Next, $w_2=1·w_1-2·v_2$ has coefficient $-2 \neq 0$ on $v_2$, so $v_2=\frac{1}{2}(w_1-w_2)$, and the list $w_1,w_2$ spans. If there were a third independent vector $w_3$, it would be a combination of $w_1,w_2$, which is impossible: that is why the plane has no three independent vectors.

>[!general] Invariance of dimension
>>[!teorema] Theorem
>> If $V$ has a basis with $n$ vectors, then every basis of $V$ has $n$ vectors.
>
>>[!demostracion] Proof
>> Let $v_1,\dots,v_n$ and $w_1,\dots,w_m$ be two bases. Since the $v_i$ span and the $w_j$ are independent, by the **exchange lemma**, $m \leq n$. Swapping the roles, $n \leq m$. Therefore $m=n$.

>[!definicion] Definition
> If $V$ has a finite basis, its **dimension** $\dim_K V$ is the number of vectors in any of its bases, and we say that $V$ is **finite-dimensional**. If it has no finite basis, we say that it is **infinite-dimensional**.

For example, $\dim_K K^n=n$, with the basis $(1,0,\dots,0),\dots,(0,\dots,0,1)$, and $\dim_{\mathbb{R}} \mathbb{C}=2$. By the **exchange lemma**, a space of dimension $n$ has no more than $n$ independent vectors.

>[!general] From a spanning list we get a basis
>>[!teorema] Theorem
>> If $v_1,\dots,v_m$ span $V$, some sublist of them is a basis of $V$. In particular, $V$ is finite-dimensional and $\dim_K V \leq m$.
>
>>[!demostracion] Proof
>> If the $v_i$ are independent, they are a basis. If not, there is a combination $\sum \lambda_iv_i=0$ with some $\lambda_j \neq 0$, and solving, $v_j=-\lambda_j^{-1}\sum_{i \neq j}\lambda_iv_i$. So, after removing $v_j$, the remaining vectors still span $V$. Repeating, since the list is finite, we reach a sublist that spans and is independent. If $V=\{0\}$, the empty list is a basis, with dimension $0$.

## Exercises

>[!ejercicio] Exercise
> Prove that $1$ and $\sqrt{2}$ are linearly independent over $\mathbb{Q}$.
>>[!demostracion]- Solution
>> Let $a·1+b\sqrt{2}=0$ with $a,b \in \mathbb{Q}$. If $b \neq 0$, then $\sqrt{2}=-\frac{a}{b} \in \mathbb{Q}$, which is false because $\sqrt{2}$ is irrational. So $b=0$, and then $a=0$.

>[!ejercicio] Exercise
> In $\mathbb{R}^2$ over $\mathbb{R}$, prove that $(1,1)$ and $(1,-1)$ form a basis and compute the coordinates of $(3,5)$.
>>[!demostracion]- Solution
>> If $a(1,1)+b(1,-1)=(x,y)$, then $a+b=x$ and $a-b=y$, so $a=\frac{x+y}{2}$ and $b=\frac{x-y}{2}$. This shows that they span, and with $x=y=0$ it gives $a=b=0$, so they are independent. For $(3,5)$, the coordinates are $a=4$ and $b=-1$: $4(1,1)-(1,-1)=(3,5)$.

>[!ejercicio] Exercise
> How many elements does a vector space of dimension $3$ over $\mathbb{Z}_2$ have? List them for $V=\mathbb{Z}_2^3$.
>>[!demostracion]- Solution
>> By **coordinates in a basis**, it has $2^3=8$ elements. In $\mathbb{Z}_2^3$ they are the eight lists of zeros and ones: $(0,0,0)$, $(1,0,0)$, $(0,1,0)$, $(0,0,1)$, $(1,1,0)$, $(1,0,1)$, $(0,1,1)$ and $(1,1,1)$.
