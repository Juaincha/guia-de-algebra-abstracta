---
description: "All the irreducible representations of the dihedral groups D_n: those of degree 1, which are two or four depending on the parity of n, and those of degree 2, which come from rotating by multiples of the angle of the polygon, with the character table of D_5 and the golden ratio."
---
In [[Character Tables]] we computed the table of $D_4$, the symmetry group of the square. There, the representation of degree $2$ came out of the regular representation, almost by elimination. In this article we see that for any polygon there is a direct way of writing down all the irreducible representations of its symmetry group: the ones of degree $2$ are the same polygon rotated in a different way. At the end, we put together the table of the pentagon, where the golden ratio appears.

Throughout the article, $n \geq 3$, $D_n$ is the symmetry group of the regular $n$-gon from [[Dihedral Group]], with the rotation $r$ and the reflection $s$, which satisfy $r^n=s^2=e$ and $s·r·s=r^{-1}$. Its elements are $r^j$ and $s·r^j$ for $0 \leq j<n$, so $|D_n|=2n$. Also, $\omega=e^{2\pi i/n}$.

## Review

- A **representation** of degree $d$ is a homomorphism $\rho:G \to GL_d(\mathbb{C})$. Its **character** is $\chi(g)=\mathrm{tr}\,\rho(g)$.
- With $\langle \varphi,\psi \rangle=\frac{1}{|G|}\sum_g \varphi(g)\overline{\psi(g)}$, a representation is irreducible if and only if $\langle \chi,\chi \rangle=1$, and two are equivalent if and only if they have the same character, by the **multiplicities** theorem from [[Orthogonality Relations]].
- If $d_1,\dots,d_k$ are the degrees of the distinct irreducibles, $d_1^2+\cdots+d_k^2=|G|$, by [[The Regular Representation]].

## The Ones of Degree 1

A representation of degree $1$ is a homomorphism $\lambda:D_n \to \mathbb{C}^\times$. As in $D_4$, from $s^2=e$ we get $\lambda(s)=\pm 1$, and from $s·r·s=r^{-1}$ we get $\lambda(r)=\lambda(r)^{-1}$, so $\lambda(r)=\pm 1$. Moreover, $\lambda(r)^n=1$.
- If $n$ is **odd**, $(-1)^n=-1$, so $\lambda(r)=1$, and there are two: the trivial one and the one that is $-1$ on the reflections.
- If $n$ is **even**, both signs are possible, and there are four, as in $D_4$.

Each choice of signs that respects $\lambda(r)^n=1$ gives a homomorphism, because it satisfies the three relations of $D_n$, as in [[Generators and Relations]].

## The Ones of Degree 2

The symmetry of the polygon is already a representation of degree $2$: $r$ rotates by $\frac{2\pi}{n}$ and $s$ reflects. If instead of rotating by $\frac{2\pi}{n}$ we rotate by $k$ times that angle, the reflection still satisfies the same relation, and we get another representation. In complex coordinates, rotating is multiplying by $\omega^k$, and it is convenient to write this with diagonal matrices.

>[!definicion] Definition
> For $k \in \mathbb{Z}$, let $\rho_k:D_n \to GL_2(\mathbb{C})$ be given by
> $$
> \rho_k(r)=\begin{pmatrix}\omega^k & 0 \\ 0 & \omega^{-k}\end{pmatrix}, \qquad \rho_k(s)=\begin{pmatrix}0 & 1 \\ 1 & 0\end{pmatrix}.
> $$

>[!general] The representations of degree 2
>>[!teorema] Theorem
>> Each $\rho_k$ is a representation of $D_n$, with character
>> $$
>> \chi_k(r^j)=\omega^{jk}+\omega^{-jk}=2\cos\frac{2\pi jk}{n}, \qquad \chi_k(s·r^j)=0.
>> $$
>> It is irreducible if and only if $n$ does not divide $2k$. Moreover, $\rho_k$ and $\rho_{n-k}$ are equivalent.
>
>>[!demostracion] Proof
>> The matrices satisfy the relations: $\rho_k(r)^n=I$ because $\omega^n=1$, $\rho_k(s)^2=I$, and
>> $$
>> \rho_k(s)\,\rho_k(r)\,\rho_k(s)=\begin{pmatrix}\omega^{-k} & 0 \\ 0 & \omega^{k}\end{pmatrix}=\rho_k(r)^{-1},
>> $$
>> because conjugating by $\rho_k(s)$ swaps the two diagonal entries. Thus $\rho_k$ is a homomorphism.
>>
>> For the character: $\rho_k(r^j)$ is diagonal with $\omega^{jk}$ and $\omega^{-jk}$, and since $\omega^{jk}=\cos\frac{2\pi jk}{n}+i\sin\frac{2\pi jk}{n}$, the sum is $2\cos\frac{2\pi jk}{n}$. The matrix $\rho_k(s·r^j)=\rho_k(s)\rho_k(r)^j$ has zeros on the diagonal, so its trace is $0$.
>>
>> For irreducibility, since $\chi_k$ is real,
>> $$
>> \langle \chi_k,\chi_k \rangle=\frac{1}{2n}\sum_{j=0}^{n-1}\big(\omega^{jk}+\omega^{-jk}\big)^2=\frac{1}{2n}\sum_{j=0}^{n-1}\big(2+\omega^{2jk}+\omega^{-2jk}\big).
>> $$
>> If $\omega^{2k} \neq 1$, the sum of the geometric progression $\sum_j \omega^{2jk}$ is $\frac{\omega^{2kn}-1}{\omega^{2k}-1}=0$, and the same goes for $-2k$, so $\langle \chi_k,\chi_k \rangle=\frac{2n}{2n}=1$. If $\omega^{2k}=1$, each term is $4$ and $\langle \chi_k,\chi_k \rangle=\frac{4n}{2n}=2$. And $\omega^{2k}=1$ if and only if $n$ divides $2k$.
>>
>> Finally, $\chi_{n-k}=\chi_k$, because $\cos$ is even and $\cos\frac{2\pi j(n-k)}{n}=\cos\big(2\pi j-\frac{2\pi jk}{n}\big)$. By the **multiplicities** theorem, they are equivalent.

![[representaciones-diedral-pentagono.svg|Two regular pentagons with their vertices numbered 0 to 4. In the one on the left, an orange arrow joins each vertex to the next one, turning a fifth of a turn, and forms the outline of the pentagon. In the one on the right, the arrow joins each vertex to the one two places further on, turning two fifths of a turn, and forms a five-pointed star|560]]

*In $D_5$, the representation $\rho_1$ rotates the pentagon by a fifth of a turn, $72^\circ$, and $\rho_2$ rotates it by two fifths, $144^\circ$. Following where vertex $0$ goes, the first traces the outline and the second draws the star.*

## All the Irreducibles

>[!general] Irreducibles of D_n
>>[!teorema] Theorem
>> The irreducible representations of $D_n$, without repeating equivalent ones, are:
>> - If $n$ is odd: the $2$ of degree $1$ and $\rho_k$ for $1 \leq k \leq \frac{n-1}{2}$.
>> - If $n$ is even: the $4$ of degree $1$ and $\rho_k$ for $1 \leq k \leq \frac{n}{2}-1$.
>
>>[!demostracion] Proof
>> For these $k$, $0<2k<n$, so $n$ does not divide $2k$ and $\rho_k$ is irreducible. They are different from each other, because $\chi_k(r)=2\cos\frac{2\pi k}{n}$ takes different values for $0<k<\frac{n}{2}$: the cosine is strictly decreasing between $0$ and $\pi$. They are not equivalent to the ones of degree $1$, because they have a different degree. It remains to see that there are no others, and for that it is enough to add up the squares of the degrees:
>> - $n$ odd: $2·1^2+\frac{n-1}{2}·2^2=2+2(n-1)=2n$.
>> - $n$ even: $4·1^2+\big(\frac{n}{2}-1\big)·2^2=4+2n-4=2n$.
>>
>> In both cases we get $|D_n|$, so there is no room left for another irreducible.

With $n=4$ there is only one of degree $2$, $\rho_1$, with character $2$, $-2$, $0$, $0$, $0$ on the classes of $e$, $r^2$, $r$, $s$ and $s·r$, which is the $\chi_5$ that in [[Character Tables]] we got from the regular representation.

## The Table of D_5

$D_5$ has four conjugacy classes: $\{e\}$, $\{r,r^4\}$, $\{r^2,r^3\}$ and the five reflections. To see this, it is enough to conjugate by the generators. Conjugating by $s$ sends $r^j$ to $s·r^j·s=r^{-j}$, so $r^j$ and $r^{-j}$ are conjugate, and conjugating by $r$ leaves them fixed, because rotations commute with each other. For the reflections, $r·(s·r^j)·r^{-1}=s·r^{-1}·r^j·r^{-1}=s·r^{j-2}$, using $r·s=s·r^{-1}$. Since $5$ is odd, subtracting $2$ repeatedly runs through all the remainders modulo $5$, so the five reflections are conjugate. By the theorem, its irreducibles are the two of degree $1$ together with $\rho_1$ and $\rho_2$. The values of the cosine are
$$
2\cos\frac{2\pi}{5}=\frac{\sqrt{5}-1}{2}=\varphi-1, \qquad 2\cos\frac{4\pi}{5}=-\frac{\sqrt{5}+1}{2}=-\varphi,
$$
where $\varphi=\frac{1+\sqrt{5}}{2}$ is the golden ratio. They can be obtained without trigonometry, as in [[The Character Table of A5]]: with $\zeta=e^{2\pi i/5}$, the numbers $\zeta+\zeta^4$ and $\zeta^2+\zeta^3$ add up to $-1$ and their product is $-1$, so they are the roots of $x^2+x-1$. Since $\chi_2(r)=2\cos\frac{4\pi}{5}$ and $\chi_2(r^2)=2\cos\frac{8\pi}{5}=2\cos\frac{2\pi}{5}$, the table is:

| size | $1$ | $2$ | $2$ | $5$ |
|---|---|---|---|---|
| | $e$ | $r$ | $r^2$ | $s$ |
| $\chi_{\mathrm{triv}}$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_{\mathrm{sgn}}$ | $1$ | $1$ | $1$ | $-1$ |
| $\chi_1$ | $2$ | $\varphi-1$ | $-\varphi$ | $0$ |
| $\chi_2$ | $2$ | $-\varphi$ | $\varphi-1$ | $0$ |

Here $\chi_{\mathrm{sgn}}$ is the one of degree $1$ that is $-1$ on the reflections. The golden ratio appears because the diagonal of the pentagon is $\varphi$ times its side, and the star in the figure is made of diagonals.

## Exercises

>[!ejercicio] Exercise
> Check that the rows $\chi_1$ and $\chi_2$ of the table of $D_5$ are orthogonal, using that $\varphi^2=\varphi+1$.
>>[!demostracion]- Solution
>> $\langle \chi_1,\chi_2 \rangle=\frac{1}{10}\big(4+2(\varphi-1)(-\varphi)+2(-\varphi)(\varphi-1)+0\big)=\frac{1}{10}\big(4-4\varphi^2+4\varphi\big)$. Since $\varphi^2=\varphi+1$, this is $\frac{1}{10}(4-4\varphi-4+4\varphi)=0$.

>[!ejercicio] Exercise
> Write down the character table of $D_3$ using this article and compare it with that of $S_3$ from [[Character Tables]].
>>[!demostracion]- Solution
>> $D_3$ has the classes $\{e\}$, $\{r,r^2\}$ and the three reflections. There are two of degree $1$ and $\rho_1$, with $\chi_1(r)=2\cos\frac{2\pi}{3}=-1$:
>>
>> | | $e$ | $r$ | $s$ |
>> |---|---|---|---|
>> | $\chi_{\mathrm{triv}}$ | $1$ | $1$ | $1$ |
>> | $\chi_{\mathrm{sgn}}$ | $1$ | $1$ | $-1$ |
>> | $\chi_1$ | $2$ | $-1$ | $0$ |
>>
>> It is the table of $S_3$, as it should be, because $D_3 \cong S_3$: the symmetries of the triangle are the permutations of its vertices.

>[!ejercicio] Exercise
> In $D_6$, what happens with $\rho_3$? Decompose it into representations of degree $1$.
>>[!demostracion]- Solution
>> With $n=6$ and $k=3$, $\omega^3=-1$, so $\rho_3(r)=-I$ and $\rho_3(s)=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Since $n=6$ divides $2k=6$, it is not irreducible. The vectors $(1,1)$ and $(1,-1)$ are eigenvectors of both matrices: $r$ acts on both by $-1$, and $s$ by $1$ and by $-1$. Thus $\rho_3$ is the sum of the two representations of degree $1$ with $\lambda(r)=-1$, one with $\lambda(s)=1$ and the other with $\lambda(s)=-1$.
