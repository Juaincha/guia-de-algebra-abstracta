---
description: "The symmetric group, made up of all the permutations of a set of n elements, with its matrix notation and cycle notation."
---
The symmetric group $(S_n,\circ)$ is the group of all permutations of a set of $n$ elements. For example, suppose we have three shapes:

![[grupo-simetrico-tres-objetos.svg|Six rows with a red triangle, a blue square and a green rhombus, each in a different order|560]]

*The six ways to arrange a red triangle, a blue square and a green rhombus in a row.*

This is the set of all permutations of the set. From combinatorics, we know that a set of $n$ elements has $n!$ permutations, so $S_n$ has $n!$ elements. But really, the elements of $S_n$ are not the ways the shapes are arranged, but the moves that rearrange them. For example, if we choose the first arrangement of the shapes as the base state, the action of leaving that arrangement unchanged is an element of $S_n$. The action of swapping the first shape with the second is another element of $S_n$. The action of moving each shape one position to the right, so that the last one goes back to the start, is also an element of $S_n$. So the shapes only serve to visualize the actions, but really each element of $S_n$ is a way of rearranging the elements of any set of $n$ elements. Since it doesn't matter which set we are rearranging, for simplicity we prefer to work with natural numbers. For example, we can say that the group $S_3$ moves the elements of $\{1,2,3\}$. Stated precisely, a permutation of $\{1,2,\dots,n\}$ is a bijective function from $\{1,2,\dots,n\}$ to itself, in the sense of [[Functions]]: every element lands somewhere, two different elements never land in the same place, and no place is left empty.

## Matrix notation and function notation

There are many notations for representing the elements of $S_n$. The first one we will use represents them by $2 \times n$ matrices. To represent the initial state of the set, we write the elements of $\{1,2,\dots,n\}$ in the first row. To represent the new arrangement, we write them rearranged in the second row. In this way, $\sigma = \begin{pmatrix} 1 & 2 & 3 \\ 3 & 1 & 2 \end{pmatrix}$ represents the permutation that moves all the elements of $\{1,2,3\}$ one position to the right.

Another notation we can use is to represent permutations as functions with an input and an output. A permutation $\sigma$ that takes an arrangement $A$ and returns another arrangement $B$ can be represented as $\sigma(A)=B$. So we can say that $\sigma = \begin{pmatrix} 1 & 2 & 3 \\ 3 & 1 & 2 \end{pmatrix}$ is equivalent to $\sigma(1,2,3)=(3,1,2)$.

## Composition

When composing permutations, we write them from right to left, so that $\beta \circ \alpha$ means doing the permutation $\alpha$ first and then the permutation $\beta$. For example, let $\alpha=\begin{pmatrix} 1 & 2 & 3 \\ 3 & 1 & 2 \end{pmatrix}$ and $\beta=\begin{pmatrix} 1 & 2 & 3 \\ 1 & 3 & 2 \end{pmatrix}$, and let's compute $\beta \circ \alpha$. The safest way is to follow each element, from right to left. $\alpha$ sends $1$ to $3$, and then $\beta$ sends $3$ to $2$, so $\beta \circ \alpha$ sends $1$ to $2$. Likewise, $\alpha$ sends $2$ to $1$ and $\beta$ leaves $1$ in place, so $2$ goes to $1$. Finally, $\alpha$ sends $3$ to $2$ and $\beta$ sends $2$ to $3$, so $3$ comes back to $3$. Therefore $\beta \circ \alpha=\begin{pmatrix} 1 & 2 & 3 \\ 2 & 1 & 3 \end{pmatrix}$.

![[grupo-simetrico-composicion-por-elementos.svg|The numbers 1, 2 and 3 in three columns, joined by colored arrows that follow each number in two steps|400]]

*To compute $\beta \circ \alpha$ we follow each element, first with $\alpha$ and then with $\beta$. $1$ ends up at $2$, $2$ at $1$ and $3$ at $3$.*

The order of composition matters. If we do $\beta$ first and then $\alpha$, $1$ stays at $1$ under $\beta$ and then $\alpha$ sends it to $3$; $2$ goes to $3$ and then to $2$; and $3$ goes to $2$ and then to $1$. So $\alpha \circ \beta=\begin{pmatrix} 1 & 2 & 3 \\ 3 & 2 & 1 \end{pmatrix}$, which is different from $\beta \circ \alpha$. Thus $S_3$ is not abelian, just like $D_3$ in [[Dihedral Group]].

Composing permutations in function notation is much simpler. Let's take the same example. Let $\alpha(1,2,3) = (3,1,2)$ and $\beta(1,2,3) = (1,3,2)$. Since the function doesn't depend on the names of the variables, we can say $\beta(x,y,z) = (x,z,y)$. Then rearranging first with $\alpha$ and then with $\beta$ becomes $\beta(\alpha(1,2,3))= \beta (3,1,2)=(3,2,1)$.

Shifting the perspective a bit, we can either treat a permutation as a function that takes one arrangement and returns another, or we can treat it as a function that takes the elements of the set and changes them. For example, in the permutation $\alpha(1,2,3) = (3,1,2)$ we can say that $1$ became $3$, $2$ became $1$ and $3$ became $2$. So $\alpha(1)=3$, $\alpha(2)=1$ and $\alpha(3)=2$. This view is the opposite of rearranging, since saying that $1$ became $3$ is the same as saying that $3$ moved to the position of $1$. What matters is that both ways give the same resulting order. Using both notations, we can say that $\alpha(1,2,3) = (\alpha(1),\alpha(2),\alpha(3))=(3,1,2)$. However, when composing, the two views give different results. As we saw, rearranging first with $\alpha$ and then with $\beta$ gives $(3,2,1)$, while $\beta \circ \alpha$, following each element, gives $(\beta(\alpha(1)),\beta(\alpha(2)),\beta(\alpha(3)))=(\beta(3),\beta(1),\beta(2))=(2,1,3)$. From now on we will use the element view, which is the one cycle notation uses.

## Cycle notation

Finally, the most widely used notation is cycle notation. We write $\sigma = (132)$ when we want to represent a cyclic permutation. This means that each element goes to the one that follows it inside the parentheses, and the last one goes to the first, closing the cycle. In this case, $\sigma=(132)$ means that $1$ becomes $3$, $3$ becomes $2$, and $2$ becomes $1$, which closes the cycle. In function notation, $\sigma(1,2,3) = (\sigma(1),\sigma(2),\sigma(3))=(3,1,2)$. If some elements are not mentioned, they are assumed not to move. For example, $(13)$ means that $1$ becomes $3$, $3$ becomes $1$ and $2$ stays fixed.

![[grupo-simetrico-ciclos.svg|The numbers 1, 3 and 2 joined by arrows in a cycle and, next to them, 1 and 3 joined by arrows in both directions with 2 apart|440]]

*In $(132)$, $1$ goes to $3$, $3$ to $2$ and $2$ to $1$. In $(13)$, $1$ and $3$ are swapped and $2$ does not move.*

When working with this notation, it is important to state which set we are working in. For example, if we work in $S_3$, $(132)$ is equivalent to $\begin{pmatrix} 1 & 2 & 3 \\ 3 & 1 & 2 \end{pmatrix}$, while in $S_4$, $(132)$ is equivalent to $\begin{pmatrix} 1 & 2 & 3 & 4\\ 3 & 1 & 2 & 4\end{pmatrix}$. With the other two notations the size of the set is always clear, but with cycle notation we have to state it. The main advantage of cycle notation is that it is very compact.

There is a theorem called the **fundamental decomposition theorem**, which states that every permutation can be written as a composition of cycles that share no elements, and that this composition is unique up to the order of the cycles. For example, $\begin{pmatrix} 1 & 2 & 3 & 4\\ 2 & 1 & 4 & 3\end{pmatrix}$ can be written as $(12) \circ (34)$, since $4$ goes to $3$ and $3$ goes to $4$, and then $2$ goes to $1$ and $1$ goes to $2$. Since the cycles share no elements, the order doesn't matter. That is, $(12) \circ (34)=(34) \circ (12)$, which means they commute. On the other hand, for cycles that share elements, and for permutations in general, the order can matter. To find the cycles of a permutation there is a recipe: start at $1$ and follow its path until you return to $1$, which gives the first cycle; then take the smallest number that hasn't appeared yet and repeat. For example, with $\sigma=\begin{pmatrix} 1 & 2 & 3 & 4 & 5\\ 3 & 5 & 1 & 2 & 4\end{pmatrix}$, $1$ goes to $3$ and $3$ goes back to $1$, which gives $(13)$; the smallest one left is $2$, which goes to $5$, $5$ goes to $4$ and $4$ goes to $2$, which gives $(254)$. So $\sigma=(13)(254)$.

Why does the recipe always work? When following the path $1,\sigma(1),\sigma(\sigma(1)),\dots$, since there are only $n$ elements, at some point a repeated one appears. The first one to repeat has to be $1$. If it were another element, say $y$, then two arrows would arrive at $y$: one from the element before $y$ the first time it appears, and another from the element before $y$ the second time. Those two elements are different, because before the first repetition there are no repeated elements, so $\sigma$ would send two different elements to the same $y$, which contradicts its being injective. That is why the path always closes by coming back to $1$. For the same reason, the path that starts from a number that hasn't appeared yet never enters an earlier cycle: the first element of the new path that was in an earlier cycle would receive two arrows, one from its neighbor in that cycle and another from the previous element of the new path, which is not in that cycle. So the cycles we obtain share no elements.

In [[Sign of a Permutation and the Alternating Group]] we will see that every permutation can also be written using cycles of only two elements.

![[grupo-simetrico-ciclos-disjuntos.svg|The numbers 1 and 2 joined by arrows in both directions and, separately, 3 and 4 joined the same way|330]]

*$(12)\circ(34)$ swaps $1$ with $2$ and $3$ with $4$. Since the cycles share no elements, the order doesn't matter.*

We should add that the permutation that moves no element, or, put another way, that sends each element to itself, is called the identity and is written $\mathrm{id}$.

## Exercise

>[!ejercicio] Exercise
>Simplify:
> 1. $(123)(123)$
> 2. $(123)(132)$
> 3. $(12)(23)(12)$
> 4. $(12)(23)(34)$
>>[!demostracion]- Solution
>> 1. $(123)(123)$. Let $\sigma=(123)$, that is, $\sigma(1,2,3)=(2,3,1)$. Changing the variables: $\sigma(x,y,z)=(y,z,x)$. Now: $(123)(123)=\sigma \circ \sigma(1,2,3)=\sigma(2,3,1)=(3,1,2)$. So $\sigma \circ \sigma(1,2,3)=\sigma^2(1,2,3)=(3,1,2)$. Since $1\mapsto 3$, $3\mapsto 2$ and $2\mapsto 1$, we get $\sigma^2=(132)$. Therefore $(123)(123)=(123)^2=(132)$.
>>
>> 2. $(123)(132)$. $(132)$ represents $1\mapsto 3$, $3\mapsto 2$ and $2\mapsto 1$. $(123)$ represents $1\mapsto 2$, $2\mapsto 3$ and $3\mapsto 1$. Applying $(132)$ and then $(123)$, we get $1\mapsto 3\mapsto 1$, $2\mapsto 1\mapsto 2$ and $3\mapsto 2\mapsto 3$. Since it sends each element to itself, $(123)(132)=\mathrm{id}$. Since by the previous result $(132)=(123)^2$, we get $(123)(123)^2=(123)^3=\mathrm{id}$.
>>
>> 3. $(12)(23)(12)$. From right to left, $(12)$ represents $1 \mapsto 2$, $2\mapsto 1$. $(23)$ represents $2 \mapsto 3$, $3 \mapsto 2$. Composing $(12) \circ (23) \circ (12)$: $1\mapsto 2 \mapsto 3\mapsto 3$, $2\mapsto 1 \mapsto 1 \mapsto 2$, $3 \mapsto 3 \mapsto 2 \mapsto 1$. Therefore $(12)(23)(12)$ represents $1\mapsto3$, $2\mapsto2$, $3\mapsto1$. So $(12)(23)(12)=(13)$.
>>
>> 4. $(12)(23)(34)$. From right to left, $(34)$ represents $3\mapsto4$, $4\mapsto3$, $(23)$ represents $2\mapsto3$, $3\mapsto2$ and $(12)$ represents $1\mapsto2$, $2\mapsto1$. Composing: $1\mapsto1 \mapsto1 \mapsto2$, $2\mapsto 2\mapsto 3\mapsto 3$, $3\mapsto4 \mapsto4 \mapsto4$, $4\mapsto 3 \mapsto2 \mapsto1$. So $1\mapsto 2$, $2 \mapsto 3$, $3 \mapsto 4$ and $4 \mapsto1$. Therefore $(12)(23)(34)=(1234)$.

## Why it is a group

After this introduction, it is time to interpret the permutations of a set as a group.

>[!teorema] Theorem
> Let $(S_n,\circ)$ be the set of all permutations of a set of $n$ elements together with the operation of function composition. Then $(S_n, \circ)$ is a group.

>[!demostracion] Proof
> Consider the set $A=\{1,2,3,\dots,n\}$. Let $S_n$ be the set of permutations of this set. Let $\alpha, \beta, \gamma \in S_n$. Then:
>
> 1. Since $\beta$ rearranges the elements of $A$ without repeating or losing any, and then $\alpha$ does the same with the result, $\alpha \circ \beta$ also rearranges the elements of $A$ without repeating or losing any. That is, $\alpha \circ \beta$ is a permutation of $A$, and therefore $\alpha \circ \beta \in S_n$. So there is closure.
>
> 2. Since the permutations of the set are functions, $(\alpha \circ \beta) \circ \gamma=\alpha \circ (\beta \circ \gamma)$. So there is associativity.
>
> 3. Consider the identity $\mathrm{id}$, defined so that for all $x\in A$, $\mathrm{id}(x)=x$. Then, for all $x \in A$, $(\mathrm{id} \circ \alpha)(x)=\mathrm{id}(\alpha(x))=\alpha(x)$, since $\alpha(x) \in A$. Therefore $\mathrm{id} \circ \alpha = \alpha$. Since $\alpha$ is arbitrary, for all $\alpha \in S_n$, $\mathrm{id} \circ \alpha = \alpha$. So there is an identity element.
>
> 4. Let $\alpha \in S_n$. Suppose first that $\alpha$ is a cycle, $\alpha = (abc\dots k)$. Then $\alpha$ amounts to $a \mapsto b$, $b\mapsto c$, and so on up to $k\mapsto a$. Consider $\beta = (k\dots cba)$. Then $\beta$ amounts to $a\mapsto k$, $b\mapsto a$, $c\mapsto b$, and so on. So the composition $\beta \circ \alpha$ amounts to $a\mapsto b \mapsto a$, $b \mapsto c \mapsto b$, and so on up to $k\mapsto a \mapsto k$. So $\beta \circ \alpha$ corresponds to $a\mapsto a$, $b \mapsto b$, $c \mapsto c$, and so on. Therefore $\beta \circ \alpha= \mathrm{id}$. If $\alpha$ is not a cycle, by the **fundamental decomposition theorem** $\alpha=\alpha_1 \circ \alpha_2 \circ \dots \circ \alpha_m$, where the $\alpha_i$ are cycles that share no elements. Let $\beta_i$ be the cycle $\alpha_i$ written backwards, and let $\beta=\beta_1 \circ \beta_2 \circ \dots \circ \beta_m$. Since cycles that share no elements commute, we can rearrange $\beta \circ \alpha$ as $(\beta_1 \circ \alpha_1) \circ (\beta_2 \circ \alpha_2) \circ \dots \circ (\beta_m \circ \alpha_m)$. By the previous case, each $\beta_i \circ \alpha_i=\mathrm{id}$, and therefore $\beta \circ \alpha=\mathrm{id}$. Since $\alpha$ is arbitrary, for each $\alpha \in S_n$ there exists a $\beta$ such that $\beta \circ \alpha = \mathrm{id}$. So there are inverses.
>
> Having gathered the four axioms, $(S_n,\circ)$ is a group.

This proof sheds light on how to find the inverse of permutations written in cycle notation: it is enough to write each cycle backwards. For example, the inverse of $\sigma=(13)(254)$ is $\sigma^{-1}=(31)(452)$, which is also written $(13)(245)$, starting each cycle with its smallest element. Let's check with $2$: $\sigma$ sends it to $5$, and $\sigma^{-1}$ sends $5$ back to $2$.

## Exercises

>[!ejercicio] Exercise
> Let $\sigma=\begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6\\ 2 & 4 & 6 & 1 & 3 & 5\end{pmatrix}$. Write $\sigma$ in cycle notation and find $\sigma^{-1}$, in cycle notation and in matrix notation.
>>[!demostracion]- Solution
>> Using the recipe: $1$ goes to $2$, $2$ goes to $4$ and $4$ goes back to $1$, which gives $(124)$. The smallest one left is $3$, which goes to $6$, $6$ goes to $5$ and $5$ goes back to $3$, which gives $(365)$. So $\sigma=(124)(365)$.
>>
>> For the inverse, we write each cycle backwards: $\sigma^{-1}=(421)(563)$, which, starting each cycle with its smallest element, is $(142)(356)$. In matrix notation, $\sigma^{-1}$ sends $1$ to $4$, $2$ to $1$, $3$ to $5$, $4$ to $2$, $5$ to $6$ and $6$ to $3$, so $\sigma^{-1}=\begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6\\ 4 & 1 & 5 & 2 & 6 & 3\end{pmatrix}$. It can also be obtained by swapping the two rows of $\sigma$ and sorting the columns by the top row. Let's check with $3$: $\sigma$ sends it to $6$, and $\sigma^{-1}$ sends $6$ back to $3$.

>[!ejercicio] Exercise
> In $S_4$, let $\tau=(1234)$. Compute $\tau^2$, $\tau^3$ and $\tau^4$, and conclude what $\tau^{-1}$ is.
>>[!demostracion]- Solution
>> $\tau$ sends each number to the next one, and $4$ to $1$. Then $\tau^2$ moves everything forward two places: $1 \mapsto 3$, $3 \mapsto 1$, $2 \mapsto 4$ and $4 \mapsto 2$, so $\tau^2=(13)(24)$. $\tau^3$ moves everything forward three places, which is the same as moving back one: $1 \mapsto 4$, $4 \mapsto 3$, $3 \mapsto 2$ and $2 \mapsto 1$, so $\tau^3=(1432)$. $\tau^4$ moves everything forward four places, and each number returns to its place, so $\tau^4=\mathrm{id}$.
>>
>> Since $\tau^3·\tau=\tau^4=\mathrm{id}$, the inverse of $\tau$ is $\tau^3=(1432)$. This agrees with the rule of writing the cycle backwards: $(4321)$, which starting with $1$ is $(1432)$.
