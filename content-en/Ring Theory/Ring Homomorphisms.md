---
description: "Ring homomorphisms, which respect addition, multiplication and the one, their kernel, which is an ideal, and the first isomorphism theorem for rings, with reduction modulo n and evaluation of polynomials as examples."
---
In [[Homomorphisms and Isomorphisms]] we saw that a group homomorphism is a function that respects the operation. A ring homomorphism respects both operations and the one. Since in particular it is a homomorphism of the additive groups, everything we know about group homomorphisms applies, and we only need to add what the multiplication says. Throughout the article, $R$ and $S$ are commutative rings.

## Definition

>[!definicion] Definition
> A **ring homomorphism** is a function $\varphi: R \to S$ such that, for all $a,b \in R$:
> 1. $\varphi(a+b)=\varphi(a)+\varphi(b)$.
> 2. $\varphi(a·b)=\varphi(a)·\varphi(b)$.
> 3. $\varphi(1)=1$.
>
> If moreover it is bijective, it is a **ring isomorphism**, and we say that $R$ and $S$ are **isomorphic**, $R \cong S$.

By the first condition, $\varphi$ is a homomorphism from $(R,+)$ to $(S,+)$, so, by the **properties of homomorphisms**, $\varphi(0)=0$ and $\varphi(-a)=-\varphi(a)$. The third condition does not follow from the other two: the function $\varphi: \mathbb{Z} \to \mathbb{Z} \times \mathbb{Z}$ with $\varphi(n)=(n,0)$ respects addition and multiplication, but $\varphi(1)=(1,0)$ is not the identity $(1,1)$.

## Examples

- **Reduction modulo $n$.** The function $\pi: \mathbb{Z} \to \mathbb{Z}_n$, $\pi(a)=[a]$, is a ring homomorphism, because $[a+b]=[a]+[b]$, $[a·b]=[a]·[b]$ and $\pi(1)=[1]$.
- **The projection onto the quotient.** More generally, if $I \trianglelefteq R$, the function $\pi: R \to R/I$, $\pi(a)=a+I$, is a ring homomorphism, by the definition of the operations in [[Quotient Rings]].
- **Evaluating a polynomial.** Let $c \in \mathbb{R}$. The function $\mathrm{ev}_c: \mathbb{R}[x] \to \mathbb{R}$ that sends each polynomial $p$ to its value $p(c)$ is a ring homomorphism, because the value at $c$ of a sum or a product of polynomials is the sum or the product of the values, and the constant polynomial $1$ has value $1$. For example, with $p=x+1$, $q=x-1$ and $c=2$: $pq=x^2-1$ has value $3$ at $2$, which is $p(2)·q(2)=3·1$.
- **Complex conjugation.** The function $\mathbb{C} \to \mathbb{C}$, $z \mapsto \overline{z}$, is a ring isomorphism, because $\overline{z+w}=\overline{z}+\overline{w}$, $\overline{zw}=\overline{z}·\overline{w}$ and $\overline{1}=1$.

## The Kernel Is an Ideal

>[!definicion] Definition
> The **kernel** of a ring homomorphism $\varphi: R \to S$ is $\ker \varphi=\{a \in R \mid \varphi(a)=0\}$.

It is the kernel of $\varphi$ as a homomorphism of the additive groups, so, since **the kernel and the image are subgroups**, it is a subgroup of $(R,+)$, and by **injectivity and kernel**, $\varphi$ is injective if and only if $\ker \varphi=\{0\}$. What is new is that it absorbs multiplication.

>[!general] The kernel is an ideal
>>[!teorema] Theorem
>> Let $\varphi: R \to S$ be a ring homomorphism. Then $\ker \varphi \trianglelefteq R$.
>
>>[!demostracion] Proof
>> We already know that $\ker \varphi$ is an additive subgroup. Let $r \in R$ and $a \in \ker \varphi$. Then, by **multiplying by zero**, $\varphi(r·a)=\varphi(r)·\varphi(a)=\varphi(r)·0=0$, so $r·a \in \ker \varphi$. Therefore $\ker \varphi$ is an ideal.

Just as kernels are normal subgroups for groups, kernels are ideals for rings. And conversely, every ideal $I$ is a kernel: that of the projection $\pi: R \to R/I$, because $\pi(a)=I$ if and only if $a \in I$.

## The First Isomorphism Theorem

>[!general] First Isomorphism Theorem for rings
>>[!teorema] Theorem
>> Let $\varphi: R \to S$ be a ring homomorphism and let $K=\ker \varphi$. Then the function $\overline{\varphi}: R/K \to \mathrm{Im}\,\varphi$, defined by $\overline{\varphi}(a+K)=\varphi(a)$, is a ring isomorphism. In particular, $R/\ker \varphi \cong \mathrm{Im}\,\varphi$.
>
>>[!demostracion] Proof
>> By the [[First Isomorphism Theorem]] for groups, applied to the additive groups, $\overline{\varphi}$ is well defined, bijective and respects addition. It respects multiplication, because $\overline{\varphi}((a+K)·(b+K))=\overline{\varphi}(ab+K)=\varphi(ab)=\varphi(a)·\varphi(b)=\overline{\varphi}(a+K)·\overline{\varphi}(b+K)$, and it sends the one to the one, because $\overline{\varphi}(1+K)=\varphi(1)=1$. Therefore $\overline{\varphi}$ is a ring isomorphism.

Notice that the image $\mathrm{Im}\,\varphi$ is a subring of $S$: it contains $\varphi(1)=1$, and by the first two conditions it is closed under subtraction and multiplication.

## Examples of the Theorem

**$\mathbb{Z}/n\mathbb{Z} \cong \mathbb{Z}_n$.** Reduction modulo $n$ is surjective and its kernel consists of the $a$ with $[a]=[0]$, that is, $n\mathbb{Z}$. The theorem says that $\mathbb{Z}/n\mathbb{Z} \cong \mathbb{Z}_n$ as rings, which we had already seen in [[Quotient Rings]].

**A quotient of $\mathbb{Z}_{12}$.** Let $\psi: \mathbb{Z}_{12} \to \mathbb{Z}_4$, $\psi([k]_{12})=[k]_4$, which in the exercise of [[First Isomorphism Theorem]] we saw is well defined and is a surjective group homomorphism with kernel $\langle [4]_{12} \rangle$. Moreover, $\psi([a]_{12}·[b]_{12})=[ab]_4=[a]_4·[b]_4$ and $\psi([1]_{12})=[1]_4$, so it is a ring homomorphism. The theorem says that $\mathbb{Z}_{12}/\langle [4] \rangle \cong \mathbb{Z}_4$ as rings.

**Evaluating at a point.** The homomorphism $\mathrm{ev}_0: \mathbb{R}[x] \to \mathbb{R}$, which sends $p$ to $p(0)$, is surjective, because the constant polynomial $c$ has value $c$. Its kernel consists of the polynomials with constant term $0$, which are the multiples of $x$, that is, $\langle x \rangle$. The theorem says that $\mathbb{R}[x]/\langle x \rangle \cong \mathbb{R}$: when we declare $x=0$, all that is left of a polynomial is its constant term.

## Exercises

>[!ejercicio] Exercise
> Prove that there is no ring homomorphism from $\mathbb{Z}_5$ to $\mathbb{Z}$.
>>[!demostracion]- Solution
>> Suppose that $\varphi: \mathbb{Z}_5 \to \mathbb{Z}$ is a ring homomorphism. Since $[5]=[0]$ in $\mathbb{Z}_5$ and $\varphi$ respects addition, $0=\varphi([0])=\varphi([1]+[1]+[1]+[1]+[1])=5·\varphi([1])=5·1=5$, which is false. Therefore no such homomorphism exists.

>[!ejercicio] Exercise
> Let $\varphi: K \to S$ be a ring homomorphism, where $K$ is a field and $S$ is not the zero ring. Prove that $\varphi$ is injective.
>>[!demostracion]- Solution
>> Since **the kernel is an ideal**, $\ker \varphi \trianglelefteq K$, and by **the ideals of a field** from [[Subrings and Ideals]], $\ker \varphi=\{0\}$ or $\ker \varphi=K$. If it were $K$, we would have $1=\varphi(1)=0$ in $S$, and by **the zero ring**, $S=\{0\}$, which contradicts the hypothesis. So $\ker \varphi=\{0\}$, and $\varphi$ is injective.

>[!ejercicio] Exercise
> Prove that the function $\mathbb{Z} \to \mathbb{Z}_2 \times \mathbb{Z}_3$, $a \mapsto ([a]_2,[a]_3)$, is a surjective ring homomorphism with kernel $6\mathbb{Z}$, and conclude that $\mathbb{Z}_6 \cong \mathbb{Z}_2 \times \mathbb{Z}_3$ as rings.
>>[!demostracion]- Solution
>> Each component is a reduction modulo $n$, which respects addition, multiplication and the one, so the pair does too. Its kernel consists of the $a$ with $[a]_2=[0]_2$ and $[a]_3=[0]_3$, that is, the numbers that are multiples of both $2$ and $3$, which are the multiples of $6$. For surjectivity, the images of $0,1,2,3,4,5$ are $(0,0)$, $(1,1)$, $(0,2)$, $(1,0)$, $(0,1)$ and $(1,2)$, writing only the representatives, which are the six elements of $\mathbb{Z}_2 \times \mathbb{Z}_3$. By the **first isomorphism theorem for rings**, $\mathbb{Z}/6\mathbb{Z} \cong \mathbb{Z}_2 \times \mathbb{Z}_3$, that is, $\mathbb{Z}_6 \cong \mathbb{Z}_2 \times \mathbb{Z}_3$. This is generalized in the [[Chinese Remainder Theorem]].
