---
description: "The product and the coproduct in a category, defined by universal properties, with the Cartesian product, the direct product of groups and the direct sum of modules, and the proof that an object defined by a universal property is unique up to isomorphism."
---
The Cartesian product of sets, the direct product of groups and the direct sum of modules are built in the same way: with ordered pairs. Category theory explains why. All three are the **product** in their category, which is defined without looking at elements, only by how it relates to the other arrows. This kind of definition, by a **universal property**, is the central tool of the theory.

## The product

>[!definicion] Definition
> Let $A$ and $B$ be objects of a category. A **product** of $A$ and $B$ is an object $P$ with two arrows $p_A: P \to A$ and $p_B: P \to B$, called **projections**, such that for every object $X$ and every pair of arrows $f: X \to A$, $g: X \to B$, there exists a **unique** arrow $h: X \to P$ with $p_A \circ h=f$ and $p_B \circ h=g$.

The definition reads like this: $P$ is an object that "contains" information about $A$ and $B$, because it has arrows to both, and it does so in the most economical way possible, because any other $X$ with arrows to $A$ and $B$ manages by going through $P$, in only one way. For example, in sets, if $f$ assigns to each student their major and $g$ their year of admission, the function $h$ assigns to them the pair (major, year), and from that pair we recover $f$ and $g$ by projecting.

![[categorias-producto.svg|A diagram with X at the top, P in the center and A and B at the bottom on either side; arrows f from X to A and g from X to B, the dashed arrow h from X to P, and the projections from P to A and to B|380]]

*The universal property of the product: every pair $f,g$ goes through $P$ in a unique way.*

**In sets.** The Cartesian product $A \times B$ with the projections $(a,b) \mapsto a$ and $(a,b) \mapsto b$ is a product in $\mathbf{Set}$: given $f$ and $g$, the function $h(x)=(f(x),g(x))$ satisfies the equations, and it is the only one, because the two coordinates of $h(x)$ are forced to be $f(x)$ and $g(x)$.

**In groups.** The direct product $G \times H$ from [[Direct Product of Groups]] is a product in $\mathbf{Grp}$: the projections are homomorphisms, and if $f$ and $g$ are homomorphisms, so is $h(x)=(f(x),g(x))$, because $h(xy)=(f(x)f(y),g(x)g(y))=h(x)h(y)$. Uniqueness is the same as in sets.

**In an ordered set.** An arrow $h: X \to P$ exists if $X \leq P$, and it is unique when it exists. So $P$ is a product of $a$ and $b$ if $P \leq a$, $P \leq b$, and every $x$ with $x \leq a$ and $x \leq b$ satisfies $x \leq P$: the product is the **infimum**. For example, in the positive integers ordered by divisibility, the product of $a$ and $b$ is $\gcd(a,b)$.

**An object with arrows to $A$ and $B$ that is not the product.** In $\mathbf{Ab}$, let $p_1=p_2: \mathbb{Z}_4 \to \mathbb{Z}_2$ be reduction modulo $2$. Is $(\mathbb{Z}_4,p_1,p_2)$ a product of $\mathbb{Z}_2$ and $\mathbb{Z}_2$? Take $X=\mathbb{Z}_2$, with $f=\mathrm{id}$ and $g=0$. An $h: \mathbb{Z}_2 \to \mathbb{Z}_4$ with $p_1 \circ h=f$ and $p_2 \circ h=g$ would have to send $1$ to an element that is both $1$ and $0$ modulo $2$, which is impossible. Having arrows to $A$ and $B$ is not enough: what defines the product is that **every** pair $f,g$ goes through it, and here $p_1$ and $p_2$ are equal, so only the pairs with $f=g$ go through.

**It does not always exist.** In the category of fields with field homomorphisms, $\mathbb{Q}$ and $\mathbb{Z}_2$ have no product: a product $P$ would have arrows to $\mathbb{Q}$ and to $\mathbb{Z}_2$, but a field homomorphism respects the characteristic, by [[Characteristic and Prime Field]], so no field has arrows to both. The definition says what property the product has **if it exists**; in each category it has to be constructed.

## Uniqueness

>[!general] Uniqueness of the product
>>[!teorema] Theorem
>> If $(P,p_A,p_B)$ and $(Q,q_A,q_B)$ are products of $A$ and $B$, there exists a unique isomorphism $\varphi: Q \to P$ with $p_A \circ \varphi=q_A$ and $p_B \circ \varphi=q_B$.
>
>>[!demostracion] Proof
>> By the universal property of $P$ applied to $q_A,q_B$, there exists a unique $\varphi: Q \to P$ with $p_A \circ \varphi=q_A$ and $p_B \circ \varphi=q_B$. In the same way, there exists $\psi: P \to Q$ with $q_A \circ \psi=p_A$ and $q_B \circ \psi=p_B$. Then $\varphi \circ \psi: P \to P$ satisfies $p_A \circ (\varphi \circ \psi)=q_A \circ \psi=p_A$, and the same with $p_B$. But $\mathrm{id}_P$ also satisfies these equations, and by the **uniqueness** in the universal property of $P$, applied to $p_A,p_B$, we get $\varphi \circ \psi=\mathrm{id}_P$. In the same way, $\psi \circ \varphi=\mathrm{id}_Q$.

That is why we speak of **the** product and write $A \times B$: any construction that satisfies the property will do, and all of them are isomorphic in a unique compatible way.

## The coproduct

Reversing all the arrows gives the dual notion.

>[!definicion] Definition
> A **coproduct** of $A$ and $B$ is an object $C$ with arrows $i_A: A \to C$ and $i_B: B \to C$, called **inclusions**, such that for every $X$ and every pair $f: A \to X$, $g: B \to X$, there exists a unique $h: C \to X$ with $h \circ i_A=f$ and $h \circ i_B=g$.

The proof of the **uniqueness of the product**, with the arrows reversed, proves that the coproduct is also unique up to a unique isomorphism.

**In sets.** The coproduct is the **disjoint union**: the set $A \sqcup B=(\{1\} \times A) \cup (\{2\} \times B)$, which contains a copy of each without mixing them, and $h$ is $f$ on the copy of $A$ and $g$ on the copy of $B$.

**In modules.** In $R\text{-}\mathbf{Mod}$, the direct sum $M \oplus N$ from [[Direct Sums and Free Modules]] is both a product and a coproduct. As a coproduct, with $i_M(m)=(m,0)$ and $i_N(n)=(0,n)$: given $f: M \to X$ and $g: N \to X$, the only option is $h(m,n)=h(m,0)+h(0,n)=f(m)+g(n)$, and it is a homomorphism. Here we use that the addition of $X$ is commutative.

**In groups.** In $\mathbf{Grp}$, $G \times H$ is not the coproduct: if $f: G \to X$ and $g: H \to X$, the formula $h(a,b)=f(a)g(b)$ is not a homomorphism when the images of $f$ and $g$ do not commute. The coproduct of groups exists, but it is a different, bigger group: the **free product**, whose elements are the words that alternate elements of $G$ and of $H$.

## Exercises

>[!ejercicio] Exercise
> In the positive integers ordered by divisibility, what is the coproduct of $a$ and $b$?
>>[!demostracion]- Solution
>> Reversing the reasoning for the product, the coproduct is a $C$ with $a \mid C$ and $b \mid C$ such that every $x$ with $a \mid x$ and $b \mid x$ satisfies $C \mid x$. That is $\operatorname{lcm}(a,b)$.

>[!ejercicio] Exercise
> Prove that $\mathbb{Z}_6$, with the inclusions $i_1(a)=3a$ from $\mathbb{Z}_2$ and $i_2(b)=2b$ from $\mathbb{Z}_3$, is a coproduct of $\mathbb{Z}_2$ and $\mathbb{Z}_3$ in $\mathbf{Ab}$, and deduce that $\mathbb{Z}_6 \cong \mathbb{Z}_2 \oplus \mathbb{Z}_3$.
>>[!demostracion]- Solution
>> The inclusions are well defined because $3·2$ and $2·3$ are multiples of $6$. Given homomorphisms $f: \mathbb{Z}_2 \to X$ and $g: \mathbb{Z}_3 \to X$, let $h(c)=f(c)+g(2c)$, where $f(c)$ uses the class of $c$ modulo $2$ and $g(2c)$ the class of $2c$ modulo $3$, which depend only on $c$ modulo $6$. It is a homomorphism, and $h(3a)=f(3a)+g(6a)=f(a)$, $h(2b)=f(2b)+g(4b)=g(b)$. It is the only one: every $c$ is $3a+2b$ for some $a,b$, because $3·1+2·1=5$ generates $\mathbb{Z}_6$, so $h$ is determined by $f$ and $g$. Since $\mathbb{Z}_2 \oplus \mathbb{Z}_3$ is also a coproduct, by the **uniqueness of the product** with the arrows reversed, they are isomorphic.

>[!ejercicio] Exercise
> Prove that in $\mathbf{Set}$, the one-element set $\{\ast\}$ has the property that from every set $X$ there is a unique function $X \to \{\ast\}$, and that the empty set has the property that there is a unique function $\emptyset \to X$.
>>[!demostracion]- Solution
>> A function $X \to \{\ast\}$ has to send everything to $\ast$, so there is exactly one. A function $\emptyset \to X$ does not have to assign anything, and the empty function is the only one. These are the **final object** and the **initial object** of $\mathbf{Set}$, which are the product and the coproduct of an empty family of objects.
