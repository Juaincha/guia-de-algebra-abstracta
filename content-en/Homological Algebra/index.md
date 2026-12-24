---
title: Homological Algebra
description: "Exact sequences of modules, which say what pieces a module is built from; when those pieces separate into a direct sum; the Hom functors and how much exactness they preserve; projective modules; the tensor product; the Ext and Tor functors; injective modules; and the snake lemma with the long exact sequence in homology."
---
Many theorems in the guide say that an object is "built" from two others: a group $G$ with a normal subgroup $N$ and the quotient $G/N$, a vector space with a subspace and its quotient, a module with a submodule. Homological algebra studies this situation with a language of its own, that of **exact sequences**: chains of homomorphisms in which what one arrow produces is exactly what the next one kills. The central question is how much we can know about a module from its pieces, and the answer leads to measuring how far a module is from being free.

![[homologica-exactitud.svg|Three ovals A, B and C; blue arrows f send A to a turquoise region inside B labeled image of f equals kernel of g, and orange arrows g send that region to the point 0 in C|500]]

*A sequence is exact at $B$ when what arrives from $A$ is exactly what goes to $0$ in $C$.*

Throughout this section, $R$ is a commutative ring and modules are $R$-modules, as in [[Module Theory/index|Module Theory]].

### Part 1: Exact Sequences
- [[Exact Sequences]]
- [[Split Exact Sequences]]

### Part 2: Hom and Projectives
- [[Hom Functors]]
- [[Projective Modules]]

### Part 3: Ext and Tor
- [[Projective Resolutions]]
- [[The Ext Functors]]
- [[Tensor Product]]
- [[The Tor Functors]]

### Part 4: Injectives
- [[Injective Modules]]
- [[Divisible Groups]]

### Part 5: Homology
- [[The Snake Lemma]]
- [[The Long Exact Sequence in Homology]]
