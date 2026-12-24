---
description: "The cancellation laws, why multiplying by a fixed element is a bijection, and what the order of a group and of its elements is, with examples in D_n, S_n and Z_n."
---
In the real numbers, the equation $2x=6$ has a unique solution, which we get by dividing by $2$. On the other hand, $0x=0$ has infinitely many solutions and $0x=1$ has none. In a group the latter never happens: since every element has an inverse, equations of the form $a·x=b$ always have exactly one solution. In this article we look at this idea and an important consequence: multiplying all the elements of a group by a fixed element only moves them around. Then we will study the order of a group and of its elements. Throughout the article, $(G,·)$ is a group and, as in [[Basic Properties]], we take closure, associativity and parentheses for granted.

## Cancellation laws

>[!general] Cancellation laws
>>[!teorema] Theorem
>> For all $a,b,c \in G$:
>> 1. $a·b=a·c \implies b=c$. This property is called **left cancellation**.
>> 2. $b·a=c·a \implies b=c$. This property is called **right cancellation**.
>
>>[!demostracion] Proof
>> 1. Let $a,b,c \in G$ with $a·b=a·c$. Multiplying both sides by $a^{-1}$ on the left, we get $a^{-1}·a·b=a^{-1}·a·c$. Since $a^{-1}·a=e$, we get $e·b=e·c$, that is, $b=c$.
>> 2. Let $a,b,c \in G$ with $b·a=c·a$. Multiplying both sides by $a^{-1}$ on the right, we get $b·a·a^{-1}=c·a·a^{-1}$. By the **two-sidedness of the inverse**, $a·a^{-1}=e$, so $b·e=c·e$, that is, $b=c$.

Without inverses, cancellation can fail. For example, in $(\mathbb{Q},·)$, which we saw in [[Definitions of a Group]] is not a group, $0·1=0·2$ but $1 \neq 2$. The problem is that $0$ has no inverse.

## Equations in a group

>[!general] Unique solution of equations
>>[!teorema] Theorem
>> For all $a,b \in G$:
>> 1. The equation $a·x=b$ has a unique solution in $G$, namely $x=a^{-1}·b$.
>> 2. The equation $x·a=b$ has a unique solution in $G$, namely $x=b·a^{-1}$.
>
>>[!demostracion] Proof
>> 1. Let $a,b \in G$. First, $a^{-1}·b \in G$ and $a·(a^{-1}·b)=e·b=b$, so $x=a^{-1}·b$ is a solution. Now let $x_1,x_2 \in G$ be two solutions, that is, $a·x_1=b$ and $a·x_2=b$. Then $a·x_1=a·x_2$, and by **left cancellation**, $x_1=x_2$. Therefore the solution is unique.
>> 2. Let $a,b \in G$. First, $(b·a^{-1})·a=b·e=b$, so $x=b·a^{-1}$ is a solution. If $x_1·a=b$ and $x_2·a=b$, then $x_1·a=x_2·a$, and by **right cancellation**, $x_1=x_2$. Therefore the solution is unique.

In a group that is not abelian, the two solutions can be different, so it matters which side we multiply on. For example, in $D_3$, with its elements $\{e,r,r^2,s,rs,r^2s\}$, the solution of $r·x=s$ is $x=r^{-1}s=r^2s$, while the solution of $x·r=s$ is $x=sr^{-1}=sr^2=rs$, using that $sr^k=r^{-k}s$, as we saw in [[Dihedral Group]].

## Bijectivity of the product

Let's fix an element $a \in G$ and multiply all the elements of the group by $a$. This defines two functions.

>[!definicion] Definition
> For each $a \in G$, we define **left multiplication** by $a$ as the function $L_a: G \to G$ given by $L_a(x)=a·x$, and **right multiplication** by $a$ as the function $R_a: G \to G$ given by $R_a(x)=x·a$.

>[!general] Bijectivity of the product
>>[!teorema] Theorem
>> For all $a \in G$, $L_a$ and $R_a$ are bijections.
>
>>[!demostracion] Proof
>> Let $a \in G$. To see that $L_a$ is injective, let $x_1,x_2 \in G$ with $L_a(x_1)=L_a(x_2)$, that is, $a·x_1=a·x_2$. By **left cancellation**, $x_1=x_2$. To see that $L_a$ is surjective, let $y \in G$. By the **unique solution of equations**, $x=a^{-1}·y$ satisfies $a·x=y$, that is, $L_a(x)=y$. Since $L_a$ is injective and surjective, it is a bijection.
>>
>> For $R_a$ the argument is identical, using **right cancellation** for injectivity and $x=y·a^{-1}$ for surjectivity.

If $G$ is finite, this means that multiplying all its elements by $a$ gives back all the elements of $G$, each one exactly once, although in a different order. That is, $L_a$ is a **permutation** of $G$, in the sense of [[Symmetric Group]]. This observation is the basis of [[Cayley's Theorem]].

![[biyectividad-multiplicar-por-r.svg|Two rows with the six elements of D3 in colored boxes, joined by arrows that take each element on top to its product by r below|620]]

*In $D_3$, $L_r$ takes each element $x$ to $r\,x$. Each element below receives exactly one arrow, so $L_r$ is a bijection. For example, $r·r^2=r^3=e$ and $r·r^2s=r^3s=s$.*

This property has several consequences. The most visible one is in [[Cayley Tables]]: each element appears exactly once in each row and in each column of the table of a finite group.

## Order of a group and of an element

>[!definicion] Definition
> The **order** of a group $G$, denoted $|G|$, is the number of elements of $G$. If $G$ has infinitely many elements, we say it has infinite order.

For example, $|D_n|=2n$, $|S_n|=n!$ and $|\mathbb{Z}_n|=n$, while $(\mathbb{Z},+)$ has infinite order. The word order is also used for elements:

>[!definicion] Definition
> Let $a \in G$. If there exists an $n \in \mathbb{N}$ such that $a^n=e$, the **order** of $a$, denoted $\mathrm{ord}(a)$, is the smallest $n \in \mathbb{N}$ that satisfies $a^n=e$. If there is none, we say that $a$ has infinite order.

The smallest $n$ exists by the **well-ordering principle**: every nonempty subset of $\mathbb{N}$ has a least element. Let's look at some examples:

- In any group, $\mathrm{ord}(e)=1$, because $e^1=e$. Moreover, $e$ is the only element of order $1$, since $a^1=a$.
- In $D_n$, $\mathrm{ord}(r)=n$, because $r^n=e$ and, for $1 \leq k \leq n-1$, $r^k$ moves each vertex $k$ positions, so $r^k \neq e$. On the other hand, $\mathrm{ord}(sr^k)=2$, because in [[Dihedral Group]] we saw that $(sr^k)^2=e$, and $sr^k \neq e$.
- In $S_3$, $\mathrm{ord}((12))=2$ and $\mathrm{ord}((123))=3$, since, as we saw in the exercise in [[Symmetric Group]], $(123)^2=(132) \neq \mathrm{id}$ and $(123)^3=\mathrm{id}$.
- In $\mathbb{Z}_n$, in additive notation, $\mathrm{ord}([1])=n$: by what we saw in [[Additive Group of Integers mod n]], $k[1]=[k] \neq [0]$ for $1 \leq k \leq n-1$, and $n[1]=[n]=[0]$.
- In $(\mathbb{Z},+)$, $1$ has infinite order, because $k·1=k \neq 0$ for all $k \in \mathbb{N}$. In $(\mathbb{R}\setminus\{0\},·)$, $\mathrm{ord}(-1)=2$, while $2$ has infinite order, because $2^k>1$ for all $k \in \mathbb{N}$.

Knowing the orders of two elements is not enough to know the order of their product. In $D_n$, $s$ and $sr$ have order $2$, but their product is $s·sr=s^2r=r$, which has order $n$. That is, by multiplying two elements of order $2$ we can get an element of any order. Likewise, in $S_3$, $(12)$ and $(23)$ have order $2$, while $(12)(23)=(123)$ has order $3$.

Elements of infinite order only appear in infinite groups:

>[!general] Finite order in finite groups
>>[!teorema] Theorem
>> If $G$ is finite, every element of $G$ has finite order, and $\mathrm{ord}(a) \leq |G|$.
>
>>[!demostracion] Proof
>> Let $m=|G|$ and let $a \in G$. Consider the $m+1$ powers $a^1,a^2,\dots,a^{m+1}$. They are all in $G$, which has only $m$ elements, so at least two of them are equal. That is, there exist $i,j \in \mathbb{N}$ with $1 \leq i < j \leq m+1$ such that $a^i=a^j$. By the **sum of exponents**, $a^j=a^i·a^{j-i}$. So $a^i·e=a^i·a^{j-i}$, and by **left cancellation**, $a^{j-i}=e$, with $j-i \in \mathbb{N}$. Since there exists an $n \in \mathbb{N}$ such that $a^n=e$, $a$ has finite order. Moreover, $\mathrm{ord}(a) \leq j-i \leq m$, that is, $\mathrm{ord}(a) \leq |G|$.

The order of an element controls all of its powers:

>[!general] Powers that give the identity
>>[!teorema] Theorem
>> Let $a \in G$ with $\mathrm{ord}(a)=n$. For all $m \in \mathbb{Z}$, $a^m=e \iff n \mid m$.
>
>>[!demostracion] Proof
>> - _Direction $\Leftarrow$_: Suppose that $n \mid m$, that is, $m=kn$ with $k \in \mathbb{Z}$. By the **product of exponents**, $a^m=a^{nk}=(a^n)^k=e^k=e$.
>> - _Direction $\Rightarrow$_: Suppose that $a^m=e$. By the division algorithm, there exist $q,r \in \mathbb{Z}$ such that $m=qn+r$ and $0 \leq r \leq n-1$. By the **sum** and **product of exponents**, $a^m=a^{qn}·a^r=(a^n)^q·a^r=e·a^r=a^r$. So $a^r=e$. Since $n$ is the smallest natural number that satisfies $a^n=e$ and $0 \leq r < n$, $r$ cannot be a natural number, so $r=0$. Therefore $m=qn$, that is, $n \mid m$.

>[!general] Equal powers
>>[!teorema] Theorem
>> Let $a \in G$ with $\mathrm{ord}(a)=n$. For all $i,j \in \mathbb{Z}$, $a^i=a^j \iff i \equiv j \pmod{n}$. In particular, $e,a,a^2,\dots,a^{n-1}$ are distinct from one another.
>
>>[!demostracion] Proof
>> Let $i,j \in \mathbb{Z}$. If $a^i=a^j$, multiplying by $a^{-i}$ on the left we get $e=a^{j-i}$. Conversely, if $a^{j-i}=e$, multiplying by $a^i$ on the left we get $a^i=a^j$. So $a^i=a^j \iff a^{j-i}=e$. By the previous theorem, $a^{j-i}=e \iff n \mid j-i$, and by the definition of congruence, $n \mid j-i \iff i \equiv j \pmod{n}$. Therefore $a^i=a^j \iff i \equiv j \pmod{n}$.
>>
>> If $0 \leq i < j \leq n-1$, then $0<j-i<n$, so $n \nmid j-i$ and $a^i \neq a^j$. Therefore $e=a^0,a,a^2,\dots,a^{n-1}$ are distinct from one another.

This theorem says that the powers of an element of order $n$ behave just like $\mathbb{Z}_n$: the exponent only matters modulo $n$. It is the same idea we saw with rotations in [[Additive Group of Integers mod n]].

![[biyectividad-orden-en-z12.svg|The twelve classes of Z12 on a circle, with a triangle of orange arrows joining 0, 4 and 8, and a square of blue arrows joining 0, 3, 6 and 9|420]]

*In $\mathbb{Z}_{12}$, adding $[4]$ over and over runs through $[0]$, $[4]$ and $[8]$ and returns to $[0]$ in three steps, so $\mathrm{ord}([4])=3$. With $[3]$ we return in four steps, so $\mathrm{ord}([3])=4$.*

## Exercises

>[!ejercicio] Exercise
> Show that for all $a \in G$, $\mathrm{ord}(a^{-1})=\mathrm{ord}(a)$.
>>[!demostracion]- Solution
>> Let $a \in G$ and let $n \in \mathbb{N}$. By **inverses with exponents**, $(a^{-1})^n=(a^n)^{-1}$. If $a^n=e$, then $(a^{-1})^n=e^{-1}=e$. Conversely, if $(a^{-1})^n=e$, then $(a^n)^{-1}=e$, and taking inverses, by the **inverse of the inverse**, $a^n=e^{-1}=e$. So, for all $n \in \mathbb{N}$, $a^n=e \iff (a^{-1})^n=e$. Since both sets of natural numbers are the same, they have the same minimum, or both are empty. Therefore $\mathrm{ord}(a^{-1})=\mathrm{ord}(a)$, including the case where both are infinite.

>[!ejercicio] Exercise
> Find the order of each element of $\mathbb{Z}_{12}$.
>>[!demostracion]- Solution
>> For each $[k]$, we look for the smallest $m \in \mathbb{N}$ such that $m[k]=[mk]=[0]$, that is, such that $12 \mid mk$. For example, for $[4]$: $1[4]=[4]$, $2[4]=[8]$ and $3[4]=[12]=[0]$, so $\mathrm{ord}([4])=3$. Doing the same with each class:
>> - $\mathrm{ord}([0])=1$.
>> - $\mathrm{ord}([1])=\mathrm{ord}([5])=\mathrm{ord}([7])=\mathrm{ord}([11])=12$.
>> - $\mathrm{ord}([2])=\mathrm{ord}([10])=6$.
>> - $\mathrm{ord}([3])=\mathrm{ord}([9])=4$.
>> - $\mathrm{ord}([4])=\mathrm{ord}([8])=3$.
>> - $\mathrm{ord}([6])=2$.
>>
>> Notice that $[k]$ and its inverse $[12-k]$ always have the same order, as the previous exercise says, and that all the orders divide $12$. The latter is no coincidence: it is **Lagrange's theorem**, which we will see in [[Cosets and Lagrange's Theorem]].

>[!ejercicio] Exercise
> Show that if every element of $G$ satisfies $a^2=e$, then $G$ is abelian.
>>[!demostracion]- Solution
>> Let $a,b \in G$. Since $a·a=e$, $a$ is its own inverse, that is, $a^{-1}=a$, and the same holds for $b$ and for $a·b$. Then, by the **inverse of a product**, $a·b=(a·b)^{-1}=b^{-1}·a^{-1}=b·a$. Since $a$ and $b$ are arbitrary, $G$ is abelian.
