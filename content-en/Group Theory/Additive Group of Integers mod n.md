---
description: "The group of integers modulo n with addition of classes, why that addition is well defined, why it is an abelian group and how it resembles the rotations of a polygon."
---
If it's 9 o'clock and 5 hours go by, the clock shows 2, not 14. On a clock, adding hours works like ordinary addition, except that when we reach 12 we start over. Something very similar happens with the rotations of a polygon: in [[Dihedral Group]] we saw that $r^n=e$, so when we compose rotations the exponents add up and, upon reaching $n$, go back to $0$. The additive group of integers modulo $n$ captures exactly this idea, but with numbers. To build it we will use the equivalence classes from [[Equivalence Relations]] and [[Partitions]].

## The integers modulo n

Recall that, for $n \in \mathbb{N}$, we define $a \equiv b \pmod{n} \iff$ there exists a $k \in \mathbb{Z}$ such that $b-a=kn$, and that this relation is an equivalence relation on $\mathbb{Z}$. The rules for computing with congruences are in [[Congruences]]. The equivalence class of $a$ is $[a]=\{y\in \mathbb{Z} \mid a \equiv y \pmod{n}\}$.

>[!definicion] Definition
> For $n \in \mathbb{N}$, the set of **integers modulo $n$** is the quotient set $\mathbb{Z}_n \coloneqq \mathbb{Z}/\equiv_n\ =\{[a] \mid a \in \mathbb{Z}\}$.

In [[Partitions]] we saw that $\mathbb{Z}/\equiv_5\ =\{[0],[1],[2],[3],[4]\}$. Before generalizing this to any $n$, we need to know exactly when two classes are equal.

>[!general] Equality of classes
>>[!teorema] Theorem
>> For all $a,b \in \mathbb{Z}$, $[a]=[b] \iff a \equiv b \pmod{n}$.
>
>>[!demostracion] Proof
>> - _Direction $\Rightarrow$_: Suppose that $[a]=[b]$. By **reflexivity**, $b \equiv b \pmod{n}$, so $b \in [b]$. Since $[b]=[a]$, $b \in [a]$, and by the definition of $[a]$, $a \equiv b \pmod{n}$.
>> - _Direction $\Leftarrow$_: Suppose that $a \equiv b \pmod{n}$. Let $y \in [b]$, that is, $b \equiv y \pmod{n}$. By **transitivity**, $a \equiv y \pmod{n}$, so $y \in [a]$. Hence $[b] \subseteq [a]$. By **symmetry**, $b \equiv a \pmod{n}$, and the same argument with the roles of $a$ and $b$ swapped gives $[a] \subseteq [b]$. By both inclusions, $[a]=[b]$.
>>
>> Having checked both directions, $[a]=[b] \iff a \equiv b \pmod{n}$.

To describe $\mathbb{Z}_n$ we will use the **division algorithm**, which is proved in [[Divisibility and Division with Remainder]]: for every $a \in \mathbb{Z}$ and $n \in \mathbb{N}$ there exist unique $q,r \in \mathbb{Z}$ such that $a=qn+r$ and $0 \leq r \leq n-1$. $r$ is called the **remainder** of dividing $a$ by $n$.

>[!general] The elements of $\mathbb{Z}_n$
>>[!teorema] Theorem
>> $\mathbb{Z}_n=\{[0],[1],\dots,[n-1]\}$, and these $n$ classes are distinct from one another. In particular, $\mathbb{Z}_n$ has exactly $n$ elements.
>
>>[!demostracion] Proof
>> Let $[a] \in \mathbb{Z}_n$. By the division algorithm, there exist $q,r \in \mathbb{Z}$ such that $a=qn+r$, with $0 \leq r \leq n-1$. Then $r-a=-qn$, with $-q \in \mathbb{Z}$, so $a \equiv r \pmod{n}$. By the **equality of classes**, $[a]=[r]$, with $r \in \{0,1,\dots,n-1\}$. Therefore $\mathbb{Z}_n \subseteq \{[0],[1],\dots,[n-1]\}$. Since each $[r]$ is the class of an integer, also $\{[0],[1],\dots,[n-1]\} \subseteq \mathbb{Z}_n$. By both inclusions, $\mathbb{Z}_n=\{[0],[1],\dots,[n-1]\}$.
>>
>> Now let $r,s \in \{0,1,\dots,n-1\}$ be such that $[r]=[s]$. By the **equality of classes**, $r \equiv s \pmod{n}$, that is, there exists a $k \in \mathbb{Z}$ such that $s-r=kn$. Since $0 \leq r,s \leq n-1$, we have $-(n-1) \leq s-r \leq n-1$, that is, $-(n-1) \leq kn \leq n-1$. Dividing by $n>0$, we get $-1 < -\frac{n-1}{n} \leq k \leq \frac{n-1}{n} < 1$. Since $k$ is an integer, $k=0$, and therefore $s-r=0$, that is, $r=s$. So two classes $[r]$ and $[s]$ with $r \neq s$ are distinct, and $\mathbb{Z}_n$ has exactly $n$ elements.

$r$ is usually called the **canonical representative** of the class $[a]$. For example, in $\mathbb{Z}_5$, $[13]=[3]$ because $13=2·5+3$, and $[-4]=[1]$ because $-4=(-1)·5+1$.

## Addition of classes

Now we want to add classes. The natural definition is to add representatives:

>[!definicion] Definition
> For all $[a],[b] \in \mathbb{Z}_n$, we define $[a]+[b] \coloneqq [a+b]$.

But there is a problem. The same class has infinitely many names: in $\mathbb{Z}_5$, $[2]=[7]=[-3]$. The definition uses the numbers $a$ and $b$, so if we compute the same sum with other names, we might get a different class, and then the definition would make no sense. For example, $[2]+[4]=[6]=[1]$, and using other names for the same classes, $[7]+[9]=[16]=[1]$. They agree, but this has to be proved for every case. When a definition does not depend on the name we choose, we say that it is **well defined**.

>[!general] Addition is well defined
>>[!teorema] Theorem
>> For all $a,a',b,b' \in \mathbb{Z}$, if $[a]=[a']$ and $[b]=[b']$, then $[a+b]=[a'+b']$.
>
>>[!demostracion] Proof
>> Let $a,a',b,b' \in \mathbb{Z}$ with $[a]=[a']$ and $[b]=[b']$. By the **equality of classes**, $a \equiv a' \pmod{n}$ and $b \equiv b' \pmod{n}$. By definition, there exist $p,q \in \mathbb{Z}$ such that $a'-a=pn$ and $b'-b=qn$. Adding both equations, we get $(a'+b')-(a+b)=pn+qn=(p+q)n$. Let $k=p+q$. Since $p,q \in \mathbb{Z}$, $k \in \mathbb{Z}$. So $(a'+b')-(a+b)=kn$, and by definition, $a+b \equiv a'+b' \pmod{n}$. By the **equality of classes**, $[a+b]=[a'+b']$.

In practice, to add in $\mathbb{Z}_n$ we add the representatives and take the remainder of dividing by $n$, just like on the clock.

![[grupo-aditivo-reloj-z5.svg|The classes zero to four on a circle, each a different color, with four numbered orange arrows that advance from class three to class two|420]]

*In $\mathbb{Z}_5$, adding $[4]$ to $[3]$ means advancing four steps around the circle from $[3]$: we pass through $[4]$, $[0]$ and $[1]$, and arrive at $[2]$. So $[3]+[4]=[2]$.*

## Additive notation

When the operation of a group is an addition, it is customary to change the notation we used in [[Basic Properties]]. The operation is written $+$ instead of $·$, the identity is written $0$ instead of $e$, and the inverse of $a$ is written $-a$ instead of $a^{-1}$. Powers change too: instead of $a^n=a·a···a$, we write $na=a+a+\dots+a$, with $n$ terms. With this, the definition of powers becomes $1a=a$ and $(n+1)a=a+na$. The properties we already proved still hold, just written differently. For example, the sum of exponents $a^m·a^n=a^{m+n}$ becomes $ma+na=(m+n)a$, and the product of exponents $(a^m)^n=a^{mn}$ becomes $n(ma)=(nm)a$. By convention, additive notation is reserved for abelian groups.

## Why it is a group

>[!teorema] Theorem
> $(\mathbb{Z}_n,+)$ is an abelian group.

>[!demostracion] Proof
> Let $[a],[b],[c] \in \mathbb{Z}_n$. Since addition is well defined, $+$ really is a binary operation on $\mathbb{Z}_n$. Then:
>
> 1. Since $a+b \in \mathbb{Z}$, $[a]+[b]=[a+b] \in \mathbb{Z}_n$. So there is **closure**.
>
> 2. By the definition of addition and by the associativity of addition in $\mathbb{Z}$: $([a]+[b])+[c]=[a+b]+[c]=[(a+b)+c]=[a+(b+c)]=[a]+[b+c]=[a]+([b]+[c])$. So there is **associativity**.
>
> 3. $[0]+[a]=[0+a]=[a]$. Since $[a]$ is arbitrary, $[0]$ is the **identity**.
>
> 4. Since $-a \in \mathbb{Z}$, $[-a] \in \mathbb{Z}_n$, and $[-a]+[a]=[-a+a]=[0]$. So every element has an **inverse**, with $-[a]=[-a]$.
>
> 5. By the commutativity of addition in $\mathbb{Z}$, $[a]+[b]=[a+b]=[b+a]=[b]+[a]$. So there is **commutativity**.
>
> Having gathered the four axioms and commutativity, $(\mathbb{Z}_n,+)$ is an abelian group.

Notice that each axiom is inherited from $(\mathbb{Z},+)$, which we already know is a group from [[Definitions of a Group]]. The only real work was proving that addition is well defined.

This explains why we built $\mathbb{Z}_n$ with equivalence classes, instead of simply taking the set $\{0,1,\dots,n-1\}$ with the rule "add and keep the remainder". The two ideas give the same results, but with the second one associativity is not obvious: we would have to prove that the remainder of dividing by $n$ the number "remainder of $a+b$, plus $c$" is equal to the remainder of dividing by $n$ the number "$a$, plus the remainder of $b+c$", which is true but takes work. With classes, on the other hand, the computations are done in $\mathbb{Z}$, where we already know everything works, and the class is taken at the end.

Also, since $(n-a)-(-a)=n=1·n$, we have $[-a]=[n-a]$, so the inverse of $[a]$ can also be written with its canonical representative as $[n-a]$. For example, in $\mathbb{Z}_5$, $-[3]=[2]$, since $[3]+[2]=[5]=[0]$.

Since $\mathbb{Z}_n$ is finite, we can write all the sums in a table, putting the result of $[a]+[b]$ in the row of $[a]$ and the column of $[b]$:

![[grupo-aditivo-tabla-z5.svg|A five-by-five table with the classes zero to four, in which each row repeats the previous one shifted one place to the left|400]]

*The table of $(\mathbb{Z}_5,+)$. Each row is the previous one shifted by one place, and each class appears exactly once in each row and in each column.*

The table is symmetric about the diagonal, because the group is abelian. The fact that each element appears only once in each row and column is no coincidence: we will prove it for every group in [[Bijectivity of the Product and Order]] and [[Cayley Tables]].

## Connection with rotations

In [[Dihedral Group]] we proved that, for $p,q \in [0,n-1]$, $r^p \circ r^q=r^c$, where $c$ is the remainder of dividing $p+q$ by $n$. Exactly the same happens in $\mathbb{Z}_n$: $[p]+[q]=[c]$. That is, if we rename each rotation $r^k$ as $[k]$, composition of rotations becomes addition in $\mathbb{Z}_n$. The rotations $\{e,r,\dots,r^{n-1}\}$ and $\mathbb{Z}_n$ are, deep down, the same group with different elements. In [[Homomorphisms and Isomorphisms]] we will formalize this idea with the concept of **isomorphism**.

Another similarity is that all the rotations are powers of $r$, and all the elements of $\mathbb{Z}_n$ are obtained by adding $[1]$ to itself:

>[!general] Multiples of $[1]$
>>[!teorema] Theorem
>> For all $k \in \mathbb{N}$, $k[1]=[k]$.
>
>>[!demostracion] Proof
>> Let $P(k): k[1]=[k]$. By definition, $1[1]=[1]$, so $P(1)$ is true. Let $P(k)$ be true, with $k \in \mathbb{N}$. Then, by the definition of powers in additive notation, $(k+1)[1]=[1]+k[1]$. Since $P(k)$ is true, $[1]+k[1]=[1]+[k]=[1+k]=[k+1]$. So $(k+1)[1]=[k+1]$, and $P(k+1)$ is true. Since $P(1)$ is true and $P(k) \implies P(k+1)$, by induction, for all $k \in \mathbb{N}$, $k[1]=[k]$.

In this way, $\mathbb{Z}_n=\{[0],1[1],2[1],\dots,(n-1)[1]\}$, just as the rotations are $\{e,r,r^2,\dots,r^{n-1}\}$. Groups in which every element is a power of a single element are called **cyclic**, and we study them in [[Cyclic Groups]].

Classes can also be multiplied, with $[a]·[b]=[a·b]$. With addition and multiplication together, $\mathbb{Z}_n$ is a ring, and we study it in [[Integral Domains and Fields]].

## Exercises

>[!ejercicio] Exercise
> In $\mathbb{Z}_8$, find the inverse of $[3]$, of $[5]$ and of $[4]$.
>>[!demostracion]- Solution
>> Since $-[a]=[n-a]$, with $n=8$: $-[3]=[5]$, since $[3]+[5]=[8]=[0]$. Likewise, $-[5]=[3]$, since $[5]+[3]=[0]$. Finally, $-[4]=[4]$, since $[4]+[4]=[8]=[0]$. That is, $[4]$ is its own inverse.

>[!ejercicio] Exercise
> Show that for every $[a] \in \mathbb{Z}_n$, $n[a]=[0]$.
>>[!demostracion]- Solution
>> First we show that for all $k \in \mathbb{N}$, $k[a]=[ka]$. Let $P(k): k[a]=[ka]$. By definition, $1[a]=[a]=[1a]$, so $P(1)$ is true. Let $P(k)$ be true. Then $(k+1)[a]=[a]+k[a]=[a]+[ka]=[a+ka]=[(k+1)a]$, so $P(k+1)$ is true. By induction, for all $k \in \mathbb{N}$, $k[a]=[ka]$.
>>
>> With $k=n$, we get $n[a]=[na]$. Since $na-0=a·n$, with $a \in \mathbb{Z}$, we have $0 \equiv na \pmod{n}$, and by the **equality of classes**, $[na]=[0]$. Therefore $n[a]=[0]$.

>[!ejercicio] Exercise
> Define the product of classes as $[a]·[b] \coloneqq [ab]$.
> 1. Show that this product is well defined.
> 2. Show that $(\mathbb{Z}_6 \setminus \{[0]\},·)$ is not a group.
>>[!demostracion]- Solution
>> 1. Let $a,a',b,b' \in \mathbb{Z}$ with $[a]=[a']$ and $[b]=[b']$. By the **equality of classes**, there exist $p,q \in \mathbb{Z}$ such that $a'=a+pn$ and $b'=b+qn$. Multiplying, $a'b'=(a+pn)(b+qn)=ab+aqn+bpn+pqn^2=ab+(aq+bp+pqn)n$. Let $k=aq+bp+pqn$, which is an integer. Then $a'b'-ab=kn$, so $ab \equiv a'b' \pmod{n}$, and by the **equality of classes**, $[ab]=[a'b']$. Therefore the product is well defined.
>>
>> 2. $[2]$ and $[3]$ are in $\mathbb{Z}_6 \setminus \{[0]\}$, but $[2]·[3]=[6]=[0]$, which is not in $\mathbb{Z}_6 \setminus \{[0]\}$. Since closure fails, $(\mathbb{Z}_6 \setminus \{[0]\},·)$ is not a group. This is similar to what happened with $(\mathbb{Q},·)$ in [[Definitions of a Group]], except that here the problem appears even though we removed $[0]$.
