---
description: "The dihedral group, made up of the symmetries of a regular polygon with n sides: rotations, reflections and how they compose."
---
The dihedral group $(D_n,\circ)$ is the group of symmetries of a regular polygon with $n$ sides. Let's take an $n$-gon and look at its vertices. A symmetry is then a transformation of the polygon that keeps its overall shape, although it may change the position of its vertices. The two basic symmetries that do this are rotation and reflection. We usually name the vertices of the polygon counterclockwise, in alphabetical or numerical order.

![[grupo-diedral-pentagono.svg|A regular pentagon with the vertices A, B, C, D and E counterclockwise, each one a different color|280]]

*A regular pentagon with its vertices named counterclockwise.*

## Rotations

To chain several symmetries together, we can think of each symmetry as a function that takes the polygon as input and outputs the polygon with its vertices moved. For this reason, symmetries are composed from right to left, just like functions. For example, doing the symmetry $a$ and then the symmetry $b$ is the same as doing the symmetry $b \circ a$. If we call $r$ the smallest counterclockwise rotation that preserves the shape of the polygon, we notice that it moves each vertex one position counterclockwise. If we do this rotation twice, $r \circ r=r^2$ moves each vertex two positions counterclockwise. In this way, $r^k$ moves each vertex $k$ positions counterclockwise. Since the polygon has $n$ vertices, $r^n$ is equivalent to doing nothing. If we call $e$ the symmetry of doing nothing, we have $r^n=e$. Also, since rotating counterclockwise and then clockwise amounts to doing nothing, we can say that rotating clockwise is $r^{-1}$. But since $r^n=e$, $r^{n-1}\circ r=e$, and therefore $r^{-1}=r^{n-1}$.

## Reflections

Now, if we call $s_A$ the reflection across the axis through vertex $A$ and the center, we notice that reflecting twice does nothing. That is, $s_A^2=e$. The same happens with each vertex: $s_B^2=e$, $s_C^2=e$, and so on. We can also reflect across the axis through the midpoint of an edge and the center. If we call $s_{AB}$ the reflection across the axis through the midpoint of the edge $\overline{AB}$ and the center, once again $s^2_{AB}=e$.

![[grupo-diedral-rotacion-y-reflexiones.svg|The pentagon with a 72-degree rotation arrow and two dotted axes, one through A and the other through the midpoint of AB|300]]

*The rotation $r$ turns the pentagon 72° counterclockwise. The reflection $s_A$ is across the axis through $A$, and $s_{AB}$ is across the one through the midpoint of $\overline{AB}$.*

An important observation is that reflecting across the axis through any vertex and the center is equivalent to doing a series of rotations and then reflecting across the axis through $A$ and the center. For example, in the pentagon in the figure, $s_B = s_A \circ r^{3}$. To check it, let's follow vertices $A$ and $B$. The rotation $r^3$ takes $A$ to the position of $D$, and $s_A$ swaps the position of $D$ with that of $C$, so $s_A \circ r^3$ leaves $A$ where $C$ was, just like $s_B$. Likewise, $r^3$ takes $B$ to the position of $E$, and $s_A$ brings it back to the position of $B$, so $B$ does not move, just like with $s_B$. Following two neighboring vertices is enough, because a symmetry is determined by where it leaves them. To avoid working with so many symbols, we don't write the composition symbol, and we assume that if two elements are written next to each other, we have to compose them. This is called juxtaposition. So we have $s_B=s_A \: r^{3}$. In the same way, we can get $s_C =s_A \: r$, $s_{AB}=s_Ar^4$, and so on. This is not a proof, but it suggests that every reflection can be written as a combination of rotations and $s_A$. That is why what we usually do is forget about the other reflections and call $s_A=s$.

With all this, the set of all rotations and reflections of the $n$-gon is $\{e,r,r^2,\dots,s_A,s_{AB},\dots\}=\{e,r,r^2,\dots,r^{n-1},s,sr,sr^2,\dots,sr^{n-1}\}$. The powers of $r$ go up to $r^{n-1}$ because $r^n=e$, and therefore, for any $k$, $r^{n+k}=r^k$, so going beyond $r^{n-1}$ gives a power of $r$ that had already appeared in the set.

## How many symmetries there are

The list above has $2n$ names. Let's see that they correspond to $2n$ different symmetries and that there are no others, so that $D_n$ has exactly $2n$ elements.

First, a symmetry is determined by where it leaves two neighboring vertices, such as $A$ and $B$. A symmetry does not deform the polygon, so two vertices joined by an edge are still joined by an edge. If we know where $A$ and $B$ end up, vertex $C$, which is the other neighbor of $B$, has to end up in the other position neighboring that of $B$. With $C$ placed, the same happens with $D$, which is the other neighbor of $C$, and so on until we go around the whole polygon.

Now let's count. Vertex $A$ can end up in any of the $n$ positions. Once $A$ is placed, vertex $B$ has to end up in one of the two neighboring positions. So there are at most $n·2=2n$ symmetries.

![[grupo-diedral-contar-simetrias.svg|Three pentagons with the vertices A, B, C, D and E in colored circles and a gray arrow in the center; in the second and the third, A is in the same corner and B in different neighboring corners, and the arrow of the third turns the other way|640]]

*On the left, the original pentagon. In the center, after $r^2$, and on the right, after the reflection $s_B$. In both cases $A$ ended up in the same corner, but $B$ ended up in different neighbors. With $r^2$ the letters are still read counterclockwise, as the gray arrow indicates, and with $s_B$ they are read clockwise. Once $A$ and $B$ are placed, the other letters are forced.*

Finally, the $2n$ elements of the list are distinct. The rotations $e,r,\dots,r^{n-1}$ are distinct from each other, because they move $A$ to different positions. Rotations keep the counterclockwise direction in which $A,B,C,\dots$ are read, while $s$ reverses it, so each $sr^k$ also reverses it, and no $sr^k$ is a rotation. And if $sr^j=sr^k$, multiplying by $s$ on the left and using $s^2=e$, we get $r^j=r^k$. Therefore $D_n$ has exactly $2n$ elements: the pentagon has $10$ symmetries and the triangle, as we saw in [[Introduction]], has $6$.

## A mixed property

One fundamental property of the dihedral group remains, and it is easier to explain visually.

![[grupo-diedral-srs.svg|Pentagons going through a reflection, a rotation and another reflection, and below through a single rotation, with icons under the arrows|640]]

*On top we apply $s$, $r$ and $s$, in that order, and below we apply $r^{-1}$. Both paths end the same way, so $srs=r^{-1}$.*

Reflecting, rotating and reflecting again gives the same as rotating in the opposite direction. That is, $srs=r^{-1}$. With this we have three fundamental properties of rotations and reflections: $r^n=e$, $s^2=e$ and $srs=r^{-1}$, with which the dihedral group can be described completely. For example, in $D_3$, to compute $(sr)(sr^2)$ we don't need to move the triangle: regrouping, $(sr)(sr^2)=(srs)r^2=r^{-1}r^2=r$. The three rules let us reduce any product to the form $r^k$ or $sr^k$.

An immediate consequence is that $D_n$ is not abelian when $n \geq 3$. Multiplying $srs=r^{-1}$ by $s$ on the left and using $s^2=e$, we get $rs=sr^{-1}$. If $rs=sr$, we would have $sr=sr^{-1}$, and multiplying by $s$ on the left again, $r=r^{-1}$, that is, $r^2=e$. But $r^2$ moves each vertex two positions, so it is not $e$ when $n \geq 3$. In words: rotating and then reflecting is not the same as reflecting and then rotating.

## Proof with complex numbers

So far none of these claims has been proved. There are several ways to prove the three fundamental properties, but I prefer to do it using complex numbers (see [[Complex Numbers]] and [[Polar Form and Roots of Unity]]).

>[!teorema] Theorem
> Let $P$ be a regular polygon with $n$ sides in the plane. Then:
> 1. $(R_{360^\circ/n})^n=e_N$
> 2. $S^2=e_N$
> 3. $SR_{360^\circ/n}S=(R_{360^\circ/n})^{-1}$
>
> Here $R_{360^\circ/n}$ is the counterclockwise rotation by $\frac{360^\circ}{n}$, $S$ is the reflection across the axis formed by a vertex and the origin, $e_N$ is the transformation that keeps all the vertices fixed, and the operation is composition of symmetries.

>[!demostracion] Proof
> We use $e_N$ instead of $e$ for the identity so as not to confuse it with Euler's number. Let's represent $P$ in the complex plane. We place one vertex, which we will call the main vertex, at $1$. We will represent the polygon so that all its vertices lie on the unit circle with equation $z=e^{i\theta}$, where $\theta$ has the form $\frac{2\pi k}{n}$, with $0 \leq k \leq n-1$. We say that the position of the vertex is $k$. We define $R_{360^\circ/n}: \mathbb{C} \rightarrow \mathbb{C}$ such that, for all $z \in \mathbb{C}$, $R_{360^\circ/n}(z)=z·e^{2\pi i/n}$. This is indeed a rotation, since if $z=e^{2\pi ik/n}$, then $R_{360^\circ/n}(z)=e^{2\pi ik/n}·e^{2\pi i/n}=e^{2\pi(k+1) i/n}$. For $0 \leq k \leq n-2$, each $k+1$ represents the vertex in the next position. For $k=n-1$, $e^{2\pi(k+1) i/n}=e^{2\pi n i/n}=e^{2\pi i}=e^{0i}$, so it goes to $k=0$. That is, each vertex moves to the next position counterclockwise.
>
>![[grupo-diedral-plano-complejo.svg|A pentagon inscribed in the unit circle of the complex plane, with a vertex at 1 and a 72-degree rotation arrow|380]]
>
>*The pentagon in the complex plane. Its vertices are on the unit circle, with the main vertex at $1$, and $R_{360^\circ/n}$ turns them 72° counterclockwise.*
>
> Now we define $S: \mathbb{C} \rightarrow \mathbb{C}$ such that, for all $z \in \mathbb{C}$, $S(z)=\overline{z}$, the conjugate of $z$. For a vertex $z=e^{i\theta}$, this gives $S(z)=e^{-i\theta}$. This corresponds to a reflection across the axis formed by the main vertex and the origin, that is, the horizontal axis, because $e^{-i\theta}=\cos(-\theta)+i\,\sin(-\theta)=\cos(\theta)-i\,\sin(\theta)$. Since the imaginary part changes sign, we are reflecting across the real axis. With these two functions:
>
>1. Let $Q(m): ({R_{360^\circ/n}})^m(z)=z·e^{2\pi im/n}$. $Q(1): R_{360^\circ/n}(z)=z·e^{2\pi i/n}$, which is the definition, so $Q(1)$ is true. Let $Q(m)$ be true. Then $({R_{360^\circ/n}})^m(z)=z·e^{2\pi im/n}$. Composing both sides with $R_{360^\circ/n}$, we get $({R_{360^\circ/n}})^{m+1}(z)=R_{360^\circ/n}(z·e^{2\pi im/n})=z·e^{2\pi im/n}·e^{2\pi i/n}=z·e^{2\pi i(m+1)/n}$, which is precisely $Q(m+1)$. Since $Q(1)$ is true and $Q(m) \implies Q(m+1)$, by induction, for all $m\in \mathbb{N}$, $({R_{360^\circ/n}})^m(z)=z·e^{2\pi im/n}$. With this identity, we have $({R_{360^\circ/n}})^n(z)=z·e^{2\pi in/n}=z·e^{2\pi i}=z$. So $({R_{360^\circ/n}})^n$ keeps each vertex fixed, and hence $({R_{360^\circ/n}})^n=e_N$.
>
>2. $S^2(z)=S \circ S(z)$. Let $z=e^{i\theta}$. Then $S(z)=e^{-i\theta}=e^{i(-\theta)}$. Since $S(z)$ has the form $e^{i\alpha}$ with $\alpha=-\theta$, $S \circ S(z)=e^{-i\alpha}=e^{-i(-\theta)}=e^{i\theta}=z$. Since $S^2$ keeps each vertex fixed, $S^2=e_N$.
>
>3. $SR_{360^\circ/n}S(z)=S \circ R_{360^\circ/n} \circ S(z)$. Let $z=e^{i\theta}$. Then $S \circ R_{360^\circ/n} \circ S(z) = S \circ R_{360^\circ/n}(e^{-i\theta})=S(e^{-i\theta}·e^{2\pi i/n})=S(e^{i((2\pi /n)-\theta)})=e^{-i((2\pi /n)-\theta)}=e^{i(\theta-2\pi /n)}=z·e^{-i2\pi /n}$. To check that it is the inverse, we can compose with $R_{360^\circ/n}$. $SR_{360^\circ/n}S \circ R_{360^\circ/n}(z)=SR_{360^\circ/n}S(e^{i\theta}·e^{2\pi i/n})= SR_{360^\circ/n} S(e^{i((2\pi /n)+\theta)})=e^{i((2\pi /n)+\theta)}·e^{-i2\pi /n}=e^{i((2\pi /n)+\theta -(2\pi /n))}=e^{i\theta}=z$. So $(SR_{360^\circ/n}S) R_{360^\circ/n}=e_N$, and therefore $SR_{360^\circ/n}S=(R_{360^\circ/n})^{-1}$.
>
> With this, we get $({R_{360^\circ/n}})^n=e_N$, $S^2=e_N$ and $SR_{360^\circ/n}S=(R_{360^\circ/n})^{-1}$.

## Why it is a group

Now comes the most important part: proving that, starting from the relations $r^n=e$, $s^2=e$ and $srs=r^{-1}$, the set $D_n$ is a group.

>[!teorema] Theorem
> Let $D_n=\{e,r,r^2,\dots,r^{n-1},s,sr,sr^2,\dots,sr^{n-1}\}$ be such that:
> 1. $\circ$ is an associative operation on $D_n$, which we also denote by juxtaposition.
> 2. For all $a\in D_n$, $ea=a$.
> 3. $r^n=e$, $s^2=e$ and $srs=r^{n-1}$.
>
> Then $(D_n,\circ)$ is a group.

>[!demostracion] Proof
> Let $D_n=\{e,r,r^2,\dots,r^{n-1},s,sr,sr^2,\dots,sr^{n-1}\}$ with $r^n=e$, $s^2=e$, $srs=r^{n-1}$. We want to show that the four group axioms hold. We leave closure for the end because it uses a property that we will prove while studying the inverse. For the purposes of this proof, $x\in [0,n-1]$ means that $x$ is an integer between $0$ and $n-1$.
> 
> 1. By hypothesis, the operation $\circ$ is associative. Therefore the associativity axiom holds in $(D_n,\circ)$.
> 2. For the identity, by hypothesis $e$ is the identity. Therefore the identity axiom holds in $(D_n,\circ)$.
> 3. For the inverse, since every element of $D_n$ can be written as $r^k$ or $sr^k$ with $k \in [0,n-1]$, we can split the problem into two cases:
>
> 3.1. Let $k \in [0,n-1]$. Consider $r^k$. Since $k \in [0,n-1]$, $n-k \in [1,n]$. Since $r^n=e=r^0$, $r^{n-k}$ can be written as $r^w$ with $w \in [0,n-1]$, so $r^{n-k} \in D_n$. Moreover, $r^{n-k}r^k=r^n=e$. Therefore $(r^k)^{-1}=r^{n-k} \in D_n$.
>
> Before the next case, we will prove a property that will be useful in a moment. By the previous case, $r^{-1}=r^{n-1}$, and in general we write $r^{-t}=(r^t)^{-1}=r^{n-t}$. Now, since $srs=r^{n-1}=r^{-1}$, multiplying both sides by $s$ on the left and on the right, $s^2rs^2=sr^{-1}s$, and therefore $r=sr^{-1}s$. Let $P(t):r^t=sr^{-t}s$. $P(0): r^0=sr^{0}s$, so $e=ss$, and $P(0)$ is true. Now let $P(x)$ be true for some $x \in [0,n-2]$. Then: $r^x=sr^{-x}s$. Multiplying on the left by $r$ on the left-hand side and by $sr^{-1}s$ on the right-hand side, which is valid because they are equal: $rr^x=sr^{-1}ssr^{-x}s$, so $r^{x+1}=sr^{-1}r^{-x}s$. Since $r^{-1}r^{-x}=r^{n-1}r^{n-x}=r^nr^{n-(x+1)}=r^{-(x+1)}$, we get $r^{x+1}=sr^{-(x+1)}s$. So $P(x) \implies P(x+1)$. Since $x+1$ runs through $[1,n-1]$, by induction, for all $t\in [0,n-1]$ we have $r^t=sr^{-t}s$.
>
> 3.2. Let $k \in [0,n-1]$. Consider $(sr^k)(sr^k)=(sr^ks)r^k$. By the previous point, $r^k=sr^{-k}s$. Multiplying by $s$ on the left and on the right, we quickly get $sr^ks=r^{-k}$. Substituting: $(sr^ks)r^k=r^{-k}r^k=e$. So $(sr^k)(sr^k)=e$, and therefore $(sr^k)^{-1}=sr^k$.
>
> Since these two cases cover all the elements of $D_n$, we have shown that every element of $D_n$ has an inverse. Therefore the inverse axiom holds in $(D_n,\circ)$.
>
> 4. For closure, we want to show that the operation applied to any two elements of $D_n$ gives an element of $D_n$. Since every element of $D_n$ can be written as $r^k$ or $sr^k$ with $0\leq k \leq n-1$, we can split the problem into cases:
>
> 4.1. Let $p,q \in [0,n-1]$. Then $r^p \circ r^q=r^{p+q}$. Let $p+q=kn+c$, with $k \in \mathbb{Z}$ and $c \in [0,n-1]$. Then: $r^{p+q}=r^{kn+c}=r^{kn}·r^c=(r^n)^k·r^c$. Since $r^n=e$, substituting: $(r^n)^k·r^c=(e)^k·r^c=r^c$. Since $c \in [0,n-1]$, $r^c \in D_n$. Therefore $r^p \circ r^q \in D_n$.
>
> 4.2. Let $p,q \in [0,n-1]$. Consider $r^p \circ sr^q$. As shown earlier, for all $t\in [0,n-1]$ we have $r^t=sr^{-t}s$, and in particular for $p$. So $r^p=sr^{-p}s$. Substituting into $r^p \circ sr^q$, we get $sr^{-p}ssr^q=sr^{-p}r^q=sr^{q-p}$. Let $q-p=kn+c$, with $k \in \mathbb{Z}$ and $c \in [0,n-1]$. Then $sr^{q-p}=sr^{kn+c}=s(r^n)^kr^c=sr^c$. Since $c \in [0,n-1]$, $sr^c \in D_n$. Therefore $r^p\circ sr^q \in D_n$.
>
> 4.3. Let $p,q \in [0,n-1]$. Consider $sr^p \circ r^q$. We know that for all $t\in [0,n-1]$ we have $r^t=sr^{-t}s$, and in particular for $p$. So $r^p=sr^{-p}s$. Substituting into $sr^p \circ r^q$, we get $ssr^{-p}sr^q=r^{-p}sr^q$. Let $-p=kn+c$, with $k \in \mathbb{Z}$ and $c \in [0,n-1]$. Then: $r^{-p}sr^q=r^{kn+c}sr^q=(r^n)^kr^csr^q=r^csr^q$. Since $c,q \in [0,n-1]$, the previous case showed $r^c\circ sr^q \in D_n$. Therefore $sr^p \circ r^q \in D_n$.
>
> 4.4. Let $p,q \in [0,n-1]$. Consider $sr^p \circ sr^q$. We know that for all $t\in [0,n-1]$ we have $r^t=sr^{-t}s$, and in particular for $p$. So $r^p=sr^{-p}s$. Substituting into $sr^p \circ sr^q$, we get $ssr^{-p}ssr^q=r^{-p}r^q$. Let $-p=kn+c$, with $k \in \mathbb{Z}$ and $c \in [0,n-1]$. Then: $r^{-p}r^q=r^{kn+c}r^q=(r^n)^kr^cr^q=r^cr^q$. Since $c,q \in [0,n-1]$, the first case showed $r^c\circ r^q \in D_n$. Therefore $sr^p \circ sr^q \in D_n$.
>
> Since we have covered every case of operating on two elements of the set, closure in $(D_n,\circ)$ is proved. Having checked the four axioms, $(D_n,\circ)$ is a group.

## Consequences

This theorem allowed us to conclude several results about the dihedral group:

- $r^k=sr^{-k}s$
- $r^{-k}=sr^ks$
- $(r^k)^{-1}=r^{n-k}$
- $(sr^k)^{-1}=sr^k$

It also gives us some deeper results. Since the proof was done abstractly, without resorting to the geometric properties of $r$ and $s$, the three fundamental properties $r^n=e$, $s^2=e$ and $srs=r^{n-1}$ are enough for $D_n$ to be a group. In particular, any combination of rotations and reflections always results in a rotation or a reflection, and the symmetries of a regular polygon obey the laws of group theory, so we can use all the properties we saw in earlier chapters. To keep practicing, here is an exercise about this group.

## Exercise

>[!ejercicio] Exercise
> Consider $(D_n,\circ)$ with $n$ even and greater than $2$. Show that for all $a\in D_n$ we have $ar^{n/2}=r^{n/2}a$. That is, $r^{n/2}$ commutes with every element of $D_n$.
>>[!demostracion]- Solution
>> Consider $(D_n,\circ)$ with $n$ even and greater than $2$. Since $r^{n/2}r^{n/2}=r^n=e$, $(r^{n/2})^{-1}=r^{n/2}$. Let $a \in D_n$. We can split into two cases according to the form of $a$:
>>
>> 1. Let $a=r^t$ with $t \in [0,n-1]$. Then $ar^{n/2}=r^tr^{n/2} =r^{t+n/2} =r^{n/2+t}=r^{n/2}r^t=r^{n/2}a$. Therefore $ar^{n/2}=r^{n/2}a$.
>>
>> 2. Let $a=sr^t$ with $t \in [0,n-1]$. Then $ar^{n/2}=sr^tr^{n/2}=sr^{n/2+t}=sr^{n/2}r^t$. We know that $sr^ks=r^{-k}$. Multiplying both sides by $s$ on the right, we get $sr^ks^2 =r^{-k}s$, which is equivalent to $sr^k=(r^{k})^{-1}s$. With $k=n/2$, we get $sr^{n/2}=(r^{n/2})^{-1}s$, and therefore $sr^{n/2}=r^{n/2}s$. Substituting, $sr^{n/2}r^t=r^{n/2}sr^t$. Since $a=sr^t$, we get $ar^{n/2}=r^{n/2}a$.
>>
>> Since all cases have been covered, for all $a\in D_n$ we have $ar^{n/2}=r^{n/2}a$. Therefore $r^{n/2}$ commutes with every element of $D_n$.
