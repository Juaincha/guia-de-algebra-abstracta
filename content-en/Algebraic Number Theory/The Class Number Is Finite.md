---
description: "Why the class group of a quadratic field is finite: every ideal contains an element of small norm, so each class has an ideal of bounded norm. With that bound we compute the class number of Z[√-2] and of Z[√-5]."
---
In [[Factorization of Ideals]] we defined the class group, which measures how far a ring of integers is from unique factorization, and we stated without proof that it is finite and that the one of $\mathbb{Z}[\sqrt{-5}]$ has $2$ elements. In this article we see why it is finite, and the argument also gives a method for computing it: it is enough to check the ideals of small norm. Throughout the article, $\mathcal{O}=\mathbb{Z}+\mathbb{Z}\theta$ is the ring of integers of a quadratic field $\mathbb{Q}(\sqrt{d})$, as in [[Ideals and Norm]], and $N(I)=|\mathcal{O}/I|$ is the norm of an ideal.

## An element of small norm

An ideal $I$ of norm $N(I)$ has "density" $\frac{1}{N(I)}$ inside $\mathcal{O}$: out of every $N(I)$ classes of the quotient, only one is $I$. That is why we expect to find in $I$ an element that is not too large, with a norm, which is a number, not too far from $N(I)$. The argument is the same pigeonhole principle as in [[Pell's Equation]].

Let $M$ be the constant

$$
M=\begin{cases} 1+|d| & \text{if } \theta=\sqrt{d}, \\[4pt] 2+\dfrac{|1-d|}{4} & \text{if } \theta=\dfrac{1+\sqrt{d}}{2}. \end{cases}
$$

>[!general] Every ideal has an element of small norm
>>[!teorema] Theorem
>> Every ideal $I \neq \{0\}$ of $\mathcal{O}$ contains some $\alpha \neq 0$ with $|N(\alpha)| \leq M·N(I)$.
>
>>[!demostracion] Proof
>> Let $s=\lfloor \sqrt{N(I)} \rfloor$, the largest integer with $s^2 \leq N(I)$. Consider the $(s+1)^2$ elements $a+b\theta$ with $0 \leq a,b \leq s$. Since $(s+1)^2>N(I)$ and the quotient $\mathcal{O}/I$ has $N(I)$ classes, two of them are in the same class, and their difference $\alpha=a+b\theta$ lies in $I$, with $|a|,|b| \leq s$ and $(a,b) \neq (0,0)$. Since $1,\theta$ is a basis, $\alpha \neq 0$.
>>
>> If $\theta=\sqrt{d}$, then $|N(\alpha)|=|a^2-db^2| \leq a^2+|d|b^2 \leq (1+|d|)s^2$. If $\theta=\frac{1+\sqrt{d}}{2}$, then $N(a+b\theta)=a^2+ab+\frac{1-d}{4}b^2$, and in the same way $|N(\alpha)| \leq \left(2+\frac{|1-d|}{4}\right)s^2$. In both cases $|N(\alpha)| \leq M s^2 \leq M·N(I)$.

![[numeros-palomar-p.svg|The points a plus b root of minus 5 drawn as a lattice, colored in two colors according to whether or not they lie in the ideal P; a rectangle marks the four points with a and b between 0 and 1, and two of them have the same color|520]]

*In $\mathbb{Z}[\sqrt{-5}]$, with $I=P=\langle 2,1+\sqrt{-5} \rangle$ and $N(P)=2$, we take $s=1$. The orange points lie in $P$ and the blue ones do not. The four points of the rectangle fall into only two classes, and two with the same color, such as $0$ and $1+\sqrt{-5}$, give an element of $P$ with norm $6 \leq 6·2$.*

## Two facts we use

To go from elements to classes we use the **conjugate ideal** $\bar{I}=\{\bar{\alpha} \mid \alpha \in I\}$, which is an ideal because conjugation is an automorphism of $\mathcal{O}$. For the same reason, conjugation gives a bijection $\mathcal{O}/I \to \mathcal{O}/\bar{I}$, so $N(\bar{I})=N(I)$. We use the following fact without proof; it generalizes what we saw with $P$ and $Q$ in [[Factorization of Ideals]]:

>[!general] An ideal times its conjugate
>>[!teorema] Theorem
>> For every ideal $I \neq \{0\}$ of $\mathcal{O}$, $I\bar{I}=\langle N(I) \rangle$.

In $\mathbb{Z}[\sqrt{-5}]$, $\bar{P}=P$ and $P^2=\langle 2 \rangle$, and $\bar{Q}=Q'$ and $QQ'=\langle 3 \rangle$, in agreement with the theorem. One consequence is that the product of ideals does define a group on the classes: the product respects equivalence, because if $\alpha I=\beta I'$ then $\alpha IJ=\beta I'J$, and the class of $\bar{I}$ is the inverse of the class of $I$, because $I\bar{I}$ is principal.

The second fact does have a two-line proof.

>[!general] Norm of a multiple of an ideal
>>[!teorema] Theorem
>> If $\beta \in \mathcal{O}$ is not $0$ and $I \neq \{0\}$ is an ideal, then $N(\beta I)=|N(\beta)|·N(I)$.
>
>>[!demostracion] Proof
>> We have $\mathcal{O} \supseteq \beta\mathcal{O} \supseteq \beta I$. Counting cosets, as in **Lagrange's theorem**, $|\mathcal{O}/\beta I|=|\mathcal{O}/\beta\mathcal{O}|·|\beta\mathcal{O}/\beta I|$. The first factor is $|N(\beta)|$, by the **norm of a principal ideal** from [[Ideals and Norm]]. For the second, multiplying by $\beta$ is a group isomorphism $\mathcal{O}/I \to \beta\mathcal{O}/\beta I$: it is surjective, and it is injective because $\beta x \in \beta I$ implies $x \in I$, since $\mathcal{O}$ is a domain. Hence the second factor is $N(I)$.

## Each class has a small ideal

The idea is as follows. Within a class we can replace an ideal $I$ by $\frac{\alpha}{\beta}I$, as long as the result stays inside $\mathcal{O}$, and by the previous theorem the norm gets multiplied by $\frac{|N(\alpha)|}{|N(\beta)|}$. To make it smaller we want $\alpha$ to have small norm and $\beta$ large norm. We will take $\beta=N(I)$, an integer whose norm as an element is $N(I)^2$, and $\alpha$ in $\bar{I}$: by $\bar{I}I=\langle N(I) \rangle$, this guarantees that dividing $\alpha I$ by $N(I)$ does not leave $\mathcal{O}$. If moreover $|N(\alpha)| \leq M·N(I)$, which is what the pigeonhole principle gives, the new norm is $N(I)·\frac{|N(\alpha)|}{N(I)^2} \leq M$, no matter how large $I$ was.

>[!general] Bound for the classes
>>[!teorema] Theorem
>> Every ideal class contains an ideal $J$ with $N(J) \leq M$.
>
>>[!demostracion] Proof
>> Let $I$ be an ideal in the class. By **every ideal has an element of small norm**, applied to $\bar{I}$, there is an $\alpha \in \bar{I}$, other than $0$, with $|N(\alpha)| \leq M·N(\bar{I})=M·N(I)$.
>>
>> Since $\alpha \in \bar{I}$, by **an ideal times its conjugate**, $\alpha I \subseteq \bar{I}I=N(I)\mathcal{O}$. So every element of $\alpha I$ is a multiple of $N(I)$, and $J=\frac{\alpha}{N(I)}I$ is contained in $\mathcal{O}$. It is an ideal, because $\alpha I$ is one, and it is equivalent to $I$, because $N(I)·J=\alpha·I$.
>>
>> By the **norm of a multiple of an ideal**, applied to both sides of $N(I)·J=\alpha·I$, $N(I)^2·N(J)=|N(\alpha)|·N(I)$, so $N(J)=\frac{|N(\alpha)|}{N(I)} \leq M$.

>[!general] The class number is finite
>>[!teorema] Theorem
>> The class group of $\mathcal{O}$ is finite.
>
>>[!demostracion] Proof
>> By the **bound for the classes**, it is enough to see that there are finitely many ideals of norm at most $M$. Let $J$ be an ideal with $N(J)=n$. In the group $\mathcal{O}/J$, which has $n$ elements, the class of $1$ satisfies $n·(1+J)=0$, because **the order of an element divides the order of the group**. Hence $n \in J$, and $J \supseteq n\mathcal{O}$. The ideals containing $n\mathcal{O}$ are determined by their image in $\mathcal{O}/n\mathcal{O}$, which is a finite set with $n^2$ elements, so there are finitely many for each $n \leq M$.

## Two computations

**$\mathbb{Z}[\sqrt{-2}]$.** Here $\theta=\sqrt{-2}$ and $M=3$, so every class contains an ideal of norm $1$, $2$ or $3$. The one of norm $1$ is $\mathcal{O}$. An ideal $J$ of norm $p \in \{2,3\}$ has a quotient with $p$ elements, which is $\mathbb{Z}_p$, a field, so $J$ is maximal and therefore prime. Moreover, it contains $p$, by the argument in the previous proof.
- If $p=2$: $2=-\sqrt{-2}^{\,2} \in J$, and since $J$ is prime, $\sqrt{-2} \in J$. So $J \supseteq \langle \sqrt{-2} \rangle$, which has norm $2$ and is maximal, so $J=\langle \sqrt{-2} \rangle$.
- If $p=3$: $3=(1+\sqrt{-2})(1-\sqrt{-2}) \in J$, so $J$ contains $1+\sqrt{-2}$ or $1-\sqrt{-2}$, which have norm $3$. As before, $J=\langle 1 \pm \sqrt{-2} \rangle$.

All of them are principal, so there is only one class: $h=1$. That is, every ideal of $\mathbb{Z}[\sqrt{-2}]$ is principal, $\mathbb{Z}[\sqrt{-2}]$ is a PID, and since **every PID is a UFD**, from [[Unique Factorization]], it has unique factorization.

**$\mathbb{Z}[\sqrt{-5}]$.** Here $M=6$. To list the ideals of norm at most $6$ we use, without proof, that every ideal is a product of prime ideals, by Dedekind's theorem from [[Factorization of Ideals]], and that $N(IJ)=N(I)N(J)$. The primes that appear have norm at most $6$, so, since **primes are maximal** from [[Ideals and Norm]], they contain $2$, $3$ or $5$.
- A prime containing $2$ contains $\langle 2 \rangle=P^2$. If it did not contain $P$, taking $x \in P$ outside of it, $x^2 \in P^2$ would be inside, which contradicts its being prime. So it contains $P$, and since $P$ is maximal, it is $P$.
- A prime containing $3$ contains $QQ'=\langle 3 \rangle$, and with the same argument it contains $Q$ or $Q'$, so it is one of them.
- A prime containing $5=-\sqrt{-5}^{\,2}$ contains $\sqrt{-5}$, and it is $\langle \sqrt{-5} \rangle$, which has norm $5$.

The products of these primes with norm at most $6$ are $P$, $Q$, $Q'$, $P^2=\langle 2 \rangle$, $\langle \sqrt{-5} \rangle$, $PQ=\langle 1+\sqrt{-5} \rangle$ and $PQ'=\langle 1-\sqrt{-5} \rangle$. The last four are principal. $P$ is not. Since $PQ$ is principal, the class of $Q$ is the inverse of the class of $P$, and since $P^2$ is principal, the inverse of the class of $P$ is itself. So $Q$, and in the same way $Q'$, lie in the class of $P$. There are exactly two classes, that of the principal ideals and that of $P$, and $h=2$.

## Exercises

>[!ejercicio] Exercise
> Use the bound to prove that $\mathbb{Z}[i]$ has class number $1$, without using that it is Euclidean.
>>[!demostracion]- Solution
>> With $d=-1$, $M=2$. An ideal of norm $2$ is maximal and contains $2=-i(1+i)^2$, so it contains $1+i$, and since $\langle 1+i \rangle$ has norm $2$, it is equal to it. Every class contains $\mathcal{O}$ or $\langle 1+i \rangle$, which are principal, so $h=1$.

>[!ejercicio] Exercise
> Compute $M$ for $\mathbb{Q}(\sqrt{-7})$ and prove that its ring of integers has class number $1$.
>>[!demostracion]- Solution
>> Since $-7 \equiv 1 \pmod 4$, $\theta=\frac{1+\sqrt{-7}}{2}$ and $M=2+\frac{8}{4}=4$. An ideal of norm $2$ or $3$ is maximal and contains $2$ or $3$. Since $N(\theta)=\frac{1+7}{4}=2$, we have $2=\theta\bar{\theta}$, and a prime containing $2$ contains $\theta$ or $\bar{\theta}$, which generate ideals of norm $2$, so it is $\langle \theta \rangle$ or $\langle \bar{\theta} \rangle$. No ideal has norm $3$: a prime containing $3$ has norm $3$ or $9$, and if it were $3$, the quotient $\mathbb{Z}_3$ would have a root of $x^2-x+2$, the minimal polynomial of $\theta$, but $x^2-x+2$ takes the values $2$, $2$ and $1$ at $0$, $1$ and $2$. Finally, by Dedekind's theorem, an ideal of norm $4$ is a product of primes containing $2$, so it is $\langle \theta \rangle^2$, $\langle \theta \rangle\langle \bar{\theta} \rangle=\langle 2 \rangle$ or $\langle \bar{\theta} \rangle^2$, all principal. Hence $h=1$.

>[!ejercicio] Exercise
> Prove that in $\mathbb{Z}[\sqrt{-5}]$ the product of any two non-principal ideals is principal.
>>[!demostracion]- Solution
>> The class group has two elements, so it is $\mathbb{Z}_2$. If $I$ and $J$ are not principal, both lie in the nontrivial class, and their product lies in the class of $[P]^2$, which is that of the principal ideals.
