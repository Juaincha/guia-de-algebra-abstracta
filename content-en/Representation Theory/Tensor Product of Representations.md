---
description: "The tensor product of two representations, whose character is the product of the characters, with the Kronecker product of matrices, the trace rule, and how it is used to build new representations from known ones, with the examples of S_3 and D_4."
---
Given two representations of a group, the direct sum from [[Subrepresentations and Maschke's Theorem]] gives another one, whose character is the sum of the characters. In this article we look at a second construction, the tensor product, whose character is the **product** of the characters. With it we build new representations from known ones, and when we decompose them, irreducibles that had not been found before sometimes show up.

Throughout the article, $G$ is a finite group and representations are over $\mathbb{C}$.

## Review

- A representation of degree $d$ is a homomorphism $\rho:G \to GL_d(\mathbb{C})$, and its **character** is $\chi(g)=\mathrm{tr}\,\rho(g)$.
- With $\langle \varphi,\psi \rangle=\frac{1}{|G|}\sum_g \varphi(g)\overline{\psi(g)}$, the number of times an irreducible with character $\psi$ appears in a representation with character $\chi$ is $\langle \chi,\psi \rangle$, by the **multiplicities** theorem from [[Orthogonality Relations]].

## The Kronecker Product

>[!definicion] Definition
> The **Kronecker product** of an $m \times m$ matrix $A$ and an $n \times n$ matrix $B$ is the $mn \times mn$ block matrix whose $(i,j)$ block is $a_{ij}B$:
> $$
> A \otimes B=\begin{pmatrix} a_{11}B & \cdots & a_{1m}B \\ \vdots & \ddots & \vdots \\ a_{m1}B & \cdots & a_{mm}B \end{pmatrix}.
> $$

![[representaciones-kronecker.svg|A 4 by 4 matrix divided into four 2 by 2 blocks, each block a different color and labeled a11 B, a12 B, a21 B and a22 B; on the left, the 2 by 2 matrices A and B being multiplied|560]]

*For $2 \times 2$, the Kronecker product replaces each entry $a_{ij}$ of $A$ with the matrix $a_{ij}B$.*

For example,
$$
\begin{pmatrix}1&2\\0&3\end{pmatrix} \otimes \begin{pmatrix}0&1\\1&0\end{pmatrix}=\begin{pmatrix}0&1&0&2\\1&0&2&0\\0&0&0&3\\0&0&3&0\end{pmatrix}.
$$

>[!general] Properties of the Kronecker product
>>[!teorema] Theorem
>> 1. $(A \otimes B)(A' \otimes B')=(AA') \otimes (BB')$.
>> 2. $I_m \otimes I_n=I_{mn}$, and if $A$ and $B$ are invertible, $(A \otimes B)^{-1}=A^{-1} \otimes B^{-1}$.
>> 3. $\mathrm{tr}(A \otimes B)=\mathrm{tr}(A)\,\mathrm{tr}(B)$.
>
>>[!demostracion] Proof
>> 1. The $(i,j)$ block of the product of the two block matrices is $\sum_k (a_{ik}B)(a'_{kj}B')=\big(\sum_k a_{ik}a'_{kj}\big)BB'$, which is the $(i,j)$ block of $(AA') \otimes (BB')$.
>> 2. The first part follows immediately from the definition. For the second, by item 1, $(A \otimes B)(A^{-1} \otimes B^{-1})=I_m \otimes I_n=I_{mn}$.
>> 3. The diagonal of $A \otimes B$ is made of the diagonals of the blocks $a_{ii}B$, so its trace is $\sum_i a_{ii}\,\mathrm{tr}(B)=\mathrm{tr}(A)\,\mathrm{tr}(B)$.

## The Tensor Product

>[!definicion] Definition
> If $\rho:G \to GL_m(\mathbb{C})$ and $\sigma:G \to GL_n(\mathbb{C})$ are representations, their **tensor product** is
> $$
> \rho \otimes \sigma:G \to GL_{mn}(\mathbb{C}), \qquad (\rho \otimes \sigma)(g)=\rho(g) \otimes \sigma(g).
> $$

By items 1 and 2 of the **properties of the Kronecker product**, $\rho \otimes \sigma$ is a homomorphism:
$$
(\rho\otimes\sigma)(gh)=\rho(g)\rho(h) \otimes \sigma(g)\sigma(h)=\big(\rho(g)\otimes\sigma(g)\big)\big(\rho(h)\otimes\sigma(h)\big).
$$
Without matrices, it is the action of $G$ on the tensor product of vector spaces $V \otimes W$, as in [[Tensor Product]], given by $g·(v \otimes w)=(g·v) \otimes (g·w)$. The matrices are those of this action in the basis $v_i \otimes w_j$.

>[!general] Character of the tensor product
>>[!teorema] Theorem
>> If $\rho$ and $\sigma$ have characters $\chi$ and $\psi$, the character of $\rho \otimes \sigma$ is the product $\chi\psi$, that is, $g \mapsto \chi(g)\psi(g)$.
>
>>[!demostracion] Proof
>> By item 3 of the **properties of the Kronecker product**, $\mathrm{tr}\big(\rho(g)\otimes\sigma(g)\big)=\mathrm{tr}\,\rho(g)\,\mathrm{tr}\,\sigma(g)=\chi(g)\psi(g)$.

In particular, the product of two characters is always a character. The same happened for the sum, but not for the difference: $\chi-\psi$ is almost never a character.

## Tensoring with One of Degree 1

The simplest case is when $\sigma=\lambda$ has degree $1$. Then $\rho \otimes \lambda$ is $g \mapsto \lambda(g)\rho(g)$: each matrix is multiplied by the number $\lambda(g)$.

>[!general] Tensoring with degree 1 preserves irreducibility
>>[!teorema] Theorem
>> If $\rho$ is irreducible with character $\chi$ and $\lambda$ has degree $1$, then $\rho \otimes \lambda$ is irreducible.
>
>>[!demostracion] Proof
>> $\lambda(g)$ is a root of unity, because $\lambda(g)^{|G|}=\lambda(g^{|G|})=1$, so $|\lambda(g)|=1$. Hence
>> $$
>> \langle \chi\lambda,\chi\lambda \rangle=\frac{1}{|G|}\sum_g |\chi(g)|^2|\lambda(g)|^2=\langle \chi,\chi \rangle=1.
>> $$

Thus representations of degree $1$ can be used to move irreducibles from one place to another. Sometimes the result is new, and sometimes it is the same one: in $S_3$, the one of degree $2$ times the sign has character $2·1$, $0·(-1)$, $-1·1$, which is again that of degree $2$.

Being equivalent does not mean that the matrices are equal. With the matrices of the triangle from [[Definition of a Representation]], the representation $\rho \otimes \mathrm{sgn}$ sends $r$ to $\rho(r)$, because $r$ is even, and $s$ to $-\rho(s)=\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}$, which is not $\rho(s)$. The matrix $P$ that translates one into the other is the rotation by $90^\circ$, $P=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$: it commutes with $\rho(r)$, because two rotations of the plane commute, and $P\rho(s)P^{-1}=-\rho(s)$, because turning by $90^\circ$ exchanges the horizontal axis of the reflection for the vertical one. Thus $P\rho(g)P^{-1}=\mathrm{sgn}(g)\rho(g)$ for $g=r$ and $g=s$, and therefore for all $g$, because $r$ and $s$ generate $D_3$.

## Decomposing a Product

**In $S_3$.** Let $\chi_3$ be the character of degree $2$, which is $2$, $0$ and $-1$ on the identity, the transpositions and the $3$-cycles. Then $\chi_3^2$ is $4$, $0$ and $1$, and
$$
\langle \chi_3^2,\chi_{\mathrm{triv}} \rangle=\tfrac{1}{6}(4+0+2)=1,\quad \langle \chi_3^2,\chi_{\mathrm{sgn}} \rangle=\tfrac{1}{6}(4+0+2)=1,\quad \langle \chi_3^2,\chi_3 \rangle=\tfrac{1}{6}(8+0-2)=1.
$$
Thus $\rho_3 \otimes \rho_3$ is the sum of the three irreducibles of $S_3$, each one once. The degrees confirm it: $4=1+1+2$.

**In $D_4$.** In the table from [[Character Tables]], the character $\chi_5$ of degree $2$ is $2$, $-2$, $0$, $0$, $0$. Its square is $4$, $4$, $0$, $0$, $0$, which is the sum of the four characters of degree $1$: all four are $1$ at $e$ and at $r^2$, and on each of the other three classes, two are $1$ and two are $-1$. Thus $\rho_5 \otimes \rho_5$ is the sum of the four representations of degree $1$.

## Exercises

>[!ejercicio] Exercise
> Compute $\begin{pmatrix}0&1\\1&0\end{pmatrix} \otimes \begin{pmatrix}a&b\\c&d\end{pmatrix}$ and check the trace rule.
>>[!demostracion]- Solution
>> $$
>> \begin{pmatrix}0&0&a&b\\0&0&c&d\\a&b&0&0\\c&d&0&0\end{pmatrix}.
>> $$
>> Its trace is $0$, and $\mathrm{tr}\begin{pmatrix}0&1\\1&0\end{pmatrix}\cdot(a+d)=0\cdot(a+d)=0$.

>[!ejercicio] Exercise
> In $D_5$, with the table from [[Representations of the Dihedral Groups]], decompose $\rho_1 \otimes \rho_1$ using $\varphi^2=\varphi+1$.
>>[!demostracion]- Solution
>> $\chi_1^2$ takes the values $4$, $(\varphi-1)^2=\varphi^2-2\varphi+1=2-\varphi$, $\varphi^2=\varphi+1$ and $0$ at $e$, $r$, $r^2$ and $s$. Comparing with the table, $\chi_{\mathrm{triv}}+\chi_{\mathrm{sgn}}+\chi_2$ takes the values $1+1+2=4$, $1+1-\varphi=2-\varphi$, $1+1+\varphi-1=\varphi+1$ and $1-1+0=0$. They are equal, so $\rho_1 \otimes \rho_1$ is the sum of the trivial representation, the sign one and $\rho_2$.

>[!ejercicio] Exercise
> Prove that if $\lambda$ and $\mu$ have degree $1$, then $\lambda \otimes \mu$ has degree $1$, and that with this product the representations of degree $1$ form a group.
>>[!demostracion]- Solution
>> The degree of $\lambda \otimes \mu$ is $1·1=1$, and its value at $g$ is $\lambda(g)\mu(g)$. The product is associative and commutative, the trivial representation is the identity, and the inverse of $\lambda$ is $g \mapsto \lambda(g)^{-1}=\overline{\lambda(g)}$, which is also a homomorphism. For an abelian group, this is the dual group of [[The Dual Group]].
