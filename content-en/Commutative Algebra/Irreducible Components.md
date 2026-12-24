---
description: "Irreducible algebraic sets, which are those that do not split as a union of two smaller ones, their correspondence with prime ideals, and why every algebraic set is a finite union of irreducibles."
---
The cross $V(xy)$ is the union of two lines, and each line cannot be split any further. Just as every integer factors into primes, every algebraic set decomposes into pieces that cannot be split, and on the algebraic side these pieces correspond to prime ideals. Throughout the article, $A=\mathbb{C}[x_1,\dots,x_n]$.

## Review

A proper ideal $P$ is **prime** if $fg \in P$ implies $f \in P$ or $g \in P$, as in [[Prime and Maximal Ideals]]. Every prime ideal is radical: if $f^k \in P$, applying the definition to $f·f^{k-1}$ several times, $f \in P$. For algebraic sets $X$ and $Y$, $X \subseteq Y$ if and only if $I(Y) \subseteq I(X)$, by **radical ideals and algebraic sets**, from [[Hilbert's Nullstellensatz]].

## Irreducible Sets

>[!definicion] Definition
> An algebraic set $X \neq \emptyset$ is **irreducible** if it cannot be written as $X=Y \cup Z$ with $Y$ and $Z$ algebraic and different from $X$.

>[!general] Irreducibles and primes
>>[!teorema] Theorem
>> An algebraic set $X$ is irreducible if and only if $I(X)$ is a prime ideal. Consequently, the irreducible algebraic sets correspond to the prime ideals of $A$.
>
>>[!demostracion] Proof
>> $X \neq \emptyset$ if and only if $I(X) \neq A$, because $I(\emptyset)=A$ and if $X$ has a point, $1 \notin I(X)$.
>>
>> _If $X$ is irreducible._ Let $fg \in I(X)$. Then $X=(X \cap V(f)) \cup (X \cap V(g))$, because at each point of $X$ the product $fg$ vanishes, and therefore $f$ or $g$ does. Both are algebraic, so one of them is $X$; if it is the first, $X \subseteq V(f)$, and $f \in I(X)$.
>>
>> _If $I(X)$ is prime._ Suppose that $X=Y \cup Z$ with $Y,Z$ algebraic and different from $X$. Since $Y \subsetneq X$, we have $I(X) \subsetneq I(Y)$, so there is $f \in I(Y)$ with $f \notin I(X)$; likewise, there is $g \in I(Z) \setminus I(X)$. But $fg$ vanishes on $Y$ and on $Z$, so $fg \in I(X)$, which contradicts $I(X)$ being prime.
>>
>> Since primes are radical, the correspondence of **radical ideals and algebraic sets** restricts to one between primes and irreducibles.

**Examples.**
- A point is irreducible: $\mathfrak{m}_p$ is maximal, and by **every maximal ideal is prime**, it is prime.
- $\mathbb{C}^n=V(0)$ is irreducible, because $\{0\}$ is prime in $A$, which is a domain.
- The line $V(x)$ in $\mathbb{C}^2$ is irreducible: $\mathbb{C}[x,y]/\langle x \rangle \cong \mathbb{C}[y]$, which is a domain, so $\langle x \rangle$ is prime by **prime ideals and domains**.
- The cross $V(xy)=V(x) \cup V(y)$ is not irreducible.

## The Decomposition

>[!general] Decomposition into irreducibles
>>[!teorema] Theorem
>> Every algebraic set $X \neq \emptyset$ is a finite union $X=X_1 \cup \cdots \cup X_r$ of irreducible algebraic sets. If we require that no $X_i$ be contained in another, the $X_i$ are determined by $X$, and they are called its **irreducible components**.
>
>>[!demostracion] Proof
>> _Existence._ Let $\mathcal{F}$ be the set of nonempty algebraic sets that are not finite unions of irreducibles, and suppose it is not empty. The ideals $I(Y)$ with $Y \in \mathcal{F}$ form a nonempty set of ideals of $A$, which is Noetherian, so by **maximal elements**, from [[Noetherian Rings]], there is a $Y \in \mathcal{F}$ with $I(Y)$ maximal among them, that is, $Y$ minimal in $\mathcal{F}$, because inclusions are reversed. $Y$ is not irreducible, so $Y=Y_1 \cup Y_2$ with $Y_i$ algebraic and different from $Y$, and therefore $Y_i \subsetneq Y$. By minimality, the $Y_i$ are not in $\mathcal{F}$: they are empty or finite unions of irreducibles, and they cannot both be empty. Hence $Y$ is also a finite union of irreducibles, a contradiction.
>>
>> _Uniqueness._ Let $X=X_1 \cup \cdots \cup X_r=X'_1 \cup \cdots \cup X'_s$ be two decompositions with no inclusions among their pieces. For each $i$, $X_i=\bigcup_j(X_i \cap X'_j)$, and each $X_i \cap X'_j$ is algebraic, by part 4 of the **properties of V and I**, from [[Algebraic Sets]]. Writing
>> $$
>> X_i=(X_i \cap X'_1) \cup \big((X_i \cap X'_2) \cup \cdots \cup (X_i \cap X'_s)\big),
>> $$
>> with both pieces algebraic, irreducibility says that one of the two is $X_i$. If it is the first, $X_i=X_i \cap X'_1$; if it is the second, we repeat the argument with one piece fewer. Thus $X_i=X_i \cap X'_j$ for some $j$, that is, $X_i \subseteq X'_j$. Likewise, $X'_j \subseteq X_k$ for some $k$, and since $X_i \subseteq X_k$, we have $i=k$ and $X_i=X'_j$. Thus each piece of one decomposition is in the other, and vice versa.

On the algebraic side, this says that every radical ideal of $A$ is the intersection of finitely many prime ideals: $I(X)=I(X_1) \cap \cdots \cap I(X_r)$. The analogy with the integers can be seen in an example. The polynomial $x^2y$ factors as $x·x·y$, just as $12=2·2·3$. Its zero set is $V(x^2y)=V(x) \cup V(y)$, the cross, with two components, one for each distinct irreducible factor. The repetition of $x$ is lost, because $V$ does not see powers: $I(V(x^2y))=\sqrt{\langle x^2y \rangle}=\langle xy \rangle=\langle x \rangle \cap \langle y \rangle$.

The components of a set need not be of the same size. In $\mathbb{C}^3$, the set $V(xy,\ xz)$ is the union of the plane $V(x)$ and the axis $V(y,z)$, which passes through it, as shown in the second exercise. Neither of the two pieces contains the other, so both are components, even though one is a surface and the other a curve.

![[conmutativa-plano-y-recta.svg|A blue plane, labeled V of x, containing the y and z axes, crossed at the origin by an orange line, the x axis, labeled V of y z; the part of the line behind the plane is dotted|440]]

*The real part of $V(xy,\ xz)$: the plane $V(x)$, in blue, and the line $V(y,z)$, in orange, which meets it at the origin. They are its two irreducible components.*

## Exercises

>[!ejercicio] Exercise
> Find the irreducible components of $V(x^2-y^2)$ in $\mathbb{C}^2$.
>>[!demostracion]- Solution
>> $x^2-y^2=(x-y)(x+y)$, so $V(x^2-y^2)=V(x-y) \cup V(x+y)$. Each one is a line, irreducible because the quotient by $\langle x-y \rangle$ or by $\langle x+y \rangle$ is isomorphic to $\mathbb{C}[x]$, and neither contains the other. They are the two diagonals.

>[!ejercicio] Exercise
> Find the irreducible components of $V(xy,\ xz)$ in $\mathbb{C}^3$.
>>[!demostracion]- Solution
>> A point makes $xy$ and $xz$ vanish if and only if $x=0$, or $y=z=0$. Thus $V(xy,xz)=V(x) \cup V(y,z)$: the plane $x=0$ and the $x$-axis. Neither contains the other, because $(1,0,0)$ is on the axis and not on the plane, and $(0,1,0)$ is on the plane and not on the axis. Both are irreducible, because the quotients are $\mathbb{C}[y,z]$ and $\mathbb{C}[x]$, which are domains.

>[!ejercicio] Exercise
> Prove that if $f \in A$ is irreducible, then $V(f)$ is irreducible.
>>[!demostracion]- Solution
>> $A$ is a unique factorization domain, because one can prove, with Gauss's lemma from [[Irreducible Polynomials]], that $R[x]$ is one when $R$ is. In a unique factorization domain, an irreducible element generates a prime ideal, so $\langle f \rangle$ is prime, and in particular radical. By **radical ideals and algebraic sets**, $I(V(f))=\sqrt{\langle f \rangle}=\langle f \rangle$, which is prime, and by **irreducibles and primes**, $V(f)$ is irreducible.
