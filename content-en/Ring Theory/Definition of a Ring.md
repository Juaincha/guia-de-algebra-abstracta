---
description: "What a ring is: a set with an addition and a multiplication that behave like those of the integers, with its main examples and its first properties, such as 0·a=0."
---
A group has a single operation. But the most familiar objects in mathematics, such as the integers, the reals or polynomials, have two: they can be added and multiplied, and the two operations are related by distributivity. A ring is the structure that captures this situation. Under addition, a ring is an abelian group, so everything from [[Group Theory/index|Group Theory]] applies.

## Definition

>[!definicion] Definition
> A **ring** is a set $R$ with two binary operations, an addition $+$ and a multiplication $·$, such that:
> 1. $(R,+)$ is an abelian group. Its identity is denoted $0$ and the inverse of $a$ is denoted $-a$.
> 2. Multiplication is **associative**: for all $a,b,c \in R$, $(a·b)·c=a·(b·c)$.
> 3. There is a **multiplicative identity** $1 \in R$: for all $a \in R$, $1·a=a·1=a$.
> 4. Multiplication is **distributive** over addition: for all $a,b,c \in R$, $a·(b+c)=a·b+a·c$ and $(a+b)·c=a·c+b·c$.
>
> If moreover $a·b=b·a$ for all $a,b \in R$, we say that $R$ is a **commutative ring**.

As with groups, we often write $ab$ instead of $a·b$, and $a-b$ instead of $a+(-b)$. Some books do not require a multiplicative identity and call what we define here a "ring with unity". In this guide every ring has a $1$.

The idea behind the list of axioms is that they are exactly the rules we use, almost without noticing, when computing with integers. For example, to expand $(a+b)(c+d)$ we apply distributivity twice and get $ac+ad+bc+bd$. If a set satisfies the axioms, every computation that uses only those rules is valid in it, no matter what its elements are: numbers, residue classes, matrices or polynomials. Notice that commutativity of multiplication is not on the list. The reason is that there are very important examples where it fails, such as matrices, and we want the theory to include them.

## Examples

- **The integers.** $(\mathbb{Z},+,·)$ is a commutative ring. It is the model example: almost everything studied about rings generalizes some property of $\mathbb{Z}$.
- **The number systems.** $\mathbb{Q}$, $\mathbb{R}$ and $\mathbb{C}$ are commutative rings with the usual addition and multiplication.
- **The integers modulo $n$.** In [[Additive Group of Integers mod n]] we saw that $(\mathbb{Z}_n,+)$ is an abelian group. Now we also multiply: $[a]·[b] \coloneqq [a·b]$. We have to check that the result does not depend on the chosen representatives. If $[a]=[a']$ and $[b]=[b']$, then $a'=a+kn$ and $b'=b+ln$, and $a'b'=ab+(al+kb+kln)n$, which is $ab$ plus a multiple of $n$, so $[a'b']=[ab]$. The properties of multiplication are inherited from those of $\mathbb{Z}$, and $\mathbb{Z}_n$ is a commutative ring, with multiplicative identity $[1]$.
- **Matrices.** The set $M_2(\mathbb{R})$ of $2 \times 2$ matrices with real entries, with entrywise addition and the matrix product, is a ring whose identity is the identity matrix $I=\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$. Recall that the product is computed row by column: $\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} e & f \\ g & h \end{pmatrix}=\begin{pmatrix} ae+bg & af+bh \\ ce+dg & cf+dh \end{pmatrix}$. This ring is not commutative: for example, $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}=\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$, while in the other order we get $\begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$.
- **Polynomials.** The set $\mathbb{R}[x]$ of polynomials with real coefficients, with the usual addition and product, is a commutative ring. We study it in [[Polynomial Rings]].
- **Functions.** The set $\mathcal{F}(\mathbb{R},\mathbb{R})$ of all functions $f: \mathbb{R} \to \mathbb{R}$, with pointwise addition and product, $(f+g)(x)=f(x)+g(x)$ and $(f·g)(x)=f(x)·g(x)$, is a commutative ring. Each axiom is checked pointwise, because it holds in $\mathbb{R}$. The zero is the constant function $0$ and the one is the constant function $1$, not the identity $x \mapsto x$. In this ring something happens that does not happen in $\mathbb{R}$: if $f(x)=0$ for $x \leq 0$ and $f(x)=x$ for $x>0$, and $g(x)=x$ for $x \leq 0$ and $g(x)=0$ for $x>0$, then neither of them is the function $0$, but $f·g=0$, because at each point one of the two factors is $0$.
- **The zero ring.** The set $\{0\}$, with $0+0=0$ and $0·0=0$, is a ring in which $1=0$. It is the only ring with this property, as we will see shortly.
- **Product of rings.** If $R$ and $S$ are rings, $R \times S$ with the componentwise operations, $(r,s)+(r',s')=(r+r',s+s')$ and $(r,s)·(r',s')=(rr',ss')$, is a ring with identity $(1,1)$. It is the ring version of the [[Direct Product of Groups]].

The tables of $\mathbb{Z}_4$ show both operations at once. In the addition table, each row is a permutation of $0,1,2,3$, as in any group. In the multiplication table this does not happen: the row of $0$ is all zeros, and the row of $2$ only takes the values $0$ and $2$.

![[anillos-suma-y-producto-z4.svg|Two four-by-four tables: on the left the addition of Z4, where each row contains 0, 1, 2 and 3 in different colors; on the right the multiplication of Z4, with the ones marked in blue and the product 2 times 2 equal to 0 marked in red|520]]

*Addition and multiplication in $\mathbb{Z}_4$. In blue, the products that equal $1$; in red, $2·2=0$, a product of two elements other than $0$ that equals $0$.*

On the other hand, $(\mathbb{N}_0,+,·)$ is not a ring, because it has no additive inverses, and $2\mathbb{Z}$, the even integers, satisfies everything except that it has no multiplicative identity.

## First Properties

Since $(R,+)$ is a group, all the [[Basic Properties]] of groups hold in a ring for addition: $0$ and the inverses $-a$ are unique, $-(-a)=a$, and we can cancel in sums. The new properties are the ones that relate addition to multiplication. In everything that follows, $R$ is a ring and $a,b \in R$.

>[!general] Multiplying by zero
>>[!teorema] Theorem
>> $0·a=a·0=0$.
>
>>[!demostracion] Proof
>> Since $0$ is the additive identity, $0+0=0$. Then, by distributivity, $0·a=(0+0)·a=0·a+0·a$. Adding $-(0·a)$ to both sides, $0=0·a$. In the same way, $a·0=a·(0+0)=a·0+a·0$, and therefore $a·0=0$.

Notice that the proof uses distributivity. It is distributivity that forces multiplying by zero to give zero, not a separate rule.

>[!general] Rules of signs
>>[!teorema] Theorem
>> $(-a)·b=a·(-b)=-(a·b)$ and $(-a)·(-b)=a·b$.
>
>>[!demostracion] Proof
>> By distributivity and **multiplying by zero**, $a·b+(-a)·b=(a+(-a))·b=0·b=0$. So $(-a)·b$ is the additive inverse of $a·b$, and by the **uniqueness of the inverse** from [[Basic Properties]], which says that an element of a group has only one inverse, $(-a)·b=-(a·b)$. In the same way, $a·b+a·(-b)=a·(b+(-b))=a·0=0$, so $a·(-b)=-(a·b)$. Finally, applying this twice, $(-a)·(-b)=-(a·(-b))=-(-(a·b))=a·b$.

In particular, $(-1)·a=-a$. So "minus times minus is plus" is not a convention but a consequence of the axioms.

>[!general] The zero ring
>>[!teorema] Theorem
>> If $1=0$ in $R$, then $R=\{0\}$.
>
>>[!demostracion] Proof
>> Let $a \in R$. By the multiplicative identity and **multiplying by zero**, $a=1·a=0·a=0$. Therefore every element of $R$ is $0$.

That is why, except in the zero ring, $1 \neq 0$.

## Units

In a ring, not every element has a multiplicative inverse: in $\mathbb{Z}$, $2$ has none, because there is no integer $b$ with $2b=1$.

>[!definicion] Definition
> An element $u \in R$ is a **unit** if there exists $v \in R$ with $u·v=v·u=1$. The set of units of $R$ is denoted $R^{\times}$.

>[!general] The units form a group
>>[!teorema] Theorem
>> $(R^{\times},·)$ is a group.
>
>>[!demostracion] Proof
>> Let $u,u' \in R^{\times}$, with inverses $v$ and $v'$. Then $(u·u')·(v'·v)=u·(u'·v')·v=u·1·v=u·v=1$, and in the same way $(v'·v)·(u·u')=1$, so $u·u' \in R^{\times}$ and we have **closure**. Multiplication is **associative** because we are in a ring. Since $1·1=1$, $1 \in R^{\times}$ is the **identity**. Finally, if $u \in R^{\times}$ with inverse $v$, the same equality $u·v=v·u=1$ says that $v \in R^{\times}$ with inverse $u$, so we have **inverses**. Therefore $R^{\times}$ is a group.

Be careful with the name: a **unit** is any element with a multiplicative inverse, not just the $1$. The $1$ is a unit, but in general there are many more. Some books call the $1$ the "unity"; in this guide we always call it the multiplicative identity, or simply one.

For example, $\mathbb{Z}^{\times}=\{1,-1\}$, which is isomorphic to $\mathbb{Z}_2$, and $\mathbb{R}^{\times}=\mathbb{R} \setminus \{0\}$. In $\mathbb{Z}_4$, the table in the figure shows that $[1]·[1]=[1]$ and $[3]·[3]=[9]=[1]$, while $[1]$ does not appear in the rows of $[0]$ and $[2]$, so $\mathbb{Z}_4^{\times}=\{[1],[3]\}$. In general, in $\mathbb{Z}_n$ the units are the classes $[a]$ with $\gcd(a,n)=1$, as shown in an exercise of [[Integral Domains and Fields]]. In $M_2(\mathbb{R})$, a matrix $A=\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ with $ad-bc \neq 0$ is a unit, because
$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}=\begin{pmatrix} ad-bc & 0 \\ 0 & ad-bc \end{pmatrix},
$$
and the same in the other order, so it is enough to divide the second matrix by $ad-bc$ to get the inverse. On the other hand, $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ is not a unit: multiplying it by any matrix on the right, the second row of the result is $0$, so we never get $I$.

## Exercises

>[!ejercicio] Exercise
> Let $R$ be a ring. Prove that $(a+b)^2=a^2+ab+ba+b^2$, where $x^2=x·x$, and that if $R$ is commutative this is $a^2+2ab+b^2$, with $2ab=ab+ab$.
>>[!demostracion]- Solution
>> By distributivity on the left and then on the right, $(a+b)·(a+b)=(a+b)·a+(a+b)·b=a·a+b·a+a·b+b·b$. Rearranging the sum, which is commutative, $(a+b)^2=a^2+ab+ba+b^2$. If $R$ is commutative, $ba=ab$, so $(a+b)^2=a^2+ab+ab+b^2=a^2+2ab+b^2$.

>[!ejercicio] Exercise
> In $M_2(\mathbb{R})$, find two matrices $A,B$ with $(A+B)^2 \neq A^2+2AB+B^2$.
>>[!demostracion]- Solution
>> By the previous exercise, $(A+B)^2=A^2+AB+BA+B^2$, so it is enough that $AB \neq BA$. With $A=\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $B=\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$, we saw that $AB=\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ and $BA=\begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$. So $(A+B)^2=A^2+AB+BA+B^2$ and $A^2+2AB+B^2$ differ by $BA-AB=\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix} \neq 0$.

>[!ejercicio] Exercise
> Let $R$ be a ring in which $a^2=a$ for all $a$. Prove that $a+a=0$ for all $a$, and that $R$ is commutative.
>>[!demostracion]- Solution
>> By the hypothesis applied to $a+a$ and the first exercise, $a+a=(a+a)^2=a^2+a^2+a^2+a^2=a+a+a+a$. Subtracting $a+a$, $0=a+a$. So $-a=a$ for all $a$. Now let $a,b \in R$. By the hypothesis applied to $a+b$, $a+b=(a+b)^2=a^2+ab+ba+b^2=a+ab+ba+b$. Subtracting $a+b$, $ab+ba=0$, so $ab=-(ba)=ba$, using that every element is its own additive inverse. Therefore $R$ is commutative. An example of such a ring is $\mathcal{P}(X)$ with symmetric difference as addition and intersection as product, which is another way of looking at the [[Boolean Algebra|Boolean algebra]] of subsets.
