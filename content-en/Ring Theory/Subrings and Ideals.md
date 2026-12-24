---
description: "Subrings, which are rings inside a ring, and ideals, which absorb multiplication and play for rings the role that normal subgroups play for groups, with the ideals of Z and of Z_n as examples."
---
In [[Subgroups]] we studied the groups that live inside another group, and in [[Normal Subgroups and Quotient Groups]] we saw that normal subgroups are exactly the ones that let us form a quotient. Something similar happens for rings, but the two roles are played by different objects: subrings are the rings inside a ring, and ideals are the ones that let us form a quotient. Throughout the article, $R$ is a ring.

## Subrings

>[!definicion] Definition
> A **subring** of $R$ is a subset $S \subseteq R$ that is a ring with the same operations as $R$ and the same $1$.

As with subgroups, we do not need to check every axiom: associativity and distributivity are inherited from $R$.

>[!general] Subring test
>>[!teorema] Theorem
>> Let $S \subseteq R$. Then $S$ is a subring of $R$ if and only if $1 \in S$ and, for all $a,b \in S$, $a-b \in S$ and $a·b \in S$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: If $S$ is a subring, it contains $1$ by definition, and since it is a ring with the operations of $R$, it is closed under subtraction and multiplication.
>> - _Direction $\Leftarrow$_: Since $1 \in S$, $S$ is not empty, and since it is closed under subtraction, by the **one-step test** from [[Subgroups]] in additive notation, $(S,+)$ is a subgroup of $(R,+)$, which is abelian because $R$ is. Multiplication is closed in $S$ by hypothesis, and it is associative and distributive because it is so in $R$. Since $1 \in S$, there is a multiplicative identity. Therefore $S$ is a ring with the operations of $R$.

For example, $\mathbb{Z}$ is a subring of $\mathbb{Q}$, which is a subring of $\mathbb{R}$, which is a subring of $\mathbb{C}$. The set $\mathbb{Z}[i]=\{a+bi \mid a,b \in \mathbb{Z}\}$ of **Gaussian integers** is a subring of $\mathbb{C}$, because it contains $1$ and $(a+bi)(c+di)=(ac-bd)+(ad+bc)i$ has integer coefficients. On the other hand, $2\mathbb{Z}$ is not a subring of $\mathbb{Z}$, because it does not contain $1$.

## Ideals

The even integers are not a subring, but they have a stronger property: any integer times an even number is even. This is the property that lets us form a quotient.

To see why, let us think about what forming a quotient $R/I$ means: it is building a new ring in which the elements of $I$ become $0$, just as in $\mathbb{Z}_n$ the multiples of $n$ become $[0]$. If $a \in I$ becomes $0$, then, for any $r \in R$, the product $r·a$ has to become $r·0$, which is $0$ by **multiplying by zero** from [[Definition of a Ring]]. That is, $r·a$ also has to be in $I$. Similarly, if $a$ and $b$ become $0$, so does $a-b$. These two requirements are exactly the definition that follows, and in [[Quotient Rings]] we will see that they are enough.

>[!definicion] Definition
> Let $R$ be a commutative ring. An **ideal** of $R$ is a subset $I \subseteq R$ such that:
> 1. $(I,+)$ is a subgroup of $(R,+)$.
> 2. For all $r \in R$ and all $a \in I$, $r·a \in I$.
>
> We write $I \trianglelefteq R$.

The second condition is called **absorption**: when we multiply an element of the ideal by any element of the ring, the result stays in the ideal. It is more demanding than being closed under multiplication: $\mathbb{Z}$ is closed under multiplication inside $\mathbb{Q}$, but it is not an ideal of $\mathbb{Q}$, because $\frac{1}{2}·1=\frac{1}{2} \notin \mathbb{Z}$. On the other hand, $2\mathbb{Z}$ is an ideal of $\mathbb{Z}$: any integer times an even number is even. In a noncommutative ring we distinguish left ideals, right ideals and two-sided ideals, but in this section we work with commutative rings.

Every commutative ring has at least two ideals: $\{0\}$, by **multiplying by zero**, and $R$ itself. An ideal $I$ is **proper** if $I \neq R$.

An example that does not come from the integers: let $c \in \mathbb{R}$ and let $I_c$ be the set of polynomials $p \in \mathbb{R}[x]$ with $p(c)=0$. It is an additive subgroup, because $0$ vanishes at $c$ and if $p(c)=q(c)=0$, then $(p-q)(c)=0$. And it absorbs, because if $p(c)=0$ and $r$ is any polynomial, $(r·p)(c)=r(c)·p(c)=r(c)·0=0$. So $I_c$ is an ideal of $\mathbb{R}[x]$. The same holds for the functions $\mathbb{R} \to \mathbb{R}$ that vanish at a point. On the other hand, the polynomials with $p(c)=1$ do not form an ideal: they do not even contain $0$.

>[!general] An ideal that contains a unit is the whole ring
>>[!teorema] Theorem
>> Let $I \trianglelefteq R$. If $I$ contains a unit, then $I=R$. In particular, $I$ is proper if and only if $1 \notin I$.
>
>>[!demostracion] Proof
>> Let $u \in I$ be a unit with inverse $v$. By absorption, $1=v·u \in I$. Then, for all $r \in R$, by absorption again, $r=r·1 \in I$. Therefore $I=R$. For the second part, if $1 \in I$, since $1$ is a unit, $I=R$, and if $1 \notin I$, then $I \neq R$.

That is why a proper ideal is never a subring: it is missing the $1$. And for the same reason:

>[!general] The ideals of a field
>>[!teorema] Theorem
>> A commutative ring $R$ with $1 \neq 0$ is a field if and only if its only ideals are $\{0\}$ and $R$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: Let $I \trianglelefteq R$ with $I \neq \{0\}$. Then $I$ contains some $a \neq 0$, which in a field is a unit, so, by the previous theorem, $I=R$.
>> - _Direction $\Leftarrow$_: Let $a \neq 0$, and let $I=\{r·a \mid r \in R\}$. It is an ideal, because $r·a-s·a=(r-s)·a \in I$ and $s·(r·a)=(s·r)·a \in I$. Since $a=1·a \in I$, $I \neq \{0\}$, so $I=R$. Then $1 \in I$, that is, $1=r·a$ for some $r$, and $a$ is a unit. Therefore $R$ is a field.

This is the ring version of **abelian simple groups** from [[Simple Groups]]: just as the $\mathbb{Z}_p$ are the abelian groups with no proper nontrivial normal subgroups, fields are the commutative rings with no proper ideals other than $\{0\}$.

## Principal Ideals

The construction in the previous proof works with any element.

>[!definicion] Definition
> Let $R$ be a commutative ring and let $a \in R$. The **ideal generated** by $a$ is $\langle a \rangle=\{r·a \mid r \in R\}$. An ideal of this form is called a **principal ideal**.

As we saw, $\langle a \rangle$ is an ideal, and it is the smallest ideal that contains $a$: every ideal that contains $a$ contains, by absorption, all the $r·a$.

>[!general] The ideals of Z
>>[!teorema] Theorem
>> The ideals of $\mathbb{Z}$ are exactly the $n\mathbb{Z}=\langle n \rangle$, with $n \in \mathbb{N}_0$. In particular, every ideal of $\mathbb{Z}$ is principal.
>
>>[!demostracion] Proof
>> Each $n\mathbb{Z}=\langle n \rangle$ is an ideal, as we saw for any principal ideal. Conversely, let $I \trianglelefteq \mathbb{Z}$. In particular, $I$ is a subgroup of $(\mathbb{Z},+)$, and by what we saw in [[Cyclic Groups]], the subgroups of $\mathbb{Z}$ are the $n\mathbb{Z}$. Therefore $I=n\mathbb{Z}$ for some $n \in \mathbb{N}_0$.

In $\mathbb{Z}$, then, ideals and additive subgroups coincide. The same happens in $\mathbb{Z}_n$: by definition, an ideal is an additive subgroup, and conversely, a subgroup of $(\mathbb{Z}_n,+)$ is cyclic, of the form $\langle [d] \rangle$, and since $[r]·[kd]=[(rk)d]$, it absorbs multiplication. So the ideals of $\mathbb{Z}_{12}$ are the six subgroups $\langle [d] \rangle$ with $d$ a divisor of $12$.

![[anillos-ideales-z12.svg|Diagram of the six ideals of Z12 ordered by inclusion: at the top Z12, below it the ideals generated by 2 and by 3 in orange, then those generated by 4 and by 6 in blue, and at the bottom the zero ideal|480]]

*The ideals of $\mathbb{Z}_{12}$ ordered by inclusion. In orange are $\langle [2] \rangle$ and $\langle [3] \rangle$, which are the largest proper ideals, and which reappear in [[Prime and Maximal Ideals]].*

## Exercises

>[!ejercicio] Exercise
> Let $I,J \trianglelefteq R$, with $R$ commutative. Prove that $I \cap J$ and $I+J=\{a+b \mid a \in I,\ b \in J\}$ are ideals of $R$.
>>[!demostracion]- Solution
>> $I \cap J$ is an additive subgroup because it is an intersection of subgroups: it contains $0$, and if $a,b \in I \cap J$, then $a-b$ is in $I$ and in $J$. If $a \in I \cap J$ and $r \in R$, by absorption in each one, $r·a \in I$ and $r·a \in J$. So $I \cap J$ is an ideal. As for $I+J$, it contains $0=0+0$, and $(a+b)-(a'+b')=(a-a')+(b-b') \in I+J$, so it is an additive subgroup. Moreover, $r·(a+b)=r·a+r·b$, with $r·a \in I$ and $r·b \in J$. So $I+J$ is an ideal.

>[!ejercicio] Exercise
> In $\mathbb{Z}$, compute $4\mathbb{Z} \cap 6\mathbb{Z}$ and $4\mathbb{Z}+6\mathbb{Z}$.
>>[!demostracion]- Solution
>> As we saw in [[Second and Third Isomorphism Theorems]], $4\mathbb{Z} \cap 6\mathbb{Z}=12\mathbb{Z}$, the common multiples, and $4\mathbb{Z}+6\mathbb{Z}=2\mathbb{Z}$, because it contains $6-4=2$ and consists of even numbers. In general, $a\mathbb{Z} \cap b\mathbb{Z}$ is generated by $\operatorname{lcm}(a,b)$ and $a\mathbb{Z}+b\mathbb{Z}$ by $\gcd(a,b)$.

>[!ejercicio] Exercise
> Prove that the set of matrices of the form $\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}$ with $a,b,c \in \mathbb{R}$ is a subring of $M_2(\mathbb{R})$.
>>[!demostracion]- Solution
>> It contains the identity, with $a=c=1$ and $b=0$. The difference of two of them is $\begin{pmatrix} a-a' & b-b' \\ 0 & c-c' \end{pmatrix}$, which has the same form. The product is $\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}\begin{pmatrix} a' & b' \\ 0 & c' \end{pmatrix}=\begin{pmatrix} aa' & ab'+bc' \\ 0 & cc' \end{pmatrix}$, which also has it. By the **subring test**, it is a subring.
