---
description: "Symmetric polynomials, which do not change when the variables are permuted, Vieta's formulas, which relate the roots of a polynomial to its coefficients, and the fundamental theorem: every symmetric polynomial can be written in terms of the elementary symmetric polynomials."
---
If the roots of $x^2-5x+3$ are $\alpha$ and $\beta$, what is $\alpha^2+\beta^2$? There is no need to compute the roots, which involve square roots: since $(x-\alpha)(x-\beta)=x^2-(\alpha+\beta)x+\alpha\beta$, we know that $\alpha+\beta=5$ and $\alpha\beta=3$, and then $\alpha^2+\beta^2=(\alpha+\beta)^2-2\alpha\beta=25-6=19$. The trick worked because $\alpha^2+\beta^2$ does not change if $\alpha$ and $\beta$ are swapped. In this article we see that this is always enough: every polynomial expression in the roots that does not change when they are permuted can be computed from the coefficients.

Throughout the article, $R$ is a commutative ring and we work in $R[x_1,\dots,x_n]$, the polynomials in $n$ variables from [[Hilbert's Basis Theorem]], which are sums of monomials $c\,x_1^{a_1}\cdots x_n^{a_n}$.

## Definition

>[!definicion] Definition
> A polynomial $f \in R[x_1,\dots,x_n]$ is **symmetric** if $f(x_{\sigma(1)},\dots,x_{\sigma(n)})=f(x_1,\dots,x_n)$ for every permutation $\sigma \in S_n$.

For example, with three variables, $x^2+y^2+z^2$ and $xyz$ are symmetric, but $x^2y+y^2z+z^2x$ is not: swapping $x$ and $y$ gives $y^2x+x^2z+z^2y$, which is a different polynomial. The most important ones are the **elementary symmetric polynomials**:

$$
e_1=\sum_i x_i, \qquad e_2=\sum_{i<j} x_ix_j, \qquad e_3=\sum_{i<j<k} x_ix_jx_k, \qquad \dots, \qquad e_n=x_1x_2\cdots x_n.
$$

That is, $e_k$ is the sum of all the products of $k$ distinct variables. With three variables, $e_1=x+y+z$, $e_2=xy+yz+zx$ and $e_3=xyz$.

## Vieta's Formulas

The elementary polynomials appear when we multiply linear factors. Expanding $(t-x_1)(t-x_2)\cdots(t-x_n)$, each term is obtained by choosing $t$ or $-x_i$ in each factor. The terms with $t^{n-k}$ choose $-x_i$ in exactly $k$ factors, and they add up to $(-1)^k e_k$:

>[!general] Vieta's Formulas
>>[!teorema] Theorem
>> In $R[x_1,\dots,x_n][t]$,
>>
>> $$
>> (t-x_1)(t-x_2)\cdots(t-x_n)=t^n-e_1t^{n-1}+e_2t^{n-2}-\cdots+(-1)^ne_n.
>> $$

For example, with $x_1=1$, $x_2=2$ and $x_3=3$, we have $e_1=6$, $e_2=1·2+1·3+2·3=11$ and $e_3=6$, and indeed $(t-1)(t-2)(t-3)=t^3-6t^2+11t-6$.

Evaluating at the roots of a polynomial, this says: if $f=t^n+c_{n-1}t^{n-1}+\cdots+c_0$ factors as $(t-\alpha_1)\cdots(t-\alpha_n)$, then $e_k(\alpha_1,\dots,\alpha_n)=(-1)^kc_{n-k}$. For example, for $t^3+pt+q$, the sum of the roots is $0$, the sum of the products of pairs is $p$, and the product is $-q$.

## The Fundamental Theorem

>[!general] Fundamental Theorem of Symmetric Polynomials
>>[!teorema] Theorem
>> Every symmetric polynomial $f \in R[x_1,\dots,x_n]$ can be written as a polynomial in $e_1,\dots,e_n$ with coefficients in $R$.

The proof is an algorithm, and it helps to see it first in an example. We order the monomials as in a dictionary, the **lexicographic order**: $x_1^{a_1}\cdots x_n^{a_n}$ comes before $x_1^{b_1}\cdots x_n^{b_n}$ if, at the first index where the exponents differ, $a_i>b_i$. For example, $x^3$ comes before $x^2y$, which comes before $xyz$. The **leading monomial** of a polynomial is the first one in this order.

**Example.** Let $f=x^3+y^3+z^3$. Its leading monomial is $x^3$, with exponents $(3,0,0)$. The product $e_1^3$ also starts with $x^3$. To subtract it we have to expand it: choosing one term from each of the three factors $x+y+z$, we get $x^3$ in only one way, $x^2y$ in three ways, depending on which factor we choose the $y$ from, and $xyz$ in $3!=6$ ways. Writing $\sum x^2y$ for the sum of the six monomials $x^2y+x^2z+y^2x+y^2z+z^2x+z^2y$, which are obtained from one another by permuting the variables,

$$
e_1^3=\sum x^3+3\sum x^2y+6xyz, \qquad f-e_1^3=-3\sum x^2y-6xyz.
$$

The new leading monomial is $-3x^2y$, with exponents $(2,1,0)$. The product $e_1e_2$ starts with $x·xy=x^2y$. Expanding it in the same way, each $x^2y$ appears once, as $x·xy$, and $xyz$ appears three times, as $x·yz$, $y·zx$ and $z·xy$, so $e_1e_2=\sum x^2y+3xyz$. Adding $3e_1e_2$,

$$
f-e_1^3+3e_1e_2=-3\sum x^2y-6xyz+3\sum x^2y+9xyz=3xyz=3e_3.
$$

Altogether,

$$
x^3+y^3+z^3=e_1^3-3e_1e_2+3e_3.
$$

At each step, the leading monomial moves down in the lexicographic order, and we choose a product of elementary polynomials that starts with it.

>[!demostracion] Proof
> _The homogeneous case is enough._ A polynomial is **homogeneous** of degree $d$ if all its monomials have total degree $d$. Permuting variables does not change the total degree of a monomial, so the degree-$d$ part of a symmetric polynomial is symmetric. It is therefore enough to prove the theorem for each homogeneous part.
>
> _The leading monomial._ Let $f$ be symmetric and homogeneous of degree $d$, with leading monomial $c\,x_1^{a_1}\cdots x_n^{a_n}$. Then $a_1 \geq a_2 \geq \cdots \geq a_n$: if we had $a_i<a_{i+1}$, swapping $x_i$ and $x_{i+1}$ would give another monomial of $f$, with the same coefficient $c$ by symmetry, that comes earlier in the order, which contradicts the fact that the first one is the leading one.
>
> _The product that starts the same way._ The leading monomial of $e_k$ is $x_1x_2\cdots x_k$. The lexicographic order respects products, because comparing two monomials means comparing their exponents, and adding the same exponents to both does not change the first index where they differ. That is why the leading monomial of a product is the product of the leading monomials, and
>
> $$
> g=e_1^{a_1-a_2}\,e_2^{a_2-a_3}\cdots e_{n-1}^{a_{n-1}-a_n}\,e_n^{a_n}
> $$
>
> has leading monomial $x_1^{a_1-a_2}(x_1x_2)^{a_2-a_3}\cdots(x_1\cdots x_n)^{a_n}=x_1^{a_1}x_2^{a_2}\cdots x_n^{a_n}$, with coefficient $1$. The exponents $a_i-a_{i+1}$ are greater than or equal to $0$ by the previous step.
>
> _Moving down._ The polynomial $f-c\,g$ is symmetric, homogeneous of degree $d$, and its leading monomial comes strictly after that of $f$. There are only finitely many monomials of degree $d$, so repeating the process we reach $0$ after finitely many steps. Adding everything up, $f$ is a polynomial in the $e_k$ with coefficients in $R$.

![[anillos-monomios-grado-3.svg|A triangle with the ten monomials of degree 3 in x, y, z; those of the form x cubed at the three corners in one color, the six of the form x squared y along the sides in another, and xyz in the center in a third|440]]

*The ten monomials of degree $3$ in $x,y,z$. Permutations of the variables move each monomial within its color, so a symmetric polynomial has the same coefficient on all the monomials of the same color.*

## A Consequence

Putting the theorem together with Vieta's formulas: if $f \in K[t]$ is monic and factors as $(t-\alpha_1)\cdots(t-\alpha_n)$ in a field $L \supseteq K$, then for every symmetric polynomial $h$ with coefficients in $K$,

$$
h(\alpha_1,\dots,\alpha_n) \in K,
$$

because $h$ is a polynomial in the $e_k(\alpha_1,\dots,\alpha_n)=\pm c_{n-k}$, which are in $K$. For example, if $\alpha,\beta,\gamma$ are the roots of $t^3-3t+1$, then $e_1=0$, $e_2=-3$, $e_3=-1$, and

$$
\alpha^3+\beta^3+\gamma^3=e_1^3-3e_1e_2+3e_3=-3.
$$

This is what [[The Discriminant]] uses to know that a certain expression in the roots lies in the field of the coefficients.

## Exercises

>[!ejercicio] Exercise
> Write $x^2+y^2+z^2$ and $x^2y^2+y^2z^2+z^2x^2$ in terms of the elementary polynomials in three variables.
>>[!demostracion]- Solution
>> $e_1^2=x^2+y^2+z^2+2(xy+yz+zx)$, so $x^2+y^2+z^2=e_1^2-2e_2$. For the second, $e_2^2=x^2y^2+y^2z^2+z^2x^2+2(xy·yz+yz·zx+zx·xy)=x^2y^2+y^2z^2+z^2x^2+2xyz(x+y+z)$, so the polynomial is $e_2^2-2e_1e_3$.

>[!ejercicio] Exercise
> If $\alpha,\beta$ are the roots of $t^2+bt+c$, compute $(\alpha-\beta)^2$ in terms of the coefficients.
>>[!demostracion]- Solution
>> $(\alpha-\beta)^2=(\alpha+\beta)^2-4\alpha\beta=e_1^2-4e_2$, with $e_1=-b$ and $e_2=c$. So $(\alpha-\beta)^2=b^2-4c$, the number that appears under the square root in the quadratic formula.

>[!ejercicio] Exercise
> Prove that $\frac{1}{\alpha}+\frac{1}{\beta}+\frac{1}{\gamma}=\frac{e_2}{e_3}$ for the roots of a cubic polynomial with $e_3 \neq 0$, and compute it for $t^3-3t+1$.
>>[!demostracion]- Solution
>> With a common denominator, $\frac{1}{\alpha}+\frac{1}{\beta}+\frac{1}{\gamma}=\frac{\beta\gamma+\alpha\gamma+\alpha\beta}{\alpha\beta\gamma}=\frac{e_2}{e_3}$. For $t^3-3t+1$, it is $\frac{-3}{-1}=3$.
