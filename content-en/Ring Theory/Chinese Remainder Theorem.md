---
description: "The Chinese remainder theorem as a ring isomorphism between Z_mn and Z_m × Z_n when m and n are coprime, how to solve systems of congruences with it, and its consequence for the units of Z_n."
---
In [[Direct Product of Groups]] we saw that $\mathbb{Z}_m \times \mathbb{Z}_n \cong \mathbb{Z}_{mn}$ as groups if and only if $\gcd(m,n)=1$. Now that we have multiplication, we can say more: the isomorphism also respects the product, so the two rings are the same. This result, which in its original form is a method for solving systems of congruences, is known as the Chinese remainder theorem, because it appears in a Chinese text from the 3rd or 4th century, the *Sunzi Suanjing*.

## The Statement

Recall from [[Definition of a Ring]] that in the product $R \times S$ of two rings the operations are done componentwise, with one $(1,1)$.

>[!general] Chinese Remainder Theorem
>>[!teorema] Theorem
>> Let $m,n \in \mathbb{N}$ with $\gcd(m,n)=1$. Then the function
>>
>> $$
>> \varphi: \mathbb{Z}_{mn} \to \mathbb{Z}_m \times \mathbb{Z}_n, \qquad \varphi([a]_{mn})=([a]_m,[a]_n)
>> $$
>>
>> is a ring isomorphism. In particular, $\mathbb{Z}_{mn} \cong \mathbb{Z}_m \times \mathbb{Z}_n$ as rings.
>
>>[!demostracion] Proof
>> Let $\psi: \mathbb{Z} \to \mathbb{Z}_m \times \mathbb{Z}_n$, $\psi(a)=([a]_m,[a]_n)$. Each component is a reduction modulo an integer, which by [[Ring Homomorphisms]] respects addition, multiplication and the one, so $\psi$ is a ring homomorphism. Its kernel consists of the $a$ with $m \mid a$ and $n \mid a$, that is, the multiples of $\operatorname{lcm}(m,n)=\frac{mn}{\gcd(m,n)}=mn$. So $\ker \psi=mn\mathbb{Z}$.
>>
>> By the **first isomorphism theorem for rings**, $\mathbb{Z}/mn\mathbb{Z} \cong \mathrm{Im}\,\psi$, via $[a]_{mn} \mapsto \psi(a)=\varphi([a]_{mn})$. In particular, $\varphi$ is well defined, it is an injective ring homomorphism and its image has $mn$ elements. Since $\mathbb{Z}_m \times \mathbb{Z}_n$ also has $mn$ elements, $\varphi$ is surjective. Therefore $\varphi$ is a ring isomorphism.

The proof is shorter than that of the **product of cyclic groups**, because the first isomorphism theorem does the work: it is enough to compute the kernel and count.

If $\gcd(m,n)>1$, the two rings are not even isomorphic as groups, by the **product of cyclic groups**. For example, $\mathbb{Z}_4 \not\cong \mathbb{Z}_2 \times \mathbb{Z}_2$.

## The Figure

![[anillos-teorema-chino-15.svg|Grid of 3 rows and 5 columns with the numbers from 0 to 14, each in the row of its remainder when divided by 3 and in the column of its remainder when divided by 5; each cell has exactly one number|520]]

*Each $k$ between $0$ and $14$ is placed in row $k \bmod 3$ and in column $k \bmod 5$. Since $\gcd(3,5)=1$, each of the $15$ cells receives exactly one number: that is the bijection $\mathbb{Z}_{15} \to \mathbb{Z}_3 \times \mathbb{Z}_5$.*

## Solving Systems of Congruences

The surjectivity of $\varphi$ says that, given $b$ and $c$, there exists an $x$ with $[x]_m=[b]_m$ and $[x]_n=[c]_n$, and injectivity says that this $x$ is unique modulo $mn$. To find it, it is enough to find the elements that correspond to $(1,0)$ and to $(0,1)$.

>[!general] Explicit solution
>>[!teorema] Theorem
>> Let $m,n$ with $\gcd(m,n)=1$, and let $u,v \in \mathbb{Z}$ with $u·m+v·n=1$. Then, for all $b,c \in \mathbb{Z}$, the integer $x=c·u·m+b·v·n$ satisfies $x \equiv b \pmod m$ and $x \equiv c \pmod n$, and every other solution is congruent to $x$ modulo $mn$.
>
>>[!demostracion] Proof
>> The integers $u$ and $v$ exist by **Bézout's identity** from [[Greatest Common Divisor]]. Modulo $m$, the term $c·u·m$ is $0$ and $v·n=1-u·m \equiv 1$, so $x \equiv b$. Modulo $n$, the term $b·v·n$ is $0$ and $u·m=1-v·n \equiv 1$, so $x \equiv c$. If $y$ is another solution, then $\varphi([x]_{mn})=\varphi([y]_{mn})$, and since $\varphi$ is injective, $[x]_{mn}=[y]_{mn}$.

In the language of rings, $e_1=[v·n]_{mn}$ and $e_2=[u·m]_{mn}$ are the elements of $\mathbb{Z}_{mn}$ that correspond to $(1,0)$ and $(0,1)$, and the solution is $x=b·e_1+c·e_2$.

**Example.** Let us look for $x$ with $x \equiv 2 \pmod 3$ and $x \equiv 3 \pmod 5$. First we need to find $u$ and $v$ with $3u+5v=1$. With small numbers, trial is enough: the multiples of $3$ are $3,6,9,\dots$, and $6$ is one more than $5$, so $2·3+(-1)·5=1$, with $u=2$ and $v=-1$. With large numbers we use the Euclidean algorithm, which is explained in [[Euclidean Domains]]. Then $x=3·2·3+2·(-1)·5=18-10=8$. Indeed, $8=2·3+2$ and $8=1·5+3$, and in the figure, $8$ is in row $2$ and column $3$. The other solutions are $8+15k$.

## More Than Two Congruences

The original problem in the *Sunzi Suanjing* asks for a number that leaves remainder $2$ when divided by $3$, remainder $3$ when divided by $5$ and remainder $2$ when divided by $7$. These are three congruences, and they are solved two at a time. By the previous example, the first two are equivalent to $x \equiv 8 \pmod{15}$, that is, $x=8+15k$. Since $\gcd(15,7)=1$, we can apply the theorem again, now with $15$ and $7$: we look for $k$ with $8+15k \equiv 2 \pmod 7$. Since $15=2·7+1 \equiv 1$ and $8 \equiv 1$, this is $1+k \equiv 2$, so $k \equiv 1 \pmod 7$. Hence $x=8+15=23$, and the solutions are $23+105k$. Indeed, $23=7·3+2=4·5+3=3·7+2$.

In general, the same argument gives the theorem for several moduli.

>[!general] Chinese Remainder Theorem for several moduli
>>[!teorema] Theorem
>> Let $n_1,\dots,n_r \in \mathbb{N}$ with $\gcd(n_i,n_j)=1$ for all $i \neq j$, and let $n=n_1 \cdots n_r$. Then $\mathbb{Z}_n \cong \mathbb{Z}_{n_1} \times \cdots \times \mathbb{Z}_{n_r}$ as rings, via $[a]_n \mapsto ([a]_{n_1},\dots,[a]_{n_r})$.
>
>>[!demostracion] Proof
>> By induction on $r$. For $r=1$ there is nothing to prove. Let $r \geq 2$ and let $m=n_1 \cdots n_{r-1}$. First, $\gcd(m,n_r)=1$: if a prime $p$ divided $m$ and $n_r$, by **Euclid's lemma** from [[Cyclic Groups]] it would divide some $n_i$ with $i<r$, and then $p$ would divide $n_i$ and $n_r$, which are coprime. By the **Chinese remainder theorem**, $\mathbb{Z}_n \cong \mathbb{Z}_m \times \mathbb{Z}_{n_r}$, via $[a]_n \mapsto ([a]_m,[a]_{n_r})$. By the induction hypothesis, $\mathbb{Z}_m \cong \mathbb{Z}_{n_1} \times \cdots \times \mathbb{Z}_{n_{r-1}}$, via $[a]_m \mapsto ([a]_{n_1},\dots,[a]_{n_{r-1}})$. Combining the two isomorphisms, which act componentwise, we get the isomorphism in the statement.

## The Units

A ring isomorphism sends units to units, and in a product, $(a,b)$ is a unit if and only if $a$ and $b$ are, because $(a,b)·(c,d)=(1,1)$ means $a·c=1$ and $b·d=1$. Therefore:

>[!general] Units of Z_mn
>>[!teorema] Theorem
>> If $\gcd(m,n)=1$, then $\mathbb{Z}_{mn}^\times \cong \mathbb{Z}_m^\times \times \mathbb{Z}_n^\times$ as groups. In particular, the number of units of $\mathbb{Z}_{mn}$ is the product of the numbers of units of $\mathbb{Z}_m$ and of $\mathbb{Z}_n$.
>
>>[!demostracion] Proof
>> Let $\varphi$ be the isomorphism of the **Chinese remainder theorem**. If $u$ is a unit with inverse $v$, then $\varphi(u)·\varphi(v)=\varphi(1)=(1,1)$, so $\varphi(u)$ is a unit, and the same holds for $\varphi^{-1}$. So $\varphi$ restricts to a bijection between $\mathbb{Z}_{mn}^\times$ and the units of $\mathbb{Z}_m \times \mathbb{Z}_n$, which respects multiplication. By the above, the units of the product are $\mathbb{Z}_m^\times \times \mathbb{Z}_n^\times$.

For example, $\mathbb{Z}_3$ has $2$ units and $\mathbb{Z}_5$ has $4$, so $\mathbb{Z}_{15}$ has $8$: they are $1,2,4,7,8,11,13,14$, the numbers between $1$ and $14$ that are coprime to $15$. With **Euler's $\varphi$ function** from [[Fermat's and Euler's Theorems]], which counts the units of $\mathbb{Z}_n$, the theorem says that $\varphi(mn)=\varphi(m)\varphi(n)$ when $\gcd(m,n)=1$. For example, $\varphi(15)=\varphi(3)\varphi(5)=2·4=8$.

## Exercises

>[!ejercicio] Exercise
> In [[Greatest Common Divisor]] we proved Bézout's identity with the Euclidean algorithm. Prove it another way for $\gcd(m,n)=1$ using ideals: show that $m\mathbb{Z}+n\mathbb{Z}=\mathbb{Z}$.
>>[!demostracion]- Solution
>> By the exercise in [[Subrings and Ideals]], $m\mathbb{Z}+n\mathbb{Z}$ is an ideal of $\mathbb{Z}$, and by **the ideals of Z**, it is $k\mathbb{Z}$ for some $k \in \mathbb{N}_0$. Since $m=m·1+n·0$ and $n=m·0+n·1$ are in $k\mathbb{Z}$, $k$ divides $m$ and $n$, so it divides $\gcd(m,n)=1$, and $k=1$. So $1 \in m\mathbb{Z}+n\mathbb{Z}$, that is, $1=u·m+v·n$ for some $u,v \in \mathbb{Z}$. In general, the same argument shows that $k$ divides $\gcd(m,n)$, and since $\gcd(m,n)$ divides every element of $m\mathbb{Z}+n\mathbb{Z}$, in particular $k$, we get $k=\gcd(m,n)$, which is Bézout's identity.

>[!ejercicio] Exercise
> Find the smallest $x \geq 0$ with $x \equiv 1 \pmod 4$ and $x \equiv 4 \pmod 9$.
>>[!demostracion]- Solution
>> Since $(-2)·4+1·9=1$, we take $u=-2$ and $v=1$. Then $x=4·(-2)·4+1·1·9=-32+9=-23$. Modulo $36$, $-23 \equiv 13$. Indeed, $13=3·4+1$ and $13=9+4$. The smallest is $x=13$.

>[!ejercicio] Exercise
> Use the Chinese remainder theorem to find all the solutions of $x^2=[1]$ in $\mathbb{Z}_{15}$.
>>[!demostracion]- Solution
>> By the isomorphism, $x^2=1$ in $\mathbb{Z}_{15}$ if and only if its image $(a,b)$ satisfies $a^2=1$ in $\mathbb{Z}_3$ and $b^2=1$ in $\mathbb{Z}_5$. Since $\mathbb{Z}_3$ and $\mathbb{Z}_5$ are fields, by the **number of roots** theorem from [[Polynomial Rings]], each equation has at most two solutions, which are $\pm 1$: $a \in \{1,2\}$ and $b \in \{1,4\}$. So there are $4$ solutions, which in the figure are the cells in rows $1,2$ and columns $1,4$: $x \in \{[1],[4],[11],[14]\}$. So in $\mathbb{Z}_{15}$, a polynomial of degree $2$ has $4$ roots, which is possible because $\mathbb{Z}_{15}$ is not a domain.

>[!ejercicio] Exercise
> Prove that $\mathbb{Z}_6$ has exactly four idempotent elements, that is, elements with $e^2=e$, and find them.
>>[!demostracion]- Solution
>> By the theorem, $\mathbb{Z}_6 \cong \mathbb{Z}_2 \times \mathbb{Z}_3$. In a domain, $e^2=e$ implies $e·(e-1)=0$, so $e=0$ or $e=1$. Since $\mathbb{Z}_2$ and $\mathbb{Z}_3$ are fields, the idempotents of the product are the pairs $(a,b)$ with $a,b \in \{0,1\}$, of which there are four. They correspond to $[0]$, $[1]$, $[3]$, which goes to $(1,0)$, and $[4]$, which goes to $(0,1)$. Indeed, $3^2=9 \equiv 3$ and $4^2=16 \equiv 4$ modulo $6$.
