---
description: "The definition of a group with its four axioms, the two-sidedness of the identity and of the inverse, and the left-sided, right-sided and two-sided versions, with solved exercises."
---
## Definition

> [!definicion] Definition
> A group is a set $G$ together with a binary operation $·$ that satisfies:
> 1. For all $a,b \in G$ we have $a·b \in G$. This property is called **closure**.
> 2. For all $a,b,c \in G$ we have $(a·b)·c=a·(b·c)$. This property is called **associativity**.
> 3. There exists an $e \in G$ such that, for all $a \in G$, $e·a=a$. $e$ is called the **identity element**.
> 4. For every $a \in G$ there exists a $b \in G$ such that $b·a=e$, where $e$ is given by the previous axiom. $b$ is denoted $a^{-1}$ and is called the **inverse**. In [[Basic Properties]] we will prove that this $b$ is unique, which justifies giving it a name of its own.

A binary operation is simply an operation that takes two elements and returns a result. More precisely, it is a rule that assigns to each ordered pair $(a,b)$ of elements a unique result, which we write $a·b$. The order of the pair matters: $a·b$ and $b·a$ are, in principle, two different results. When the group is $G$ and the operation is $·$, the group is denoted $(G,·)$. Usually, when the group is abstract, $·$ is called multiplication or simply the operation. Several properties follow from this definition. It is very important to keep in mind that if $a=b$, then we can apply the substitution rule, since they are exactly the same object, and we can also perform the same operation on both sides.

Before going on, it is worth noticing something odd about this definition: the identity and the inverse are only required on the left, with $e·a=a$ and $b·a=e$. With numbers we are used to order not mattering, but with the symmetries of the triangle it does matter: doing $r$ and then $s$ is not the same as doing $s$ and then $r$. So one may wonder whether a $b$ with $b·a=e$ also satisfies $a·b=e$. The two theorems that follow show that it does, using only the four axioms. The key idea is to apply the inverse axiom twice: once to $a$, to get $b$, and once more to $b$, to get a $c$ with $c·b=e$.

>[!general] Two-sidedness of the inverse
>>[!teorema] Theorem
>> For every $a \in G$ there exists an $a^{-1} \in G$ such that $a^{-1}·a=a·a^{-1}=e$.
>
>>[!demostracion] Proof
>>By the **identity** axiom, there exists an $e_1 \in G$ such that for all $a \in G$, $e_1·a=a$. Let $a \in G$. The **inverse** axiom guarantees that there exists a $b\in G$ such that $b·a=e_1$. Consider $(b·a)·b$, which exists by the **closure** axiom. Since $b·a=e_1$, substituting we get $(b·a)·b= e_1·b=b$. Therefore $(b·a)·b=b$. By the **inverse** axiom, there exists a $c \in G$ such that $c·b=e_1$. Multiplying both sides of $(b·a)·b=b$ by $c$ on the left, we get $c·((b·a)·b)=c·b$. By the **associativity** axiom, $c·((b·a)·b)=(c·(b·a))·b=((c·b)·a)·b$. Since $c·b=e_1$, substituting we get $((c·b)·a)·b=(e_1·a)·b=a·b$, and all of this was equal to $c·b$. Hence $a·b=c·b$. Since $c·b=e_1$, $a·b=e_1$. We had also already established that $b·a=e_1$. Therefore the inverse $b=a^{-1}$ satisfies $a^{-1}·a=a·a^{-1}=e_1$. Since $a \in G$ is arbitrary and $e_1$ is the identity $e$ of the definition, for every $a \in G$ there exists an $a^{-1} \in G$ such that $a^{-1}·a=a·a^{-1}=e$.

>[!general] Two-sidedness of the identity
>>[!teorema] Theorem
>> There exists an $e \in G$ such that, for all $a \in G$, $e·a=a·e=a$.
>
>>[!demostracion] Proof
>> By the **identity** axiom, there exists an $e_1 \in G$ such that, for all $a \in G$, $e_1·a=a$. Let $a \in G$. By the **inverse** axiom, there exists a $b\in G$ such that $b·a=e_1$. Consider $a·e_1$. Substituting $e_1=b·a$, $a·e_1=a·(b·a)$. By the **associativity** axiom, $a·(b·a)=(a·b)·a$. By the theorem on **two-sidedness of the inverse**, $a·b=e_1$. Substituting, $(a·b)·a=e_1·a=a$. By transitivity, $a·e_1=a$. Also, by the **identity** axiom, $e_1·a=a$. Since $a\in G$ is arbitrary, there exists an $e_1 \in G$ such that for all $a\in G$, $e_1·a=a·e_1=a$.

## Three equivalent definitions

In the definition of a group given above, the inverse and the identity were defined on the left. We have just shown that with that definition one can prove the two-sidedness of both the inverse and the identity, and it is trivial that the two-sidedness of the inverse and the identity gives the one-sided property of the inverse and the identity. Hence we can state that defining groups with a left inverse and a left identity is **equivalent** to defining groups with a two-sided inverse and identity.

The right-sided case remains, that is, that the axiomatization with a right inverse and a right identity also lets us prove two-sidedness. The argument is identical, but with everything done in mirror image: every time we multiplied on the left before, we now multiply on the right. I encourage you to try it before reading the solution.

>[!ejercicio] Exercise
> Define a group as a set $G$ together with a binary operation $·$ on $G$ that satisfies:
> 1. For all $a,b \in G$, $a·b \in G$.
> 2. For all $a,b,c \in G$, $(a·b)·c=a·(b·c)$.
> 3. There exists an $e \in G$ such that, for all $a \in G$, $a·e=a$.
> 4. For every $a \in G$ there exists a $b \in G$ such that $a·b=e$.
>
> Show that under this definition one can prove the two-sidedness of the inverse and of the identity.
>
>>[!demostracion]- Solution
>> Let $e$ be the right identity of axiom 3. Let $a \in G$, and let $b \in G$ be such that $a·b=e$, which exists by axiom 4. Applying axiom 4 to $b$, there exists a $c \in G$ such that $b·c=e$.
>>
>> First, the inverse. By axiom 3, $b·e=b$, and substituting $e=a·b$, we get $b·(a·b)=b$. Multiplying both sides by $c$ on the right, $(b·(a·b))·c=b·c=e$. On the other hand, using associativity twice, $(b·(a·b))·c=b·((a·b)·c)=b·(a·(b·c))$, and since $b·c=e$, this is $b·(a·e)=b·a$. Hence $b·a=e$. Since we already knew that $a·b=e$, the right inverse is also a left inverse.
>>
>> Now, the identity. Substituting $e=a·b$ and using associativity, $e·a=(a·b)·a=a·(b·a)$. By what we just proved, $b·a=e$, so $a·(b·a)=a·e=a$. Hence $e·a=a$, and together with $a·e=a$, the right identity is also a left identity. Since $a$ is arbitrary, we have the two-sidedness of the inverse and of the identity.

With that out of the way, we can state that these three definitions of a group are equivalent, where the equivalence with the right-sided definition is precisely the previous exercise:

> [!definicion] Left-sided definition
> A group is a set $G$ together with a binary operation $·$ on $G$ that satisfies:
> 1. For all $a,b \in G$, $a·b \in G$.
> 2. For all $a,b,c \in G$, $(a·b)·c=a·(b·c)$.
> 3. There exists an $e \in G$ such that, for all $a \in G$, $e·a=a$.
> 4. For every $a \in G$ there exists a $b \in G$ such that $b·a=e$.

> [!definicion] Right-sided definition
> A group is a set $G$ together with a binary operation $·$ on $G$ that satisfies:
> 1. For all $a,b \in G$, $a·b \in G$.
> 2. For all $a,b,c \in G$, $(a·b)·c=a·(b·c)$.
> 3. There exists an $e \in G$ such that, for all $a \in G$, $a·e=a$.
> 4. For every $a \in G$ there exists a $b \in G$ such that $a·b=e$.

> [!definicion] Two-sided definition
> A group is a set $G$ together with a binary operation $·$ on $G$ that satisfies:
> 1. For all $a,b \in G$, $a·b \in G$.
> 2. For all $a,b,c \in G$, $(a·b)·c=a·(b·c)$.
> 3. There exists an $e \in G$ such that, for all $a \in G$, $e·a=a·e=a$.
> 4. For every $a \in G$ there exists a $b \in G$ such that $b·a=a·b=e$.

Sometimes it can be useful to use either the left-sided or the right-sided definition to identify a group, since properties are sometimes easier to spot on one side than on the other.

What we cannot do is mix the sides, asking for a left identity and a right inverse. Let's look at an example. Let $G=\{p,q\}$ with the operation $x·y=y$, that is, the result is always the second factor:

$$
\begin{array}{c|cc}
· & p & q \\
\hline
p & p & q \\
q & p & q
\end{array}
$$

This operation is associative, because $(x·y)·z=z$ and $x·(y·z)=y·z=z$. The element $p$ is a left identity, because $p·y=y$ for all $y$. And every element has a right inverse with respect to $p$, because $x·p=p$ for all $x$. However, it is not a group: if it were, it would have a two-sided identity $e$, which would satisfy $q·e=q$. But $q·e=e$, so $e=q$, and then $p·e=p·q=q \neq p$, so $e$ would not be a right identity. The proofs of two-sidedness work precisely because the identity and the inverse are on the same side.

## Examples of group proofs

Now let's practice showing whether certain sets with an operation are groups or not. To show that a structure is a group we must verify all four axioms, and to show that it is not a group we must refute at least one axiom.

>[!ejercicio] Exercise
> Determine whether $(\mathbb{N}_0,+)$ is a group.
>
>>[!demostracion]- Solution
>>We know that the natural numbers with zero are closed under addition, since the sum of positive numbers and zero always gives a positive number or zero. We also know that addition is associative, since $(a+b)+c=a+(b+c)$. Moreover, there exists an $e\in \mathbb{N}_0$ such that, for all $a \in \mathbb{N}_0$, $a+e=a$, namely $e=0$, since $a+0=a$. But the last axiom fails: it is not true that for every $a \in \mathbb{N}_0$ there exists a $b \in \mathbb{N}_0$ such that $a+b=0$. The only number that satisfies this is $b=-a$, but if $a>0$, then $-a<0$ and so it is not in $\mathbb{N}_0$. The only element with an inverse is $0$, since $0+0=0$. But since not every element has an inverse, $(\mathbb{N}_0,+)$ is not a group.

>[!ejercicio] Exercise
> Determine whether $(\mathbb{Q},·)$ is a group.
>>[!demostracion]- Solution
>> First, we know that the product of two rational numbers is another rational number. Next, we know that in the rationals $(a·b)·c=a·(b·c)$. Now, we know that there exists an $e \in \mathbb{Q}$ such that, for all $a \in \mathbb{Q}$, $e·a=a$, namely $e=1$, since $1·a=a$. But once again the inverse fails. We know that for every $a \in \mathbb{Q} \setminus \{0\}$ there exists a $b \in \mathbb{Q}$ such that $b·a=1$, where $b=\frac{1}{a}$. The problem is $0$: there is no $b \in \mathbb{Q}$ such that $b·0=1$. In fact, we know that for every $b \in \mathbb{Q}$ we have $b·0=0$. Since $0$ has no multiplicative inverse, $(\mathbb{Q},·)$ is not a group.

>[!ejercicio] Exercise
> Determine whether $(\mathbb{N},\star)$ is a group, where $a \star b=a^b$.
>>[!demostracion]- Solution
>> First, for all $a,b\in \mathbb{N}$ we have $a \star b=a^b \in \mathbb{N}$, so there is closure. But let's test associativity: on one hand, $(a \star b) \star c=(a^b)^c=a^{bc}$. On the other hand, $a \star (b \star c)=a^{(b^c)}$. These two expressions do not always agree. For example, with $a=b=2$ and $c=3$, $(2 \star 2) \star 3=2^{2·3}=2^6=64$, while $2 \star (2 \star 3)=2^{(2^3)}=2^8=256$. Since associativity fails, $(\mathbb{N},\star)$ is not a group.

>[!ejercicio] Exercise
> Determine whether $(\mathbb{Z},+)$ is a group.
>>[!demostracion]- Solution
>> We know that if $a,b,c \in \mathbb{Z}$ we have $a+b \in \mathbb{Z}$, so closure holds, and $(a+b)+c=a+(b+c)$, so there is associativity. Now, just as with $\mathbb{N}_0$, there exists an $e \in \mathbb{Z}$ such that, for all $a \in \mathbb{Z}$, $a+e=a$, namely $e=0$. So the identity exists. Finally, for every $a \in \mathbb{Z}$, $-a \in \mathbb{Z}$, so for every $a \in \mathbb{Z}$ there exists a $b \in \mathbb{Z}$ such that $a+b=0$, namely $b=-a$, so the inverse exists. Since it satisfies the axioms, $(\mathbb{Z},+)$ is a group.

## Abelian groups

An additional property that is often worth studying is **commutativity**.

>[!definicion] Definition
> A group $G$ is called **abelian** or commutative if for all $a,b\in G$ we have $a·b=b·a$.
>
> We say that $a\in G$ commutes with $b\in G$ if $a·b=b·a$.

![[definiciones-de-grupo-cubo-no-abeliano.svg|Five three-by-three cubes, one on the left and two rows of two joined by arrows R and U, which end up with different colors|600]]

*On the Rubik's cube, turning $R$ and then $U$ does not leave the cube the same as turning $U$ and then $R$. That is why the cube group is **not** abelian.*

>[!ejercicio] Exercise
> Show that $(\mathbb{R} \setminus \{0\},·)$ is an abelian group.
>>[!demostracion]- Solution
>> First we must show that $(\mathbb{R} \setminus \{0\},·)$ is a group. For all $a,b\in\mathbb{R} \setminus \{0\}$ their product is a nonzero real number. Therefore $a·b \in\mathbb{R} \setminus \{0\}$ and we have **closure**. Moreover, for all $a,b,c\in\mathbb{R} \setminus \{0\}$ we have $(a·b)·c=a·(b·c)$, so we have **associativity**. We know that for every $a\in \mathbb{R}$ we have $1·a=a$, and since $1 \neq 0$, $1 \in\mathbb{R} \setminus \{0\}$. Therefore the **identity** exists, with $e=1$. Finally, we know that for every nonzero $a\in \mathbb{R}$ there exists a nonzero $\frac{1}{a}$ such that $\frac{1}{a}·a=1$. Hence the **inverse** exists.
>>
>> Having satisfied the four axioms, $(\mathbb{R} \setminus \{0\},·)$ is a group. Finally, for all $a,b\in \mathbb{R} \setminus \{0\}$ we have $a·b=b·a$. Therefore $(\mathbb{R} \setminus \{0\},·)$ is an abelian group.
