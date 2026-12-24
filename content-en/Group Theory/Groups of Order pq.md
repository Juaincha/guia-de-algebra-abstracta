---
description: "The classification of the groups of order pq, with p<q primes: if p doesn't divide q-1 the only one is the cyclic group, and if it does there are exactly two, the cyclic group and a nonabelian semidirect product. Includes the criterion for two semidirect products to be isomorphic."
---
With the [[Sylow Theorems]] and [[Semidirect Products]] we can describe all the groups of certain orders. The cleanest case is that of the orders $pq$, with $p<q$ primes, such as $6=2·3$, $15=3·5$ or $21=3·7$. The answer depends on a single arithmetic fact: whether or not $p$ divides $q-1$.

## When two semidirect products are the same

Different homomorphisms $\varphi: H \to \mathrm{Aut}(N)$ can give isomorphic groups. The following criterion is enough for the cases in this article and in [[Groups of Order 12]].

>[!general] Changing the action by an automorphism
>>[!teorema] Theorem
>> Let $\varphi: H \to \mathrm{Aut}(N)$ be a homomorphism and $\alpha \in \mathrm{Aut}(H)$. Then $N \rtimes_{\varphi \circ \alpha} H \cong N \rtimes_\varphi H$.
>
>>[!demostracion] Proof
>> Let $\Psi(n,h)=(n,\alpha(h))$, which is bijective because $\alpha$ is. In $N \rtimes_{\varphi \circ \alpha} H$, $(n_1,h_1)(n_2,h_2)=(n_1\varphi_{\alpha(h_1)}(n_2),h_1h_2)$, whose image is $(n_1\varphi_{\alpha(h_1)}(n_2),\alpha(h_1)\alpha(h_2))$. That is exactly $(n_1,\alpha(h_1))(n_2,\alpha(h_2))$ in $N \rtimes_\varphi H$. Hence $\Psi$ is an isomorphism.

That is, what matters is not which element of $H$ acts in which way, but the shape of the action up to renaming the elements of $H$.

## The classification

>[!general] Groups of order pq
>>[!teorema] Theorem
>> Let $p<q$ be primes and let $G$ be a group of order $pq$.
>> 1. If $p \nmid q-1$, then $G \cong \mathbb{Z}_{pq}$.
>> 2. If $p \mid q-1$, then $G$ is isomorphic to $\mathbb{Z}_{pq}$ or to a unique nonabelian group $\mathbb{Z}_q \rtimes \mathbb{Z}_p$.
>
>>[!demostracion] Proof
>> **The Sylow $q$-subgroup is normal.** By the Sylow theorems, the number $n_q$ of Sylow $q$-subgroups divides $p$ and satisfies $n_q \equiv 1 \pmod q$. Since $p<q$, the only divisor of $p$ that is $\equiv 1 \pmod q$ is $1$. Hence there is a unique Sylow $q$-subgroup $Q$, and it is normal. It has order $q$, so $Q \cong \mathbb{Z}_q$.
>>
>> **There is a complement.** Let $P$ be a Sylow $p$-subgroup, of order $p$, so $P \cong \mathbb{Z}_p$. Since $|P \cap Q|$ divides $p$ and $q$, $P \cap Q=\{e\}$, and then $|PQ|=pq$, so $PQ=G$. By the **internal semidirect product**, $G \cong \mathbb{Z}_q \rtimes_\varphi \mathbb{Z}_p$ for some homomorphism $\varphi: \mathbb{Z}_p \to \mathrm{Aut}(\mathbb{Z}_q)$.
>>
>> **The possible actions.** $\mathrm{Aut}(\mathbb{Z}_q) \cong \mathbb{Z}_q^\times$ is cyclic of order $q-1$. The image of $\varphi$ has order dividing $p$, so it is $1$ or $p$.
>> 1. If $p \nmid q-1$, the image cannot have order $p$, so $\varphi$ is trivial, and $G \cong \mathbb{Z}_q \times \mathbb{Z}_p \cong \mathbb{Z}_{pq}$, by the [[Chinese Remainder Theorem]].
>> 2. If $p \mid q-1$, it can be trivial, which gives $\mathbb{Z}_{pq}$, or injective. A cyclic group has a unique subgroup of each order dividing its order, as in [[Cyclic Groups]], so all the injective $\varphi$ have the same image $A$, of order $p$. If $\varphi$ and $\varphi'$ are two of them, $\alpha=\varphi^{-1} \circ \varphi'$, taking $\varphi^{-1}: A \to \mathbb{Z}_p$, is an automorphism of $\mathbb{Z}_p$ with $\varphi'=\varphi \circ \alpha$, and by the previous theorem the two products are isomorphic. That product is not abelian, because $\mathbb{Z}_p$ acts on $\mathbb{Z}_q$ nontrivially, so it is not isomorphic to $\mathbb{Z}_{pq}$.

## Examples

| Order | $p \mid q-1$? | Groups |
| --- | :---: | --- |
| $6=2·3$ | yes | $\mathbb{Z}_6$ and $S_3 \cong D_3$ |
| $10=2·5$ | yes | $\mathbb{Z}_{10}$ and $D_5$ |
| $15=3·5$ | no | only $\mathbb{Z}_{15}$ |
| $21=3·7$ | yes | $\mathbb{Z}_{21}$ and $\mathbb{Z}_7 \rtimes \mathbb{Z}_3$ |
| $33=3·11$ | no | only $\mathbb{Z}_{33}$ |
| $35=5·7$ | no | only $\mathbb{Z}_{35}$ |

With $p=2$, always $2 \mid q-1$, and the nonabelian group is $D_q$: the nontrivial action of $\mathbb{Z}_2$ on $\mathbb{Z}_q$ is $k \mapsto -k$, as in the example of the dihedral group in [[Semidirect Products]]. This recovers what we saw in [[Groups of Small Order]] about the groups of order $2p$.

## Exercises

>[!ejercicio] Exercise
> Prove that every group of order $15$ is cyclic, and give another order of the form $pq$ with the same property.
>>[!demostracion]- Solution
>> $15=3·5$ and $3 \nmid 4$, so by the theorem the group is $\mathbb{Z}_{15}$. Another example is $35=5·7$, because $5 \nmid 6$.

>[!ejercicio] Exercise
> How many groups of order $39$ are there, up to isomorphism?
>>[!demostracion]- Solution
>> $39=3·13$ and $3 \mid 12$, so there are two: $\mathbb{Z}_{39}$ and a nonabelian semidirect product $\mathbb{Z}_{13} \rtimes \mathbb{Z}_3$. To build it we need an element of order $3$ in $\mathbb{Z}_{13}^\times$, such as $3$, because $3^3=27 \equiv 1 \pmod{13}$.

>[!ejercicio] Exercise
> In the nonabelian group of order $21$, with $a$ of order $7$, $b$ of order $3$ and $bab^{-1}=a^2$, compute $b^2ab^{-2}$ and check that $b^3ab^{-3}=a$.
>>[!demostracion]- Solution
>> Conjugating by $b$ squares $a$, so conjugating twice raises it to the fourth power: $b^2ab^{-2}=b(a^2)b^{-1}=(bab^{-1})^2=a^4$. Three times gives $a^8=a$, because $a^7=e$. This is consistent with $b^3=e$.
