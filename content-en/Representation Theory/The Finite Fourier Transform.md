---
description: "The Fourier transform of a function on Z_n, which writes any function as a combination of the characters of the group: the inversion formula, convolution turning into a product, and its use for multiplying polynomials and finding the eigenvalues of circulant matrices, such as that of the cycle with n vertices."
---
In [[The Dual Group]] we saw that the characters of $\mathbb{Z}_n$ are the functions $\chi_j(k)=\omega^{jk}$, with $\omega=e^{2\pi i/n}$, and that they are orthogonal to each other. Since there are $n$ of them and the space of functions $f: \mathbb{Z}_n \to \mathbb{C}$ has dimension $n$, they form a basis. Writing a function in that basis is the **finite Fourier transform**, the discrete version of the idea of decomposing a signal into frequencies. In this article we look at the formula, why it can be inverted, and two uses: multiplying polynomials and computing eigenvalues.

Throughout the article, a **function** is a function $f: \mathbb{Z}_n \to \mathbb{C}$, which can be thought of as a vector $(f(0),\dots,f(n-1))$ in $\mathbb{C}^n$, and $\omega=e^{2\pi i/n}$.

## The Transform

>[!definicion] Definition
> The **Fourier transform** of $f$ is the function $\hat{f}: \mathbb{Z}_n \to \mathbb{C}$ given by
>
> $$
> \hat{f}(j)=\sum_{k=0}^{n-1}f(k)\,\omega^{-jk}.
> $$

With the inner product from [[Orthogonality Relations]], $\hat{f}(j)=n\,\langle f,\chi_j \rangle$: it measures how much $f$ resembles the character $\chi_j$, which is a wave that goes $j$ times around the unit circle as $k$ runs through $\mathbb{Z}_n$.

**Example.** In $\mathbb{Z}_4$, with $\omega=i$, let $f=(1,1,0,0)$. Then $\hat{f}(j)=1+i^{-j}$:

$$
\hat{f}(0)=2, \qquad \hat{f}(1)=1-i, \qquad \hat{f}(2)=0, \qquad \hat{f}(3)=1+i.
$$

## Inversion

The transform loses no information: from $\hat{f}$ we recover $f$.

>[!general] Inversion Formula
>>[!teorema] Theorem
>> For every function $f$ and every $k$,
>>
>> $$
>> f(k)=\frac{1}{n}\sum_{j=0}^{n-1}\hat{f}(j)\,\omega^{jk}.
>> $$
>
>>[!demostracion] Proof
>> Substituting $\hat{f}$ and changing the order of summation,
>>
>> $$
>> \frac{1}{n}\sum_j\sum_m f(m)\,\omega^{-jm}\omega^{jk}=\frac{1}{n}\sum_m f(m)\sum_j\omega^{j(k-m)}.
>> $$
>>
>> The inner sum is the sum of the values of the character $\chi_{k-m}$, which by the **orthogonality in an abelian group** from [[The Dual Group]] is $n$ if $k-m=0$ and $0$ otherwise. Only the term $m=k$ remains, which gives $\frac{1}{n}f(k)·n=f(k)$.

In the example, $f(0)=\frac{1}{4}\big(2+(1-i)+0+(1+i)\big)=1$, as it should be.

The formula says that every function is a combination of the characters, $f=\frac{1}{n}\sum_j\hat{f}(j)\chi_j$, and that the coefficients are the values of the transform.

## Convolution

>[!definicion] Definition
> The **convolution** of $f$ and $g$ is the function $(f*g)(k)=\sum_{m \in \mathbb{Z}_n}f(m)\,g(k-m)$.

Convolution appears when multiplying polynomials "with wraparound". If $p(x)=\sum f(k)x^k$ and $q(x)=\sum g(k)x^k$, and we reduce $p·q$ using $x^n=1$, the coefficient of $x^k$ is the sum of the $f(m)g(l)$ with $m+l \equiv k$ modulo $n$, which is $(f*g)(k)$. The transform turns this complicated operation into a pointwise multiplication.

>[!general] Convolution Theorem
>>[!teorema] Theorem
>> $\widehat{f*g}(j)=\hat{f}(j)\,\hat{g}(j)$ for all $j$.
>
>>[!demostracion] Proof
>> $\widehat{f*g}(j)=\sum_k\sum_m f(m)\,g(k-m)\,\omega^{-jk}$. Writing $\omega^{-jk}=\omega^{-jm}\omega^{-j(k-m)}$ and replacing the variable $k$ by $l=k-m$, which runs through $\mathbb{Z}_n$ as $k$ does,
>>
>> $$
>> \widehat{f*g}(j)=\sum_m f(m)\,\omega^{-jm}\sum_l g(l)\,\omega^{-jl}=\hat{f}(j)\,\hat{g}(j).
>> $$

**Example.** In $\mathbb{Z}_4$, the function $f=(1,1,0,0)$ from the previous example corresponds to the polynomial $1+x$. Its square is $(1+x)^2=1+2x+x^2$, so $f*f=(1,2,1,0)$. By the theorem, $\widehat{f*f}=\hat{f}^2$, whose values are
$$
2^2=4, \qquad (1-i)^2=-2i, \qquad 0^2=0, \qquad (1+i)^2=2i,
$$
and the inversion formula, with $\omega=i$, gives back the coefficients:
$$
\tfrac{1}{4}\big(4-2i+0+2i\big)=1, \qquad \tfrac{1}{4}\big(4+(-2i)i+0+(2i)(-i)\big)=\tfrac{1}{4}(4+2+2)=2,
$$
and in the same way we get $1$ and $0$ for $x^2$ and $x^3$.

Since $1+2x+x^2$ has degree $2<4$, reducing with $x^4=1$ left nothing to "wrap around", and the convolution gave the true product. If the degree reaches $n$ or more, the coefficients get mixed: in $\mathbb{Z}_4$, $(1+x)^4=1+4x+6x^2+4x^3+x^4$ reduces to $2+4x+6x^2+4x^3$. That is why, to truly multiply two polynomials of degrees $a$ and $b$, we choose $n>a+b$ and pad their coefficients with zeros.

Thus, to multiply two polynomials we can transform their coefficients, multiply pointwise, and come back with the inversion formula. Computed directly, a transform costs about $n^2$ multiplications, like the convolution. But there is an algorithm, the **fast Fourier transform**, that computes it with about $n\log n$, by splitting $\mathbb{Z}_n$ into halves when $n$ is a power of $2$. That is why computers multiply huge numbers with this method.

## Circulant Matrices

An $n \times n$ matrix is **circulant** if each row is the previous one shifted one place to the right:

$$
C=\begin{pmatrix} c_0 & c_{n-1} & \cdots & c_1 \\ c_1 & c_0 & \cdots & c_2 \\ \vdots & & \ddots & \vdots \\ c_{n-1} & c_{n-2} & \cdots & c_0 \end{pmatrix},
$$

that is, the $(k,m)$ entry is $c_{k-m}$, with indices in $\mathbb{Z}_n$. Then $(Cv)(k)=\sum_m c_{k-m}v(m)=(c*v)(k)$: multiplying by $C$ is taking the convolution with $c$.

>[!general] Eigenvalues of a circulant
>>[!teorema] Theorem
>> Each character $\chi_j$, viewed as a vector, is an eigenvector of $C$ with eigenvalue $\hat{c}(j)$. In particular, the eigenvalues of $C$ are $\hat{c}(0),\dots,\hat{c}(n-1)$.
>
>>[!demostracion] Proof
>> $(C\chi_j)(k)=\sum_m c_{k-m}\,\omega^{jm}$. With $t=k-m$, this is $\sum_t c_t\,\omega^{j(k-t)}=\omega^{jk}\sum_t c_t\,\omega^{-jt}=\hat{c}(j)\,\chi_j(k)$. The $n$ characters are linearly independent, because they are orthogonal, so these are all the eigenvalues.

**The cycle with $n$ vertices.** The adjacency matrix of the cycle, with a $1$ in position $(k,m)$ if the vertices $k$ and $m$ are neighbors, is circulant with $c_1=c_{n-1}=1$ and the rest $0$. Its eigenvalues are

$$
\hat{c}(j)=\omega^{-j}+\omega^{j}=2\cos\frac{2\pi j}{n}, \qquad j=0,1,\dots,n-1.
$$

![[representaciones-ciclo-6.svg|On the left, a hexagon with six vertices numbered 0 to 5, joined by edges in a cycle. On the right, a number line from minus 2 to 2 with the six eigenvalues marked: 2 once, 1 twice, minus 1 twice and minus 2 once, each one as twice the cosine of an angle of the circle|560]]

*The cycle with $6$ vertices and the eigenvalues of its adjacency matrix, $2\cos\frac{2\pi j}{6}$ for $j=0,\dots,5$: $2$, $1$, $-1$, $-2$, $-1$ and $1$.*

## Exercises

>[!ejercicio] Exercise
> Compute the transform of the function $\delta$, which is $1$ at $0$ and $0$ elsewhere, and that of the constant function $1$.
>>[!demostracion]- Solution
>> $\hat{\delta}(j)=\delta(0)\,\omega^0=1$ for all $j$. For the constant function, $\hat{1}(j)=\sum_k\omega^{-jk}$, which by orthogonality is $n$ if $j=0$ and $0$ otherwise. That is, $\hat{1}=n\,\delta$: a function concentrated at one point has all frequencies equally, and a constant has a single frequency.

>[!ejercicio] Exercise
> Find the eigenvalues of $\begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$.
>>[!demostracion]- Solution
>> It is circulant with $c=(2,1,1)$. With $\omega=e^{2\pi i/3}$, $\hat{c}(0)=4$ and $\hat{c}(j)=2+\omega^{-j}+\omega^{-2j}=2-1=1$ for $j=1,2$, because $1+\omega+\omega^2=0$. The eigenvalues are $4$, $1$ and $1$.

>[!ejercicio] Exercise
> Prove **Parseval's identity**: $\sum_k|f(k)|^2=\frac{1}{n}\sum_j|\hat{f}(j)|^2$.
>>[!demostracion]- Solution
>> $\sum_j|\hat{f}(j)|^2=\sum_j\sum_k\sum_m f(k)\overline{f(m)}\,\omega^{-jk}\omega^{jm}=\sum_{k,m}f(k)\overline{f(m)}\sum_j\omega^{j(m-k)}$. The inner sum is $n$ if $k=m$ and $0$ otherwise, so we are left with $n\sum_k|f(k)|^2$.
