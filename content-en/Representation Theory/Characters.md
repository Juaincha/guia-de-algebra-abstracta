---
description: "The character of a representation, which is the function giving the trace of each matrix, why the matrices of a finite group are diagonalizable with roots of unity as eigenvalues, and the basic properties of characters with the examples of S_3."
---
A representation of degree $n$ assigns to each element of the group an $n \times n$ matrix, and that is a lot of information, which moreover depends on the basis. The character keeps only one number per element, the trace, which does not depend on the basis. The surprising thing is that this number is enough: in [[Orthogonality Relations]] we will see that the character determines the representation. Throughout the article, $G$ is a finite group and representations are over $\mathbb{C}$, as in [[Definition of a Representation]].

## The Trace

The **trace** of a square matrix $A$ is the sum of its diagonal, $\mathrm{tr}(A)=\sum_i A_{ii}$. It satisfies $\mathrm{tr}(A+B)=\mathrm{tr}(A)+\mathrm{tr}(B)$ and

$$
\mathrm{tr}(AB)=\sum_i\sum_k A_{ik}B_{ki}=\sum_k\sum_i B_{ki}A_{ik}=\mathrm{tr}(BA).
$$

In particular, $\mathrm{tr}(PAP^{-1})=\mathrm{tr}(AP^{-1}P)=\mathrm{tr}(A)$, so the trace of a linear map $V \to V$ does not depend on the basis in which it is written. If $A=PDP^{-1}$ with $D$ diagonal, the trace of $A$ is that of $D$, that is, the sum of the eigenvalues of $A$ that appear on the diagonal of $D$.

## The Matrices of a Finite Group Are Diagonalizable

The idea of the proof can be seen with $m=2$. If $A^2=I$, every vector splits into two pieces:

$$
v=\frac{v+Av}{2}+\frac{v-Av}{2}.
$$

The first piece satisfies $A\frac{v+Av}{2}=\frac{Av+v}{2}$, so it is $0$ or an eigenvector with eigenvalue $1$, and the second satisfies $A\frac{v-Av}{2}=-\frac{v-Av}{2}$, with eigenvalue $-1$. Thus the eigenvectors span everything. The polynomials $\frac{x+1}{2}$ and $\frac{1-x}{2}$ that appear take the value $1$ at one of the roots of $x^2-1$ and $0$ at the other. The general proof uses polynomials like these for the $m$ roots of $x^m-1$.

>[!general] Diagonalization of an element
>>[!teorema] Theorem
>> Let $A$ be a complex $n \times n$ matrix with $A^m=I$ for some $m \geq 1$. Then $\mathbb{C}^n$ has a basis of eigenvectors of $A$, and its eigenvalues are $m$-th roots of unity.
>
>>[!demostracion] Proof
>> Let $\zeta_1,\dots,\zeta_m$ be the $m$ $m$-th roots of unity, which are distinct, and let
>>
>> $$
>> L_j(x)=\prod_{i \neq j}\frac{x-\zeta_i}{\zeta_j-\zeta_i}.
>> $$
>>
>> Each $L_j$ takes the value $1$ at $\zeta_j$ and $0$ at the other $\zeta_i$. The polynomial $L_1+\cdots+L_m-1$ has degree less than $m$ and vanishes at the $m$ roots, so it is $0$, by the bound on the number of roots of a polynomial from [[Polynomials over a Field]]. Hence $\sum_j L_j(A)=I$, and every $v$ is $v=\sum_j L_j(A)v$.
>>
>> Moreover, $(x-\zeta_j)L_j(x)$ is a constant multiple of $\prod_i(x-\zeta_i)=x^m-1$, so $(A-\zeta_jI)L_j(A)v=0$: each $L_j(A)v$ is $0$ or an eigenvector with eigenvalue $\zeta_j$. Thus the eigenvectors of $A$ span $\mathbb{C}^n$, and by **from a spanning list we get a basis**, from [[Vector Spaces over a Field]], there is a basis made of them. Finally, if $Av=\lambda v$ with $v \neq 0$, then $v=A^mv=\lambda^mv$, and $\lambda^m=1$.

If $\rho$ is a representation and $g$ has order $m$, then $\rho(g)^m=\rho(g^m)=I$, and the theorem applies to $\rho(g)$.

**Example.** In the triangle representation from [[Definition of a Representation]], the rotation $\rho(r)$ satisfies $\rho(r)^3=I$, so its eigenvalues are cube roots of unity. Over $\mathbb{R}$ it has no eigenvectors, because it turns every vector in the plane by $120^\circ$, but over $\mathbb{C}$ it does. With $\omega=e^{2\pi i/3}=-\frac{1}{2}+\frac{\sqrt{3}}{2}i$,
$$
\rho(r)\begin{pmatrix} 1 \\ -i \end{pmatrix}=\begin{pmatrix} -\tfrac{1}{2}+\tfrac{\sqrt{3}}{2}i \\ \tfrac{\sqrt{3}}{2}+\tfrac{1}{2}i \end{pmatrix}=\omega\begin{pmatrix} 1 \\ -i \end{pmatrix}, \qquad \rho(r)\begin{pmatrix} 1 \\ i \end{pmatrix}=\omega^2\begin{pmatrix} 1 \\ i \end{pmatrix},
$$
where the second computation is the first with everything conjugated, because $\rho(r)$ has real entries. In the basis $(1,-i)$, $(1,i)$, the rotation is the diagonal matrix with $\omega$ and $\omega^2$, and its trace is $\omega+\omega^2=-1$, the same as that of $\rho(r)$ in the original basis. That is why it pays to work over $\mathbb{C}$: there every matrix $\rho(g)$ can be diagonalized.

![[representaciones-valores-propios-rotacion.svg|The unit circle of the complex plane with the three cube roots of unity: 1 in gray, and omega and omega squared in blue with arrows from the origin; the sum of those two arrows, completed with a dotted parallelogram, is an orange arrow that reaches minus 1|420]]

*The eigenvalues of $\rho(r)$ are $\omega$ and $\omega^2$, in blue, on the circle of radius $1$. Their sum, in orange, is $-1$, which is the trace of $\rho(r)$: the character adds up the eigenvalues.*

## The Character

>[!definicion] Definition
> The **character** of a representation $\rho: G \to GL(V)$ is the function $\chi_\rho: G \to \mathbb{C}$, $\chi_\rho(g)=\mathrm{tr}\,\rho(g)$.

>[!general] Properties of characters
>>[!teorema] Theorem
>> Let $\chi$ be the character of a representation $\rho$ of degree $n$. For all $g,h \in G$:
>> 1. $\chi(e)=n$.
>> 2. $\chi(hgh^{-1})=\chi(g)$: the character is constant on each conjugacy class.
>> 3. $\chi(g^{-1})=\overline{\chi(g)}$.
>> 4. Equivalent representations have the same character, and the character of a direct sum is the sum of the characters.
>
>>[!demostracion] Proof
>> 1. $\rho(e)=I$, whose trace is $n$.
>> 2. $\mathrm{tr}\,\rho(hgh^{-1})=\mathrm{tr}(\rho(h)\rho(g)\rho(h)^{-1})=\mathrm{tr}\,\rho(g)$.
>> 3. By the **diagonalization of an element**, in some basis $\rho(g)$ is diagonal, with eigenvalues $\lambda_1,\dots,\lambda_n$ that are roots of unity. In that basis, $\rho(g^{-1})=\rho(g)^{-1}$ is diagonal with entries $\lambda_i^{-1}$. Since $|\lambda_i|=1$, we have $\lambda_i^{-1}=\overline{\lambda_i}$, and $\chi(g^{-1})=\sum\overline{\lambda_i}=\overline{\chi(g)}$.
>> 4. If $\sigma(g)=P\rho(g)P^{-1}$, the traces agree. The matrix of a direct sum is block diagonal, and its trace is the sum of the traces of the blocks.

A function $G \to \mathbb{C}$ that is constant on each conjugacy class is called a **class function**. Thus characters are class functions, and to describe one it is enough to give its value on each conjugacy class, as in [[Class Equation and Center of a Group]].

## The Characters of S_3

$S_3$ has three conjugacy classes: $\{e\}$, the three transpositions, and the two $3$-cycles.

- **Trivial:** $\chi_1=1$ everywhere.
- **Sign:** $\chi_2$ is $1$ at $e$, $-1$ on the transpositions and $1$ on the $3$-cycles.
- **Permutation:** the permutation matrix of $\sigma$ has a $1$ on the diagonal for each point that $\sigma$ fixes. Thus the character counts fixed points: it is $3$, $1$ and $0$ on the three classes.
- **Triangle:** with the matrices of [[Definition of a Representation]], $\mathrm{tr}\,\rho(e)=2$, $\mathrm{tr}\,\rho(s)=0$ and $\mathrm{tr}\,\rho(r)=-1$. The reflections are the transpositions and the rotations are the $3$-cycles, so $\chi_3$ is $2$, $0$ and $-1$.

| | $e$ | $(1\,2)$ | $(1\,2\,3)$ |
|---|---|---|---|
| trivial | $1$ | $1$ | $1$ |
| sign | $1$ | $-1$ | $1$ |
| permutation | $3$ | $1$ | $0$ |
| triangle | $2$ | $0$ | $-1$ |

The permutation character is the sum of the trivial and triangle characters, as it should be given the decomposition $\mathbb{C}^3=L \oplus W$ from [[Subrepresentations and Maschke's Theorem]].

**The regular representation.** Its character is $\chi_{\mathrm{reg}}(e)=|G|$ and $\chi_{\mathrm{reg}}(g)=0$ if $g \neq e$, because if $g \neq e$, then $gx \neq x$ for all $x$, and the permutation matrix of $g$ has no ones on the diagonal.

## Exercises

>[!ejercicio] Exercise
> Prove that $|\chi(g)| \leq \chi(e)$, with equality if $\rho(g)$ is a scalar.
>>[!demostracion]- Solution
>> In a basis where $\rho(g)$ is diagonal, $\chi(g)=\lambda_1+\cdots+\lambda_n$ with $|\lambda_i|=1$, so $|\chi(g)| \leq \sum|\lambda_i|=n=\chi(e)$. If $\rho(g)=\lambda I$, then $|\chi(g)|=n|\lambda|=n$.

>[!ejercicio] Exercise
> Prove that the character of a representation of a group whose elements all satisfy $g^2=e$ takes only integer values.
>>[!demostracion]- Solution
>> The eigenvalues of $\rho(g)$ satisfy $\lambda^2=1$, so they are $\pm 1$, and their sum is an integer.

>[!ejercicio] Exercise
> Compute the character of the representation of $\mathbb{Z}_4$ on $\mathbb{C}^2$ by rotations, $\rho(k)=R^k$ with $R=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
>>[!demostracion]- Solution
>> $R^0=I$, $R$, $R^2=-I$ and $R^3=-R$ have traces $2$, $0$, $-2$ and $0$. Since $R$ has eigenvalues $i$ and $-i$, the character is the sum of the degree $1$ characters that send $1$ to $i$ and to $-i$: $(1,i,-1,-i)+(1,-i,-1,i)=(2,0,-2,0)$.
