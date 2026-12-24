---
description: "Functions between groups that respect the operation, their kernel and image, and isomorphisms, which formalize the idea that two groups are the same with different names, with the classification of cyclic groups."
---
Several times in this guide we have said that two groups are "the same group with different names": the rotations of $D_n$ and $\mathbb{Z}_n$ in [[Additive Group of Integers mod n]], or $\mathbb{Z}_4$ with its elements renamed in [[Cayley Tables]]. To say this precisely, we need functions between groups that respect the operation. These functions are called homomorphisms, and when they are also bijective, isomorphisms. Throughout the article, $(G,·)$ and $(G',*)$ are groups, with identities $e$ and $e'$.

## Homomorphisms

>[!definicion] Definition
> A function $\varphi: G \to G'$ is a **homomorphism** if, for all $a,b \in G$, $\varphi(a·b)=\varphi(a)*\varphi(b)$.

That is, it makes no difference whether we operate in $G$ and then apply $\varphi$, or apply $\varphi$ and then operate in $G'$. Some examples:

- $\pi: \mathbb{Z} \to \mathbb{Z}_n$, with $\pi(k)=[k]$, is a homomorphism, because by the definition of addition of classes, $\pi(a+b)=[a+b]=[a]+[b]=\pi(a)+\pi(b)$.
- $\exp: (\mathbb{R},+) \to (\mathbb{R}^+,·)$, with $\exp(x)=e^x$, is a homomorphism, because $e^{x+y}=e^x·e^y$. Here $e$ is Euler's number, not the identity.
- For any pair of groups, the function that sends everything to $e'$ is a homomorphism, called the **trivial** homomorphism.
- $f: \mathbb{Z} \to \mathbb{Z}$, with $f(x)=x+1$, is **not** a homomorphism: $f(0+0)=1$, while $f(0)+f(0)=2$.

![[homomorfismos-z-a-z4.svg|On top the integers from minus three to eight in circles of four colors and below the four classes of Z4, with an arrow from each integer to its class|640]]

*The homomorphism $\pi: \mathbb{Z} \to \mathbb{Z}_4$ sends each integer to its class. The integers with a thick border, the multiples of $4$, go to $[0]$.*

## Properties

>[!general] Properties of homomorphisms
>>[!teorema] Theorem
>> Let $\varphi: G \to G'$ be a homomorphism. Then:
>> 1. $\varphi(e)=e'$.
>> 2. For all $a \in G$, $\varphi(a^{-1})=\varphi(a)^{-1}$.
>> 3. For all $a \in G$ and $n \in \mathbb{Z}$, $\varphi(a^n)=\varphi(a)^n$.
>
>>[!demostracion] Proof
>> 1. Since $e·e=e$, $\varphi(e)=\varphi(e·e)=\varphi(e)*\varphi(e)$. Also, $\varphi(e)=e'*\varphi(e)$. By transitivity, $\varphi(e)*\varphi(e)=e'*\varphi(e)$, and by **right cancellation** in $G'$, $\varphi(e)=e'$.
>>
>> 2. Let $a \in G$. By the previous point, $\varphi(a^{-1})*\varphi(a)=\varphi(a^{-1}·a)=\varphi(e)=e'$. By the **uniqueness of the inverse** in $G'$, $\varphi(a^{-1})=\varphi(a)^{-1}$.
>>
>> 3. Let $a \in G$ and let $P(n): \varphi(a^n)=\varphi(a)^n$. $P(1)$ is true because $a^1=a$. If $P(k)$ is true, then $\varphi(a^{k+1})=\varphi(a·a^k)=\varphi(a)*\varphi(a^k)=\varphi(a)*\varphi(a)^k=\varphi(a)^{k+1}$, so $P(k+1)$ is true. By induction, the property holds for all $n \in \mathbb{N}$. For $n=0$, it is point 1. For $n=-m$ with $m \in \mathbb{N}$, by point 2, $\varphi(a^{-m})=\varphi((a^m)^{-1})=\varphi(a^m)^{-1}=(\varphi(a)^m)^{-1}=\varphi(a)^{-m}$.

## Kernel and image

>[!definicion] Definition
> Let $\varphi: G \to G'$ be a homomorphism. The **kernel** of $\varphi$ is $\ker \varphi \coloneqq \{a \in G \mid \varphi(a)=e'\}$, and the **image** of $\varphi$ is $\mathrm{Im}\,\varphi \coloneqq \{\varphi(a) \mid a \in G\}$.

For example, the kernel of $\pi: \mathbb{Z} \to \mathbb{Z}_4$ consists of the integers that go to $[0]$, that is, $4\mathbb{Z}$, and its image is all of $\mathbb{Z}_4$.

>[!general] The kernel and the image are subgroups
>>[!teorema] Theorem
>> Let $\varphi: G \to G'$ be a homomorphism. Then $\ker \varphi \leq G$ and $\mathrm{Im}\,\varphi \leq G'$.
>
>>[!demostracion] Proof
>> By the **properties of homomorphisms**, $\varphi(e)=e'$, so $e \in \ker \varphi$ and $e' \in \mathrm{Im}\,\varphi$, and neither of them is empty. We will use the **one-step test** from [[Subgroups]].
>>
>> Let $a,b \in \ker \varphi$. Then $\varphi(a·b^{-1})=\varphi(a)*\varphi(b)^{-1}=e'*(e')^{-1}=e'$, so $a·b^{-1} \in \ker \varphi$. Therefore $\ker \varphi \leq G$.
>>
>> Let $x,y \in \mathrm{Im}\,\varphi$, that is, $x=\varphi(a)$ and $y=\varphi(b)$ with $a,b \in G$. Then $x*y^{-1}=\varphi(a)*\varphi(b)^{-1}=\varphi(a·b^{-1})$, so $x*y^{-1} \in \mathrm{Im}\,\varphi$. Therefore $\mathrm{Im}\,\varphi \leq G'$.

The kernel measures how much information $\varphi$ loses. If the kernel is as small as possible, nothing is lost:

>[!general] Injectivity and kernel
>>[!teorema] Theorem
>> Let $\varphi: G \to G'$ be a homomorphism. Then $\varphi$ is injective if and only if $\ker \varphi=\{e\}$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: Suppose that $\varphi$ is injective and let $a \in \ker \varphi$. Then $\varphi(a)=e'=\varphi(e)$, and by injectivity, $a=e$. Since $e \in \ker \varphi$, $\ker \varphi=\{e\}$.
>> - _Direction $\Leftarrow$_: Suppose that $\ker \varphi=\{e\}$ and let $a,b \in G$ with $\varphi(a)=\varphi(b)$. Then $\varphi(a·b^{-1})=\varphi(a)*\varphi(b)^{-1}=e'$, so $a·b^{-1} \in \ker \varphi$, that is, $a·b^{-1}=e$. Multiplying by $b$ on the right, $a=b$. Therefore $\varphi$ is injective.

## Isomorphisms

>[!definicion] Definition
> An **isomorphism** is a bijective homomorphism. If there exists an isomorphism $\varphi: G \to G'$, we say that $G$ and $G'$ are **isomorphic** and write $G \cong G'$.

An isomorphism is exactly a change of names: each element of $G$ corresponds to a unique element of $G'$, and the Cayley table of $G$, with the names changed, is that of $G'$. That is why two isomorphic groups share every property that depends only on the operation: the same order, the same orders of elements, and one is abelian or cyclic if and only if the other is.

>[!general] Isomorphisms preserve the order of elements
>>[!teorema] Theorem
>> Let $\varphi: G \to G'$ be an isomorphism. For all $a \in G$, $\mathrm{ord}(\varphi(a))=\mathrm{ord}(a)$, including the case where both are infinite.
>
>>[!demostracion] Proof
>> Let $a \in G$ and $n \in \mathbb{N}$. By the **properties of homomorphisms**, $\varphi(a)^n=\varphi(a^n)$. If $a^n=e$, then $\varphi(a)^n=\varphi(e)=e'$. If $\varphi(a)^n=e'$, then $\varphi(a^n)=e'$, so $a^n \in \ker \varphi$, and since $\varphi$ is injective, by **injectivity and kernel**, $a^n=e$. So $a^n=e \iff \varphi(a)^n=e'$ for all $n \in \mathbb{N}$, and the two orders coincide.

This lets us prove that two groups are **not** isomorphic. For example, $\mathbb{Z}_4 \not\cong V$, because $\mathbb{Z}_4$ has an element of order $4$ and $V$ does not. And $\mathbb{Z}_6 \not\cong D_3$, even though both have $6$ elements, because $\mathbb{Z}_6$ is abelian and $D_3$ is not.

## Rotations and the integers modulo n

Now we can prove what we announced in [[Additive Group of Integers mod n]].

>[!general] Rotations and integers modulo $n$
>>[!teorema] Theorem
>> Let $R_n=\langle r \rangle \leq D_n$ be the subgroup of rotations. Then $(\mathbb{Z}_n,+) \cong (R_n,\circ)$.
>
>>[!demostracion] Proof
>> We define $\varphi: \mathbb{Z}_n \to R_n$ by $\varphi([k])=r^k$. First we must check that it is **well defined**, since $[k]$ has many names. If $[k]=[k']$, by the **equality of classes**, $k \equiv k' \pmod{n}$, and since $\mathrm{ord}(r)=n$, by **equal powers**, $r^k=r^{k'}$. So $\varphi([k])$ does not depend on the name of the class.
>>
>> It is a homomorphism: $\varphi([a]+[b])=\varphi([a+b])=r^{a+b}=r^a \circ r^b=\varphi([a]) \circ \varphi([b])$.
>>
>> It is surjective, because every element of $R_n$ has the form $r^k=\varphi([k])$. It is injective, because if $[k] \in \ker \varphi$, then $r^k=e$, and by **powers that give the identity**, $n \mid k$, so $[k]=[0]$. By **injectivity and kernel**, $\varphi$ is injective.
>>
>> Therefore $\varphi$ is an isomorphism, and $\mathbb{Z}_n \cong R_n$.

## Classification of cyclic groups

The same proof works for any cyclic group, and it tells us that there is only one cyclic group of each size:

>[!general] Classification of cyclic groups
>>[!teorema] Theorem
>> Let $G=\langle a \rangle$ be a cyclic group. If $|G|=n$, then $G \cong \mathbb{Z}_n$. If $G$ is infinite, then $G \cong \mathbb{Z}$.
>
>>[!demostracion] Proof
>> If $|G|=n$, by the **size of the subgroup generated**, $\mathrm{ord}(a)=n$. The function $\varphi: \mathbb{Z}_n \to G$ with $\varphi([k])=a^k$ is an isomorphism, with exactly the same proof as the previous theorem, replacing $r$ by $a$.
>>
>> If $G$ is infinite, $a$ has infinite order, because if it had order $n$, $G=\langle a \rangle$ would have $n$ elements. We define $\psi: \mathbb{Z} \to G$ by $\psi(k)=a^k$. By the **sum of exponents**, $\psi(j+k)=a^{j+k}=a^j·a^k=\psi(j)·\psi(k)$, so it is a homomorphism. It is surjective because $G=\{a^k \mid k \in \mathbb{Z}\}$. For injectivity, let $k \in \ker \psi$, that is, $a^k=e$. If $k>0$, $a$ would have finite order. If $k<0$, $a^{-k}=(a^k)^{-1}=e$ with $-k>0$, and again $a$ would have finite order. So $k=0$, and by **injectivity and kernel**, $\psi$ is injective. Therefore $G \cong \mathbb{Z}$.

In other words, to know a cyclic group it is enough to know how many elements it has. Everything we proved in [[Cyclic Groups]] for $\mathbb{Z}_n$ holds, through the isomorphism, for any cyclic group with $n$ elements.

## Homomorphisms out of a cyclic group

To define a homomorphism from a cyclic group we don't need to say where each element goes: it is enough to say where the generator goes, because everything else is a power of it, and by the **properties of homomorphisms**, powers go to powers. The only condition is that the image of the generator respects the relation that the generator satisfies. In $\mathbb{Z}_n$, that relation is that adding $[1]$ to itself $n$ times gives $[0]$.

>[!general] Homomorphisms from $\mathbb{Z}_n$
>>[!teorema] Theorem
>> Let $x \in G'$. There exists a homomorphism $\varphi: \mathbb{Z}_n \to G'$ with $\varphi([1])=x$ if and only if $x^n=e'$. In that case it is unique, and it is given by $\varphi([k])=x^k$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: Let $\varphi$ be a homomorphism with $\varphi([1])=x$. By the **multiples of $[1]$** from [[Additive Group of Integers mod n]], $[k]=k[1]$ for all $k \in \mathbb{N}$, and by the **properties of homomorphisms**, written in additive notation on the left, $\varphi([k])=\varphi(k[1])=\varphi([1])^k=x^k$. Moreover, $\varphi([0])=e'=x^0$. So $\varphi$ is forced to be $\varphi([k])=x^k$, and therefore it is unique. In particular, $e'=\varphi([0])=\varphi([n])=x^n$.
>> - _Direction $\Leftarrow$_: Suppose that $x^n=e'$, and define $\varphi([k])=x^k$. It is **well defined**: if $[k]=[k']$, then $k'=k+tn$ for some $t \in \mathbb{Z}$, and by the **sum** and **product of exponents**, $x^{k'}=x^k*(x^n)^t=x^k*e'=x^k$. It is a **homomorphism**: $\varphi([a]+[b])=\varphi([a+b])=x^{a+b}=x^a*x^b=\varphi([a])*\varphi([b])$. And it satisfies $\varphi([1])=x$.

For example, let's find the homomorphisms from $\mathbb{Z}_6$ to $\mathbb{Z}_4$. In additive notation, the condition is $6x=[0]$ in $\mathbb{Z}_4$. Trying the four elements: $6[0]=[0]$, $6[1]=[6]=[2]$, $6[2]=[12]=[0]$ and $6[3]=[18]=[2]$. So only $x=[0]$ and $x=[2]$ work, and there are exactly two homomorphisms: the trivial one and $\varphi([k])=[2k]$. Neither of them is surjective, something we will see in another way in [[First Isomorphism Theorem]].

## Exercises

>[!ejercicio] Exercise
> Show that $\cong$ is reflexive, symmetric and transitive.
>>[!demostracion]- Solution
>> 1. The identity $\mathrm{id}: G \to G$ is bijective and satisfies $\mathrm{id}(a·b)=a·b=\mathrm{id}(a)·\mathrm{id}(b)$, so $G \cong G$.
>> 2. Let $\varphi: G \to G'$ be an isomorphism. Since it is bijective, it has an inverse function $\varphi^{-1}: G' \to G$, which is also bijective. Let $x,y \in G'$, with $x=\varphi(a)$ and $y=\varphi(b)$. Then $\varphi^{-1}(x*y)=\varphi^{-1}(\varphi(a)*\varphi(b))=\varphi^{-1}(\varphi(a·b))=a·b=\varphi^{-1}(x)·\varphi^{-1}(y)$. So $\varphi^{-1}$ is an isomorphism and $G' \cong G$.
>> 3. Let $\varphi: G \to G'$ and $\psi: G' \to G''$ be isomorphisms. A composition of bijections is bijective, and $\psi(\varphi(a·b))=\psi(\varphi(a)*\varphi(b))=\psi(\varphi(a))\star\psi(\varphi(b))$, where $\star$ is the operation of $G''$. So $\psi \circ \varphi$ is an isomorphism and $G \cong G''$.
>>
>> That is why we usually say that $\cong$ behaves like an equivalence relation between groups.

>[!ejercicio] Exercise
> Show that $\exp: (\mathbb{R},+) \to (\mathbb{R}^+,·)$ is an isomorphism.
>>[!demostracion]- Solution
>> We already saw that it is a homomorphism. It is injective because its kernel is $\{x \in \mathbb{R} \mid e^x=1\}=\{0\}$, which is the identity of $(\mathbb{R},+)$. It is surjective because, for every $y \in \mathbb{R}^+$, $x=\ln y$ satisfies $e^x=y$. So $\exp$ is an isomorphism, and $(\mathbb{R},+) \cong (\mathbb{R}^+,·)$. Its inverse is $\ln$, which turns products into sums: $\ln(xy)=\ln x+\ln y$.

>[!ejercicio] Exercise
> Show that the function $\varphi: G \to G$ defined by $\varphi(x)=x^{-1}$ is a homomorphism if and only if $G$ is abelian.
>>[!demostracion]- Solution
>> By the **inverse of a product**, $\varphi(a·b)=(a·b)^{-1}=b^{-1}·a^{-1}$, while $\varphi(a)·\varphi(b)=a^{-1}·b^{-1}$.
>>
>> If $G$ is abelian, $b^{-1}·a^{-1}=a^{-1}·b^{-1}$, so $\varphi$ is a homomorphism. Conversely, if $\varphi$ is a homomorphism, for all $a,b \in G$ we have $b^{-1}·a^{-1}=a^{-1}·b^{-1}$. Applying this to $a^{-1}$ and $b^{-1}$, which are also elements of $G$, and using the **inverse of the inverse**, we get $b·a=a·b$. So $G$ is abelian.
