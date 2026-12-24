---
description: "El teorema de Gauss y Wantzel: el polígono regular de n lados se puede construir con regla y compás si y solo si φ(n) es una potencia de 2, es decir, si n es una potencia de 2 por primos de Fermat distintos; por eso el heptágono no se puede construir y el de 17 lados sí."
---
Los griegos sabían construir con regla y compás el triángulo equilátero, el cuadrado, el pentágono y el hexágono, y a partir de ellos los polígonos con el doble de lados. Durante dos mil años nadie supo construir el heptágono, ni ningún polígono nuevo. En 1796, con diecinueve años, Gauss construyó el polígono regular de $17$ lados, y explicó exactamente cuáles se pueden construir. La explicación es la teoría de Galois de las [[Extensiones ciclotómicas]].

## Construir un polígono es construir un coseno

En [[Construcciones con regla y compás]] vimos que los números reales construibles forman un cuerpo, que contiene la raíz cuadrada de cada uno de sus elementos positivos, y que si $\alpha$ es construible, $[\mathbb{Q}(\alpha):\mathbb{Q}]$ es una potencia de $2$. Construir el $n$-ágono regular inscrito en un círculo de radio $1$ es lo mismo que construir el ángulo $\frac{2\pi}{n}$, y eso es lo mismo que construir el número $c_n=\cos\frac{2\pi}{n}$: dado el ángulo, su coseno es la proyección de un punto, y dado el coseno, el ángulo se obtiene levantando una perpendicular.

Además, $c_n$ está muy relacionado con $\zeta=\zeta_n$: como $\zeta^{-1}=\overline{\zeta}$, se tiene $\zeta+\zeta^{-1}=2c_n$, así que $c_n \in \mathbb{Q}(\zeta)$. Y $\zeta$ es raíz de $x^2-2c_nx+1$, porque $\zeta^2+1=\zeta(\zeta+\zeta^{-1})=2c_n\zeta$. Luego $[\mathbb{Q}(\zeta):\mathbb{Q}(c_n)] \leq 2$, y como $\zeta$ no es real para $n \geq 3$, es exactamente $2$.

## El teorema

>[!general] Teorema de Gauss y Wantzel
>>[!teorema] Teorema
>> Sea $n \geq 3$. El $n$-ágono regular es construible con regla y compás si y solo si $\varphi(n)$ es una potencia de $2$.
>
>>[!demostracion] Demostración
>> Por el párrafo anterior y la **ley de la torre** de [[Ley de la torre]], $\varphi(n)=[\mathbb{Q}(\zeta):\mathbb{Q}]=2·[\mathbb{Q}(c_n):\mathbb{Q}]$, usando que $[\mathbb{Q}(\zeta):\mathbb{Q}]=\varphi(n)$, por el teorema de Gauss de [[Extensiones ciclotómicas]].
>>
>> **$\Rightarrow$.** Si el polígono es construible, $c_n$ es construible y $[\mathbb{Q}(c_n):\mathbb{Q}]$ es una potencia de $2$. Luego $\varphi(n)$ también lo es.
>>
>> **$\Leftarrow$.** Supongamos que $\varphi(n)=2^m$. Sea $G=\mathrm{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$, de orden $2^m$, y sea $H=\{\mathrm{id},\kappa\}$, donde $\kappa$ es la conjugación compleja, cuyo cuerpo fijo es $\mathbb{Q}(\zeta) \cap \mathbb{R}$, que contiene a $\mathbb{Q}(c_n)$ y tiene su mismo grado $2^{m-1}$, así que es $\mathbb{Q}(c_n)$. Como $G$ es abeliano, $H$ es normal y $G/H$ es un grupo de orden $2^{m-1}$. Por [[Series de composición y teorema de Jordan-Hölder]], los factores de composición de un $2$-grupo son todos $\mathbb{Z}_2$, así que hay una cadena $G/H=\bar{G}_0 \supseteq \bar{G}_1 \supseteq \cdots \supseteq \bar{G}_{m-1}=\{e\}$ en la que cada paso tiene índice $2$. Tomando las preimagenes, se obtiene una cadena $G=G_0 \supseteq G_1 \supseteq \cdots \supseteq G_{m-1}=H$ con índice $2$ en cada paso.
>>
>> Por el [[Teorema fundamental de Galois]], los cuerpos fijos forman una torre $\mathbb{Q}=F_0 \subseteq F_1 \subseteq \cdots \subseteq F_{m-1}=\mathbb{Q}(c_n)$ con $[F_{i+1}:F_i]=2$, y todos son reales porque están dentro de $\mathbb{Q}(c_n) \subseteq \mathbb{R}$. Una extensión de grado $2$ se obtiene agregando una raíz cuadrada: si $\beta \in F_{i+1} \setminus F_i$ tiene polinomio mínimo $x^2+bx+c$, completando el cuadrado $F_{i+1}=F_i(\sqrt{d})$ con $d=b^2-4c \in F_i$, y $d>0$ porque $\sqrt{d}=2\beta+b$ es real. Por inducción, si todo $F_i$ es construible, también lo es $F_{i+1}$, porque la raíz cuadrada de un construible positivo es construible. Luego $c_n \in F_{m-1}$ es construible.

## Primos de Fermat

¿Para qué $n$ es $\varphi(n)$ una potencia de $2$? Si $n=2^ap_1^{k_1} \cdots p_r^{k_r}$ con primos impares distintos, entonces
$$
\varphi(n)=\varphi(2^a)·\prod_i p_i^{k_i-1}(p_i-1).
$$
Para que sea una potencia de $2$, cada $k_i$ tiene que ser $1$, y cada $p_i-1$ tiene que ser una potencia de $2$. Un primo de la forma $2^s+1$ se llama un **primo de Fermat**, y se puede ver que $s$ tiene que ser una potencia de $2$. Los únicos que se conocen son
$$
3, \quad 5, \quad 17, \quad 257, \quad 65537.
$$
Así:

>[!general] Los polígonos construibles
>>[!teorema] Teorema
>> El $n$-ágono regular es construible si y solo si $n$ es una potencia de $2$ por un producto de primos de Fermat distintos.

| $n$ | $\varphi(n)$ | ¿Construible? |
| :---: | :---: | :---: |
| $5$ | $4$ | sí |
| $7$ | $6$ | no |
| $9$ | $6$ | no |
| $15$ | $8$ | sí |
| $17$ | $16$ | sí |
| $257$ | $256$ | sí |

El caso $n=9$ ya apareció en [[Construcciones con regla y compás]]: construir el $9$-ágono sería construir el ángulo de $40°$, y con él el de $20°$, que es imposible porque $\cos 20°$ tiene grado $3$.

**El pentágono.** En [[Extensiones ciclotómicas]] vimos que $2c_5=\frac{\sqrt{5}-1}{2}$, que se construye con una raíz cuadrada. La torre es $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt{5})=\mathbb{Q}(c_5)$, de un solo paso.

**El polígono de 17 lados.** El grupo $\mathbb{Z}_{17}^\times$ es cíclico de orden $16$, así que la torre tiene $3$ pasos hasta $\mathbb{Q}(c_{17})$, de grado $8$, y hacen falta tres raíces cuadradas anidadas. La fórmula de Gauss es
$$
16\cos\frac{2\pi}{17}=-1+\sqrt{17}+\sqrt{34-2\sqrt{17}}+2\sqrt{17+3\sqrt{17}-\sqrt{34-2\sqrt{17}}-2\sqrt{34+2\sqrt{17}}}.
$$

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Cuáles de los polígonos regulares de $3$ a $20$ lados son construibles?
>>[!demostracion]- Solución
>> Los $n$ con $\varphi(n)$ potencia de $2$: $3,4,5,6,8,10,12,15,16,17,20$. No lo son $7,9,11,13,14,18,19$, porque $\varphi$ vale $6,6,10,12,6,6,18$.

>[!ejercicio] Ejercicio
> Demuestra que si el $n$-ágono y el $m$-ágono son construibles y $\mathrm{mcd}(m,n)=1$, entonces el $mn$-ágono es construible.
>>[!demostracion]- Solución
>> Por el [[Teorema chino del resto]], $\mathbb{Z}_{mn}^\times \cong \mathbb{Z}_m^\times \times \mathbb{Z}_n^\times$, así que $\varphi(mn)=\varphi(m)\varphi(n)$, que es producto de potencias de $2$. Por el teorema, el $mn$-ágono es construible. Por ejemplo, del triángulo y el pentágono sale el $15$-ágono.

>[!ejercicio] Ejercicio
> Demuestra que si $2^s+1$ es primo, entonces $s$ es una potencia de $2$.
>>[!demostracion]- Solución
>> Si $s$ tuviera un divisor impar $t>1$, con $s=tu$, entonces $x^t+1$ es divisible por $x+1$, porque $-1$ es raíz cuando $t$ es impar. Con $x=2^u$, el número $2^s+1$ sería divisible por $2^u+1$, que está estrictamente entre $1$ y $2^s+1$. Luego $s$ no tiene divisores impares mayores que $1$, así que es una potencia de $2$.
