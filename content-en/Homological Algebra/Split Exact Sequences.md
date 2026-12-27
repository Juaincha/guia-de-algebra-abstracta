---
description: "When a short exact sequence 0→A→B→C→0 satisfies B≅A⊕C: the splitting lemma, with its three equivalent conditions; why Z_4 does not split; and why every sequence that ends with a free module does split."
---
In [[Exact Sequences]] we saw that $\mathbb{Z}_4$ and $\mathbb{Z}_2 \times \mathbb{Z}_2$ are built from the same pieces: a $\mathbb{Z}_2$ inside and a $\mathbb{Z}_2$ as the quotient. The difference is that in $\mathbb{Z}_2 \times \mathbb{Z}_2$ the pieces sit "side by side", while in $\mathbb{Z}_4$ they are glued together: the quotient cannot be put back inside the group. This difference can be detected with a homomorphism going back.

## The splitting lemma

>[!general] Splitting Lemma
>>[!teorema] Theorem
>> Let $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ be a short exact sequence. The following conditions are equivalent:
>> 1. There is a homomorphism $r: B \to A$ with $r \circ f=\mathrm{id}_A$, a **retraction**.
>> 2. There is a homomorphism $s: C \to B$ with $g \circ s=\mathrm{id}_C$, a **section**.
>> 3. There is an isomorphism $\varphi: B \to A \oplus C$ that sends each $f(a)$ to $(a,0)$ and such that the second coordinate of $\varphi(b)$ is $g(b)$.
>
>>[!demostracion] Proof
>> **$1 \Rightarrow 3$.** Let $\varphi(b)=(r(b),g(b))$, which is a homomorphism. It satisfies $\varphi(f(a))=(r(f(a)),g(f(a)))=(a,0)$, because $g \circ f=0$. It is injective: if $r(b)=0$ and $g(b)=0$, then by exactness $b=f(a)$ for some $a$, and $a=r(f(a))=r(b)=0$, so $b=0$. It is surjective: given $(a,c)$, since $g$ is surjective there is a $b_0$ with $g(b_0)=c$, and $b=b_0+f(a-r(b_0))$ satisfies $r(b)=r(b_0)+a-r(b_0)=a$ and $g(b)=g(b_0)=c$.
>>
>> **$2 \Rightarrow 3$.** Let $\psi: A \oplus C \to B$, $\psi(a,c)=f(a)+s(c)$. It is injective: if $f(a)+s(c)=0$, applying $g$ gives $c=0$, and then $f(a)=0$, so $a=0$. It is surjective: given $b$, the element $b-s(g(b))$ satisfies $g(b-s(g(b)))=g(b)-g(b)=0$, so it is $f(a)$ for some $a$, and $b=\psi(a,g(b))$. Let $\varphi=\psi^{-1}$. Since $\psi(a,0)=f(a)$, we get $\varphi(f(a))=(a,0)$. And if $\varphi(b)=(a,c)$, then $b=f(a)+s(c)$ and $g(b)=c$.
>>
>> **$3 \Rightarrow 1$ and $3 \Rightarrow 2$.** Let $r(b)$ be the first coordinate of $\varphi(b)$, and let $s(c)=\varphi^{-1}(0,c)$. Then $r(f(a))=a$, because $\varphi(f(a))=(a,0)$, and $g(s(c))$ is the second coordinate of $\varphi(s(c))=(0,c)$, which is $c$.

>[!definicion] Definition
> A short exact sequence **splits** if it satisfies the conditions of the splitting lemma.

The section $s$ is the way to "put the quotient back" inside $B$: for each $c \in C$ it chooses an element of $B$ that projects to $c$, and it does so in a way compatible with addition. We can always choose **some** $b$ with $g(b)=c$, because $g$ is surjective; the hard part is for that choice to be a homomorphism.

The retraction $r$ does the same from the other side: it is a way to "project" $B$ onto the copy of $A$ that lives inside, without moving the elements of that copy. And condition 3 says that, with either of the two, $B$ is the direct sum of the copy of $A$ and a copy of $C$, so that $f$ is "put $A$ in as the first coordinate" and $g$ is "keep the second coordinate".

![[homologica-seccion-y-retraccion.svg|The sequence 0, A, B, C, 0 in a row, with a blue arrow f from A to B and an orange arrow g from B to C; underneath, a dotted purple arrow r goes back from B to A and a dotted green arrow s goes back from C to B|560]]

*The arrows $f$ and $g$, in blue and orange, form the short exact sequence; the dotted ones are a retraction $r$, in purple, with $r \circ f=\mathrm{id}_A$, and a section $s$, in green, with $g \circ s=\mathrm{id}_C$. The splitting lemma says that either one is enough to have the other.*

Condition 3 asks for more than $B \cong A \oplus C$: it asks for an isomorphism that respects $f$ and $g$. The difference matters. There are sequences that do not split even though $B$ is isomorphic to $A \oplus C$ by some other isomorphism, as in the last exercise; what cannot happen is that $B$ is **not** isomorphic to $A \oplus C$ and the sequence splits.

## Examples

**$\mathbb{Z}_2 \times \mathbb{Z}_2$ splits.** In $0 \to \mathbb{Z}_2 \to \mathbb{Z}_2 \times \mathbb{Z}_2 \to \mathbb{Z}_2 \to 0$, the function $s(b)=(0,b)$ is a section. It is not the only one: $s'(b)=(b,b)$ is one too, because $(1,1)$ has second coordinate $1$ and $2·(1,1)=(0,0)$. Each section gives a different complement of the copy $\{(0,0),(1,0)\}$ of $\mathbb{Z}_2$: the first gives $\{(0,0),(0,1)\}$ and the second $\{(0,0),(1,1)\}$. For the sequence to split it is enough that there is one.

**$\mathbb{Z}_4$ does not split.** In $0 \to \mathbb{Z}_2 \to \mathbb{Z}_4 \to \mathbb{Z}_2 \to 0$, a section would have to send $1$ to an odd element of $\mathbb{Z}_4$, so that reducing modulo $2$ gives $1$. But a homomorphism $s: \mathbb{Z}_2 \to \mathbb{Z}_4$ satisfies $2s(1)=s(1+1)=s(0)=0$, and the only elements of $\mathbb{Z}_4$ with $2x=0$ are $0$ and $2$, which are even. So there is no section. This is what we expected: if it split, $\mathbb{Z}_4$ would be isomorphic to $\mathbb{Z}_2 \oplus \mathbb{Z}_2$.

**The multiples of $n$ do not split.** In $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z} \to \mathbb{Z}_n \to 0$ with $n \geq 2$, a section would be a homomorphism $s: \mathbb{Z}_n \to \mathbb{Z}$, and $n·s(1)=s(0)=0$ forces $s(1)=0$, so $s=0$, which is not a section.

## When the quotient is free

There is one situation in which there is always a section: when the quotient is a free module, as in [[Direct Sums and Free Modules]]. The reason is that, in a free module, it is enough to choose where the elements of a basis go, and any choice works.

>[!general] Sequences that end with a free module split
>>[!teorema] Theorem
>> If $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ is short exact and $C$ is free, then it splits, and $B \cong A \oplus C$.
>
>>[!demostracion] Proof
>> Let $\{c_i\}$ be a basis of $C$. Since $g$ is surjective, for each $i$ we choose $b_i \in B$ with $g(b_i)=c_i$. Every element of $C$ can be written uniquely as $\sum r_ic_i$, with only finitely many $r_i$ different from $0$, so we can define $s\left(\sum r_ic_i\right)=\sum r_ib_i$. By the uniqueness of coordinates, $s$ is a homomorphism, and $g\left(s\left(\sum r_ic_i\right)\right)=\sum r_ig(b_i)=\sum r_ic_i$. So $s$ is a section.

In particular, since every vector space has a basis, **every short exact sequence of vector spaces splits**. That is why the $\mathbb{Z}_4$ phenomenon never shows up in linear algebra: every subspace has a complement, and a space is determined by the dimension of a subspace and that of its quotient.

## Exercises

>[!ejercicio] Exercise
> Let $g: \mathbb{Z}^2 \to \mathbb{Z}$, $g(x,y)=x+y$. Find a section of the sequence $0 \to \ker g \to \mathbb{Z}^2 \xrightarrow{g} \mathbb{Z} \to 0$, and write $\mathbb{Z}^2$ as a direct sum of $\ker g$ and a copy of $\mathbb{Z}$.
>>[!demostracion]- Solution
>> $g$ is surjective, because $g(n,0)=n$. Since $\mathbb{Z}$ is free with basis $\{1\}$, it is enough to choose an element with $g=1$, such as $(1,0)$, and $s(n)=(n,0)$ is a section. The kernel is $\ker g=\{(x,-x)\}$, generated by $(1,-1)$, and every $(x,y)$ can be written as $(x+y,0)+(-y,y)$, with the first summand in the image of $s$ and the second in $\ker g$. So $\mathbb{Z}^2=\langle(1,0)\rangle \oplus \langle(1,-1)\rangle$.

>[!ejercicio] Exercise
> Prove that the sequence $0 \to \mathbb{Z}_3 \xrightarrow{1 \mapsto 2} \mathbb{Z}_6 \xrightarrow{\text{mod } 2} \mathbb{Z}_2 \to 0$ is exact and splits. Why does this not contradict what happens with $\mathbb{Z}_4$?
>>[!demostracion]- Solution
>> The map $1 \mapsto 2$ is injective, because $2,4,0$ are distinct, and its image $\{0,2,4\}$ is the even elements, which is the kernel of reduction modulo $2$. The function $s: \mathbb{Z}_2 \to \mathbb{Z}_6$ with $s(1)=3$ is a homomorphism, because $2·3=6=0$, and $3$ is odd, so it is a section. So $\mathbb{Z}_6 \cong \mathbb{Z}_3 \oplus \mathbb{Z}_2$, as the [[Chinese Remainder Theorem]] says. With $\mathbb{Z}_4$ this fails because there is no odd element of order $2$; in $\mathbb{Z}_6$ there is one, namely $3$.

>[!ejercicio] Exercise
> Prove that if a short exact sequence $0 \to A \to B \to C \to 0$ of abelian groups splits and $A$ and $C$ are torsion-free, then so is $B$.
>>[!demostracion]- Solution
>> If it splits, $B \cong A \oplus C$. If $n(a,c)=0$ with $n \geq 1$, then $na=0$ and $nc=0$, and since $A$ and $C$ are torsion-free, $a=0$ and $c=0$. So $A \oplus C$ is torsion-free, and so is $B$.

>[!ejercicio] Exercise
> Let $B=\mathbb{Z}_4 \oplus \mathbb{Z}_4 \oplus \cdots \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \cdots$, the direct sum of infinitely many copies of $\mathbb{Z}_4$ and infinitely many copies of $\mathbb{Z}_2$, and let $f: \mathbb{Z}_2 \to B$ be the homomorphism that sends $1$ to $2$ in the first copy of $\mathbb{Z}_4$, and to $0$ in the others. Let $C=B/f(\mathbb{Z}_2)$. Prove that $B \cong \mathbb{Z}_2 \oplus C$, but that the sequence $0 \to \mathbb{Z}_2 \xrightarrow{f} B \to C \to 0$ does not split.
>>[!demostracion]- Solution
>> When we take the quotient by $\{0,2\}$ in the first copy of $\mathbb{Z}_4$, that copy becomes $\mathbb{Z}_4/\{0,2\} \cong \mathbb{Z}_2$ and the others stay the same, so $C$ is a sum of infinitely many copies of $\mathbb{Z}_4$ and infinitely many copies of $\mathbb{Z}_2$, that is, $C \cong B$. Adding one more copy of $\mathbb{Z}_2$ to infinitely many changes nothing, so $\mathbb{Z}_2 \oplus C \cong B$.
>>
>> If the sequence split, there would be an isomorphism $\varphi: B \to \mathbb{Z}_2 \oplus C$ with $\varphi(f(1))=(1,0)$. But $f(1)$ is twice an element of $B$, the $1$ of the first copy of $\mathbb{Z}_4$, so $\varphi(f(1))$ is also twice something. And $(1,0)$ is not: twice $(x,c)$ is $(2x,2c)=(0,2c)$. So it does not split. The reason is that the copy of $\mathbb{Z}_2$ that $f$ puts in is "glued" to a $\mathbb{Z}_4$, as in the example of $\mathbb{Z}_4$, even though elsewhere in $B$ there are plenty of loose copies of $\mathbb{Z}_2$.
