---
description: "The snake lemma, which joins the kernels and cokernels of three homomorphisms between two exact sequences into a single exact sequence, with the construction of the connecting homomorphism, the short five lemma, and the multiplication-by-n sequence for abelian groups."
---
In [[Exact Sequences]] we saw that a short exact sequence describes a module built from a submodule and a quotient. We often have two such sequences and homomorphisms between their pieces, and we want to know what happens to the kernels and quotients of those homomorphisms. The snake lemma answers: they form a single exact sequence, which is drawn as a snake winding across the diagram. In this article we see the statement, the construction of the homomorphism that crosses over, and two consequences.

Throughout the article, modules are modules over a ring $R$, as in [[Definition of a Module]]. Readers who only know abelian groups can read everything with $R=\mathbb{Z}$.

## Review

- A sequence $A \xrightarrow{f} B \xrightarrow{g} C$ is **exact at $B$** if $\mathrm{Im}\,f=\ker g$. In particular, $g \circ f=0$.
- $0 \to A \xrightarrow{f} B$ is exact exactly when $f$ is injective, and $B \xrightarrow{g} C \to 0$ is exact exactly when $g$ is surjective.

## Cokernels and commutative diagrams

>[!definicion] Definition
> The **cokernel** of a homomorphism $\alpha:A \to A'$ is the quotient
> $$
> \mathrm{coker}\,\alpha=A'/\mathrm{Im}\,\alpha.
> $$

The kernel measures how far $\alpha$ is from being injective, and the cokernel, how far it is from being surjective: $\alpha$ is surjective if and only if $\mathrm{coker}\,\alpha=0$. For example, multiplication by $2$ on $\mathbb{Z}$ has kernel $0$ and cokernel $\mathbb{Z}/2\mathbb{Z} \cong \mathbb{Z}_2$.

A **commutative diagram** is a picture of modules and arrows in which all paths between two modules give the same homomorphism. In a square
$$
\begin{array}{ccc}
A & \xrightarrow{\ f\ } & B \\
{\scriptstyle \alpha}\big\downarrow & & \big\downarrow{\scriptstyle \beta} \\
A' & \xrightarrow{\ f'\ } & B'
\end{array}
$$
this means $\beta \circ f=f' \circ \alpha$: going right and then down is the same as going down and then right.

## The statement

>[!general] Snake Lemma
>>[!teorema] Theorem
>> Consider a commutative diagram with exact rows
>> $$
>> \begin{array}{ccccccc}
>> & A & \xrightarrow{\ f\ } & B & \xrightarrow{\ g\ } & C & \to 0 \\
>> & {\scriptstyle \alpha}\big\downarrow & & \big\downarrow{\scriptstyle \beta} & & \big\downarrow{\scriptstyle \gamma} & \\
>> 0 \to & A' & \xrightarrow{\ f'\ } & B' & \xrightarrow{\ g'\ } & C' &
>> \end{array}
>> $$
>> Then there is a homomorphism $\delta:\ker \gamma \to \mathrm{coker}\,\alpha$, called the **connecting homomorphism**, such that the sequence
>> $$
>> \ker \alpha \xrightarrow{\ f\ } \ker \beta \xrightarrow{\ g\ } \ker \gamma \xrightarrow{\ \delta\ } \mathrm{coker}\,\alpha \xrightarrow{\ \bar{f}'\ } \mathrm{coker}\,\beta \xrightarrow{\ \bar{g}'\ } \mathrm{coker}\,\gamma
>> $$
>> is exact. Here $f$ and $g$ are the restrictions to the kernels, $\bar{f}'(a'+\mathrm{Im}\,\alpha)=f'(a')+\mathrm{Im}\,\beta$, and likewise for $\bar{g}'$. Moreover, if $f$ is injective, so is $\ker \alpha \to \ker \beta$, and if $g'$ is surjective, so is $\mathrm{coker}\,\beta \to \mathrm{coker}\,\gamma$.

![[homologica-serpiente.svg|A diagram with three rows of modules: at the top the kernels of alpha, beta and gamma, in the middle the two exact rows A, B, C and A prime, B prime, C prime joined by vertical arrows, and at the bottom the cokernels; an orange S-shaped arrow goes down from the kernel of gamma, at the top right, crosses the diagram and reaches the cokernel of alpha, at the bottom left|560]]

*The sequence in the lemma runs through the kernels from left to right, goes down along the arrow $\delta$, in orange, and runs through the cokernels. The shape of that arrow is what gives the lemma its name.*

Before the proof, we need to check that the arrows between kernels and between cokernels make sense. If $a \in \ker \alpha$, then $\beta(f(a))=f'(\alpha(a))=0$, so $f(a) \in \ker \beta$, and the same goes for $g$. And $\bar{f}'$ is well defined because $f'$ sends $\mathrm{Im}\,\alpha$ into $\mathrm{Im}\,\beta$: $f'(\alpha(a))=\beta(f(a))$.

## Constructing the connecting map

The arrow $\delta$ is the heart of the lemma. For a $c \in \ker \gamma$, it is built in three steps, which you can trace on the diagram with your finger:
1. **Lift and step back.** Since $g$ is surjective, there is a $b \in B$ with $g(b)=c$.
2. **Go down.** Look at $\beta(b) \in B'$. By commutativity, $g'(\beta(b))=\gamma(g(b))=\gamma(c)=0$, so $\beta(b) \in \ker g'=\mathrm{Im}\,f'$.
3. **Step back.** There is an $a' \in A'$ with $f'(a')=\beta(b)$, and it is unique, because $f'$ is injective.

We define $\delta(c)=a'+\mathrm{Im}\,\alpha \in \mathrm{coker}\,\alpha$.

>[!general] The connecting map is well defined
>>[!teorema] Theorem
>> The element $\delta(c)$ does not depend on the $b$ chosen in step 1, and $\delta$ is a homomorphism.
>
>>[!demostracion] Proof
>> Let $b_1,b_2$ with $g(b_1)=g(b_2)=c$, which give $a_1',a_2'$. Since $g(b_1-b_2)=0$, by exactness of the top row, $b_1-b_2=f(a)$ for some $a \in A$. Then
>> $$
>> f'(a_1'-a_2')=\beta(b_1-b_2)=\beta(f(a))=f'(\alpha(a)),
>> $$
>> and since $f'$ is injective, $a_1'-a_2'=\alpha(a) \in \mathrm{Im}\,\alpha$. So $a_1'$ and $a_2'$ give the same class in $\mathrm{coker}\,\alpha$.
>>
>> To see that it is a homomorphism: if $b_1$ works for $c_1$ and $b_2$ for $c_2$, then $b_1+b_2$ works for $c_1+c_2$, and since $\beta$ and $f'$ are homomorphisms, the resulting $a'$ is $a_1'+a_2'$. The same goes for $r\,c$ and $r\,b$ with $r \in R$.

## The proof

>[!general] Exactness around the connecting map
>>[!teorema] Theorem
>> The sequence of the snake lemma is exact at $\ker \gamma$ and at $\mathrm{coker}\,\alpha$.
>
>>[!demostracion] Proof
>> **At $\ker \gamma$.** If $c=g(b)$ with $b \in \ker \beta$, we can use that $b$ in step 1, and then $\beta(b)=0$, $a'=0$ and $\delta(c)=0$. Conversely, if $\delta(c)=0$, the $a'$ we built is $\alpha(a)$ for some $a \in A$. Let $b_0=b-f(a)$. Then $g(b_0)=g(b)-g(f(a))=c$, and
>> $$
>> \beta(b_0)=\beta(b)-\beta(f(a))=f'(a')-f'(\alpha(a))=0,
>> $$
>> so $b_0 \in \ker \beta$ and $c=g(b_0)$ is in the image of $\ker \beta$.
>>
>> **At $\mathrm{coker}\,\alpha$.** If $\delta(c)=a'+\mathrm{Im}\,\alpha$, then $\bar{f}'(\delta(c))=f'(a')+\mathrm{Im}\,\beta=\beta(b)+\mathrm{Im}\,\beta=0$. Conversely, if $\bar{f}'(a'+\mathrm{Im}\,\alpha)=0$, then $f'(a')=\beta(b)$ for some $b \in B$. Let $c=g(b)$. It is an element of $\ker \gamma$, because $\gamma(g(b))=g'(\beta(b))=g'(f'(a'))=0$, and in the construction of $\delta(c)$ we can use this $b$, which gives $\delta(c)=a'+\mathrm{Im}\,\alpha$.

Exactness at $\ker \beta$ and at $\mathrm{coker}\,\beta$, and the last two sentences of the statement, are proved by chasing elements in the same way, but they are shorter. They are in the exercises.

## The short five lemma

The first consequence says that if the ends of two short exact sequences correspond under isomorphisms, so do the middles.

>[!general] Short Five Lemma
>>[!teorema] Theorem
>> Consider a commutative diagram of short exact sequences
>> $$
>> \begin{array}{ccccccc}
>> 0 \to & A & \xrightarrow{\ f\ } & B & \xrightarrow{\ g\ } & C & \to 0 \\
>> & {\scriptstyle \alpha}\big\downarrow & & \big\downarrow{\scriptstyle \beta} & & \big\downarrow{\scriptstyle \gamma} & \\
>> 0 \to & A' & \xrightarrow{\ f'\ } & B' & \xrightarrow{\ g'\ } & C' & \to 0
>> \end{array}
>> $$
>> If $\alpha$ and $\gamma$ are isomorphisms, so is $\beta$.
>
>>[!demostracion] Proof
>> By the snake lemma, $\ker \alpha \to \ker \beta \to \ker \gamma$ is exact. Since the ends are $0$, so is the middle: every element of $\ker \beta$ goes to $0$ in $\ker \gamma=0$, so it comes from $\ker \alpha=0$, and it is $0$. So $\beta$ is injective. In the same way, $\mathrm{coker}\,\alpha \to \mathrm{coker}\,\beta \to \mathrm{coker}\,\gamma$ is exact with ends $0$, so $\mathrm{coker}\,\beta=0$ and $\beta$ is surjective.

Careful: the lemma requires a $\beta$ that makes the diagram commute. In [[Exact Sequences]] we saw that $\mathbb{Z}_4$ and $\mathbb{Z}_2 \times \mathbb{Z}_2$ are built from the same pieces, $\mathbb{Z}_2$ and $\mathbb{Z}_2$, and are not isomorphic. That does not contradict the lemma: what happens is that there is no homomorphism $\beta$ between them that makes the diagram commute with the identities at the ends. In fact, the lemma itself proves it: if one existed, it would be an isomorphism, and there is none.

We can also see it by hand. Put $\mathbb{Z}_4$ on top, with $f(1)=2$ and $g$ the reduction modulo $2$, and $\mathbb{Z}_2 \times \mathbb{Z}_2$ on the bottom, with $f'(1)=(1,0)$ and $g'(a,b)=b$. A $\beta: \mathbb{Z}_4 \to \mathbb{Z}_2 \times \mathbb{Z}_2$ that makes the left square commute satisfies $\beta(2)=\beta(f(1))=f'(1)=(1,0)$. But $\beta(2)=2\beta(1)$, and in $\mathbb{Z}_2 \times \mathbb{Z}_2$ twice any element is $(0,0)$. With the rows swapped something similar happens: a $\beta': \mathbb{Z}_2 \times \mathbb{Z}_2 \to \mathbb{Z}_4$ would have to send $(0,1)$ to an odd element, by the right square, and $2·(0,1)=(0,0)$ forces it to go to $0$ or to $2$.

## Multiplication by n

For an abelian group $A$ and an integer $n \geq 1$, let $A[n]=\{a \in A : n\,a=0\}$, the elements whose order divides $n$. Multiplication by $n$, $a \mapsto n\,a$, has kernel $A[n]$ and cokernel $A/nA$.

>[!general] Multiplication by n in an exact sequence
>>[!teorema] Theorem
>> If $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ is a short exact sequence of abelian groups, then there is an exact sequence
>> $$
>> 0 \to A[n] \to B[n] \to C[n] \xrightarrow{\ \delta\ } A/nA \to B/nB \to C/nC \to 0.
>> $$
>
>>[!demostracion] Proof
>> Write the sequence twice, one above the other, with multiplication by $n$ as the three vertical arrows. The diagram commutes, because $f(n\,a)=n\,f(a)$ and the same goes for $g$. Since $f$ is injective and $g$ is surjective, the snake lemma gives the sequence, with the two zeros at the ends.

**Example.** For $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \to \mathbb{Z}_2 \to 0$, with $n=2$, the sequence is
$$
0 \to 0 \to 0 \to \mathbb{Z}_2 \xrightarrow{\ \delta\ } \mathbb{Z}_2 \xrightarrow{\ 0\ } \mathbb{Z}_2 \to \mathbb{Z}_2 \to 0.
$$
The middle arrow, $\mathbb{Z}/2\mathbb{Z} \to \mathbb{Z}/2\mathbb{Z}$, is the one induced by multiplication by $2$, which is $0$. By exactness, $\delta$ must be surjective, so it is an isomorphism: it sends $1 \in \mathbb{Z}_2$ to $1+2\mathbb{Z}$. With the construction: we lift $1$ to $1 \in \mathbb{Z}$, go down by multiplying by $2$, and step back by dividing by $2$, which gives $1$ again.

## Exercises

>[!ejercicio] Exercise
> Prove that the sequence of the snake lemma is exact at $\ker \beta$.
>>[!demostracion]- Solution
>> Since $g \circ f=0$, the image of $\ker \alpha$ lies in the kernel of $\ker \beta \to \ker \gamma$. Conversely, if $b \in \ker \beta$ and $g(b)=0$, by exactness of the row, $b=f(a)$ with $a \in A$. Then $f'(\alpha(a))=\beta(f(a))=\beta(b)=0$, and since $f'$ is injective, $\alpha(a)=0$. So $a \in \ker \alpha$ and $b$ comes from $\ker \alpha$.

>[!ejercicio] Exercise
> Prove that the sequence of the snake lemma is exact at $\mathrm{coker}\,\beta$.
>>[!demostracion]- Solution
>> Since $g' \circ f'=0$, the image of $\bar{f}'$ lies in the kernel of $\bar{g}'$. Conversely, if $\bar{g}'(b'+\mathrm{Im}\,\beta)=0$, then $g'(b')=\gamma(c)$ for some $c \in C$. Since $g$ is surjective, $c=g(b)$, and $g'(b'-\beta(b))=g'(b')-\gamma(g(b))=0$. By exactness of the bottom row, $b'-\beta(b)=f'(a')$, so $b'+\mathrm{Im}\,\beta=f'(a')+\mathrm{Im}\,\beta=\bar{f}'(a'+\mathrm{Im}\,\alpha)$.

>[!ejercicio] Exercise
> Prove the last two sentences of the lemma: if $f$ is injective, $\ker \alpha \to \ker \beta$ is injective, and if $g'$ is surjective, $\mathrm{coker}\,\beta \to \mathrm{coker}\,\gamma$ is surjective.
>>[!demostracion]- Solution
>> The first is immediate: $\ker \alpha \to \ker \beta$ is the restriction of $f$. For the second, given $c'+\mathrm{Im}\,\gamma$, since $g'$ is surjective there is a $b'$ with $g'(b')=c'$, and $\bar{g}'(b'+\mathrm{Im}\,\beta)=c'+\mathrm{Im}\,\gamma$.

>[!ejercicio] Exercise
> Prove that if the sequence $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ splits, as in [[Split Exact Sequences]], the $\delta$ of **multiplication by n in an exact sequence** is $0$. Then compute $\delta$ for $0 \to \mathbb{Z}_2 \to \mathbb{Z}_4 \to \mathbb{Z}_2 \to 0$ with $n=2$, where the first arrow is $x \mapsto 2x$, and conclude once again that this sequence does not split.
>>[!demostracion]- Solution
>> Let $s:C \to B$ be a section. For $c \in C[n]$, in step 1 we can use $b=s(c)$, and then $n\,b=s(n\,c)=s(0)=0$, so $a'=0$ and $\delta(c)=0$.
>>
>> In the example, let $c=1 \in \mathbb{Z}_2$, which is in $\mathbb{Z}_2[2]$. We lift it to $b=1 \in \mathbb{Z}_4$, multiply by $2$ and get $2 \in \mathbb{Z}_4$, which is the image of $1 \in \mathbb{Z}_2$. So $\delta(1)=1+2\mathbb{Z}_2$, which is not $0$ in $\mathbb{Z}_2/2\mathbb{Z}_2=\mathbb{Z}_2$. Since $\delta \neq 0$, the sequence does not split.
