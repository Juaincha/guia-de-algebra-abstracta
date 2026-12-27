---
title: Symbols and Notation
description: "A table of the symbols and notation used in the guide, with their meaning and the article where they are defined."
---
This page collects the symbols that appear throughout the guide. If, while reading an article, you come across notation you don't recognize, look it up here: each row says how it is read, what it means in a few words, and links to the article where it is introduced, which is the place to go back to for the full definition and its first examples. The specific letters are the usual ones: $G$ is a group, $R$ a ring, $K$ and $L$ fields, $M$ and $N$ modules, and $p$ a prime number.

## Logic and sets

| Symbol | Read as | Meaning | Where it is defined |
|---|---|---|---|
| $\neg A$, $A \land B$, $A \lor B$ | not $A$; $A$ and $B$; $A$ or $B$ | Negation, conjunction and disjunction of propositions. | [[Introduction to Propositional Logic]] |
| $A \Rightarrow B$, $A \Leftrightarrow B$ | $A$ implies $B$; $A$ if and only if $B$ | Implication, defined as $\neg A \lor B$, and the biconditional. | [[Introduction to Propositional Logic]] |
| $P \equiv Q$ | $P$ is equivalent to $Q$ | The two propositions have the same truth table. | [[Introduction to Propositional Logic]] |
| $\coloneqq$ | is defined as | The left-hand side is a new name for the right-hand side. | [[Introduction to Propositional Logic]] |
| $A \uparrow B$, $A \downarrow B$ | $A$ nand $B$; $A$ nor $B$ | The negations $\neg(A \land B)$ and $\neg(A \lor B)$. | [[The Sixteen Connectives]] |
| $\forall x \in X$ | for all $x$ in $X$ | Universal quantifier. | [[Quantifiers]] |
| $\exists x \in X$, $\exists!\, x \in X$ | there exists an $x$ in $X$; there exists a unique | Existential quantifier, and its version with uniqueness. | [[Quantifiers]] |
| $(\mathcal{B},\lor,\land,\neg)$ | Boolean algebra | A set with two operations and a complement that satisfy the laws of logic. | [[Boolean Algebra]] |
| $A \subseteq B$ | $A$ is a subset of $B$ | Every element of $A$ is in $B$. | [[Sets]] |
| $A \subset B$ | $A$ is a proper subset of $B$ | $A \subseteq B$ and $A \neq B$. | [[Order Relations]] |
| $A \cup B$, $A \cap B$, $A \setminus B$, $A^c$ | union, intersection, difference, complement | Operations on subsets of a set $X$. | [[Sets]] |
| $A \times B$ | $A$ cross $B$ | Cartesian product: the ordered pairs $(a,b)$. | [[Sets]] |
| $\mathcal{P}(X)$ | power set of $X$ | The set of all subsets of $X$. | [[Sets]] |
| $\mathbb{N}$ | the natural numbers | The integers $1,2,3,\dots$, on which induction is done. | [[Proof Methods]] |
| $\mathbb{N}_0$ | the natural numbers with zero | The integers $0,1,2,\dots$ | [[Subgroups]] |

## Relations and functions

| Symbol | Read as | Meaning | Where it is defined |
|---|---|---|---|
| $a \sim b$ | $a$ is related to $b$ | The pair $(a,b)$ is in the relation $\sim$. | [[Equivalence Relations]] |
| $[x]$ | class of $x$ | Equivalence class of $x$: the elements related to $x$. | [[Partitions]] |
| $A/\sim$ | $A$ modulo $\sim$ | Quotient set: the set of equivalence classes. | [[Partitions]] |
| $a \preceq b$, $a \prec b$ | $a$ is less than or equal to $b$; strictly less | An arbitrary partial order, and its strict version. | [[Order Relations]] |
| $a \approx b$ | $a$ is connected to $b$ | There is a chain of related elements from $a$ to $b$. | [[Tolerance Relations]] |
| $f: A \to B$ | $f$ from $A$ to $B$ | Function with domain $A$ and codomain $B$. | [[Functions]] |
| $\mathrm{Im}\,f$ | image of $f$ | The values that $f$ takes. | [[Functions]] |
| $g \circ f$ | $g$ composed with $f$ | Apply $f$ first and then $g$. | [[Functions]] |
| $\mathrm{id}_A$ | identity on $A$ | The function that leaves each element of $A$ in place. | [[Functions]] |
| $f^{-1}$ | inverse of $f$ | The function that undoes $f$; it exists if and only if $f$ is bijective. | [[Functions]] |

## Arithmetic

| Symbol | Read as | Meaning | Where it is defined |
|---|---|---|---|
| $a \mid b$ | $a$ divides $b$ | $b=ak$ for some integer $k$. | [[Divisibility and Division with Remainder]] |
| $a \nmid b$ | $a$ does not divide $b$ | Negation of the above. | [[Divisibility and Division with Remainder]] |
| $\gcd(a,b)$ | greatest common divisor | The largest common divisor of $a$ and $b$. | [[Greatest Common Divisor]] |
| $\operatorname{lcm}(a,b)$ | least common multiple | The smallest positive common multiple of $a$ and $b$. | [[Greatest Common Divisor]] |
| $a \equiv b \pmod n$ | $a$ is congruent to $b$ modulo $n$ | $n$ divides $a-b$. | [[Congruences]] |

## Groups

| Symbol | Read as | Meaning | Where it is defined |
|---|---|---|---|
| $(G,·)$, $e$, $a^{-1}$ | group $G$, identity, inverse of $a$ | A set with an associative operation, an identity and inverses. | [[Definitions of a Group]] |
| $a^n$ | $a$ to the $n$ | Product of $n$ copies of $a$; with $n$ negative, of its inverse. | [[Basic Properties]] |
| $+$, $0$, $-a$, $na$ | additive notation | The same theory when the operation is written as addition. | [[Additive Group of Integers mod n]] |
| $\mathbb{Z}_n$ | Z $n$ | The integers modulo $n$, with classes $[a]$ and the addition $[a]+[b]=[a+b]$. | [[Additive Group of Integers mod n]] |
| $\vert G \vert$ | order of $G$ | The number of elements of the group. | [[Bijectivity of the Product and Order]] |
| $\mathrm{ord}(a)$ | order of $a$ | The smallest $n \geq 1$ with $a^n=e$. | [[Bijectivity of the Product and Order]] |
| $H \leq G$ | $H$ is a subgroup of $G$ | $H$ is a group with the operation of $G$. | [[Subgroups]] |
| $\langle a \rangle$ | subgroup generated by $a$ | The powers of $a$. | [[Subgroups]] |
| $Z(G)$ | center of $G$ | The elements that commute with everything. | [[Subgroups]] |
| $V$ | Klein group | The group of order $4$ in which every element is its own inverse. | [[Cayley Tables]] |
| $S_n$ | symmetric group | The $n!$ permutations of $n$ elements, with composition. | [[Symmetric Group]] |
| $(a_1\,a_2\,\cdots\,a_k)$ | cycle | The permutation that sends each $a_i$ to the next one and $a_k$ to $a_1$. | [[Symmetric Group]] |
| $D_n$ | dihedral group | The $2n$ symmetries of a regular polygon with $n$ sides, generated by $r$ and $s$. | [[Dihedral Group]] |
| $Q_8$ | quaternion group | The group $\{\pm 1,\pm i,\pm j,\pm k\}$, written with matrices. | [[Groups of Small Order]] |
| $aH$, $Ha$ | coset | The products $ah$, or $ha$, with $h \in H$. | [[Cosets and Lagrange's Theorem]] |
| $[G:H]$ | index of $H$ in $G$ | The number of cosets of $H$. | [[Cosets and Lagrange's Theorem]] |
| $\mathbb{Z}_n^\times$ | units modulo $n$ | The classes $[a]$ with $\gcd(a,n)=1$, with multiplication. | [[Fermat's and Euler's Theorems]] |
| $\varphi(n)$ | phi of $n$ | Euler's function: the integers between $1$ and $n$ coprime to $n$. | [[Fermat's and Euler's Theorems]] |
| $G \cong G'$ | $G$ is isomorphic to $G'$ | There is a bijective homomorphism between them. | [[Homomorphisms and Isomorphisms]] |
| $\ker \varphi$, $\mathrm{Im}\,\varphi$ | kernel and image of $\varphi$ | The elements that go to the identity, and the values the homomorphism takes. | [[Homomorphisms and Isomorphisms]] |
| $N \trianglelefteq G$ | $N$ is normal in $G$ | $gN=Ng$ for all $g$. | [[Normal Subgroups and Quotient Groups]] |
| $G/N$ | $G$ modulo $N$ | Quotient group: the classes $aN$ with $aN·bN=(ab)N$. | [[Normal Subgroups and Quotient Groups]] |
| $G \times H$ | direct product | The pairs $(g,h)$, operated coordinate by coordinate. | [[Direct Product of Groups]] |
| $\mathrm{sgn}(\sigma)$ | sign of $\sigma$ | $1$ if the permutation is even, $-1$ if it is odd. | [[Sign of a Permutation and the Alternating Group]] |
| $A_n$ | alternating group | The even permutations of $S_n$. | [[Sign of a Permutation and the Alternating Group]] |
| $g \star x$ | $g$ acts on $x$ | An action of $G$ on a set $X$. | [[Group Actions and the Orbit-Stabilizer Theorem]] |
| $G \star x$, $G_x$ | orbit and stabilizer of $x$ | The places to which $G$ can move $x$, and the elements that leave it fixed. | [[Group Actions and the Orbit-Stabilizer Theorem]] |
| $\mathrm{Fix}(g)$ | fixed points of $g$ | The $x$ with $g \star x=x$. | [[Burnside's Lemma]] |
| $\mathrm{cl}(x)$ | conjugacy class of $x$ | The conjugates $axa^{-1}$. | [[Class Equation and Center of a Group]] |
| $C_G(x)$ | centralizer of $x$ | The elements that commute with $x$. | [[Class Equation and Center of a Group]] |
| $\mathrm{Aut}(G)$ | automorphisms of $G$ | The isomorphisms $G \to G$, with composition. | [[Inner Automorphisms]] |
| $\mathrm{Inn}(G)$, $\mathrm{Out}(G)$ | inner automorphisms, outer automorphisms | The conjugations $c_a(x)=axa^{-1}$, and the quotient $\mathrm{Aut}(G)/\mathrm{Inn}(G)$. | [[Inner Automorphisms]] |
| $N \rtimes_\varphi H$ | semidirect product | Pairs $(n,h)$ in which $h$ acts on $N$ through $\varphi$. | [[Semidirect Products]] |
| $\mathrm{Syl}_p(G)$, $n_p$ | Sylow $p$ of $G$ | The Sylow $p$-subgroups of $G$, and how many there are. | [[Sylow Theorems]] |
| $N_G(H)$ | normalizer of $H$ | The $g$ with $gHg^{-1}=H$. | [[Sylow Theorems]] |
| $F(S)$, $F_n$ | free group | The reduced words in the letters of $S$; $F_n$ if there are $n$ letters. | [[Free Groups]] |
| $\langle\langle R \rangle\rangle$ | normal subgroup generated by $R$ | The smallest normal subgroup containing $R$. | [[Generators and Relations]] |
| $\langle S \mid R \rangle$ | presented group | The group with generators $S$ and relations $R$. | [[Generators and Relations]] |
| $[G,G]$ | commutator subgroup | The subgroup generated by the commutators $aba^{-1}b^{-1}$. | [[Functors]] |

## Rings

| Symbol | Read as | Meaning | Where it is defined |
|---|---|---|---|
| $R^{\times}$ | units of $R$ | The elements with a multiplicative inverse. | [[Definition of a Ring]] |
| $\mathbb{Z}[i]$ | Gaussian integers | The complex numbers $a+bi$ with $a,b$ integers. | [[Subrings and Ideals]] |
| $I \trianglelefteq R$ | $I$ is an ideal of $R$ | An additive subgroup that absorbs products. | [[Subrings and Ideals]] |
| $\langle a \rangle$, $\langle a_1,\dots,a_n \rangle$ | generated ideal | The multiples $ra$, or the combinations $r_1a_1+\cdots+r_na_n$. | [[Subrings and Ideals]], [[Principal Ideal Domains]] |
| $R/I$ | $R$ modulo $I$ | Quotient ring: the classes $a+I$. | [[Quotient Rings]] |
| $M_n(R)$ | matrices over $R$ | The $n \times n$ matrices with entries in $R$. | [[Matrix Rings]] |
| $GL_n(K)$ | general linear group | The invertible $n \times n$ matrices. | [[Matrix Rings]] |
| $\mathbb{H}$ | quaternions | The $a+bi+cj+dk$ with real coefficients; a division ring. | [[Division Rings and Quaternions]] |
| $a \approx b$ | $a$ and $b$ are associates | $a=ub$ with $u$ a unit. | [[Divisibility in a Domain]] |
| $\mathrm{PID}$, $\mathrm{UFD}$ | principal ideal domain, unique factorization domain | Abbreviations for the two kinds of domain. | [[Principal Ideal Domains]], [[Unique Factorization]] |
| $\mathrm{Frac}(D)$ | field of fractions of $D$ | The fractions $\frac{a}{b}$ with $a,b \in D$ and $b \neq 0$. | [[Field of Fractions]] |
| $R[x]$ | polynomials over $R$ | The expressions $a_0+a_1x+\cdots+a_nx^n$ with $a_i \in R$. | [[Polynomial Rings]] |
| $\deg f$ | degree of $f$ | The largest exponent with a coefficient different from $0$. | [[Polynomial Rings]] |
| $R[x_1,\dots,x_n]$ | polynomials in $n$ variables | Polynomials in $x_n$ with coefficients in $R[x_1,\dots,x_{n-1}]$. | [[Hilbert's Basis Theorem]] |
| $e_1,\dots,e_n$ | elementary symmetric polynomials | $e_k$ is the sum of the products of $k$ distinct variables. | [[Symmetric Polynomials]] |
| $R[\![x]\!]$ | formal series over $R$ | The infinite sums $\sum a_nx^n$, without worrying about convergence; $\mathrm{ord}(f)$ is the first exponent with a nonzero coefficient. | [[Formal Power Series]] |
| $\Phi_m(x)$ | cyclotomic polynomial | The product of the $x-\zeta$ with $\zeta$ a primitive $m$-th root of unity. | [[Wedderburn's Theorem]] |
| $\mathfrak{m}$ | maximal ideal | The unique maximal ideal of a local ring; $R/\mathfrak{m}$ is the residue field. | [[Local Rings and Nakayama's Lemma]] |
| $S^{-1}D$ | localization of $D$ at $S$ | The fractions $\frac{a}{s}$ with denominator in $S$. | [[Localization]] |
| $V(S)$ | zeros of $S$ | The points of $\mathbb{C}^n$ where the polynomials of $S$ vanish. | [[Algebraic Sets]] |
| $I(X)$ | ideal of $X$ | The polynomials that vanish at every point of $X$. | [[Algebraic Sets]] |
| $\sqrt{J}$ | radical of $J$ | The $f$ with some power $f^k$ in $J$. | [[Algebraic Sets]] |

## Fields and Galois theory

| Symbol | Read as | Meaning | Where it is defined |
|---|---|---|---|
| $\mathrm{char}(K)$ | characteristic of $K$ | The smallest $n$ with $n·1=0$, or $0$ if there is none. | [[Characteristic and Prime Field]] |
| $F(a)=a^p$ | Frobenius | In characteristic $p$, raising to the $p$-th power respects sums and products. | [[Characteristic and Prime Field]] |
| $L/K$ | $L$ over $K$ | An extension: $L$ is a field that contains $K$. It is not a quotient. | [[Extensions and Degree]] |
| $[L:K]$ | degree of $L$ over $K$ | The dimension of $L$ as a vector space over $K$. | [[Extensions and Degree]] |
| $K(\alpha)$ | $K$ adjoin $\alpha$ | The smallest subfield that contains $K$ and $\alpha$. | [[Extensions and Degree]] |
| $\overline{\mathbb{Q}}$ | algebraic numbers | The complex numbers that are roots of a nonzero polynomial with rational coefficients. | [[The Algebraic Numbers]] |
| $\mathbb{F}_q$ | the field with $q$ elements | The unique finite field with $q=p^n$ elements, up to isomorphism. | [[Existence and Uniqueness of Finite Fields]] |
| $\mathrm{Aut}(L/K)$ | automorphisms of $L$ over $K$ | The automorphisms of $L$ that fix each element of $K$. | [[Field Automorphisms]] |
| $f'$ | derivative of $f$ | The formal derivative $c_1+2c_2x+\cdots+nc_nx^{n-1}$. | [[Splitting Field]] |
| $\mathrm{Gal}(L/K)$ | Galois group | $\mathrm{Aut}(L/K)$ when $L/K$ is Galois. | [[Galois Extensions]] |
| $L^H$ | fixed field of $H$ | The elements of $L$ that no automorphism of $H$ moves. | [[Galois Extensions]] |
| $\zeta_n$ | zeta $n$ | The $n$-th root of unity $e^{2\pi i/n}$. | [[Solvability by Radicals]] |
| $\Delta$ | discriminant | The product of the squares of the differences of the roots. | [[The Discriminant]] |

## Modules and linear algebra

| Symbol | Read as | Meaning | Where it is defined |
|---|---|---|---|
| $R^n$ | $R$ to the $n$ | The lists of $n$ elements of $R$, as an $R$-module. | [[Definition of a Module]] |
| $\langle m_1,\dots,m_k \rangle$ | generated submodule | The combinations $r_1m_1+\cdots+r_km_k$. | [[Submodules and Quotient Modules]] |
| $M/N$ | $M$ modulo $N$ | Quotient module: the classes $m+N$. | [[Submodules and Quotient Modules]] |
| $M_1 \oplus \cdots \oplus M_k$ | direct sum | The lists $(m_1,\dots,m_k)$, operated component by component. | [[Direct Sums and Free Modules]] |
| $\mathbb{Z}(p^\infty)$ | Prüfer group | The fractions whose denominator is a power of $p$, modulo $\mathbb{Z}$. | [[Noetherian Modules]] |
| $V_T$ | $V$ as a $K[x]$-module | The space $V$ on which $x$ acts as the operator $T$. | [[Matrices and Canonical Forms]] |
| $J_e(\lambda)$ | Jordan block | The $e \times e$ matrix with $\lambda$ on the diagonal and $1$ just above it. | [[Matrices and Canonical Forms]] |
| $\chi_A(x)$ | characteristic polynomial | $\det(xI-A)$. | [[Invariant Factors of a Matrix]] |

## Representations

| Symbol | Read as | Meaning | Where it is defined |
|---|---|---|---|
| $GL(V)$ | linear group of $V$ | The bijective linear maps $V \to V$; with $V=\mathbb{C}^n$, $GL_n(\mathbb{C})$. | [[Definition of a Representation]] |
| $\rho: G \to GL(V)$ | representation | A homomorphism that makes $G$ act by linear maps. | [[Definition of a Representation]] |
| $\mathrm{tr}(A)$ | trace of $A$ | The sum of the diagonal. | [[Characters]] |
| $\chi_\rho$ | character of $\rho$ | The function $g \mapsto \mathrm{tr}\,\rho(g)$. | [[Characters]] |
| $\rho_{\mathrm{reg}}$ | regular representation | $G$ acting on itself on the left. | [[The Regular Representation]] |
| $\langle \varphi,\psi \rangle$ | inner product | The average of $\varphi(g)\overline{\psi(g)}$ over $G$. | [[Orthogonality Relations]] |
| $\rho \otimes \sigma$ | tensor product | The representation $g \mapsto \rho(g) \otimes \sigma(g)$, with $\otimes$ the Kronecker product of matrices. | [[Tensor Product of Representations]] |
| $\mathrm{Ind}_H^G W$ | induced from $H$ to $G$ | The representation of $G$ built from copies of one of $H$. | [[Induced Representations]] |
| $\widehat{G}$ | dual group | The homomorphisms $G \to \mathbb{C}^\times$. | [[The Dual Group]] |
| $\hat{f}$ | Fourier transform of $f$ | $\hat{f}(j)=\sum_k f(k)\,\omega^{-jk}$. | [[The Finite Fourier Transform]] |
| $f*g$ | convolution | $(f*g)(k)=\sum_m f(m)\,g(k-m)$. | [[The Finite Fourier Transform]] |
| $V_\lambda$ | irreducible associated with $\lambda$ | The irreducible representation of $S_n$ of the partition $\lambda$. | [[Young Diagrams]] |

## Categories and homological algebra

| Symbol | Read as | Meaning | Where it is defined |
|---|---|---|---|
| $\mathcal{C}$ | category | Objects, arrows between them, and an associative composition with identities. | [[Definition of a Category]] |
| $\mathrm{Hom}(A,B)$ | arrows from $A$ to $B$ | The set of morphisms $A \to B$. | [[Definition of a Category]] |
| $\mathbf{Set}$, $\mathbf{Grp}$, $\mathbf{Ab}$, $\mathbf{Ring}$ | sets, groups, abelian groups, rings | Concrete categories, with their functions or homomorphisms as arrows. | [[Definition of a Category]] |
| $F: \mathcal{C} \to \mathcal{D}$ | functor | Assigns objects to objects and arrows to arrows, respecting composition. | [[Functors]] |
| $\eta: F \Rightarrow G$ | natural transformation | One arrow $\eta_A$ per object, compatible with all the arrows. | [[Natural Transformations]] |
| $\mathrm{Hom}(A,-)$, $\mathrm{Nat}(F,G)$ | Hom functor; natural transformations | The functor $X \mapsto \mathrm{Hom}(A,X)$, and the set of natural transformations $F \Rightarrow G$. | [[Yoneda Lemma]] |
| $A \times B$ | product | The object with projections to $A$ and $B$ through which every pair of arrows factors. | [[Products and Coproducts]] |
| $A \sqcup B$ | disjoint union | The coproduct in $\mathbf{Set}$. | [[Products and Coproducts]] |
| $0 \to A \to B \to C \to 0$ | short exact sequence | $A \to B$ injective, $B \to C$ surjective, and image equal to kernel. | [[Exact Sequences]] |
| $\mathrm{coker}\,\alpha$ | cokernel of $\alpha$ | The quotient of the codomain by the image. | [[The Snake Lemma]] |
| $\delta$ | connecting homomorphism | The arrow $\ker \gamma \to \mathrm{coker}\,\alpha$ of the snake lemma. | [[The Snake Lemma]] |
| $\mathrm{Hom}_R(M,N)$ | Hom from $M$ to $N$ | The $R$-module homomorphisms $M \to N$, as a module. | [[Hom Functors]] |
| $M \otimes N$ | $M$ tensor $N$ | Tensor product, generated by the $m \otimes n$. | [[Tensor Product]] |
| $d_n$, $H_n$ | differential, homology in degree $n$ | The arrows of a complex, with $d_n \circ d_{n+1}=0$, and the quotient $\ker d_n/\mathrm{Im}\,d_{n+1}$. | [[Projective Resolutions]] |
| $\mathrm{Ext}^n(A,B)$ | ext $n$ | Homology of $\mathrm{Hom}$ applied to a projective resolution of $A$. | [[The Ext Functors]] |
| $\mathrm{Tor}_n(A,B)$ | tor $n$ | Homology of $\otimes B$ applied to a projective resolution of $A$. | [[The Tor Functors]] |

## Number theory

| Symbol | Read as | Meaning | Where it is defined |
|---|---|---|---|
| $N(a+bi)$ | norm in $\mathbb{Z}[i]$ | The number $a^2+b^2$. | [[Euclidean Domains]] |
| $\mathrm{ind}_g(a)$ | index of $a$ to the base $g$ | The exponent $k$ with $g^k \equiv a$; the discrete logarithm. | [[Primitive Roots]] |
| $\left(\frac{a}{p}\right)$ | Legendre symbol | $1$ if $a$ is a quadratic residue modulo $p$, $-1$ if it is not, $0$ if $p \mid a$. | [[Quadratic Residues]] |
| $\mathbb{Q}(\sqrt{d})$ | quadratic field | The numbers $a+b\sqrt{d}$ with $a,b$ rational and $d$ squarefree. | [[Quadratic Fields]] |
| $\bar{\alpha}$ | conjugate of $\alpha$ | $a-b\sqrt{d}$ for $\alpha=a+b\sqrt{d}$. | [[Quadratic Fields]] |
| $N(\alpha)$, $T(\alpha)$ | norm and trace | $\alpha\bar{\alpha}$ and $\alpha+\bar{\alpha}$. | [[Quadratic Fields]] |
| $\mathcal{O}_K$, $\mathcal{O}$ | ring of integers | The algebraic integers that lie in $K$; $\mathcal{O}$ when $K$ is a fixed quadratic field. | [[Algebraic Integers]] |
| $N(I)$ | norm of an ideal | The number of elements of $\mathcal{O}/I$. | [[Ideals and Norm]] |
| $IJ$ | product of ideals | The ideal generated by the products $ab$ with $a \in I$ and $b \in J$. | [[Factorization of Ideals]] |
| $h_K$ | class number | The order of the ideal class group. | [[Factorization of Ideals]] |
