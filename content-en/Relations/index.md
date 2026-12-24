---
title: Relations
description: "What a relation is, how it is represented in diagrams, and what kinds there are."
---
A relation is a property that can be true or false of two objects. For example, "2 is less than 4" is true, and the relation is "is less than". Another example is "Mario is Luigi's brother", which is also true, and the relation is "is a brother of". Formally, a relation is defined as follows:

>[!definicion] Definition
> A **binary relation** $\sim$ on a set $A$ is a subset of $A \times A$. If the pair $(a,b)$ belongs to that subset, we write $a \sim b$ and say that $a$ is related to $b$.

Relations can be represented in diagrams:

![[relaciones-una-relacion-en-a.svg|The letters a, b, c and d inside an ellipse, joined by blue arrows, with a loop at a and another at d|420]]

*A relation $\sim$ on the set $A=\{a,b,c,d\}$.*

If the relation is $\sim$, the arrow from $a$ to $b$ indicates $a \sim b$. In this case, the relation is the set of pairs $\{(a,a),(a,b),(a,c),(b,a),(b,d),(c,b),(d,c),(d,d)\}$, that is, $a \sim a$, $a \sim b$, $a \sim c$, $b \sim a$, $b \sim d$, $c \sim b$, $d \sim c$ and $d \sim d$. Note that a relation does not have to go both ways: in the diagram, $b \sim d$ but not $d \sim b$. There are different kinds of relations, such as equivalence relations, order relations and tolerance relations.

- [[Sets]]
- [[Equivalence Relations]]
- [[Partitions]]
- [[Order Relations]]
- [[Maximal Elements and Chains]]
- [[Zorn's Lemma]] *Recommendation: come back after [[Ring Theory/index|Ring Theory]] and [[Field Theory/index|Field Theory]]*
- [[Tolerance Relations]]
- [[Functions]]
- [[Countable Sets]]
