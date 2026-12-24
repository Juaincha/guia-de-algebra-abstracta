---
description: "The Gauss-Wantzel theorem: the regular polygon with n sides can be constructed with straightedge and compass if and only if φ(n) is a power of 2, that is, if n is a power of 2 times distinct Fermat primes; that is why the heptagon cannot be constructed and the 17-gon can."
---
The Greeks knew how to construct with straightedge and compass the equilateral triangle, the square, the pentagon and the hexagon, and from them the polygons with twice as many sides. For two thousand years nobody knew how to construct the heptagon, or any new polygon. In 1796, at nineteen years old, Gauss constructed the regular polygon with $17$ sides, and explained exactly which ones can be constructed. The explanation is the Galois theory of [[Cyclotomic Extensions]].

## Constructing a polygon is constructing a cosine

In [[Straightedge and Compass Constructions]] we saw that the constructible real numbers form a field, which contains the square root of each of its positive elements, and that if $\alpha$ is constructible, $[\mathbb{Q}(\alpha):\mathbb{Q}]$ is a power of $2$. Constructing the regular $n$-gon inscribed in a circle of radius $1$ is the same as constructing the angle $\frac{2\pi}{n}$, and that is the same as constructing the number $c_n=\cos\frac{2\pi}{n}$: given the angle, its cosine is the projection of a point, and given the cosine, the angle is obtained by raising a perpendicular.

Moreover, $c_n$ is closely related to $\zeta=\zeta_n$: since $\zeta^{-1}=\overline{\zeta}$, we have $\zeta+\zeta^{-1}=2c_n$, so $c_n \in \mathbb{Q}(\zeta)$. And $\zeta$ is a root of $x^2-2c_nx+1$, because $\zeta^2+1=\zeta(\zeta+\zeta^{-1})=2c_n\zeta$. Hence $[\mathbb{Q}(\zeta):\mathbb{Q}(c_n)] \leq 2$, and since $\zeta$ is not real for $n \geq 3$, it is exactly $2$.

## The theorem

>[!general] Gauss-Wantzel Theorem
>>[!teorema] Theorem
>> Let $n \geq 3$. The regular $n$-gon is constructible with straightedge and compass if and only if $\varphi(n)$ is a power of $2$.
>
>>[!demostracion] Proof
>> By the previous paragraph and the **tower law** from [[Tower Law]], $\varphi(n)=[\mathbb{Q}(\zeta):\mathbb{Q}]=2·[\mathbb{Q}(c_n):\mathbb{Q}]$, using that $[\mathbb{Q}(\zeta):\mathbb{Q}]=\varphi(n)$, by Gauss's theorem from [[Cyclotomic Extensions]].
>>
>> **$\Rightarrow$.** If the polygon is constructible, $c_n$ is constructible and $[\mathbb{Q}(c_n):\mathbb{Q}]$ is a power of $2$. Hence so is $\varphi(n)$.
>>
>> **$\Leftarrow$.** Suppose that $\varphi(n)=2^m$. Let $G=\mathrm{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$, of order $2^m$, and let $H=\{\mathrm{id},\kappa\}$, where $\kappa$ is complex conjugation, whose fixed field is $\mathbb{Q}(\zeta) \cap \mathbb{R}$, which contains $\mathbb{Q}(c_n)$ and has the same degree $2^{m-1}$, so it is $\mathbb{Q}(c_n)$. Since $G$ is abelian, $H$ is normal and $G/H$ is a group of order $2^{m-1}$. By [[Composition Series and the Jordan-Hölder Theorem]], the composition factors of a $2$-group are all $\mathbb{Z}_2$, so there is a chain $G/H=\bar{G}_0 \supseteq \bar{G}_1 \supseteq \cdots \supseteq \bar{G}_{m-1}=\{e\}$ in which each step has index $2$. Taking preimages, we get a chain $G=G_0 \supseteq G_1 \supseteq \cdots \supseteq G_{m-1}=H$ with index $2$ at each step.
>>
>> By the [[Fundamental Theorem of Galois Theory]], the fixed fields form a tower $\mathbb{Q}=F_0 \subseteq F_1 \subseteq \cdots \subseteq F_{m-1}=\mathbb{Q}(c_n)$ with $[F_{i+1}:F_i]=2$, and they are all real because they lie inside $\mathbb{Q}(c_n) \subseteq \mathbb{R}$. An extension of degree $2$ is obtained by adjoining a square root: if $\beta \in F_{i+1} \setminus F_i$ has minimal polynomial $x^2+bx+c$, completing the square gives $F_{i+1}=F_i(\sqrt{d})$ with $d=b^2-4c \in F_i$, and $d>0$ because $\sqrt{d}=2\beta+b$ is real. By induction, if all of $F_i$ is constructible, so is $F_{i+1}$, because the square root of a positive constructible number is constructible. Hence $c_n \in F_{m-1}$ is constructible.

## Fermat primes

For which $n$ is $\varphi(n)$ a power of $2$? We use two facts from [[Fermat's and Euler's Theorems]]: $\varphi(mn)=\varphi(m)\varphi(n)$ if $m$ and $n$ are coprime, and $\varphi(p^k)=p^k-p^{k-1}=p^{k-1}(p-1)$ for $p$ prime, because between $1$ and $p^k$ the numbers that are not coprime to $p^k$ are the $p^{k-1}$ multiples of $p$. So, if $n=2^ap_1^{k_1} \cdots p_r^{k_r}$ with distinct odd primes,
$$
\varphi(n)=\varphi(2^a)·\prod_i p_i^{k_i-1}(p_i-1),
$$
where $\varphi(2^a)=2^{a-1}$ if $a \geq 1$, and $\varphi(1)=1$: always a power of $2$. For the product to be a power of $2$, no odd prime can appear in it. Since $p_i$ is odd, the factor $p_i^{k_i-1}$ forces $k_i=1$, and the factor $p_i-1$ has to be a power of $2$. For example, $n=9=3^2$ fails because of the factor $3^{2-1}=3$, and $n=7$ fails because $7-1=6$ is not a power of $2$. A prime of the form $2^s+1$ is called a **Fermat prime**, and by the last exercise of this article, $s$ has to be a power of $2$. The only known ones are
$$
3, \quad 5, \quad 17, \quad 257, \quad 65537.
$$
So:

>[!general] The constructible polygons
>>[!teorema] Theorem
>> The regular $n$-gon is constructible if and only if $n$ is a power of $2$ times a product of distinct Fermat primes.

| $n$ | $\varphi(n)$ | Constructible? |
| :---: | :---: | :---: |
| $5$ | $4$ | yes |
| $7$ | $6$ | no |
| $9$ | $6$ | no |
| $15$ | $8$ | yes |
| $17$ | $16$ | yes |
| $257$ | $256$ | yes |

The case $n=9$ already appeared in [[Straightedge and Compass Constructions]]: constructing the $9$-gon would mean constructing the angle of $40°$, and with it the angle of $20°$, which is impossible because $\cos 20°$ has degree $3$.

**The pentagon.** In [[Cyclotomic Extensions]] we saw that $2c_5=\frac{\sqrt{5}-1}{2}$, which is constructed with one square root. The tower is $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt{5})=\mathbb{Q}(c_5)$, with a single step.

**The 17-gon.** The group $\mathbb{Z}_{17}^\times$ is cyclic of order $16$, so the tower has $3$ steps up to $\mathbb{Q}(c_{17})$, of degree $8$, and three nested square roots are needed.

The first step can be done by hand, and it shows how the proof turns into computations. Let $\zeta=\zeta_{17}$, and let $\sigma_a$ be the automorphism with $\sigma_a(\zeta)=\zeta^a$. The group $\mathbb{Z}_{17}^\times$ is generated by $3$, and its only subgroup of index $2$ is the subgroup of squares,
$$
C=\{1,2,4,8,9,13,15,16\},
$$
whose complement is $N=\{3,5,6,7,10,11,12,14\}$. As in the recipe for finding fixed fields in [[Fundamental Theorem of Galois Theory]], we add up the images of $\zeta$ under the $\sigma_a$ with $a \in C$:
$$
\eta_0=\sum_{a \in C}\zeta^a, \qquad \eta_1=\sum_{a \in N}\zeta^a.
$$
$\eta_0$ is fixed by every $\sigma_c$ with $c \in C$, because multiplying by $c$ permutes the elements of $C$, and $\sigma_3$ swaps $\eta_0$ and $\eta_1$, because $3C=N$. We compute their sum and their product:
- $\eta_0+\eta_1=\zeta+\zeta^2+\cdots+\zeta^{16}=-1$, because $\zeta$ is a root of $\Phi_{17}=1+x+\cdots+x^{16}$.
- Expanding $\eta_0\eta_1$ gives $64$ terms $\zeta^{a+b}$ with $a \in C$ and $b \in N$. None of them is $\zeta^0=1$, because $-1=16 \in C$, so $-a \in C$ and $b \neq -a$. Let $m_k$ be the number of pairs $(a,b) \in C \times N$ with $a+b \equiv k \pmod{17}$. Multiplying by $c \in C$ sends $C$ to $C$ and $N$ to $N$, so it takes the pairs with sum $k$ to the pairs with sum $ck$, and $m_{ck}=m_k$. Multiplying by $3$ takes $(a,b)$ to $(3a,3b) \in N \times C$, which read backwards, $(3b,3a)$, is a pair in $C \times N$ with sum $3k$, so $m_{3k}=m_k$. Since $3$ generates $\mathbb{Z}_{17}^\times$, all the $m_k$ are equal, and since they add up to $64$, each is $4$. Hence $\eta_0\eta_1=4(\zeta+\cdots+\zeta^{16})=-4$.

So $\eta_0$ and $\eta_1$ are the roots of $x^2+x-4$, that is, $\frac{-1 \pm \sqrt{17}}{2}$. Since $\sqrt{17}$ is not rational, $\eta_0$ has degree $2=[\mathbb{Z}_{17}^\times:C]$, and by **recognizing a fixed field**, the first floor of the tower is the fixed field of $C$, which is $\mathbb{Q}(\eta_0)=\mathbb{Q}(\sqrt{17})$. Since $-1 \in C$, the exponents of $\eta_0$ come in pairs $a,-a$, so $\eta_0=2\left(\cos\frac{2\pi}{17}+\cos\frac{4\pi}{17}+\cos\frac{8\pi}{17}+\cos\frac{16\pi}{17}\right) \approx 1.56$ is the $+$ sign.

![[galois-periodos-17.svg|The unit circle with the seventeen 17th roots of unity, each labeled with its exponent. The one with exponent 0, which is the number 1, in black; the eight with square exponent in turquoise and the other eight in orange. On the real axis, a turquoise diamond at eta zero, to the right of the circle, and an orange diamond at eta one, to the left|620]]

*Each point $\zeta^a$ is labeled with its exponent $a$: in turquoise the $a$ in $C$, the squares modulo $17$, and in orange those in $N$. Each color is symmetric about the real axis, so its sum is real: the turquoise diamond is $\eta_0 \approx 1.56$ and the orange one is $\eta_1 \approx -2.56$.*

The next two steps repeat the idea with the subgroups of orders $4$ and $2$, splitting the eight roots of each color into sums of four and then of two. At the end, Gauss's formula appears:
$$
16\cos\frac{2\pi}{17}=-1+\sqrt{17}+\sqrt{34-2\sqrt{17}}+2\sqrt{17+3\sqrt{17}-\sqrt{34-2\sqrt{17}}-2\sqrt{34+2\sqrt{17}}}.
$$

## Exercises

>[!ejercicio] Exercise
> Which of the regular polygons with $3$ to $20$ sides are constructible?
>>[!demostracion]- Solution
>> The $n$ with $\varphi(n)$ a power of $2$: $3,4,5,6,8,10,12,15,16,17,20$. The ones that are not are $7,9,11,13,14,18,19$, because $\varphi$ takes the values $6,6,10,12,6,6,18$.

>[!ejercicio] Exercise
> Prove that if the $n$-gon and the $m$-gon are constructible and $\gcd(m,n)=1$, then the $mn$-gon is constructible.
>>[!demostracion]- Solution
>> By the [[Chinese Remainder Theorem]], $\mathbb{Z}_{mn}^\times \cong \mathbb{Z}_m^\times \times \mathbb{Z}_n^\times$, so $\varphi(mn)=\varphi(m)\varphi(n)$, which is a product of powers of $2$. By the theorem, the $mn$-gon is constructible. For example, from the triangle and the pentagon we get the $15$-gon.

>[!ejercicio] Exercise
> Prove that if $2^s+1$ is prime, then $s$ is a power of $2$.
>>[!demostracion]- Solution
>> If $s$ had an odd divisor $t>1$, with $s=tu$, then $x^t+1$ would be divisible by $x+1$, because $-1$ is a root when $t$ is odd. With $x=2^u$, the number $2^s+1$ would be divisible by $2^u+1$, which lies strictly between $1$ and $2^s+1$. Hence $s$ has no odd divisors greater than $1$, so it is a power of $2$.
