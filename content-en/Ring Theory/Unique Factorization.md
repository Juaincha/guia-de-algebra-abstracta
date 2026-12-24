---
description: "Unique factorization domains, why factorization is unique when irreducibles are prime, why every principal ideal domain has unique factorization, and the fundamental theorem of arithmetic as a consequence."
---
The **fundamental theorem of arithmetic** says that every integer greater than $1$ is a product of primes, in only one way up to order, as we saw in [[Prime Numbers and Factorization]]. In [[Divisibility in a Domain]] we saw that in $\mathbb{Z}[\sqrt{-5}]$ this fails, because $6=2·3=(1+\sqrt{-5})(1-\sqrt{-5})$. In this article we see what is needed for it to work, and we prove that it works in every principal ideal domain, with the fundamental theorem of arithmetic as a special case. Throughout the article, $R$ is an integral domain.

## Definition

In an arbitrary ring, factorization can only be unique up to two things: the order of the factors, and units. For example, in $\mathbb{Z}$, $6=2·3=3·2=(-2)·(-3)$, and all three are "the same" factorization.

>[!definicion] Definition
> A **unique factorization domain**, or **UFD**, is an integral domain $R$ such that every $a \in R$ other than $0$ and not a unit satisfies:
> 1. **Existence.** $a=p_1 \cdots p_n$ for some irreducibles $p_1,\dots,p_n$.
> 2. **Uniqueness.** If also $a=q_1 \cdots q_m$ with the $q_j$ irreducible, then $n=m$ and, after reordering the $q_j$, we have $p_i \approx q_i$ for all $i$.

## Uniqueness

Uniqueness depends exactly on irreducibles being prime.

>[!general] Uniqueness of the factorization
>>[!teorema] Theorem
>> Suppose that in $R$ every irreducible is prime. If $p_1 \cdots p_n=q_1 \cdots q_m$ with all the $p_i$ and $q_j$ irreducible, then $n=m$ and, after reordering the $q_j$, $p_i \approx q_i$ for all $i$.
>
>>[!demostracion] Proof
>> By induction on $n$. Let $n=1$. If we had $m \geq 2$, we would have $p_1=q_1·(q_2 \cdots q_m)$ with $p_1$ irreducible, so $q_1$ or $q_2 \cdots q_m$ would be a unit. But neither is, because a product of non-units in a domain is not a unit: if $q_1·c=u$ with $u$ a unit, then $q_1·(cu^{-1})=1$ and $q_1$ would be a unit. So $m=1$ and $p_1=q_1$.
>>
>> Let $n \geq 2$ and suppose the theorem holds for products of $n-1$ irreducibles. Since $p_n$ is irreducible, it is prime, and it divides $q_1 \cdots q_m$. Since $q_1 \cdots q_m=q_1·(q_2 \cdots q_m)$, and $p_n$ is prime, it divides $q_1$ or $q_2 \cdots q_m$. In the second case, we repeat the argument with $q_2·(q_3 \cdots q_m)$, and so on: after at most $m-1$ steps, $p_n$ divides some $q_j$. Reordering, suppose that $p_n \mid q_m$, that is, $q_m=p_n·u$. Since $q_m$ is irreducible and $p_n$ is not a unit, $u$ is a unit, so $p_n \approx q_m$. Then
>>
>> $$
>> p_1 \cdots p_{n-1}·p_n=q_1 \cdots q_{m-1}·u·p_n,
>> $$
>>
>> and by **cancellation in a domain**, from [[Integral Domains and Fields]], $p_1 \cdots p_{n-1}=(u·q_1)·q_2 \cdots q_{m-1}$. The element $u·q_1$ is irreducible because it is an associate of an irreducible. If $m=1$, the right-hand side would be $u$, a unit, which is impossible because the left-hand side is not. So $m-1 \geq 1$, and by the induction hypothesis, $n-1=m-1$ and, after reordering, $p_1 \approx u·q_1 \approx q_1$ and $p_i \approx q_i$ for $2 \leq i \leq n-1$. Therefore $n=m$ and $p_i \approx q_i$ for all $i$.

The converse also holds: in a UFD, every irreducible is prime, as one of the exercises asks you to prove. So in $\mathbb{Z}[\sqrt{-5}]$ factorization is not unique precisely because $2$ is irreducible but not prime.

## Existence in a PID

For existence we have to rule out an element that can be split forever: $a=a_1·b_1$, $a_1=a_2·b_2$, and so on without end. In $\mathbb{Z}$ it is clear why this does not happen: if we split $60=2·30$, then $30=2·15$ and $15=3·5$, each factor we keep splitting is smaller in absolute value, so the process ends. In the language of ideals, each step enlarges the ideal: $\langle 60 \rangle \subsetneq \langle 30 \rangle \subsetneq \langle 15 \rangle \subsetneq \langle 5 \rangle$, because dividing by a factor that is not a unit gives a generator of which the previous one is a multiple. In an arbitrary ring there is no "size" that goes down, but in a PID chains of ideals have the following property, which does the same job.

>[!general] Chains of ideals in a PID
>>[!teorema] Theorem
>> Let $R$ be a PID and let $I_1 \subseteq I_2 \subseteq I_3 \subseteq \cdots$ be a chain of ideals of $R$. Then there exists $N$ such that $I_n=I_N$ for all $n \geq N$.
>
>>[!demostracion] Proof
>> Let $I=\bigcup_{n} I_n$. It is an ideal: if $a,b \in I$, then $a \in I_k$ and $b \in I_l$ for some $k,l$, and if $k \leq l$, both are in $I_l$, so $a-b \in I_l \subseteq I$, and for all $r \in R$, $r·a \in I_k \subseteq I$. Since $R$ is a PID, $I=\langle d \rangle$, and since $d \in I$, $d \in I_N$ for some $N$. Then, for all $n \geq N$, $I=\langle d \rangle \subseteq I_N \subseteq I_n \subseteq I$, so $I_n=I_N$.

>[!general] Existence of the factorization in a PID
>>[!teorema] Theorem
>> Let $R$ be a PID. Every $a \in R$ other than $0$ and not a unit is a product of irreducibles.
>
>>[!demostracion] Proof
>> Suppose that there exists an $a_0$, other than $0$ and not a unit, that is not a product of irreducibles. In particular, $a_0$ is not irreducible, so $a_0=b·c$ with $b$ and $c$ not units, and both other than $0$. If $b$ and $c$ were products of irreducibles, $a_0$ would be one too, so one of the two, say $a_1$, is not. Since $a_1 \mid a_0$, $\langle a_0 \rangle \subseteq \langle a_1 \rangle$, and the inclusion is strict: if they were equal, by the **characterization of associates**, $a_0 \approx a_1$, and the other factor would be a unit. Repeating the argument with $a_1$ we get $a_2$, and so on, a chain
>>
>> $$
>> \langle a_0 \rangle \subsetneq \langle a_1 \rangle \subsetneq \langle a_2 \rangle \subsetneq \cdots
>> $$
>>
>> that never stops. This contradicts the theorem on **chains of ideals in a PID**. Therefore every $a$ other than $0$ and not a unit is a product of irreducibles.

## Every PID Is a UFD

>[!general] Every PID is a UFD
>>[!teorema] Theorem
>> Every principal ideal domain is a unique factorization domain.
>
>>[!demostracion] Proof
>> Let $R$ be a PID. Existence is the previous theorem. Since **in a PID, irreducible and prime are the same**, from [[Principal Ideal Domains]], every irreducible of $R$ is prime, so uniqueness is the **uniqueness of the factorization**. Therefore $R$ is a UFD.

Putting this together with what came before, for integral domains:

$$
\text{Euclidean} \implies \text{PID} \implies \text{UFD}.
$$

Neither arrow can be reversed. There are PIDs that are not Euclidean, such as $\mathbb{Z}\left[\frac{1+\sqrt{-19}}{2}\right]$, although proving it is long. And there are UFDs that are not PIDs: $\mathbb{Z}[x]$ is not a PID, as we saw in [[Principal Ideal Domains]], but one can prove that it is a UFD, using Gauss's lemma from [[Irreducible Polynomials]].

## Consequences

**The fundamental theorem of arithmetic.** $\mathbb{Z}$ is Euclidean, so it is a UFD. Since the irreducibles of $\mathbb{Z}$ are the $\pm p$ with $p$ prime, and the associates of an integer are itself and its negative, this says that every integer $n>1$ is a product of prime numbers, unique up to order. For example, $60=2·2·3·5$, and every other factorization of $60$ into irreducibles, such as $(-2)·2·(-3)·5$, is obtained by changing signs and reordering.

**Polynomials.** $K[x]$ is Euclidean, so every polynomial of degree at least $1$ is a product of irreducible polynomials, unique up to order and nonzero constants. If we require the factors to be monic, the factorization is unique up to order and a constant in front. For example, in $\mathbb{R}[x]$, $2x^3-2x=2·x·(x-1)·(x+1)$.

**Gaussian integers.** $\mathbb{Z}[i]$ is Euclidean, so it is a UFD. Its irreducibles are studied in [[Gaussian Integers]].

**$\mathbb{Z}[\sqrt{-5}]$.** Since it is not a UFD, it is not a PID either, nor a Euclidean domain, with any norm.

## Exercises

>[!ejercicio] Exercise
> Prove that in a UFD every irreducible is prime.
>>[!demostracion]- Solution
>> Let $p$ be irreducible and suppose that $p \mid a·b$, that is, $a·b=p·c$. If $a=0$ or $b=0$, $p$ divides that factor. If $a$ is a unit, $b=a^{-1}·p·c$ and $p \mid b$; the same if $b$ is a unit. Otherwise, $a$ and $b$ are products of irreducibles, and $c \neq 0$ because $a·b \neq 0$, so $c$ is a unit or a product of irreducibles. Putting this together, $a·b$ has two factorizations: that of $a$ followed by that of $b$, and $p$ followed by that of $c$ (if $c$ is a unit, it is absorbed into $p$). By uniqueness, $p$ is an associate of some irreducible in the factorization of $a$ or of $b$, and then $p$ divides $a$ or $b$.

>[!ejercicio] Exercise
> Factor $x^4-1$ into irreducibles in $\mathbb{R}[x]$ and in $\mathbb{C}[x]$.
>>[!demostracion]- Solution
>> $x^4-1=(x^2-1)(x^2+1)=(x-1)(x+1)(x^2+1)$. In $\mathbb{R}[x]$, $x^2+1$ has no roots, and by the degree $2$ criterion from [[Irreducible Polynomials]], it is irreducible, so that is the factorization. In $\mathbb{C}[x]$, $x^2+1=(x-i)(x+i)$, so $x^4-1=(x-1)(x+1)(x-i)(x+i)$.

>[!ejercicio] Exercise
> Prove that in a UFD, any two nonzero elements have a greatest common divisor.
>>[!demostracion]- Solution
>> If $a$ or $b$ is a unit, that unit is a greatest common divisor. Otherwise, write $a=u·p_1^{e_1} \cdots p_k^{e_k}$ and $b=v·p_1^{f_1} \cdots p_k^{f_k}$, where $u,v$ are units, the $p_i$ are pairwise non-associate irreducibles, and $e_i,f_i \geq 0$, using the same $p_i$ for both. Let $d=p_1^{\min(e_1,f_1)} \cdots p_k^{\min(e_k,f_k)}$. Then $d \mid a$ and $d \mid b$. If $c \mid a$ and $c \mid b$, by uniqueness, each irreducible of $c$ is an associate of some $p_i$, and it appears at most $\min(e_i,f_i)$ times, so $c \mid d$. Therefore $d$ is a greatest common divisor.
