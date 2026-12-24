---
description: "Burnside's lemma, which counts orbits by averaging how many elements each symmetry fixes: how many different necklaces there are if rotating a necklace doesn't change it, with and without allowing it to be flipped over."
---
How many different necklaces of $4$ beads can be made with white and black beads? There are $2^4=16$ ways to paint the four positions, but two paintings that can be obtained from each other by rotating the necklace are the same necklace. So the question is how many **orbits** the action of the rotations on the $16$ paintings has, in the sense of [[Group Actions and the Orbit-Stabilizer Theorem]]. In this article we see a formula that answers this kind of question without having to list the orbits, just by counting how many elements each symmetry fixes.

Throughout the article, $G$ is a finite group acting on a finite set $X$, with the notation $g \star x$, and we write $G \star x$ for the orbit of $x$ and $G_x$ for its stabilizer.

## Counting by hand

Let's number the positions $1,2,3,4$ around the circle, and write a painting as a word, such as $\mathrm{WWBB}$ (W for white, B for black). The rotations form the cyclic group $\{e,r,r^2,r^3\}$, where $r$ rotates by one position. Grouping the $16$ words into orbits:
- $\mathrm{WWWW}$ and $\mathrm{BBBB}$, each on its own.
- One black: $\mathrm{BWWW},\ \mathrm{WBWW},\ \mathrm{WWBW},\ \mathrm{WWWB}$.
- One white: the four of the form $\mathrm{WBBB}$.
- Two blacks together: $\mathrm{BBWW},\ \mathrm{WBBW},\ \mathrm{WWBB},\ \mathrm{BWWB}$.
- Two blacks apart: $\mathrm{BWBW}$ and $\mathrm{WBWB}$.

There are $6$ necklaces. The orbits have different sizes, $1$, $1$, $4$, $4$, $4$ and $2$, so it isn't enough to divide $16$ by $4$.

![[grupos-collares-4.svg|Six circular necklaces of four beads each, one per orbit: all white, all black, one black, one white, two blacks together and two blacks opposite; below each one, the number of paintings in its orbit: 1, 1, 4, 4, 4 and 2|560]]

*The $6$ necklaces of $4$ beads with two colors. Below each one, how many of the $16$ paintings represent it.*

## The lemma

The idea is to count in two ways the pairs $(g,x)$ with $g \star x=x$. For each $g \in G$, let

$$
\mathrm{Fix}(g)=\{x \in X \mid g \star x=x\},
$$

be the set of elements that $g$ fixes.

>[!general] Burnside's Lemma
>>[!teorema] Theorem
>> The number of orbits of the action is
>>
>> $$
>> \frac{1}{|G|}\sum_{g \in G}|\mathrm{Fix}(g)|.
>> $$
>
>>[!demostracion] Proof
>> Let $F=\{(g,x) \in G \times X \mid g \star x=x\}$. Counting by $g$ first, $|F|=\sum_{g}|\mathrm{Fix}(g)|$. Counting by $x$ first, for each $x$ the elements $g$ with $g \star x=x$ form the stabilizer $G_x$, so $|F|=\sum_{x}|G_x|$. By the **orbit-stabilizer theorem**, $|G_x|=\frac{|G|}{|G \star x|}$, and so
>>
>> $$
>> \sum_{g \in G}|\mathrm{Fix}(g)|=|G|\sum_{x \in X}\frac{1}{|G \star x|}.
>> $$
>>
>> In the last sum, each orbit $O$ appears once for each of its $|O|$ elements, and each time it contributes $\frac{1}{|O|}$, so it contributes $1$ in total. Hence the sum is the number of orbits, and it only remains to divide by $|G|$.

In words: the number of orbits is the **average**, over the elements of the group, of how many points each one fixes. Although the lemma bears Burnside's name, Cauchy and Frobenius already knew it.

## The necklaces, again

Let's count how many paintings each rotation fixes.
- $e$ moves nothing: it fixes all $16$.
- $r$ and $r^3$ move each position to the next or the previous one, so a fixed painting has all four beads the same color: there are $2$.
- $r^2$ swaps the opposite positions $1 \leftrightarrow 3$ and $2 \leftrightarrow 4$. A fixed painting has bead $1$ equal to bead $3$ and bead $2$ equal to bead $4$: there are $2·2=4$.

By the lemma, there are $\frac{16+2+4+2}{4}=6$ necklaces, just as when we counted by hand.

In this example we can see the whole proof at work. In the following table there is one row for each rotation, one column for each painting, and a large dot at each pair $(g,x)$ with $g \star x=x$, that is, at each element of the set $F$ from the proof.

![[grupos-burnside-pares.svg|A table with four rows, e, r, r squared and r cubed, and sixteen columns headed by the four-bead necklaces, grouped into six colored bands according to their orbit; a large black dot marks each pair in which the rotation fixes the painting; on the right the row sums, 16, 2, 4 and 2, and below the column sums, which add up to 4 in each band|720]]

*The pairs $(g,x)$ with $g \star x=x$ for the necklaces of $4$ beads. Each colored band is an orbit: turquoise for the two one-color paintings, blue for one black bead, green for one white bead, orange for two adjacent black beads and purple for two separated black beads. On the right, the sum of each row is $|\mathrm{Fix}(g)|$; below, the sum of each column is $|G_x|$.*

Adding up by rows we get $16+2+4+2=24$. Adding up by columns, each column counts the elements of the stabilizer of its painting, and here is the key point: within each band, the columns add up to exactly $4=|G|$. An orbit with many paintings has small stabilizers, and one with few paintings has large ones. The blue orbit has $4$ paintings, each fixed only by $e$, and the purple one has $2$, each fixed by $e$ and by $r^2$. That is the **orbit-stabilizer theorem**: $|G \star x|·|G_x|=|G|$. So each orbit contributes $|G|$ dots to the table, the table has $|G|$ times the number of orbits, $24=4·6$, and dividing by $|G|$ leaves the number of orbits.

With $3$ colors, without listing anything: $e$ fixes all $3^4=81$ paintings, $r$ and $r^3$ fix $3$, and $r^2$ fixes $3^2=9$. There are $\frac{81+3+9+3}{4}=24$ necklaces.

## Bracelets: they can be flipped over

A **bracelet** is a necklace that can also be flipped over, as if looked at from the other side. Now the dihedral group $D_4$ from [[Dihedral Group]] acts, with the $4$ rotations and $4$ reflections of the square. For $3$ colors, the reflections are of two kinds:
- The $2$ that pass through two opposite beads fix those two and swap the other two: a fixed painting is chosen with $3$ colors for each of the two fixed beads and one for the pair, $3^3=27$.
- The $2$ that pass through the midpoints of two sides swap the beads in pairs: $3^2=9$.

By the lemma, there are $\frac{81+3+9+3+27+27+9+9}{8}=\frac{168}{8}=21$ bracelets. There are fewer than the $24$ necklaces because some different necklaces are mirror images of each other, like $\mathrm{WBGG}$ and $\mathrm{WGGB}$, with a third color $\mathrm{G}$ (gray): when flipped over, they count as a single bracelet.

## Exercises

>[!ejercicio] Exercise
> How many necklaces of $6$ beads are there with $2$ colors, if only rotation is allowed?
>>[!demostracion]- Solution
>> The group is $\{e,r,\dots,r^5\}$. $e$ fixes $2^6=64$. $r$ and $r^5$ fix $2$. $r^2$ and $r^4$ split the positions into two cycles, $\{1,3,5\}$ and $\{2,4,6\}$, and fix $2^2=4$. $r^3$ splits them into three opposite pairs and fixes $2^3=8$. The total is $\frac{64+2+4+8+4+2}{6}=\frac{84}{6}=14$.

>[!ejercicio] Exercise
> In how many ways can the vertices of an equilateral triangle be painted with $k$ colors, if two paintings that can be obtained from each other by a symmetry of the triangle are considered equal?
>>[!demostracion]- Solution
>> The group is $D_3$, with $6$ elements. The identity fixes $k^3$, the two rotations fix $k$, and each of the three reflections fixes one vertex and swaps the other two, so it fixes $k^2$. The total is $\frac{k^3+3k^2+2k}{6}$. For $k=2$ this gives $\frac{8+12+4}{6}=4$: all three vertices the same color, in two ways, or two of one color and one of the other, in two ways.

>[!ejercicio] Exercise
> Prove that if $G$ acts on $X$ so that there is a single orbit, then the average of $|\mathrm{Fix}(g)|$ is $1$. Use this to prove that, if $|X| \geq 2$, there is a $g \in G$ that fixes no element.
>>[!demostracion]- Solution
>> By the lemma, the average is the number of orbits, which is $1$. The identity fixes all $|X| \geq 2$ elements, so it is above the average. If no $g$ had $|\mathrm{Fix}(g)|=0$, all of them would have at least $1$, and with the identity above that, the average would be greater than $1$. Hence some $g$ fixes nothing.
