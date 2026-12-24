---
description: "The characters of a finite abelian group: they are homomorphisms to the complex numbers of absolute value 1, they themselves form a group, the dual group, which is isomorphic to the original group, and they satisfy two orthogonality relations. Examples with Z_4, Z_2 × Z_2 and the characters modulo 5."
---
In [[Schur's Lemma]] we saw that the irreducible representations of an abelian group have degree $1$, and we found those of a cyclic group: $\rho_j(k)=\omega^{jk}$. A representation of degree $1$ is a $1 \times 1$ matrix, that is, a number, so it is the same thing as its character. In this article we study all the irreducible characters of a finite abelian group at once, and we see that they have a structure of their own: they can be multiplied with each other, and they form a group that is a copy of the original group.

Throughout the article, $G$ is a finite abelian group, written multiplicatively, and $\mathbb{C}^\times$ is the multiplicative group of the complex numbers other than $0$.

## Characters of Degree 1

>[!definicion] Definition
> A **character** of $G$ is a homomorphism $\chi: G \to \mathbb{C}^\times$. The set of characters of $G$ is written $\widehat{G}$.

By **Schur's lemma** for abelian groups, the characters of $G$ are exactly the irreducible characters of [[Characters]], and by [[The Regular Representation]] there are exactly $|G|$ of them. Their values are roots of unity: if $g^m=e$, then $\chi(g)^m=\chi(g^m)=1$. In particular, $|\chi(g)|=1$ and $\overline{\chi(g)}=\chi(g)^{-1}=\chi(g^{-1})$.

**The characters of $\mathbb{Z}_4$.** Since $e^{2\pi i/4}=i$, the character $\chi_j$ sends $k$ to $i^{jk}$:

| | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- |
| $\chi_0$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_1$ | $1$ | $i$ | $-1$ | $-i$ |
| $\chi_2$ | $1$ | $-1$ | $1$ | $-1$ |
| $\chi_3$ | $1$ | $-i$ | $-1$ | $i$ |

![[representaciones-caracteres-z4.svg|A grid of four rows and four columns of small unit circles; in each one, an arrow from the center points to the value of the character at that element: in the first row they all point to the right, in the second they turn a quarter turn at each step, in the third they alternate right and left, and in the fourth they turn a quarter turn in the other direction|480]]

*The four characters of $\mathbb{Z}_4$, with each value drawn as an arrow on the unit circle. Moving along a row, the arrow always turns by the same angle.*

**The characters of $\mathbb{Z}_2 \times \mathbb{Z}_2$.** A character sends each generator to $\pm 1$, because the generators have order $2$, and it is determined by these two signs:

| | $(0,0)$ | $(1,0)$ | $(0,1)$ | $(1,1)$ |
| --- | --- | --- | --- | --- |
| $\chi_{00}$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_{10}$ | $1$ | $-1$ | $1$ | $-1$ |
| $\chi_{01}$ | $1$ | $1$ | $-1$ | $-1$ |
| $\chi_{11}$ | $1$ | $-1$ | $-1$ | $1$ |

Both groups have $4$ elements, but the tables tell them apart: in $\mathbb{Z}_4$ the values $\pm i$, of order $4$, appear, and in $\mathbb{Z}_2 \times \mathbb{Z}_2$ all the values are $\pm 1$.

## The Dual Group

Two characters can be multiplied pointwise: $(\chi\psi)(g)=\chi(g)\psi(g)$. This is another homomorphism, because $\mathbb{C}^\times$ is abelian: $\chi(gh)\psi(gh)=\chi(g)\psi(g)·\chi(h)\psi(h)$.

>[!general] The characters form a group
>>[!teorema] Theorem
>> $\widehat{G}$, with the pointwise product, is an abelian group with $|G|$ elements. Its identity is the trivial character, $\chi_0(g)=1$, and the inverse of $\chi$ is $\bar{\chi}$, with $\bar{\chi}(g)=\overline{\chi(g)}$.
>
>>[!demostracion] Proof
>> The product is associative and commutative because it is so in $\mathbb{C}^\times$, pointwise. $\chi_0\chi=\chi$, and $\chi\bar{\chi}=\chi_0$ because $\chi(g)\overline{\chi(g)}=|\chi(g)|^2=1$. That $\bar{\chi}$ is a character follows from the fact that conjugation respects products. We already know that there are $|G|$ characters.

The group $\widehat{G}$ is called the **dual group** of $G$. In the example of $\mathbb{Z}_4$, $\chi_j\chi_l=\chi_{j+l}$, with $j+l$ taken modulo $4$, so $\widehat{\mathbb{Z}_4} \cong \mathbb{Z}_4$, with $\chi_1$ as a generator. This holds in general.

>[!general] The dual is isomorphic to the group
>>[!teorema] Theorem
>> $\widehat{G} \cong G$.
>
>>[!demostracion] Proof
>> _The cyclic case._ If $G=\mathbb{Z}_n$, the characters are the $\chi_j(k)=\omega^{jk}$, with $\omega=e^{2\pi i/n}$, and $\chi_j\chi_l=\chi_{j+l}$. Thus $j \mapsto \chi_j$ is an isomorphism $\mathbb{Z}_n \to \widehat{\mathbb{Z}_n}$.
>>
>> _A product._ If $G=A \times B$, each pair of characters $\alpha \in \widehat{A}$ and $\beta \in \widehat{B}$ gives a character $(\alpha,\beta)(a,b)=\alpha(a)\beta(b)$ of $G$. Different pairs give different characters, because they can be recovered from $\alpha(a)=(\alpha,\beta)(a,e)$ and $\beta(b)=(\alpha,\beta)(e,b)$. This gives $|A|·|B|=|G|$ characters, which are all of them, and $\widehat{A \times B} \cong \widehat{A} \times \widehat{B}$.
>>
>> _In general._ By the **fundamental theorem of finite abelian groups**, from [[Finite Abelian Groups]], $G$ is a product of cyclic groups. Applying the two previous cases, $\widehat{G}$ is the product of the same cyclic groups.

The isomorphism in the proof depends on a choice of generators, so there is no "natural" way of pairing each element with a character. What is natural is the way back: each $g \in G$ gives a function $\chi \mapsto \chi(g)$ on $\widehat{G}$, and this identifies $G$ with the dual of its dual.

## The Two Orthogonality Relations

For abelian groups, the orthogonality from [[Orthogonality Relations]] can be proved in one line, and it comes with another one for the columns of the table.

>[!general] Orthogonality in an abelian group
>>[!teorema] Theorem
>> 1. **Rows.** For $\chi \in \widehat{G}$, $\sum_{g \in G}\chi(g)$ is $|G|$ if $\chi=\chi_0$ and $0$ otherwise.
>> 2. **Columns.** For $g \in G$, $\sum_{\chi \in \widehat{G}}\chi(g)$ is $|G|$ if $g=e$ and $0$ otherwise.
>
>>[!demostracion] Proof
>> 1. If $\chi \neq \chi_0$, there is an $h$ with $\chi(h) \neq 1$. Since $g \mapsto hg$ runs through $G$, $\sum_g\chi(g)=\sum_g\chi(hg)=\chi(h)\sum_g\chi(g)$, and since $\chi(h) \neq 1$, the sum is $0$.
>> 2. If $g \neq e$, by the previous theorem $G$ is a product of cyclic groups, and some coordinate of $g$ is not $0$; the character that is $\omega$ on the generator of that coordinate and $1$ on the others satisfies $\psi(g) \neq 1$. Since $\chi \mapsto \psi\chi$ runs through $\widehat{G}$, the sum gets multiplied by $\psi(g) \neq 1$ and is $0$, just as before.

Since $\chi\bar{\psi}$ is another character, the first relation applied to it gives $\langle \chi,\psi \rangle=0$ if $\chi \neq \psi$, which is the orthogonality of the rows of the table. We can check it in the tables of $\mathbb{Z}_4$ and $\mathbb{Z}_2 \times \mathbb{Z}_2$: every row other than the first adds up to $0$, and so does every column other than the first.

## The Characters Modulo 5

A classical application is the characters of the group $\mathbb{Z}_5^\times=\{1,2,3,4\}$ of invertible classes modulo $5$, under multiplication. It is cyclic of order $4$, generated by $2$, because $2^1=2$, $2^2=4$, $2^3=3$ and $2^4=1$. A character is determined by $\chi(2)$, which is a fourth root of unity:

| | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- |
| $\chi_0$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_1$ | $1$ | $i$ | $-i$ | $-1$ |
| $\chi_2$ | $1$ | $-1$ | $-1$ | $1$ |
| $\chi_3$ | $1$ | $-i$ | $i$ | $-1$ |

The character $\chi_2$ is the Legendre symbol $\left(\frac{a}{5}\right)$ from [[Quadratic Residues]]: it is $1$ on the squares modulo $5$, which are $1$ and $4$, and $-1$ on the rest. The characters of $\mathbb{Z}_n^\times$ are called **Dirichlet characters**, and Dirichlet used them to prove that there are infinitely many primes in each progression $a,\ a+n,\ a+2n,\dots$ with $\gcd(a,n)=1$. The second orthogonality relation is what allows one to single out the primes of just one progression.

## Exercises

>[!ejercicio] Exercise
> Write down the character table of $\mathbb{Z}_3$ and check the two orthogonality relations.
>>[!demostracion]- Solution
>> With $\omega=e^{2\pi i/3}$, the rows are $(1,1,1)$, $(1,\omega,\omega^2)$ and $(1,\omega^2,\omega)$. Every row and every column other than the first adds up to $1+\omega+\omega^2=0$, because $\omega$ is a root of $x^3-1=(x-1)(x^2+x+1)$ and is not $1$.

>[!ejercicio] Exercise
> Prove that if $g \neq e$, there is a character $\chi$ with $\chi(g) \neq 1$. That is, the characters **separate** the elements of $G$.
>>[!demostracion]- Solution
>> If every $\chi$ satisfied $\chi(g)=1$, the sum in the second orthogonality relation would be $|\widehat{G}|=|G| \neq 0$, but since $g \neq e$, the sum is $0$.

>[!ejercicio] Exercise
> Find the characters of $\mathbb{Z}_8^\times=\{1,3,5,7\}$ and explain why its table looks like that of $\mathbb{Z}_2 \times \mathbb{Z}_2$.
>>[!demostracion]- Solution
>> All the elements satisfy $a^2 \equiv 1 \pmod 8$: $9$, $25$ and $49$ leave remainder $1$. Thus $\mathbb{Z}_8^\times$ is not cyclic, and since it has order $4$, it is isomorphic to $\mathbb{Z}_2 \times \mathbb{Z}_2$, with generators $3$ and $5$ and $7=3·5$. The characters send $3$ and $5$ to $\pm 1$, and the table is that of $\mathbb{Z}_2 \times \mathbb{Z}_2$ with the columns $1,3,5,7$ in place of $(0,0),(1,0),(0,1),(1,1)$.
