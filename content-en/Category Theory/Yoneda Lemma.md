---
description: "Representable functors, like the forgetful functor of groups, which is Hom(Z,-), and the Yoneda lemma, which says that an object is determined by the arrows going out of it: the natural transformations from Hom(A,-) to a functor F correspond to the elements of F(A)."
---
Category theory proposes studying an object through its arrows to and from the other objects, instead of through its elements. The Yoneda lemma says that this proposal loses nothing: an object is completely determined, up to isomorphism, by the arrows going out of it. It is the most basic and most used result of the theory, and although its statement looks abstract, the proof is short and almost forced.

## Representable functors

Let $A$ be an object of a category $\mathcal{C}$. The **Hom functor** $\mathrm{Hom}(A,-): \mathcal{C} \to \mathbf{Set}$ sends each object $X$ to the set $\mathrm{Hom}(A,X)$ of arrows $A \to X$, and each arrow $f: X \to Y$ to the function $f_*: \mathrm{Hom}(A,X) \to \mathrm{Hom}(A,Y)$, $\varphi \mapsto f \circ \varphi$. It is a functor, as in [[Functors]], because $(g \circ f)_*=g_* \circ f_*$ and $(\mathrm{id})_*=\mathrm{id}$, by the associativity of composition. In [[Hom Functors]] we saw its version for modules.

>[!definicion] Definition
> A functor $F: \mathcal{C} \to \mathbf{Set}$ is **representable** if it is naturally isomorphic to $\mathrm{Hom}(A,-)$ for some object $A$, which is said to **represent** $F$.

Several familiar functors are representable:
- **The forgetful functor of groups.** The functor $U: \mathbf{Grp} \to \mathbf{Set}$ that forgets the operation is represented by $\mathbb{Z}$: a homomorphism $\mathbb{Z} \to G$ is the same as choosing the image of $1$, so $\mathrm{Hom}(\mathbb{Z},G) \cong U(G)$, and the bijection $\varphi \mapsto \varphi(1)$ is natural in $G$.
- **The forgetful functor of rings.** The functor $\mathbf{Ring} \to \mathbf{Set}$ is represented by $\mathbb{Z}[x]$: a ring homomorphism $\mathbb{Z}[x] \to R$ is evaluation at an element of $R$, as in [[Free Objects and Adjunctions]].
- **The elements of order dividing $n$.** The functor that sends each group $G$ to the set $\{g \in G \mid g^n=e\}$ is represented by $\mathbb{Z}_n$: a homomorphism $\mathbb{Z}_n \to G$ is the same as choosing the image $g$ of $1$, with the only condition $g^n=e$.

## The Yoneda lemma

Given two functors $F,G: \mathcal{C} \to \mathcal{D}$, we write $\mathrm{Nat}(F,G)$ for the set of [[Natural Transformations|natural transformations]] $F \Rightarrow G$. The lemma answers a concrete question: how many natural transformations are there from $\mathrm{Hom}(A,-)$ to another functor $F$, and how can they be described?

>[!general] Yoneda Lemma
>>[!teorema] Theorem
>> Let $F: \mathcal{C} \to \mathbf{Set}$ be a functor and $A$ an object of $\mathcal{C}$. The function
>> $$
>> \Phi: \mathrm{Nat}(\mathrm{Hom}(A,-),F) \to F(A), \qquad \eta \mapsto \eta_A(\mathrm{id}_A),
>> $$
>> which sends each natural transformation to the image of the identity of $A$, is a bijection.
>
>>[!demostracion] Proof
>> **A natural transformation is determined by $\eta_A(\mathrm{id}_A)$.** Let $\eta: \mathrm{Hom}(A,-) \Rightarrow F$ be natural, and let $u=\eta_A(\mathrm{id}_A) \in F(A)$. For any object $X$ and any arrow $\varphi: A \to X$, naturality for the arrow $\varphi$ says that $\eta_X \circ \varphi_*=F(\varphi) \circ \eta_A$. Applying both sides to $\mathrm{id}_A$:
>> $$
>> \eta_X(\varphi)=\eta_X(\varphi \circ \mathrm{id}_A)=F(\varphi)\big(\eta_A(\mathrm{id}_A)\big)=F(\varphi)(u).
>> $$
>> So all the $\eta_X$ are determined by $u$, and $\Phi$ is injective.
>>
>> **Every element comes from a natural transformation.** Given $u \in F(A)$, we define $\eta_X(\varphi)=F(\varphi)(u)$. It is natural: for $f: X \to Y$ and $\varphi: A \to X$,
>> $$
>> \eta_Y(f \circ \varphi)=F(f \circ \varphi)(u)=F(f)\big(F(\varphi)(u)\big)=F(f)\big(\eta_X(\varphi)\big),
>> $$
>> which is the naturality condition. And $\eta_A(\mathrm{id}_A)=F(\mathrm{id}_A)(u)=u$. Hence $\Phi$ is surjective.

The idea is that the identity $\mathrm{id}_A$ is a "universal" element of $\mathrm{Hom}(A,A)$: every arrow $\varphi: A \to X$ is obtained from it by applying $\varphi_*$, so it is enough to know where it goes.

![[categorias-yoneda-cuadrado.svg|On the left, a square with Hom of A A at the top left, Hom of A X at the top right, F of A at the bottom left and F of X at the bottom right; the blue horizontal arrows are phi star and F of phi, and the orange vertical ones are eta sub A and eta sub X. On the right, the same square with elements: the identity of A goes to phi, the identity of A goes to u, phi goes to F of phi applied to u, and u goes to F of phi applied to u|680]]

*On the left, the naturality condition for $\varphi: A \to X$; on the right, what happens to $\mathrm{id}_A$ along the two paths. Going right first, in blue, and then down, in orange, we reach $\eta_X(\varphi)$; going down first and then right, we reach $F(\varphi)(u)$, in green. Since the square commutes, $\eta_X(\varphi)=F(\varphi)(u)$.*

**An example: natural operations on rings.** Let $U: \mathbf{Ring} \to \mathbf{Set}$ be the forgetful functor, which is represented by $\mathbb{Z}[x]$. A natural transformation $\eta: U \Rightarrow U$ is an "operation" that gives, in each ring $R$, a function $\eta_R: R \to R$, compatible with all homomorphisms: $\eta_S(\varphi(a))=\varphi(\eta_R(a))$ for every $\varphi: R \to S$. For example, $a \mapsto a^2+3a$ is one, because homomorphisms respect sums and products. The lemma says there are no others: all of them have the form $a \mapsto p(a)$ with $p \in \mathbb{Z}[x]$. The proof, in this case, is the proof of the lemma. Let $p=\eta_{\mathbb{Z}[x]}(x)$, the image of the variable in the polynomial ring. Given $a \in R$, let $\varphi_a: \mathbb{Z}[x] \to R$ be the evaluation homomorphism, with $\varphi_a(x)=a$. Naturality for $\varphi_a$ gives
$$
\eta_R(a)=\eta_R(\varphi_a(x))=\varphi_a\big(\eta_{\mathbb{Z}[x]}(x)\big)=\varphi_a(p)=p(a).
$$
So an operation that works the same way in every ring is determined by what it does to the variable $x$ in the "most general" ring $\mathbb{Z}[x]$, which plays the role of $\mathrm{id}_A$. That is why, for example, there is no natural operation that is $a \mapsto |a|$ on $\mathbb{R}$: it would have to be $a \mapsto p(a)$ for some polynomial $p$, and then $p(a)=a$ for infinitely many $a>0$ and $p(a)=-a$ for infinitely many $a<0$, which forces $p=x$ and $p=-x$ at the same time.

## Consequence: an object is its arrows

>[!general] Objects with the same Hom
>>[!teorema] Theorem
>> If $\mathrm{Hom}(A,-)$ and $\mathrm{Hom}(B,-)$ are naturally isomorphic, then $A \cong B$.
>
>>[!demostracion] Proof
>> Let $\eta: \mathrm{Hom}(A,-) \Rightarrow \mathrm{Hom}(B,-)$ be a natural isomorphism, with inverse $\theta$. By the Yoneda lemma with $F=\mathrm{Hom}(B,-)$, $\eta$ is determined by $g=\eta_A(\mathrm{id}_A) \in \mathrm{Hom}(B,A)$, and $\eta_X(\varphi)=\varphi \circ g$. In the same way, $\theta_X(\psi)=\psi \circ f$ with $f=\theta_B(\mathrm{id}_B) \in \mathrm{Hom}(A,B)$. Since $\theta \circ \eta$ is the identity, $\mathrm{id}_A=\theta_A(\eta_A(\mathrm{id}_A))=g \circ f$, and in the same way $\eta \circ \theta=\mathrm{id}$ gives $f \circ g=\mathrm{id}_B$. Hence $f: A \to B$ is an isomorphism.

So, in particular, the object that represents a functor is unique up to isomorphism. For example, if a group $G$ has the property that the homomorphisms $G \to H$ correspond naturally to the elements of $H$, then $G \cong \mathbb{Z}$. The universal properties of [[Products and Coproducts]] and of [[Free Objects and Adjunctions]] are cases of this same idea: each one says that a certain functor is representable, and the uniqueness up to isomorphism follows from this theorem.

## Exercises

>[!ejercicio] Exercise
> Which object of $\mathbf{Grp}$ represents the functor that sends each group $G$ to the set of pairs $(g,h) \in G \times G$?
>>[!demostracion]- Solution
>> The free group $F_2$ on two letters $a$ and $b$: by its universal property, from [[Free Groups]], a homomorphism $F_2 \to G$ is the same as choosing the images of $a$ and $b$, that is, a pair $(g,h)$.

>[!ejercicio] Exercise
> Use the Yoneda lemma to count the natural transformations from the forgetful functor $U: \mathbf{Grp} \to \mathbf{Set}$ to itself.
>>[!demostracion]- Solution
>> Since $U \cong \mathrm{Hom}(\mathbb{Z},-)$, the natural transformations $U \Rightarrow U$ correspond to the elements of $U(\mathbb{Z})=\mathbb{Z}$. The one corresponding to $n$ sends each $g \in G$ to $g^n$. There are infinitely many, one for each integer.

>[!ejercicio] Exercise
> Prove that the functor that sends each ring $R$ to the set of its elements with $a^2=a$ is represented by $\mathbb{Z}[x]/\langle x^2-x \rangle$.
>>[!demostracion]- Solution
>> A homomorphism $\mathbb{Z}[x] \to R$ is evaluation at some $a \in R$, and it descends to the quotient by $\langle x^2-x \rangle$ if and only if $x^2-x$ goes to $0$, that is, if $a^2=a$. So the homomorphisms $\mathbb{Z}[x]/\langle x^2-x \rangle \to R$ correspond to the $a$ with $a^2=a$, naturally in $R$.
