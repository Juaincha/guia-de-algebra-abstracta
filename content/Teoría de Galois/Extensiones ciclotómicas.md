---
description: "Las extensiones ciclotómicas Q(ζ_n), generadas por una raíz n-ésima primitiva de la unidad: su grupo de Galois es el grupo de unidades módulo n, con la demostración completa para n primo y los ejemplos de Q(ζ_5), que contiene a √5, y de Q(ζ_8)."
---
En [[Resolubilidad por radicales]] usamos que agregar raíces de la unidad da extensiones de Galois con grupo abeliano. En este artículo calculamos ese grupo exactamente. La respuesta une la teoría de Galois con la aritmética módulo $n$: el grupo de Galois de $\mathbb{Q}(\zeta_n)$ es $\mathbb{Z}_n^\times$, el grupo de las unidades módulo $n$.

Como en el resto de la sección, $\zeta_n=e^{2\pi i/n}$ (ver [[Forma polar y raíces de la unidad]]). Una raíz $n$-ésima de la unidad $\zeta_n^k$ es **primitiva** si su orden multiplicativo es exactamente $n$, lo que pasa si y solo si $\mathrm{mcd}(k,n)=1$, como en [[Grupos cíclicos]]. Así, hay $\varphi(n)$ raíces primitivas, donde $\varphi(n)$ es la cantidad de enteros entre $1$ y $n$ coprimos con $n$, es decir, $\varphi(n)=|\mathbb{Z}_n^\times|$.

## El polinomio ciclotómico

En [[Teorema de Wedderburn]] definimos el **polinomio ciclotómico** $\Phi_n(x)$ como el producto de los $x-\zeta$, con $\zeta$ recorriendo las raíces $n$-ésimas primitivas, y vimos que es mónico, que tiene coeficientes enteros y que $x^n-1=\prod_{d \mid n}\Phi_d(x)$. Su grado es $\varphi(n)$, y $\zeta_n$ es una de sus raíces.

La fórmula $x^n-1=\prod_{d \mid n}\Phi_d(x)$ dice que cada raíz $n$-ésima de la unidad es primitiva para exactamente un $d$, su orden, que divide a $n$. También da una manera de calcular los $\Phi_n$ uno tras otro, dividiendo $x^n-1$ por los $\Phi_d$ con $d \mid n$ y $d<n$, que ya se conocen. Por ejemplo,
$$
\Phi_4(x)=\frac{x^4-1}{\Phi_1(x)\Phi_2(x)}=\frac{x^4-1}{(x-1)(x+1)}=x^2+1, \qquad \Phi_6(x)=\frac{x^6-1}{\Phi_1(x)\Phi_2(x)\Phi_3(x)}=\frac{x^6-1}{(x^2-1)(x^2+x+1)}=x^2-x+1.
$$
Los primeros son:

| $n$ | $\varphi(n)$ | $\Phi_n(x)$ |
| :---: | :---: | :---: |
| $1$ | $1$ | $x-1$ |
| $2$ | $1$ | $x+1$ |
| $3$ | $2$ | $x^2+x+1$ |
| $4$ | $2$ | $x^2+1$ |
| $5$ | $4$ | $x^4+x^3+x^2+x+1$ |
| $6$ | $2$ | $x^2-x+1$ |
| $8$ | $4$ | $x^4+1$ |
| $12$ | $4$ | $x^4-x^2+1$ |

Las raíces de $\Phi_4=x^2+1$ son $\pm i$, las dos raíces cuartas de la unidad de orden $4$; las de $\Phi_6$ son $\frac{1 \pm i\sqrt{3}}{2}$, las raíces sextas de orden $6$.

>[!general] El ciclotómico de un primo es irreducible
>>[!teorema] Teorema
>> Si $p$ es primo, $\Phi_p(x)=x^{p-1}+x^{p-2}+\cdots+x+1$, y es irreducible sobre $\mathbb{Q}$.
>
>>[!demostracion] Demostración
>> Las raíces $p$-ésimas de la unidad distintas de $1$ son todas primitivas, así que $\Phi_p(x)=\frac{x^p-1}{x-1}=x^{p-1}+\cdots+1$. Un polinomio $f(x)$ es irreducible si y solo si $f(x+1)$ lo es, porque una factorización de uno da una del otro cambiando $x$ por $x \pm 1$. Y
>> $$
>> \Phi_p(x+1)=\frac{(x+1)^p-1}{x}=x^{p-1}+\binom{p}{1}x^{p-2}+\binom{p}{2}x^{p-3}+\cdots+\binom{p}{p-1}.
>> $$
>> Los coeficientes $\binom{p}{k}$ con $1 \leq k \leq p-1$ son múltiplos de $p$, porque $p$ divide al numerador $p!$ y no al denominador $k!(p-k)!$, y el término constante es $\binom{p}{p-1}=p$, que no es múltiplo de $p^2$. Por el **criterio de Eisenstein** de [[Polinomios irreducibles]], $\Phi_p(x+1)$ es irreducible.

Un teorema de Gauss dice que $\Phi_n$ es irreducible sobre $\mathbb{Q}$ para **todo** $n$. La demostración para $n$ que no es primo es más larga, y no la incluimos.

## El grupo de Galois

>[!general] El grupo de Galois ciclotómico
>>[!teorema] Teorema
>> La extensión $\mathbb{Q}(\zeta_n)/\mathbb{Q}$ es de Galois, y la función que manda cada $\sigma$ en la clase de $a$, donde $\sigma(\zeta_n)=\zeta_n^a$, es un homomorfismo inyectivo $\mathrm{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q}) \to \mathbb{Z}_n^\times$. Como $\Phi_n$ es irreducible, es un isomorfismo, y $[\mathbb{Q}(\zeta_n):\mathbb{Q}]=\varphi(n)$.
>
>>[!demostracion] Demostración
>> Por **agregar raíces de la unidad**, de [[Resolubilidad por radicales]], la extensión es de Galois. Un automorfismo $\sigma$ manda $\zeta_n$ en otra raíz de $x^n-1$ con el mismo orden $n$, porque $\sigma$ respeta productos y es inyectivo. Luego $\sigma(\zeta_n)=\zeta_n^a$ con $\mathrm{mcd}(a,n)=1$, y $a$ está bien definido módulo $n$. Si $\tau(\zeta_n)=\zeta_n^b$, entonces $\sigma(\tau(\zeta_n))=\sigma(\zeta_n)^b=\zeta_n^{ab}$, así que la función es un homomorfismo. Es inyectiva porque $\sigma$ queda determinado por $\sigma(\zeta_n)$, ya que $\zeta_n$ genera la extensión.
>>
>> Por último, $[\mathbb{Q}(\zeta_n):\mathbb{Q}]$ es el grado del polinomio mínimo de $\zeta_n$, que es $\Phi_n$ por ser irreducible, mónico y anularse en $\zeta_n$. Así, el grupo de Galois tiene $\varphi(n)=|\mathbb{Z}_n^\times|$ elementos, y el homomorfismo inyectivo es biyectivo.

## Ejemplo: la raíz quinta de la unidad

Sea $\zeta=\zeta_5$. Por el teorema, $\mathrm{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q}) \cong \mathbb{Z}_5^\times=\{1,2,3,4\}$, que es cíclico de orden $4$, generado por $2$: $2^1=2$, $2^2=4$, $2^3=8 \equiv 3$, $2^4=16 \equiv 1$. Su único subgrupo propio no trivial es $\{1,4\}$, y por el [[Teorema fundamental de Galois]] hay un único cuerpo intermedio, de grado $2$ sobre $\mathbb{Q}$.

![[galois-ciclotomico-5.svg|A la izquierda, el círculo unitario con las cinco raíces quintas de la unidad: 1 en negro, zeta y zeta a la cuarta en azul, simétricas respecto al eje real, y zeta cuadrado y zeta cubo en naranja. A la derecha, la cadena Q, Q de raíz de 5 y Q de zeta, con grado 2 en cada paso y el subgrupo uno cuatro rotulado|560]]

*El automorfismo que corresponde a $4$ manda $\zeta$ en $\zeta^4=\overline{\zeta}$: es la conjugación compleja, que refleja el pentágono en el eje real. El cuerpo que deja fijo es $\mathbb{Q}(\sqrt{5})$.*

El automorfismo $\sigma_4$ manda $\zeta \mapsto \zeta^4=\zeta^{-1}$, así que deja fijo a $\eta=\zeta+\zeta^{-1}=2\cos 72°$. Para encontrar $\eta$, usamos que $1+\zeta+\zeta^2+\zeta^3+\zeta^4=0$, porque $\zeta$ es raíz de $\Phi_5$. Como $\zeta^3=\zeta^{-2}$ y $\zeta^4=\zeta^{-1}$,
$$
\eta^2+\eta-1=(\zeta^2+2+\zeta^{-2})+(\zeta+\zeta^{-1})-1=1+\zeta+\zeta^2+\zeta^{-2}+\zeta^{-1}=0.
$$
Luego $\eta=\frac{-1+\sqrt{5}}{2}$, la raíz positiva, y el cuerpo intermedio es $\mathbb{Q}(\eta)=\mathbb{Q}(\sqrt{5})$. Así se obtiene $\cos 72°=\frac{\sqrt{5}-1}{4}$, que es la clave para construir el pentágono regular con regla y compás, como vemos en [[Polígonos regulares construibles]].

## Ejemplo: la raíz octava de la unidad

Sea $\zeta=\zeta_8=\frac{\sqrt{2}}{2}(1+i)$. El grupo $\mathbb{Z}_8^\times=\{1,3,5,7\}$ es $\mathbb{Z}_2 \times \mathbb{Z}_2$, porque todos sus elementos cumplen $a^2 \equiv 1 \pmod 8$, como en [[Productos semidirectos]]. Tiene tres subgrupos de orden $2$, y hay tres cuerpos intermedios de grado $2$. Como $\zeta^2=i$ y $\zeta+\zeta^{-1}=\sqrt{2}$, son
$$
\mathbb{Q}(i), \qquad \mathbb{Q}(\sqrt{2}), \qquad \mathbb{Q}(\sqrt{-2}),
$$
donde el último sale de $\zeta+\zeta^3=i\sqrt{2}$. Así, $\mathbb{Q}(\zeta_8)=\mathbb{Q}(i,\sqrt{2})$, con el mismo diagrama que $\mathbb{Q}(\sqrt{2},\sqrt{3})$ en la portada de la sección.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $[\mathbb{Q}(\zeta_{12}):\mathbb{Q}]$ y la estructura de su grupo de Galois.
>>[!demostracion]- Solución
>> $\mathbb{Z}_{12}^\times=\{1,5,7,11\}$, con $\varphi(12)=4$. Como $5^2=25$, $7^2=49$ y $11^2=121$ son todos $\equiv 1 \pmod{12}$, no hay elementos de orden $4$, y el grupo es $\mathbb{Z}_2 \times \mathbb{Z}_2$. El grado es $4$.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Q}(\zeta_7)$ contiene un único cuerpo de grado $3$ sobre $\mathbb{Q}$, y da un elemento que lo genere.
>>[!demostracion]- Solución
>> $\mathbb{Z}_7^\times$ es cíclico de orden $6$, generado por $3$, porque $3^1=3$, $3^2=2$, $3^3=6$, $3^4=4$, $3^5=5$, $3^6=1$. Un cíclico de orden $6$ tiene un único subgrupo de orden $2$, $\{1,6\}$, y por el teorema fundamental un único cuerpo fijo, de grado $6/2=3$. El automorfismo $\sigma_6$ manda $\zeta_7 \mapsto \zeta_7^{-1}$, así que $\zeta_7+\zeta_7^{-1}=2\cos\frac{2\pi}{7}$ queda fijo, y genera ese cuerpo porque no es racional.

>[!ejercicio] Ejercicio
> Demuestra que la conjugación compleja restringida a $\mathbb{Q}(\zeta_n)$ corresponde a $-1 \in \mathbb{Z}_n^\times$.
>>[!demostracion]- Solución
>> Como $|\zeta_n|=1$, su conjugado es $\overline{\zeta_n}=\zeta_n^{-1}=\zeta_n^{n-1}$. La conjugación compleja es un automorfismo de $\mathbb{C}$ que manda $\mathbb{Q}(\zeta_n)$ en sí mismo, y como manda $\zeta_n$ en $\zeta_n^{-1}$, corresponde a la clase de $-1$.
