---
description: "Limits and colimits, which bring together in a single definition the product, the terminal object, the equalizer, the pullback and their duals: the coproduct, the coequalizer and the pushout, with their descriptions in sets, groups and modules, and kernels and cokernels as special cases."
---
In [[Products and Coproducts]] we saw two constructions defined by a universal property. There are many more with the same shape: the kernel of a homomorphism, the set where two functions agree, the fibered product of two functions with the same target. All of them are cases of a single idea, the **limit** of a diagram, and their versions with the arrows reversed are the **colimits**.

## Diagrams and cones

A **diagram** in a category $\mathcal{C}$ is a collection of objects and of arrows between them, like two objects $A,B$ with no arrows, or two arrows $f,g: A \to B$, or two arrows $f: A \to C$ and $g: B \to C$ with the same target.

>[!definicion] Definition
> A **cone** over a diagram is an object $X$ with an arrow $x_D: X \to D$ to each object $D$ of the diagram, such that for each arrow $d: D \to D'$ of the diagram, $d \circ x_D=x_{D'}$. A **limit** of the diagram is a cone $(L,\ell_D)$ such that, for every cone $(X,x_D)$, there exists a **unique** arrow $h: X \to L$ with $\ell_D \circ h=x_D$ for all $D$.

That is, the limit is the "biggest" cone: all other cones go through it in a unique way. With the same proof as the **uniqueness of the product**, two limits of the same diagram are isomorphic by a unique isomorphism compatible with the arrows.

## Examples of limits

**The product.** For the diagram of two objects $A$ and $B$ with no arrows, a cone is an object with arrows to $A$ and to $B$, and the limit is the [[Products and Coproducts|product]].

**The terminal object.** For the empty diagram, a cone is simply an object, and the limit is an object $T$ with a unique arrow $X \to T$ from each $X$. In $\mathbf{Set}$ it is a one-element set, and in $\mathbf{Grp}$ it is the trivial group.

**The equalizer.** For two arrows $f,g: A \to B$, a cone is an arrow $x: X \to A$ with $f \circ x=g \circ x$. In $\mathbf{Set}$, the limit is the subset $E=\{a \in A \mid f(a)=g(a)\}$ with the inclusion: a function $x$ with $f \circ x=g \circ x$ has its image inside $E$, and the only way to see it as a function into $E$ is the same $x$. In $\mathbf{Grp}$ and in modules, $E$ is moreover a subgroup or a submodule.

**The kernel.** In groups or modules, the equalizer of $f: A \to B$ and the homomorphism $0$ is $\{a \mid f(a)=0\}=\ker f$. So the kernel is a limit.

**The pullback.** For two arrows $f: A \to C$ and $g: B \to C$ with the same target, the limit is called the **pullback** or **fibered product**.

![[categorias-pullback.svg|A square with P at the top left, A at the top right, B at the bottom left and C at the bottom right, with arrows f from A to C and g from B to C; arrows p A and p B go out of P; an object X at the top left, outside the square, with arrows u to A and v to B, and a dashed arrow h from X to P|360]]

*The universal property of the pullback: for every pair $u,v$ with $f \circ u=g \circ v$ there is a unique $h$ that makes the picture commute.*

In $\mathbf{Set}$, the pullback is $P=\{(a,b) \in A \times B \mid f(a)=g(b)\}$, with the two projections. For example, if $f: A \to C$ and $g$ is the inclusion of a subset $B \subseteq C$, the pullback is the preimage $f^{-1}(B)$.

## Colimits

Reversing all the arrows we get the **colimits**: a **cocone** has arrows from the objects of the diagram to $X$, and the colimit is the cocone through which all others go in a unique way.

- **The coproduct** is the colimit of two objects with no arrows. In $\mathbf{Set}$ it is the disjoint union, and in modules it is the direct sum, as in [[Products and Coproducts]].
- **The initial object** is the colimit of the empty diagram: an object with a unique arrow to each $X$. In $\mathbf{Set}$ it is the empty set, in $\mathbf{Grp}$ it is the trivial group, and in $\mathbf{Ring}$ it is $\mathbb{Z}$.
- **The coequalizer** of $f,g: A \to B$ is a universal arrow $q: B \to Q$ with $q \circ f=q \circ g$. In modules it is the quotient $B/\mathrm{Im}(f-g)$. With $g=0$, it is the **cokernel** $B/\mathrm{Im}\,f$ of [[Exact Sequences]].
- **The pushout** of $f: C \to A$ and $g: C \to B$ is the colimit of the diagram with the same source. In $\mathbf{Grp}$ it is the **amalgamated product**, which glues $A$ and $B$ together along $C$, and which is built with [[Generators and Relations]].

## Exercises

>[!ejercicio] Exercise
> Prove that in $\mathbf{Set}$ the pullback of $f: A \to C$ and $g: B \to C$ is $P=\{(a,b) \mid f(a)=g(b)\}$.
>>[!demostracion]- Solution
>> With the projections $p_A(a,b)=a$ and $p_B(a,b)=b$, we have $f \circ p_A=g \circ p_B$ by the definition of $P$. If $u: X \to A$ and $v: X \to B$ satisfy $f \circ u=g \circ v$, then $h(x)=(u(x),v(x))$ lies in $P$, and it satisfies $p_A \circ h=u$ and $p_B \circ h=v$. It is the only one, because the two coordinates of $h(x)$ are forced to be $u(x)$ and $v(x)$.

>[!ejercicio] Exercise
> In $\mathbf{Ring}$, prove that $\mathbb{Z}$ is the initial object and that the ring $\{0\}$ is the terminal object.
>>[!demostracion]- Solution
>> A ring homomorphism $\mathbb{Z} \to R$ has to send $1$ to $1$, and then $n \mapsto n·1$; it is unique, as in [[Characteristic and Prime Field]]. Into $\{0\}$ there is exactly one function from any ring, the constant $0$, and it is a homomorphism because $1=0$ holds in $\{0\}$.

>[!ejercicio] Exercise
> Describe the equalizer of $f,g: \mathbb{Z} \to \mathbb{Z}_6$, with $f(n)=n \bmod 6$ and $g(n)=3n \bmod 6$, in the category of abelian groups.
>>[!demostracion]- Solution
>> It is $\{n \mid n \equiv 3n \pmod 6\}=\{n \mid 2n \equiv 0 \pmod 6\}=\{n \mid 3 \mid n\}=3\mathbb{Z}$, with the inclusion into $\mathbb{Z}$. It is also the kernel of $f-g$, which is $n \mapsto -2n \bmod 6$.
