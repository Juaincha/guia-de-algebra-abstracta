---
description: "Algebraic integers, which are the complex roots of monic polynomials with integer coefficients, why the only rational ones among them are the integers, and why their sums and products are also algebraic integers."
---
The Gaussian integers $a+bi$ look like the integers, but they live in $\mathbb{C}$. Algebraic number theory looks, inside each number field such as $\mathbb{Q}(i)$ or $\mathbb{Q}(\sqrt{-5})$, for the elements that behave like integers, in order to do arithmetic with them: divisibility, primes and factorizations. Throughout this section, numbers are complex.

## Review

A number $\alpha \in \mathbb{C}$ is **algebraic** if it is a root of a nonzero polynomial with coefficients in $\mathbb{Q}$, as in [[Algebraic Elements and Minimal Polynomial]]. A polynomial is **monic** if its leading coefficient is $1$. By the **root criterion**, from [[Irreducible Polynomials]], if $\frac{p}{q}$, with $\gcd(p,q)=1$, is a root of $a_nx^n+\cdots+a_0 \in \mathbb{Z}[x]$, then $p \mid a_0$ and $q \mid a_n$.

## The definition

>[!definicion] Definition
> A number $\alpha \in \mathbb{C}$ is an **algebraic integer** if it is a root of a monic polynomial with integer coefficients.

**Examples.**
- Every $n \in \mathbb{Z}$, a root of $x-n$.
- $i$, a root of $x^2+1$, and $\sqrt{2}$, a root of $x^2-2$.
- $\sqrt{-5}$, a root of $x^2+5$, and the cube root of unity $\omega=\frac{-1+\sqrt{-3}}{2}$, a root of $x^2+x+1$.
- $\varphi=\frac{1+\sqrt{5}}{2}$, the golden ratio, a root of $x^2-x-1$, even though it has a $2$ in the denominator.

**Why monic?** Every algebraic number is a root of a polynomial with integer coefficients, because it is enough to multiply the polynomial by a common denominator. For example, $\frac{1}{2}$ is a root of $2x-1$. If the definition asked only for integer coefficients, every algebraic number would be "integral", including $\frac{1}{2}$, and the word would say nothing. Asking for leading coefficient $1$ is what prevents dividing: in $x^n+a_{n-1}x^{n-1}+\cdots+a_0=0$, the highest power of $\alpha$ is written in terms of the lower ones using only sums and products of integers, with no divisions. That is the property used by every proof in this article.

The difference between algebraic numbers and algebraic integers is only a denominator, as between $\mathbb{Q}$ and $\mathbb{Z}$:

>[!general] Clearing denominators
>>[!teorema] Theorem
>> If $\alpha$ is a root of $a_nx^n+a_{n-1}x^{n-1}+\cdots+a_0 \in \mathbb{Z}[x]$ with $a_n \neq 0$, then $a_n\alpha$ is an algebraic integer.
>
>>[!demostracion] Proof
>> We multiply the equality $a_n\alpha^n+a_{n-1}\alpha^{n-1}+\cdots+a_1\alpha+a_0=0$ by $a_n^{n-1}$ and write $\beta=a_n\alpha$:
>>
>> $$
>> \beta^n+a_{n-1}\beta^{n-1}+a_{n-2}a_n\,\beta^{n-2}+\cdots+a_1a_n^{n-2}\,\beta+a_0a_n^{n-1}=0.
>> $$
>>
>> So $\beta$ is a root of a monic polynomial with integer coefficients.

For example, $\alpha=\frac{1+\sqrt{3}}{2}$ is a root of $2x^2-2x-1$, and the theorem says that $2\alpha=1+\sqrt{3}$ is a root of $x^2-2x-2$. Indeed, $(1+\sqrt{3})^2-2(1+\sqrt{3})-2=4+2\sqrt{3}-2-2\sqrt{3}-2=0$.

>[!general] Rational algebraic integers are integers
>>[!teorema] Theorem
>> If $r \in \mathbb{Q}$ is an algebraic integer, then $r \in \mathbb{Z}$.
>
>>[!demostracion] Proof
>> Let $r=\frac{p}{q}$ with $\gcd(p,q)=1$ and $q>0$, a root of a monic polynomial $x^n+\cdots+a_0 \in \mathbb{Z}[x]$. By the **root criterion**, $q$ divides the leading coefficient, which is $1$, so $q=1$ and $r=p \in \mathbb{Z}$.

So $\frac{1}{2}$ is not an algebraic integer, and the word "integer" is well deserved: inside $\mathbb{Q}$, the algebraic integers are the usual integers.

## A criterion with modules

To see that the sum and the product of algebraic integers are algebraic integers, it helps to have a criterion that does not require finding the polynomial. A **$\mathbb{Z}$-submodule** of $\mathbb{C}$ is a subgroup of $(\mathbb{C},+)$, as in [[Definition of a Module]]; it is **finitely generated** if it has the form $\mathbb{Z}m_1+\cdots+\mathbb{Z}m_k$.

The idea can be seen with the golden ratio $\varphi$, which satisfies $\varphi^2=\varphi+1$. Let $M=\mathbb{Z}+\mathbb{Z}\varphi$, the integer combinations of $1$ and $\varphi$. Multiplying by $\varphi$ does not leave $M$: $\varphi·1=\varphi$ and $\varphi·\varphi=1+\varphi$. Conversely, if we know only that, we can recover the polynomial: writing $\varphi·(1,\varphi)=(\varphi,1+\varphi)$ with the matrix $A=\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$, the number $\varphi$ is an eigenvalue of $A$, and $\det(xI-A)=x^2-x-1$. The criterion says that this always works.

>[!general] Module criterion
>>[!teorema] Theorem
>> A number $\alpha$ is an algebraic integer if and only if there is a finitely generated $\mathbb{Z}$-submodule $M \neq \{0\}$ of $\mathbb{C}$ with $\alpha M \subseteq M$.
>
>>[!demostracion] Proof
>> _If $\alpha$ is a root of $x^n+a_{n-1}x^{n-1}+\cdots+a_0$._ Let $M=\mathbb{Z}+\mathbb{Z}\alpha+\cdots+\mathbb{Z}\alpha^{n-1}$. Multiplying by $\alpha$ sends each $\alpha^j$ with $j<n-1$ to $\alpha^{j+1} \in M$, and $\alpha^{n-1}$ to $\alpha^n=-a_{n-1}\alpha^{n-1}-\cdots-a_0 \in M$.
>>
>> _If such an $M=\mathbb{Z}m_1+\cdots+\mathbb{Z}m_k$ exists._ Since $\alpha m_i \in M$, we have $\alpha m_i=\sum_ja_{ij}m_j$ with $a_{ij} \in \mathbb{Z}$. Let $A=(a_{ij})$ and let $v=(m_1,\dots,m_k) \neq 0$. Then $(\alpha I-A)v=0$, so the matrix $\alpha I-A$ is not invertible and $\det(\alpha I-A)=0$. Expanding the determinant, $\det(xI-A)$ is a monic polynomial of degree $k$ with integer coefficients, and $\alpha$ is a root of it.

>[!general] The algebraic integers form a ring
>>[!teorema] Theorem
>> If $\alpha$ and $\beta$ are algebraic integers, then so are $\alpha+\beta$, $\alpha-\beta$ and $\alpha\beta$.
>
>>[!demostracion] Proof
>> Let $n$ and $m$ be the degrees of monic polynomials with integer coefficients that have $\alpha$ and $\beta$ as roots. Let $M$ be the $\mathbb{Z}$-submodule generated by the $nm$ products $\alpha^i\beta^j$ with $0 \leq i<n$ and $0 \leq j<m$, which contains $1$. Let us see that multiplying a generator by $\alpha$ does not leave $M$. If $i<n-1$, then $\alpha·\alpha^i\beta^j=\alpha^{i+1}\beta^j$ is another generator. If $i=n-1$, writing the polynomial of $\alpha$ as $x^n+a_{n-1}x^{n-1}+\cdots+a_0$,
>>
>> $$
>> \alpha·\alpha^{n-1}\beta^j=\alpha^n\beta^j=-a_{n-1}\alpha^{n-1}\beta^j-\cdots-a_1\alpha\beta^j-a_0\beta^j,
>> $$
>>
>> which is an integer combination of generators. The same holds for $\beta$, using its polynomial. Hence $\alpha M \subseteq M$ and $\beta M \subseteq M$, and therefore $(\alpha \pm \beta)M \subseteq M$ and $\alpha\beta M \subseteq M$. By the **module criterion**, all three are algebraic integers.

The proof gives a method for finding the polynomial, even if we do not know it. For example, for $\gamma=i+\sqrt{2}$, the module is $M=\mathbb{Z}+\mathbb{Z}i+\mathbb{Z}\sqrt{2}+\mathbb{Z}i\sqrt{2}$, and multiplying each generator by $\gamma$:

$$
\gamma·1=i+\sqrt{2},\qquad \gamma·i=-1+i\sqrt{2},\qquad \gamma·\sqrt{2}=2+i\sqrt{2},\qquad \gamma·i\sqrt{2}=2i-\sqrt{2}.
$$

Writing the coefficients in rows, in the order $1,i,\sqrt{2},i\sqrt{2}$, we obtain the matrix $A$ from the second part of the **module criterion**, and

$$
A=\begin{pmatrix} 0 & 1 & 1 & 0 \\ -1 & 0 & 0 & 1 \\ 2 & 0 & 0 & 1 \\ 0 & 2 & -1 & 0 \end{pmatrix}, \qquad \det(xI-A)=x^4-2x^2+9.
$$

We can check it directly: $\gamma^2=1+2\sqrt{2}\,i$, so $(\gamma^2-1)^2=-8$, that is, $\gamma^4-2\gamma^2+9=0$.

So, for each field $K$ that is a finite extension of $\mathbb{Q}$, the set $\mathcal{O}_K$ of algebraic integers that lie in $K$ is a subring of $K$. It is called the **ring of integers** of $K$, and it is the main character of this section. By the first theorem, $\mathcal{O}_{\mathbb{Q}}=\mathbb{Z}$.

## Exercises

>[!ejercicio] Exercise
> Find a monic polynomial with integer coefficients that has $\sqrt{2}+\sqrt{3}$ as a root.
>>[!demostracion]- Solution
>> Let $\alpha=\sqrt{2}+\sqrt{3}$. Then $\alpha^2=5+2\sqrt{6}$, so $(\alpha^2-5)^2=24$, that is, $\alpha^4-10\alpha^2+1=0$. The polynomial is $x^4-10x^2+1$.

>[!ejercicio] Exercise
> Prove that $\frac{1+\sqrt{3}}{2}$ is not an algebraic integer.
>>[!demostracion]- Solution
>> Let $\alpha=\frac{1+\sqrt{3}}{2}$. If it were an algebraic integer, then so would be its conjugate $\alpha'=\frac{1-\sqrt{3}}{2}$, which is a root of the same polynomial, because the automorphism $\sqrt{3} \mapsto -\sqrt{3}$ of $\mathbb{Q}(\sqrt{3})$ fixes the integer coefficients. Then $\alpha\alpha'=\frac{1-3}{4}=-\frac{1}{2}$ would be a rational algebraic integer, which contradicts the fact that **rational algebraic integers are integers**.

>[!ejercicio] Exercise
> Prove that if $\alpha$ is an algebraic integer, then so is $\sqrt{\alpha}$ (either of the two square roots).
>>[!demostracion]- Solution
>> If $\alpha$ is a root of a monic polynomial $f(x) \in \mathbb{Z}[x]$, then $\sqrt{\alpha}$ is a root of $f(x^2)$, which is also monic with integer coefficients.
