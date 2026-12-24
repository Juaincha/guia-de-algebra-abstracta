---
description: "Techniques for working with group presentations: the presentation of the quaternion group, how innocent-looking rules can collapse a group, how to tell groups apart by counting homomorphisms and the limit imposed by the word problem."
---
A presentation is a very compact description, but it doesn't show the elements of the group directly. To know how many elements $\langle S \mid R \rangle$ has, or whether it is isomorphic to another group, we have to deduce it from the relations. This article collects three techniques that are useful in practice and shows an example of how deceptive relations can be.

## Counting with a normal form

The technique from [[Generators and Relations]] works for many finite groups: von Dyck's theorem gives a surjective homomorphism onto a known group, and the relations let us write each element in a standard form, of which there are few. Let's look at the case of the quaternion group $Q_8$ from [[Groups of Small Order]], made up of the matrices $\pm\mathbf{1}$, $\pm I$, $\pm J$ and $\pm K$.

>[!general] Presentation of the quaternions
>>[!teorema] Theorem
>> $Q_8 \cong \langle i,j \mid i^4, i^2=j^2, jij^{-1}=i^{-1} \rangle$.
>
>>[!demostracion] Proof
>> In $Q_8$, $I^2=J^2=-\mathbf{1}$, so $I^4=\mathbf{1}$ and $I^2=J^2$. Moreover $J^{-1}=-J$, $JI=-K$ and $KJ=-I$, so that
>> $$
>> JIJ^{-1}=(JI)(-J)=(-K)(-J)=KJ=-I=I^{-1}.
>> $$
>> The matrices $I$ and $J$ generate $Q_8$, because $IJ=K$ and the powers of $I$ give $\pm\mathbf{1}$ and $\pm I$. By von Dyck's theorem, there is a surjective homomorphism from the presented group $P$ onto $Q_8$ with $i \mapsto I$ and $j \mapsto J$.
>>
>> In $P$, from $jij^{-1}=i^{-1}$ we get $ji=i^{-1}j$, which lets us move each $j$ to the right of the powers of $i$. Moreover $j^2=i^2$, so a power of $j$ can be written as a power of $i$ times $j^0$ or $j^1$, and $j^{-1}=j^{-2}j=i^{-2}j$. Hence every element of $P$ is $i^aj^b$ with $0 \leq a<4$ and $b \in \{0,1\}$, so $|P| \leq 8=|Q_8|$, and the homomorphism is bijective.

Comparing with the presentation $\langle r,s \mid r^4, s^2, srs^{-1}=r^{-1} \rangle$ of $D_4$, the only difference is that $s^2=e$ was replaced by $j^2=i^2$. That change in a single rule is what separates the two nonabelian groups of order $8$.

## Rules that collapse the group

Relations can have consequences that are not visible at first sight. A surprising example is the two rules $xyx^{-1}=y^2$ and $yxy^{-1}=x^2$, which seem to describe an interesting group with two generators.

>[!general] A group that looks large and is trivial
>>[!teorema] Theorem
>> $\langle x,y \mid xyx^{-1}=y^2, yxy^{-1}=x^2 \rangle$ is the trivial group.
>
>>[!demostracion] Proof
>> The relations say that $xy=y^2x$ and that $yx=x^2y$. Using the first and then the second,
>> $$
>> xy=y^2x=y(yx)=y(x^2y)=yx^2y.
>> $$
>> Canceling $y$ on the right, $x=yx^2$, and canceling $x$ on the right, $e=yx$. Hence $y=x^{-1}$. Substituting into the first relation, $xx^{-1}x^{-1}=x^{-2}$, that is, $x^{-1}=x^{-2}$, and multiplying by $x^2$ we get $x=e$. Then also $y=x^{-1}=e$, and since $x$ and $y$ generate the group, the group is $\{e\}$.

The lesson is that a presentation guarantees nothing about the size of the group: the relations can force almost everything to equal $e$. That is why, to prove that a presented group is not trivial, or that two elements are different, we need to find a concrete group where the relations hold and those elements are different, and use von Dyck's theorem.

For example, if we remove the second rule, the group $\langle x,y \mid xyx^{-1}=y^2 \rangle$ is no longer trivial. In $\mathbb{Z}$, written additively, the elements $1$ and $0$ satisfy the relation, because $1+0-1=0=2·0$, and they generate $\mathbb{Z}$. By von Dyck's theorem there is a surjective homomorphism onto $\mathbb{Z}$ with $x \mapsto 1$ and $y \mapsto 0$, so the group is infinite and $x$ has infinite order, because its image does. That choice sends $y$ to the identity, so it says nothing about $y$. To see that $y \neq e$ we use another group: in $S_3$, $x=(1\,2)$ and $y=(1\,2\,3)$ satisfy $xyx^{-1}=(2\,1\,3)=(1\,3\,2)=y^2$, so there is a homomorphism with $y \mapsto (1\,2\,3) \neq \mathrm{id}$, and then $y \neq e$ in the presented group.

## Telling groups apart by counting homomorphisms

How do we prove that two presented groups are **not** isomorphic? A general method is to count the homomorphisms into a small group. If $G \cong G'$, composing with the isomorphism gives a bijection between the homomorphisms $G \to H$ and the homomorphisms $G' \to H$, so there are the same number of them. And, by von Dyck's theorem, counting the homomorphisms out of $\langle S \mid R \rangle$ means counting the ways of assigning elements of $H$ to the letters so that the relations hold.

For example, let's compare $\langle a \mid a^6 \rangle \cong \mathbb{Z}_6$ and $\langle r,s \mid r^3, s^2, srs^{-1}=r^{-1} \rangle \cong D_3$, counting the homomorphisms into $\mathbb{Z}_3$, written additively:
- For $\mathbb{Z}_6$, we have to choose $a \in \mathbb{Z}_3$ with $6a=0$, and all $3$ elements work. There are $3$ homomorphisms.
- For $D_3$, we have to choose $r,s \in \mathbb{Z}_3$ with $3r=0$, $2s=0$ and $s+r-s=-r$. The second gives $s=0$, because $2$ is invertible modulo $3$, and the third says $r=-r$, that is, $2r=0$, so $r=0$. There is $1$ homomorphism.

Since $3 \neq 1$, the groups are not isomorphic. In this case we already knew it because one is abelian and the other isn't, but the method works just as well with infinite groups or with presentations where it isn't obvious at first sight which group they describe.

## The word problem

The three techniques above work in many examples, but not always. The **word problem** asks whether there is a procedure that, given a finite presentation $\langle S \mid R \rangle$ and a word $w$, decides whether $w=e$ in the group. For free groups the answer is easy, reduce $w$ and see if it ends up empty, and the same goes for finite groups, abelian groups or groups with a normal form like the ones above.

In 1955 and 1958, Novikov and Boone proved independently that, in general, such a procedure **does not exist**: there are finite presentations, with a finite number of generators and relations, for which no algorithm can decide which words equal $e$. We don't prove this theorem, because it uses the theory of computation, but it explains why working with presentations requires ingenuity: presentations are the most compact way to describe a group, and for that very reason they hide a lot of information.

## Exercises

>[!ejercicio] Exercise
> Prove that $\langle a,b \mid a^2, b^3, ab=ba \rangle$ and $\langle a,b \mid a^2, b^3, aba^{-1}=b^{-1} \rangle$ are not isomorphic, by counting the homomorphisms into $\mathbb{Z}_3$.
>>[!demostracion]- Solution
>> In both cases, $2a=0$ in $\mathbb{Z}_3$ forces $a=0$, and $3b=0$ holds for every $b$. In the first, $a+b=b+a$ always holds, so there are $3$ homomorphisms. In the second, the relation $aba^{-1}=b^{-1}$ becomes $a+b-a=-b$, that is, $2b=0$, and then $b=0$: there is $1$ homomorphism. Hence they are not isomorphic. The first is $\mathbb{Z}_6$ and the second is $D_3$.

>[!ejercicio] Exercise
> Prove that $\langle a,b \mid a^2, b^2, (ab)^2 \rangle$ is abelian and has $4$ elements.
>>[!demostracion]- Solution
>> Since $a^2=b^2=e$, we have $a^{-1}=a$ and $b^{-1}=b$. From $(ab)^2=e$ we get $ab=(ab)^{-1}=b^{-1}a^{-1}=ba$, so the generators commute and the group is abelian. This is the presentation from the first exercise in [[Generators and Relations]], so it is $\mathbb{Z}_2 \times \mathbb{Z}_2$, with $4$ elements.

>[!ejercicio] Exercise
> Prove that in $\langle x,y \mid x^2=y^3 \rangle$ the element $x^2$ commutes with $x$ and with $y$.
>>[!demostracion]- Solution
>> Clearly $x^2$ commutes with $x$, because $x^2·x=x^3=x·x^2$. For $y$, we use that $x^2=y^3$: $x^2·y=y^3·y=y^4=y·y^3=y·x^2$. Since $x^2$ commutes with both generators, it commutes with the whole group.
