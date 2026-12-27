---
description: "The basic properties of a group, proved step by step: uniqueness of the identity and of the inverse, inverse of a product, inverse of the inverse and the laws of exponents."
---
Now that we have proved the two-sided properties of the identity and the inverse, it is time to describe the rest of the properties. Throughout the article, $(G,·)$ is a group.

## Uniqueness of the identity and of the inverse

>[!general] Uniqueness of the identity
>>[!teorema] Theorem
>> There exists a unique $e \in G$ such that, for all $a \in G$, $e·a=a$.
>
>>[!demostracion] Proof
>> Let $e_1$ be the identity given by the axiom, which by the **two-sidedness of the identity** also satisfies $a·e_1=a$ for all $a \in G$. Let $e_2 \in G$ be such that, for all $a \in G$, $e_2·a=a$. Let $a=e_1$. Then, by the property of $e_2$, $e_2·e_1=e_1$. On the other hand, since $e_1$ is also a right identity, $e_2·e_1=e_2$. By transitivity, $e_1=e_2$. Since any left identity is equal to $e_1$, there exists a unique $e \in G$ such that, for all $a \in G$, $e·a=a$.

>[!general] Uniqueness of the inverse
>>[!teorema] Theorem
>>For every $a \in G$, there exists a unique $a^{-1} \in G$ such that $a^{-1}·a=e$.
>
>>[!demostracion] Proof
>> Let $a \in G$. Let $b_1,b_2 \in G$ be such that $b_1·a=e$ and $b_2·a=e$. Since both products are equal to $e$, we get $b_1·a=b_2·a$. Multiplying both sides by $b_1$ on the right, we get $(b_1·a)·b_1=(b_2·a)·b_1$. By the **associativity** axiom, $(b_1·a)·b_1=b_1·(a·b_1)$ and $(b_2·a)·b_1=b_2·(a·b_1)$. By the **two-sidedness of the inverse**, $a·b_1=e$, $a·b_2=e$. Substituting, we get $b_1·(a·b_1)=b_1·e=b_1$ and $b_2·(a·b_1)=b_2·e=b_2$. By transitivity, $b_1=b_2$. Since any two inverses are equal, there exists a unique $a^{-1}$ such that $a^{-1}·a=e$.

## Properties of the inverse

From now on, we will take closure and associativity for granted, and we will not use parentheses to separate group operations. We will also take for granted that $a^{-1}$ is the inverse of $a$, and we will not cite every axiom. Now we add a couple of properties of the inverse:

>[!general] Inverse of the inverse
>>[!teorema] Theorem
>> For all $a\in G$, $(a^{-1})^{-1}=a$.
>
>>[!demostracion] Proof
>> Let $a \in G$. Consider $(a^{-1})^{-1}$. We know that $(a^{-1})^{-1}=(a^{-1})^{-1}·e$. Since $e=a^{-1}·a$, we get $(a^{-1})^{-1}·e=(a^{-1})^{-1}·a^{-1}·a$. Since $(a^{-1})^{-1}·a^{-1}=e$, we get $(a^{-1})^{-1}·a^{-1}·a=e·a=a$. By transitivity, $(a^{-1})^{-1}=a$. Since $a \in G$ is arbitrary, for all $a \in G$, $(a^{-1})^{-1}=a$.

>[!general] Inverse of a product
>>[!teorema] Theorem
>> For all $a,b\in G$, $(a·b)^{-1}=b^{-1}·a^{-1}$.
>
>>[!demostracion] Proof
>> Let $a,b \in G$. Since $(a·b)^{-1}$ is the inverse of $a·b$, we have $(a·b)^{-1}·a·b=e$. Multiplying both sides by $b^{-1}$ on the right: $(a·b)^{-1}·a·b·b^{-1}=e·b^{-1}$, so $(a·b)^{-1}·a=b^{-1}$. Multiplying both sides by $a^{-1}$ on the right: $(a·b)^{-1}·a·a^{-1}=b^{-1}·a^{-1}$, so $(a·b)^{-1}=b^{-1}·a^{-1}$. Therefore, for all $a,b \in G$, $(a·b)^{-1}=b^{-1}·a^{-1}$.

![[propiedades-basicas-inverso-del-producto.svg|Three cubes in a row, with forward arrows R and U, orange return arrows U prime and R prime, and rotation icons|600]]

*To undo $R$ followed by $U$, we first apply $U'$ and then $R'$; that is, we undo the last turn first.*

The reversed order is not a detail. It is the same thing that happens when getting dressed: if you put on your socks first and then your shoes, to get undressed you take off your shoes first. In a group that is not abelian, $(a·b)^{-1}$ and $a^{-1}·b^{-1}$ can be different. In the Rubik's cube, the inverse of "$R$ and then $U$" is "$U'$ and then $R'$". If it were also "$R'$ and then $U'$", then "$U'$ and then $R'$" and "$R'$ and then $U'$" would be the same move, and taking the inverse of both, so would "$R$ and then $U$" and "$U$ and then $R$". But in [[Definitions of a Group]] we saw that these two moves leave the cube different.

## Powers

To talk about repeated multiplication of the same element, we can define exponents as follows:

>[!definicion] Definition
> For all $a \in G$, $n \in \mathbb{N}$, we define $a^1=a$ and $a^{n+1}=a·a^n$.

In this way, $a^n=a·a···a$, with $n$ factors. To prove the properties of this operation, we use the [[Proof Methods#Induction|principle of induction]].

>[!general] Sum of exponents
>>[!teorema] Theorem
>> For all $a \in G$, $m,n \in \mathbb{N}$, $a^m·a^n=a^{m+n}$.
>
>>[!demostracion] Proof
>> Let $a \in G$ and $n \in \mathbb{N}$, and for each $m \in \mathbb{N}$ consider $P(m): a^m·a^n=a^{m+n}$. $P(1): a^1·a^n=a^{1+n}$, and by definition $a^1=a$. So $P(1): a^1·a^n=a·a^n=a^{1+n}$. Since $1+n=n+1$, $a·a^n=a^{n+1}$. So by definition, $P(1)$ is true. Now, let $P(k)$ be true, with $k \in \mathbb{N}$. Then $a^k·a^n=a^{k+n}$. Multiplying both sides by $a$ on the left, we get $a·a^k·a^n=a·a^{k+n}$. By definition, $a·a^k=a^{k+1}$ and $a·a^{k+n}=a^{k+n+1}$. Since $k+n+1=k+1+n$, we get $a·a^{k+n}=a^{k+1+n}$. Substituting in the equation: $a^{k+1}·a^n=a^{k+1+n}$, which is exactly $P(k+1): a^{k+1}·a^n=a^{k+1+n}$. Therefore $P(k+1)$ is true. Since $P(1)$ is true and $P(k) \implies P(k+1)$, by induction, for all $m \in \mathbb{N}$, $a^m·a^n=a^{m+n}$. Since $a$ and $n$ are arbitrary, for all $a \in G$, $m,n \in \mathbb{N}$, $a^m·a^n=a^{m+n}$.

![[propiedades-basicas-suma-de-exponentes.svg|Two number lines, on top three turquoise jumps and two blue ones from 0 to 10, and below five green jumps from 0 to 10|600]]

*In $(\mathbb{Z},+)$, with $a=2$, the power $a^n$ means adding $2$ to itself $n$ times. Three jumps followed by two land at the same point as five jumps, so $a^3·a^2=a^5$.*

>[!general] Inverses with exponents
>>[!teorema] Theorem
>> For all $a\in G$, $n \in \mathbb{N}$, ${(a^{-1})}^n={(a^n)}^{-1}$.
>
>>[!demostracion] Proof
>>Let $a\in G$ and $P(n):{(a^{-1})}^n={(a^n)}^{-1}$. Then $P(1): {(a^{-1})}^1={(a^1)}^{-1}$. By definition, $a^1=a$, ${(a^{-1})}^1=a^{-1}$. So $P(1): a^{-1}=a^{-1}$. Therefore $P(1)$ is true.
>>
>> Let $P(k)$ be true, with $k\in \mathbb{N}$. Consider ${(a^{-1})}^{k+1}$. By definition, ${(a^{-1})}^{k+1}=a^{-1}·{(a^{-1})}^k$. Since $P(k)$ is true, ${(a^{-1})}^k={(a^k)}^{-1}$. Substituting, we get $a^{-1}·{(a^k)}^{-1}$. By the inverse of a product, $a^{-1}·{(a^k)}^{-1}={(a^k·a)}^{-1}$. By the sum of exponents, ${(a^k·a)}^{-1}={(a^{k+1})}^{-1}$. Therefore we get ${(a^{-1})}^{k+1}={(a^{k+1})}^{-1}$, so $P(k+1)$ is true. Since $P(1)$ is true and $P(k) \implies P(k+1)$, by induction, for all $n \in \mathbb{N}$, ${(a^{-1})}^n={(a^n)}^{-1}$. Since $a\in G$ is arbitrary, for all $a\in G$, $n \in \mathbb{N}$, ${(a^{-1})}^n={(a^n)}^{-1}$.

## Powers with integer exponents

With these two properties it is natural to extend exponents to all integers as follows:

>[!definicion] Definition
> For all $a \in G$, $n \in \mathbb{Z}$, we define $a^1=a$, $a^{n+1}=a·a^n$, and for $n>0$, $a^{-n}={(a^n)}^{-1}={(a^{-1})}^n$.

![[propiedades-basicas-potencias-enteras.svg|A half-line starting at a white point at 0, with blue jumps that get longer starting from 1 and orange ones that get shorter toward 0|640]]

*The powers of $a=2$ in $(\mathbb{R}^+,·)$. Each blue jump multiplies by $a$ and each orange jump multiplies by $a^{-1}=\frac{1}{2}$, so the orange jumps get closer to $0$ without ever reaching it.*

In this way, with $n=-1$, we get $a^{-1+1}=a·a^{-1}$, so $a^0=e$. That is, $a^n$ with $n>0$ means multiplying by $a$ $n$ times, $a^{-n}$ means multiplying by $a^{-1}$ $n$ times, and $a^0$ means multiplying by nothing. For example, $a^{-3}=a^{-1}·a^{-1}·a^{-1}$, and the definition says that this coincides with $(a^3)^{-1}$, as we already proved in **inverses with exponents**.

The previous properties extend to every $n \in \mathbb{Z}$. The idea is that multiplying by $a$ raises the exponent by $1$, and multiplying by $a^{-1}$ lowers it by $1$, also when the exponent is negative. For example, $a^2·a^{-3}=a·a·a^{-1}·a^{-1}·a^{-1}=a^{-1}$, because each $a$ cancels with an $a^{-1}$, and indeed $2+(-3)=-1$. We prove it in two steps.

>[!general] Raising and lowering an exponent
>>[!teorema] Theorem
>> For all $a \in G$, $n \in \mathbb{Z}$, we have $a·a^n=a^{n+1}$ and $a^{-1}·a^n=a^{n-1}$.
>
>>[!demostracion] Proof
>> Let $a \in G$ and $n \in \mathbb{Z}$. For $n \geq 1$, $a·a^n=a^{n+1}$ is the definition. For $n=0$, $a·a^0=a·e=a=a^1$. For $n<0$, let us write $n=-k$ with $k \in \mathbb{N}$. By definition, $a^{-k}=(a^{-1})^k$. If $k=1$, $a·a^{-1}=e=a^0$. If $k \geq 2$, by the definition of power, $(a^{-1})^k=a^{-1}·(a^{-1})^{k-1}$, so $a·a^{-k}=a·a^{-1}·(a^{-1})^{k-1}=(a^{-1})^{k-1}=a^{-(k-1)}=a^{n+1}$. Hence $a·a^n=a^{n+1}$ for all $n \in \mathbb{Z}$.
>>
>> For the second equality, let $m=n-1$. By the first one, $a·a^{m}=a^{m+1}=a^n$. Multiplying both sides by $a^{-1}$ on the left, $a^{m}=a^{-1}·a^n$, that is, $a^{-1}·a^n=a^{n-1}$.

>[!general] Sum of integer exponents
>>[!teorema] Theorem
>> For all $a \in G$, $m,n \in \mathbb{Z}$, $a^m·a^n=a^{m+n}$.
>
>>[!demostracion] Proof
>> Let $a \in G$ and $n \in \mathbb{Z}$, and let $P(m): a^m·a^n=a^{m+n}$. We will do induction upward and downward from $m=0$. First, $P(0)$ is true, because $a^0·a^n=e·a^n=a^n=a^{0+n}$.
>>
>> Let $P(k)$ be true, with $k \in \mathbb{Z}$. By **raising and lowering an exponent**, $a^{k+1}=a·a^k$, so $a^{k+1}·a^n=a·a^k·a^n=a·a^{k+n}=a^{k+n+1}$, where in the last step we used **raising and lowering an exponent** again. So $P(k+1)$ is true. Likewise, $a^{k-1}=a^{-1}·a^k$, so $a^{k-1}·a^n=a^{-1}·a^k·a^n=a^{-1}·a^{k+n}=a^{k+n-1}$, and $P(k-1)$ is true.
>>
>> Since $P(0)$ is true and each $P(k)$ implies $P(k+1)$, by induction $P(m)$ holds for all $m \geq 0$. Since moreover each $P(k)$ implies $P(k-1)$, starting from $P(0)$ and going down one at a time, $P(m)$ holds for all $m<0$. Therefore, for all $m,n \in \mathbb{Z}$, $a^m·a^n=a^{m+n}$.

In the same way, **inverses with exponents** holds for every $n \in \mathbb{Z}$: for $n>0$ it is the theorem we already proved, for $n=0$ both sides are $e$, and for $n=-k$ with $k>0$, $(a^{-1})^{-k}=((a^{-1})^k)^{-1}=((a^k)^{-1})^{-1}=a^k=(a^{-k})^{-1}$, using the definition, **inverses with exponents** and **inverse of the inverse**. We continue with the properties:

>[!general] Product of exponents
>> [!teorema] Theorem
>> For all $a \in G$, $m,n \in \mathbb{Z}$, we have $(a^m)^n=a^{mn}$.
>
>> [!demostracion] Proof
>> Let $a\in G$, $m \in \mathbb{Z}$. Let $P(n): (a^m)^n=a^{mn}$. $P(1): (a^m)^1=a^{m·1}$, that is, $a^m=a^m$. So $P(1)$ is true. Now, let $P(k)$ be true. Then $(a^m)^k=a^{mk}$. Multiplying both sides by $a^m$ on the left: $a^m·(a^m)^k=a^m·a^{mk}$. By the **sum of integer exponents**: $a^m·(a^m)^k=(a^m)^1·(a^m)^k=(a^m)^{k+1}$ on the left, $a^m·a^{mk}=a^{mk+m}=a^{m(k+1)}$ on the right. So we get $(a^m)^{k+1}= a^{m(k+1)}$, that is, $P(k+1)$ is true. Since $P(1)$ is true and $P(k) \implies P(k+1)$, by induction, for all $n\in \mathbb{N}$ we have $(a^m)^n=a^{mn}$.
>>
>> Now let $s \in \mathbb{Z}^-$ with $s=-n$, where $n\in \mathbb{N}$. Then $(a^m)^s=(a^m)^{-n}=((a^m)^n)^{-1}$. Since we already proved $(a^m)^n=a^{mn}$, substituting: $((a^m)^n)^{-1}=(a^{mn})^{-1}=a^{-mn}$. Substituting $-n=s$: $a^{-mn}=a^{ms}$. Therefore $(a^m)^s=a^{ms}$, so the property holds for negative exponents. To include $0$, we note that $(a^m)^0=e=a^0=a^{m0}$, so $(a^m)^0=a^{m0}$, and therefore the property holds for all $n \in \mathbb{Z}$. Since $a\in G$ and $m\in \mathbb{Z}$ are arbitrary, for all $a\in G$, $m,n\in \mathbb{Z}$ we have $(a^m)^n=a^{mn}$.

These basic properties are enough to work with groups. Starting with the next chapter we will look at important groups in which to apply the properties we have learned so far.

## Exercises

>[!ejercicio] Exercise
> Prove that, for all $a,b,c \in G$, $(a·b·c)^{-1}=c^{-1}·b^{-1}·a^{-1}$.
>>[!demostracion]- Solution
>> Let $a,b,c \in G$. Grouping $a·b·c=(a·b)·c$ and using the **inverse of a product** with the elements $a·b$ and $c$, we get $(a·b·c)^{-1}=c^{-1}·(a·b)^{-1}$. Using the **inverse of a product** again, now with $a$ and $b$, $(a·b)^{-1}=b^{-1}·a^{-1}$. Substituting, $(a·b·c)^{-1}=c^{-1}·b^{-1}·a^{-1}$. As in the example of getting dressed, to undo three steps we undo the last one first.

>[!ejercicio] Exercise
> Let $a \in G$ be such that $a·a=a$. Prove that $a=e$.
>>[!demostracion]- Solution
>> Multiplying both sides of $a·a=a$ by $a^{-1}$ on the left, we get $a^{-1}·a·a=a^{-1}·a$. Since $a^{-1}·a=e$, the left side is $e·a=a$ and the right side is $e$. Therefore $a=e$. That is, the identity is the only element of a group that doesn't change when multiplied by itself.

>[!ejercicio] Exercise
> Suppose that $a·a=e$ for all $a \in G$. Prove that $G$ is abelian.
>>[!demostracion]- Solution
>> If $a·a=e$, then $a$ is an inverse of itself, and by the **uniqueness of the inverse**, $a^{-1}=a$. This holds for every element of $G$. Let $a,b \in G$. Since $a·b$ is also an element of $G$, $(a·b)^{-1}=a·b$. By the **inverse of a product**, $(a·b)^{-1}=b^{-1}·a^{-1}=b·a$. By transitivity, $a·b=b·a$. Since $a$ and $b$ are arbitrary, $G$ is abelian.
