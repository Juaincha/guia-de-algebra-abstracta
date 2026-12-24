---
description: "Initial and terminal objects, the simplest universal property, with the examples of sets, groups, rings and ordered sets, why they are unique up to isomorphism, and how the product is a terminal object in an auxiliary category."
---
In [[Products and Coproducts]] we defined the product by a universal property: there is a unique arrow into it satisfying certain conditions. In this article we look at the simplest universal property of all, with no conditions: an object that receives exactly one arrow from each object, or that sends out exactly one arrow to each object. These are few objects, but they appear in every familiar category, and many universal properties can be rewritten in this form.

## Review

A **category** has objects, sets of arrows $\mathrm{Hom}(A,B)$, an associative composition and identities $\mathrm{id}_A$, as in [[Definition of a Category]]. An arrow $f:A \to B$ is an **isomorphism** if it has an inverse $g:B \to A$, with $g \circ f=\mathrm{id}_A$ and $f \circ g=\mathrm{id}_B$.

## The definition

>[!definicion] Definition
> Let $\mathcal{C}$ be a category.
> 1. An object $I$ is **initial** if for every object $X$ there is exactly one arrow $I \to X$.
> 2. An object $T$ is **terminal** if for every object $X$ there is exactly one arrow $X \to T$.

![[categorias-inicial-terminal.svg|Two diagrams. On the left, an object I in the center with an arrow going out to each of four objects around it. On the right, an object T in the center with an arrow coming in from each of four objects around it|560]]

*On the left, an initial object $I$: exactly one arrow goes out of it to each object. On the right, a terminal object $T$: exactly one arrow comes into it from each object.*

## Examples

**In sets.** In $\mathbf{Set}$, the empty set $\emptyset$ is initial: there is exactly one function $\emptyset \to X$, the one that does not have to send anything anywhere. Every one-element set $\{\ast\}$ is terminal: there is exactly one function $X \to \{\ast\}$, the one that sends everything to $\ast$. The empty set is not terminal, because there are no functions from a nonempty set into $\emptyset$.

**In groups.** In $\mathbf{Grp}$, the trivial group $\{e\}$ is both initial and terminal. A homomorphism $\{e\} \to G$ has to send $e$ to the identity of $G$, so there is only one, and a homomorphism $G \to \{e\}$ sends everything to $e$. An object that is both initial and terminal is called a **zero object**. Modules have the same kind of zero object, the module $\{0\}$.

**In rings.** In $\mathbf{Ring}$, commutative rings with identity, $\mathbb{Z}$ is initial: a homomorphism $\varphi:\mathbb{Z} \to R$ satisfies $\varphi(1)=1$, so $\varphi(n)=1+\cdots+1$ for $n>0$ and $\varphi(-n)=-\varphi(n)$, and it is determined. The zero ring $\{0\}$, where $1=0$, is terminal. But $\{0\}$ is not initial, because a homomorphism $\{0\} \to \mathbb{Z}$ would have to send $1=0$ to $1$ and to $0$ at the same time.

Being initial depends on the arrows of the category, not only on the object. The same $\mathbb{Z}$, viewed in $\mathbf{Grp}$, is not initial: a group homomorphism $\mathbb{Z} \to G$ does not have to send $1$ anywhere in particular, and there is one for each element of $G$, the one that sends $n \mapsto g^n$. In $\mathbf{Ring}$ the condition $\varphi(1)=1$ rules out every option but one.

**In an ordered set.** As a category, an ordered set has an arrow $a \to b$ exactly when $a \leq b$. An initial object is an element that lies below all the others, that is, the **minimum**, and a terminal one is the **maximum**, as in [[Maximal Elements and Chains]]. For example, among the divisors of $12$ ordered by divisibility, $1$ is initial and $12$ is terminal, and in $(\mathbb{Z},\leq)$ there are none.

## Uniqueness

>[!general] Uniqueness of the initial object
>>[!teorema] Theorem
>> If $I$ and $I'$ are initial objects, there is a unique isomorphism $I \to I'$. The same holds for terminal objects.
>
>>[!demostracion] Proof
>> Since $I$ is initial, there is a unique arrow $f:I \to I'$, and since $I'$ is initial, there is a unique $g:I' \to I$. The composition $g \circ f$ is an arrow $I \to I$, and so is the identity $\mathrm{id}_I$. Since $I$ is initial, there is only one arrow $I \to I$, so $g \circ f=\mathrm{id}_I$. In the same way, $f \circ g=\mathrm{id}_{I'}$. Hence $f$ is an isomorphism, and it is the only one because it is the only arrow $I \to I'$. For terminal objects, the argument is the same with the arrows reversed.

The trick in the proof, using that the identity is the only arrow from an object to itself, is the same as in the **uniqueness of the product** from [[Products and Coproducts]]. That is no coincidence.

## The product is a terminal object

Let $A$ and $B$ be objects of $\mathcal{C}$. We form an auxiliary category whose objects are the triples $(X,f,g)$ with $f:X \to A$ and $g:X \to B$, and whose arrows $(X,f,g) \to (Y,f',g')$ are the arrows $h:X \to Y$ of $\mathcal{C}$ with $f' \circ h=f$ and $g' \circ h=g$. Composition and identities are those of $\mathcal{C}$.

>[!general] The product as a terminal object
>>[!teorema] Theorem
>> $(P,p_A,p_B)$ is a product of $A$ and $B$ if and only if it is a terminal object of the auxiliary category.
>
>>[!demostracion] Proof
>> That $(P,p_A,p_B)$ is terminal says that for each $(X,f,g)$ there is exactly one $h:X \to P$ with $p_A \circ h=f$ and $p_B \circ h=g$. That is, word for word, the definition of a product.

That is why the uniqueness of the product is a case of the **uniqueness of the initial object**, in its terminal version. The same happens with the coproduct, which is an initial object in a similar category, and with the free objects of [[Free Objects and Adjunctions]]. Almost every universal property says that some object is initial or terminal in the right category.

## Exercises

>[!ejercicio] Exercise
> Does $\mathbf{Ring}$ have a zero object? What about the category of fields with field homomorphisms?
>>[!demostracion]- Solution
>> In $\mathbf{Ring}$, the initial object is $\mathbb{Z}$ and the terminal object is $\{0\}$, which are not isomorphic, so there is no zero object. In fields there is neither an initial nor a terminal object: a field homomorphism respects the characteristic, as in [[Characteristic and Prime Field]], so there are no arrows between $\mathbb{Q}$ and $\mathbb{Z}_2$ in either direction, and an initial object would have to have arrows to both.

>[!ejercicio] Exercise
> In $\mathbf{Set}$, what are the arrows from the terminal object $\{\ast\}$ to a set $X$?
>>[!demostracion]- Solution
>> A function $\{\ast\} \to X$ is determined by the image of $\ast$, which is any element of $X$. So the arrows $\{\ast\} \to X$ are, in practice, the elements of $X$. That is why it is sometimes said that in $\mathbf{Set}$ the elements of a set are the arrows out of the terminal object.

>[!ejercicio] Exercise
> Prove that if $T$ is terminal, then $A \times T \cong A$ for every object $A$, assuming the product exists.
>>[!demostracion]- Solution
>> Let us check that $(A,\mathrm{id}_A,t)$, with $t:A \to T$ the unique arrow, is a product of $A$ and $T$. Given $f:X \to A$ and $g:X \to T$, we look for $h:X \to A$ with $\mathrm{id}_A \circ h=f$ and $t \circ h=g$. The first forces $h=f$, and the second always holds, because there is only one arrow $X \to T$. So $h$ exists and is unique. By the **uniqueness of the product**, $A \times T \cong A$.
