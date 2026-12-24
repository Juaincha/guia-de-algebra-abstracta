---
description: "The ideals of the ring of integers of a quadratic field: they are free modules of rank 2, they have finite index, their norm is the size of the quotient, the norm of a principal ideal is the norm of its generator, and the nonzero prime ideals are maximal."
---
To recover unique factorization, Dedekind proposed factoring ideals instead of elements. Before doing that, we need to understand what the ideals of a ring of integers look like, and the main tool is counting: each nonzero ideal leaves a finite quotient, and the size of that quotient, the norm of the ideal, plays the role that the norm of elements played in [[Units and Factorization]]. Throughout the article, $\mathcal{O}$ is the ring of integers of a quadratic field $\mathbb{Q}(\sqrt{d})$, as in [[Quadratic Fields]].

## Review

- $\mathcal{O}=\mathbb{Z}+\mathbb{Z}\theta$, with $\theta=\sqrt{d}$ or $\theta=\frac{1+\sqrt{d}}{2}$ depending on $d$ modulo $4$, by the **ring of integers of a quadratic field**. So $1,\theta$ is a basis, and $\mathcal{O} \cong \mathbb{Z}^2$ as an abelian group.
- By the exercise on submodules in [[Structure Theorem for Modules]], every subgroup of $\mathbb{Z}^2$ is a free $\mathbb{Z}$-module of rank at most $2$.
- By the [[Smith Normal Form]], if $A$ is a $2 \times 2$ integer matrix with $\det A \neq 0$, the quotient $\mathbb{Z}^2/A\mathbb{Z}^2$ has $|\det A|$ elements: its Smith normal form is $\mathrm{diag}(d_1,d_2)$, the quotient is $\mathbb{Z}_{d_1} \oplus \mathbb{Z}_{d_2}$, and $d_1d_2=\pm\det A$, because elementary operations change the determinant by at most a sign.

## Ideals have finite index

>[!general] Ideals of a ring of integers
>>[!teorema] Theorem
>> Let $I \neq \{0\}$ be an ideal of $\mathcal{O}$. Then:
>> 1. $I$ contains an integer $m \geq 1$, and the quotient $\mathcal{O}/I$ is finite.
>> 2. As an abelian group, $I$ is free of rank $2$: $I=\mathbb{Z}\beta_1+\mathbb{Z}\beta_2$ for some $\beta_1,\beta_2$.
>> 3. $\mathcal{O}$ is Noetherian.
>
>>[!demostracion] Proof
>> 1. Let $\alpha \in I$ be different from $0$. Since $\bar{\alpha} \in \mathcal{O}$, we have $N(\alpha)=\alpha\bar{\alpha} \in I$, which is an integer other than $0$; let $m=|N(\alpha)|$. Then $I \supseteq m\mathcal{O}=m\mathbb{Z}+m\mathbb{Z}\theta$, and $\mathcal{O}/m\mathcal{O} \cong \mathbb{Z}_m \oplus \mathbb{Z}_m$ has $m^2$ elements. Since $\mathcal{O}/I$ is a quotient of $\mathcal{O}/m\mathcal{O}$, it has at most $m^2$ elements.
>> 2. As a subgroup of $\mathcal{O} \cong \mathbb{Z}^2$, $I$ is free of rank at most $2$, and it contains $m$ and $m\theta$, which are independent, so its rank is $2$.
>> 3. By part 2, every ideal is generated, even as a group, by two elements.

>[!definicion] Definition
> The **norm** of an ideal $I \neq \{0\}$ of $\mathcal{O}$ is $N(I)=|\mathcal{O}/I|$, the number of classes in the quotient.

>[!general] Norm of a principal ideal
>>[!teorema] Theorem
>> If $\alpha \in \mathcal{O}$ is not $0$, then $N(\langle \alpha \rangle)=|N(\alpha)|$.
>
>>[!demostracion] Proof
>> The ideal $\langle \alpha \rangle=\alpha\mathcal{O}$ is the image of $\mathcal{O}$ under the $\mathbb{Z}$-linear map $\mu(x)=\alpha x$. Let $A$ be the matrix of $\mu$ in the basis $1,\theta$; then $\mathcal{O}/\alpha\mathcal{O} \cong \mathbb{Z}^2/A\mathbb{Z}^2$ has $|\det A|$ elements. The determinant of $\mu$ does not depend on the basis of $\mathbb{Q}(\sqrt{d})$ in which it is computed, because changing basis means conjugating by an invertible matrix. In the basis $1,\sqrt{d}$, with $\alpha=a+b\sqrt{d}$, we have $\mu(1)=a+b\sqrt{d}$ and $\mu(\sqrt{d})=db+a\sqrt{d}$, so
>>
>> $$
>> \det A=\det\begin{pmatrix} a & db \\ b & a \end{pmatrix}=a^2-db^2=N(\alpha).
>> $$

For example, in $\mathbb{Z}[i]$, the quotient by $\langle 1+i \rangle$ has $N(1+i)=2$ elements, and in $\mathbb{Z}[\sqrt{-5}]$, the quotient by $\langle 2 \rangle$ has $N(2)=4$. The figure in [[Structure Theorem for Modules]] shows one more case: identifying $a+bi$ with the point $(a,b)$, the multiples of $2-i$ in $\mathbb{Z}[i]$ are the integer combinations of $2-i$ and $i(2-i)=1+2i$, that is, of $(2,-1)$ and $(1,2)$. These are the orange points in the figure, and the quotient has $5=N(2-i)$ classes, one per color.

## Prime ideals

>[!general] Primes are maximal
>>[!teorema] Theorem
>> Every prime ideal $P \neq \{0\}$ of $\mathcal{O}$ is maximal, and it contains exactly one prime $p$ of $\mathbb{Z}$. Moreover, $N(P)$ is $p$ or $p^2$.
>
>>[!demostracion] Proof
>> By [[Prime and Maximal Ideals]], $\mathcal{O}/P$ is a domain, and it is finite by the **ideals of a ring of integers**. A finite domain $D$ is a field: for $x \neq 0$, the map $y \mapsto xy$ is injective, because $xy=xy'$ implies $y=y'$, and since $D$ is finite, it is surjective, so $xy=1$ for some $y$. Hence $P$ is maximal.
>>
>> $P \cap \mathbb{Z}$ is a prime ideal of $\mathbb{Z}$, nonzero because it contains $|N(\alpha)|$ for any $\alpha \in P$ other than $0$. Hence $P \cap \mathbb{Z}=p\mathbb{Z}$ for a prime $p$. Since $p\mathcal{O} \subseteq P$, $\mathcal{O}/P$ is a quotient of $\mathcal{O}/p\mathcal{O}$, which has $p^2$ elements, and it is a field containing $\mathbb{Z}_p$, so its size is $p$ or $p^2$.

## Exercises

>[!ejercicio] Exercise
> Let $P=\langle 2,1+\sqrt{-5} \rangle$ in $\mathbb{Z}[\sqrt{-5}]$. Prove that $P=\{a+b\sqrt{-5} \mid a \equiv b \pmod 2\}$ and that $N(P)=2$.
>>[!demostracion]- Solution
>> Let $Q=\{a+b\sqrt{-5} \mid a \equiv b \pmod 2\}$. It contains $2$ and $1+\sqrt{-5}$, and it is an ideal: it is a subgroup, and multiplying by $\sqrt{-5}$ sends $a+b\sqrt{-5}$ to $-5b+a\sqrt{-5}$, with $-5b \equiv b \equiv a \pmod 2$. Hence $P \subseteq Q$. Conversely, if $a \equiv b \pmod 2$, then $a+b\sqrt{-5}=b(1+\sqrt{-5})+(a-b)$, with $a-b$ even, so it lies in $P$. The quotient has two classes, that of $0$ and that of $1$, because every element with $a \not\equiv b$ differs from $1$ by an element of $Q$.

>[!ejercicio] Exercise
> Prove that the ideal $P$ of the previous exercise is not principal.
>>[!demostracion]- Solution
>> If $P=\langle \alpha \rangle$, then by the **norm of a principal ideal**, $|N(\alpha)|=N(P)=2$, but no element of $\mathbb{Z}[\sqrt{-5}]$ has norm $2$, because $a^2+5b^2=2$ has no integer solutions.

>[!ejercicio] Exercise
> Prove that $\mathbb{Z}[i]/\langle 3 \rangle$ is a field with $9$ elements.
>>[!demostracion]- Solution
>> It has $N(3)=9$ elements. By [[Gaussian Integers]], $3$ is prime in $\mathbb{Z}[i]$, because $3 \equiv 3 \pmod 4$, so $\langle 3 \rangle$ is a nonzero prime ideal, and since **primes are maximal**, the quotient is a field.
