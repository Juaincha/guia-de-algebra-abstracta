---
description: "Group actions, which formalize the idea of a group moving the elements of a set, with orbits, stabilizers and the orbit-stabilizer theorem."
---
The first groups we saw, like [[Dihedral Group|the dihedral group]] and [[Symmetric Group|the symmetric group]], came from moving things around: the vertices of a polygon or the elements of a set. A group action is the general definition of that idea. It lets us study a set using a group, and also the other way around, study a group by seeing how it moves a set. Throughout the article, $(G,·)$ is a group with identity $e$ and $X$ is a nonempty set.

## Group actions

>[!definicion] Definition
> An **action** of $G$ on $X$ is a function $G \times X \to X$, which we write $(g,x) \mapsto g \star x$, such that:
> 1. For all $x \in X$, $e \star x=x$.
> 2. For all $a,b \in G$ and $x \in X$, $(a·b) \star x=a \star (b \star x)$.
>
> We then say that $G$ **acts** on $X$.

The first condition says that the identity moves nothing, and the second that moving by $b$ and then by $a$ is the same as moving by $a·b$, just as with composition of symmetries.

**Examples.**
- $S_n$ acts on $\{1,2,\dots,n\}$ by $\sigma \star i=\sigma(i)$. The first condition holds because $\mathrm{id}(i)=i$, and the second because $(\tau \circ \sigma)(i)=\tau(\sigma(i))$.
- $D_n$ acts on the vertices of the $n$-gon: $g \star x$ is the vertex to which the symmetry $g$ takes the vertex $x$. It also acts on the sides of the polygon, on its diagonals or on the points of the plane.
- Every group acts on itself **by left multiplication**, with $X=G$ and $a \star x=a·x$. The two conditions are $e·x=x$ and associativity.
- Every group acts on itself **by conjugation**, with $X=G$ and $a \star x=a·x·a^{-1}$. We have $e·x·e^{-1}=x$ and $(a·b)·x·(a·b)^{-1}=a·(b·x·b^{-1})·a^{-1}$, because $(a·b)^{-1}=b^{-1}·a^{-1}$.

Not every reasonable formula is an action. If we define $a \star x=x·a$, multiplying on the right, the first condition holds, but the second asks that $(a·b) \star x=x·a·b$ be equal to $a \star (b \star x)=a \star (x·b)=x·b·a$, and in a group that is not abelian this can fail. For example, in $D_3$, with $a=r$, $b=s$ and $x=e$, the first side is $rs$ and the second is $sr=r^2s$. The problem is that, when multiplying on the right, the last element to act ends up on the right, the opposite of what the second condition asks. It is fixed with $a \star x=x·a^{-1}$, which is an action, because $(a·b) \star x=x·(a·b)^{-1}=x·b^{-1}·a^{-1}=a \star (x·b^{-1})=a \star (b \star x)$.

An action is the same thing as a homomorphism from $G$ to the permutation group of $X$ that we saw in [[Cayley's Theorem]].

>[!general] An action is a homomorphism to $S_X$
>>[!teorema] Theorem
>> Let $\star$ be an action of $G$ on $X$. For each $a \in G$, let $\rho_a: X \to X$ be defined by $\rho_a(x)=a \star x$. Then $\rho_a \in S_X$, and the function $\rho: G \to S_X$ defined by $\rho(a)=\rho_a$ is a homomorphism.
>
>>[!demostracion] Proof
>> Let $a,b \in G$. For all $x \in X$, by the second condition, $\rho_{a·b}(x)=(a·b) \star x=a \star (b \star x)=\rho_a(\rho_b(x))$. So $\rho_{a·b}=\rho_a \circ \rho_b$. By the first condition, $\rho_e(x)=e \star x=x$, so $\rho_e=\mathrm{id}$. Then $\rho_{a^{-1}} \circ \rho_a=\rho_{a^{-1}·a}=\rho_e=\mathrm{id}$, and likewise $\rho_a \circ \rho_{a^{-1}}=\mathrm{id}$. So $\rho_a$ has inverse function $\rho_{a^{-1}}$, which means it is bijective and $\rho_a \in S_X$. Therefore $\rho$ is well defined, and since $\rho_{a·b}=\rho_a \circ \rho_b$, it is a homomorphism.

For example, for the action of $G$ on itself by left multiplication, $\rho_a$ is the function $L_a(x)=a·x$, and $\rho$ is exactly the homomorphism $\lambda$ from the proof of [[Cayley's Theorem]]. There we saw that it is injective because $a \star e=a$, so Cayley's theorem says that this action loses no information about $G$.

## Orbits and stabilizers

>[!definicion] Definition
> Let $\star$ be an action of $G$ on $X$ and let $x \in X$.
> 1. The **orbit** of $x$ is the set of places to which $x$ can be moved: $G \star x=\{g \star x \mid g \in G\}$.
> 2. The **stabilizer** of $x$ is the set of elements that don't move $x$: $G_x=\{g \in G \mid g \star x=x\}$.

The orbit is a subset of $X$, while the stabilizer is a subset of $G$. Let's first see that the orbits divide $X$ into parts.

>[!general] The orbits form a partition
>>[!teorema] Theorem
>> Let $\sim$ be the relation on $X$ defined by $x \sim y$ if there exists $g \in G$ with $y=g \star x$. Then $\sim$ is an equivalence relation, and the equivalence class of $x$ is its orbit $G \star x$.
>
>>[!demostracion] Proof
>> Let $x,y,z \in X$.
>> 1. **Reflexive**: $x=e \star x$, so $x \sim x$.
>> 2. **Symmetric**: if $y=g \star x$, applying $g^{-1}$ to both sides, $g^{-1} \star y=g^{-1} \star (g \star x)=(g^{-1}·g) \star x=e \star x=x$. So $y \sim x$.
>> 3. **Transitive**: if $y=g \star x$ and $z=h \star y$, then $z=h \star (g \star x)=(h·g) \star x$. So $x \sim z$.
>>
>> Therefore $\sim$ is an equivalence relation. The class of $x$ is the set of $y$ with $x \sim y$, that is, of the $y=g \star x$ with $g \in G$, which is $G \star x$.

As we saw in [[Partitions]], the equivalence classes form a partition, so each element of $X$ lies in exactly one orbit.

>[!general] The stabilizer is a subgroup
>>[!teorema] Theorem
>> For all $x \in X$, $G_x \leq G$.
>
>>[!demostracion] Proof
>> Since $e \star x=x$, $e \in G_x$, so $G_x$ is nonempty. Let $a,b \in G_x$. Since $b \star x=x$, by the symmetry in the previous theorem, $b^{-1} \star x=x$. Then $(a·b^{-1}) \star x=a \star (b^{-1} \star x)=a \star x=x$, so $a·b^{-1} \in G_x$. By the **one-step test** from [[Subgroups]], $G_x \leq G$.

## The orbit-stabilizer theorem

In a square, no vertex is special: the rotations take any vertex to any other. The same happens with the midpoints of the sides. The orbits and stabilizers of these points can be read off the figure.

![[acciones-orbitas-cuadrado.svg|A square resting on a corner with the vertices A, B, C and D in turquoise, the midpoints of the sides in orange and a dotted vertical axis through A and C|360]]

*$D_4$ acting on the square. The four turquoise vertices form one orbit, and the four orange midpoints form another. The only element other than the identity that fixes $A$ is the reflection $s_A$ across the dotted axis.*

In $D_4$, which has $8$ elements, the orbit of $A$ is the $4$ vertices, and its stabilizer is $\{e,s_A\}$, with $2$ elements. The orbit of the midpoint of $AB$ is the $4$ midpoints, and its stabilizer is $\{e,s_{AB}\}$, where $s_{AB}$ is the reflection across the axis through the midpoints of $AB$ and of $CD$. The orbit of the center of the square is just the center, and its stabilizer is all of $D_4$. In all three cases we have $8=4·2=4·2=1·8$. This is no coincidence.

>[!general] Orbit-Stabilizer Theorem
>>[!teorema] Theorem
>> Let $\star$ be an action of $G$ on $X$ and let $x \in X$. Then the function $f$ from the left cosets of $G_x$ to the orbit $G \star x$, defined by $f(gG_x)=g \star x$, is a bijection. In particular, if $G$ is finite, $|G \star x|=[G:G_x]$ and $|G|=|G \star x|·|G_x|$.
>
>>[!demostracion] Proof
>> Let $g,h \in G$. We have:
>>
>> $$
>> g \star x=h \star x \iff g^{-1} \star (h \star x)=x \iff (g^{-1}·h) \star x=x \iff g^{-1}·h \in G_x,
>> $$
>> where in the first equivalence we applied $g^{-1}$ to both sides in one direction and $g$ in the other. By the theorem that **cosets are equivalence classes** from [[Cosets and Lagrange's Theorem]], $g^{-1}·h \in G_x$ if and only if $gG_x=hG_x$. So $g \star x=h \star x \iff gG_x=hG_x$.
>>
>> The direction $\Leftarrow$ says that $f$ is **well defined**, because $f(gG_x)$ does not depend on the representative. The direction $\Rightarrow$ says that $f$ is **injective**. Moreover, every element of $G \star x$ has the form $g \star x=f(gG_x)$, so $f$ is **surjective**. Therefore $f$ is a bijection.
>>
>> If $G$ is finite, the number of cosets of $G_x$ equals the number of elements of the orbit, that is, $[G:G_x]=|G \star x|$. By **Lagrange's theorem**, $[G:G_x]=\frac{|G|}{|G_x|}$. Therefore $|G|=|G \star x|·|G_x|$.

The proof has the same shape as that of the [[First Isomorphism Theorem]]: an equivalence is used in one direction to see that the function is well defined and in the other to see that it is injective.

>[!general] The size of an orbit divides the order of the group
>>[!teorema] Theorem
>> If $G$ is finite, for all $x \in X$, $|G \star x|$ divides $|G|$.
>
>>[!demostracion] Proof
>> By the **orbit-stabilizer theorem**, $|G|=|G \star x|·|G_x|$, and $|G_x|$ is a positive integer. Therefore $|G \star x|$ divides $|G|$.

## Counting symmetries

The theorem is also useful for counting how many symmetries a figure has without having to find them all. It is enough to know how many places a point can occupy and how many symmetries leave it fixed.

**The rotations of the tetrahedron.** Let $G$ be the rotation group of a regular tetrahedron, like the one on the [[Group Theory/index|section's home page]], acting on its vertices. By rotating, any vertex can be taken to any other, so the orbit of a vertex $v$ has $4$ elements. The rotations that fix $v$ are those that turn around the axis through $v$ and the center of the opposite face: the ones by $0°$, $120°$ and $240°$. So $|G_v|=3$ and $|G|=4·3=12$. We get the same by acting on the $6$ edges: the stabilizer of an edge has $2$ elements, the rotation that moves nothing and the one by $180°$ around the axis joining its midpoint with that of the opposite edge, and $12=6·2$. In [[Sign of a Permutation and the Alternating Group]] we saw that this group is $A_4$.

**The rotations of the cube.** Let $G$ be the rotation group of a cube, acting on its $6$ faces. Every face can be taken to any other by rotating, so the orbit of a face has $6$ elements. The rotations that fix a face are the turns by $0°$, $90°$, $180°$ and $270°$ around the axis perpendicular to it. So the cube has $6·4=24$ rotations.

In [[Burnside's Lemma]] we will use the theorem to count orbits, such as how many different necklaces can be made. In [[Class Equation and Center of a Group]] we will study the action by conjugation in detail, and in [[Sylow Theorems]] we will use actions to prove results about the group itself.

## Exercises

>[!ejercicio] Exercise
> Consider the action of $D_3$ on itself by conjugation, $a \star x=a·x·a^{-1}$. Find the orbit and the stabilizer of $r$ and of $s$, and check the orbit-stabilizer theorem.
>>[!demostracion]- Solution
>> We will use that $s·r^k·s=r^{-k}$, which we saw in [[Dihedral Group]], and that $r^3=s^2=e$. For $r$: conjugating by a rotation doesn't change $r$, because rotations commute with each other. Conjugating by a reflection $r^ks$ gives $r^ks·r·(r^ks)^{-1}=r^k·(s·r·s)·r^{-k}=r^k·r^{-1}·r^{-k}=r^{-1}=r^2$, using that $(r^ks)^{-1}=s^{-1}·r^{-k}=s·r^{-k}$. So the orbit of $r$ is $\{r,r^2\}$ and its stabilizer is $\{e,r,r^2\}$, and $6=2·3$.
>>
>> For $s$: conjugating by $r^k$ gives $r^k·s·r^{-k}=r^k·r^k·s=r^{2k}s$, using that $s·r^{-k}=r^k·s$. With $k=0,1,2$ we get $s$, $r^2s$ and $r^4s=rs$. Conjugating by a reflection gives nothing new, because conjugating by $r^ks$ is the same as conjugating first by $s$, which fixes $s$, and then by $r^k$. So the orbit of $s$ is $\{s,rs,r^2s\}$ and its stabilizer is $\{e,s\}$, and $6=3·2$.

>[!ejercicio] Exercise
> Let $\star$ be an action of $G$ on $X$, and let $x \in X$ and $g \in G$. Show that $G_{g \star x}=g·G_x·g^{-1}$, that is, that the stabilizers of two points in the same orbit are conjugate.
>>[!demostracion]- Solution
>> Let $y=g \star x$. Let $h \in G_x$. Then $(g·h·g^{-1}) \star y=g \star (h \star (g^{-1} \star (g \star x)))=g \star (h \star x)=g \star x=y$, so $g·h·g^{-1} \in G_y$. So $g·G_x·g^{-1} \subseteq G_y$.
>>
>> Now let $k \in G_y$. Since $x=g^{-1} \star y$, by the same argument with $g^{-1}$ instead of $g$ and the roles of $x$ and $y$ swapped, $g^{-1}·k·g \in G_x$. So $k=g·(g^{-1}·k·g)·g^{-1} \in g·G_x·g^{-1}$, and hence $G_y \subseteq g·G_x·g^{-1}$. Therefore $G_{g \star x}=g·G_x·g^{-1}$.

>[!ejercicio] Exercise
> Let $G$ be a finite group acting on a set $X$ with $|X|=7$, and suppose that $|G|=15$. Show that there exists an $x \in X$ that no element of $G$ moves.
>>[!demostracion]- Solution
>> Since **the size of an orbit divides the order of the group**, each orbit has $1$, $3$, $5$ or $15$ elements. Since $|X|=7$, none has $15$. Since **the orbits form a partition**, $7$ is the sum of the sizes of the orbits. If no orbit had $1$ element, $7$ would be a sum of threes and fives, but $3$, $5$, $6$, $8$, $9$, $10$, $\dots$ never give $7$: with only threes we get multiples of $3$, with one five we get $5$ plus a multiple of $3$, which doesn't give $7$ because $2$ is not a multiple of $3$, and with two or more fives we go past $7$. So there is an orbit $\{x\}$ with one element. Therefore $g \star x=x$ for all $g \in G$.
