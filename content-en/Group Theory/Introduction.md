---
description: "What group theory studies, starting from the symmetries of an equilateral triangle and the four properties they have in common."
---
Group theory is an area of mathematics that studies structures called **groups**, which are interesting because they can represent sets of symmetries and their compositions.

## The symmetries of the triangle

When we study the symmetries of an equilateral triangle, we notice that we can rotate it 120° counterclockwise, rotate it 840° clockwise, reflect it across the vertical axis, and so on. All of these transformations are symmetries because, after applying them, the triangle occupies exactly the same place again. Even so, we can tell one transformation from another if we number the vertices.

In general, we like to give names to the valid transformations. In this case, we call $r$ the rotation by 120° counterclockwise and $s$ the reflection across the vertical axis. One can prove that every possible symmetry of the equilateral triangle can be written as a combination of $s$ and $r$. In fact, there are exactly six: doing nothing, $r$, $r^2$, $s$, $rs$ and $r^2s$, as the picture shows. In [[Dihedral Group]] we will study this kind of group in depth.

![[introduccion-simetrias-del-triangulo.svg|Six equilateral triangles with the vertices 1, 2 and 3 in different positions, two with a rotation arrow and three with a dotted axis|560]]

*The six symmetries of the equilateral triangle. The action of doing nothing is called $e$.*

## The four properties

The key thing about groups is that they have four properties:
1. Doing two symmetries in a row amounts to doing a single symmetry, which is also in the group. For example, in the triangle, rotating 120° counterclockwise and then rotating 120° counterclockwise again amounts to rotating 240° counterclockwise. This property is called **closure**.
2. Composition of transformations is associative. For example, in the triangle, rotating 120° counterclockwise and then doing "reflect vertically and then rotate 120° clockwise" is the same as first doing "rotate 120° counterclockwise and then reflect vertically" and then rotating 120° clockwise. This becomes much simpler with the notation $a\circ (b\circ c) = (a\circ b) \circ c$. This property is called **associativity**.
3. They have an element that leaves everything as it was. For example, in the triangle it is the symmetry of doing nothing. This element is called the **identity element**.
4. Each element has an inverse that undoes the transformation. For example, in the triangle the inverse of a rotation by 120° counterclockwise is a rotation by 120° clockwise. This element is called the **inverse**.

Any set that has an operation and satisfies these four properties is a group, even if it is not so obvious that it has anything to do with symmetries.

## The Rubik's cube

Another group is that of the possible moves on a Rubik's cube. In Rubik's cube notation, we can turn any of the six faces clockwise by applying $L$, $R$, $U$, $D$, $F$ and $B$. We can also turn any of the six faces counterclockwise by applying $L'$, $R'$, $U'$, $D'$, $F'$ and $B'$. Naturally, $R$ and $R'$ cancel out, since doing one and then the other amounts to doing nothing. So $R'$ is the inverse of $R$. Composing face turns always gives another transformation of the cube. With all this, and since composition of transformations is always associative, the set of all transformations of the Rubik's cube forms a group.

![[introduccion-cubo-giro-y-su-inverso.svg|Three three-by-three cubes in a row, joined by arrows, where the middle one has its right layer turned|570]]

*Turning the right face with $R$ changes one column of the top face and one of the front face. Turning it with $R'$ puts the cube back the way it was.*

It's time to understand groups from an algebraic point of view! Later on we will connect it back to this notion of symmetry.
