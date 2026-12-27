---
description: "La localización de un dominio: agregar como inversos solo algunos elementos, los de un conjunto multiplicativo. Con los ejemplos de Z[1/2] y de Z_(p), las fracciones cuyo denominador no es múltiplo de p, y la demostración de que localizar conserva la propiedad de ser noetheriano."
---
El [[Cuerpo de fracciones]] invierte todos los elementos distintos de $0$. Muchas veces conviene invertir solo algunos. Por ejemplo, para estudiar los enteros "cerca del primo $p$" conviene poder dividir por cualquier número que no sea múltiplo de $p$, pero no por $p$. Eso es localizar: la palabra viene de la geometría, donde estos anillos describen lo que pasa cerca de un punto.

Sea $D$ un dominio de integridad con cuerpo de fracciones $K$.

## Conjuntos multiplicativos

>[!definicion] Definición
> Un subconjunto $S \subseteq D$ es **multiplicativo** si $1 \in S$, $0 \notin S$, y el producto de dos elementos de $S$ está en $S$. La **localización** de $D$ en $S$ es
> $$
> S^{-1}D=\left\{\frac{a}{s} \in K \,\middle|\, a \in D,\ s \in S\right\}.
> $$

Es un subanillo de $K$, porque contiene a $\frac{1}{1}$, y $\frac{a}{s}-\frac{b}{t}=\frac{at-bs}{st}$ y $\frac{a}{s}·\frac{b}{t}=\frac{ab}{st}$, con $st \in S$. Contiene a $D$, porque $a=\frac{a}{1}$, y en él cada $s \in S$ es invertible, con inverso $\frac{1}{s}$.

## Ejemplos

**Invertir un elemento.** Si $f \neq 0$, el conjunto $S=\{1,f,f^2,\dots\}$ es multiplicativo, y $S^{-1}D$ se escribe $D\left[\frac{1}{f}\right]$. Por ejemplo, $\mathbb{Z}\left[\frac{1}{2}\right]$ son los racionales cuyo denominador es una potencia de $2$, como $\frac{3}{8}$, pero no $\frac{1}{3}$.

**Localizar en un primo.** Si $P$ es un ideal primo de $D$, el conjunto $S=D \setminus P$ es multiplicativo: $1 \notin P$ porque $P$ es propio, $0 \in P$, y si $s,t \notin P$ entonces $st \notin P$, que es justamente la definición de ideal primo de [[Ideales primos y maximales]]. La localización se escribe $D_P$:
$$
D_P=\left\{\frac{a}{s} \,\middle|\, a \in D,\ s \notin P\right\}.
$$
Con $D=\mathbb{Z}$ y $P=\langle p \rangle$, el anillo $\mathbb{Z}_{\langle p \rangle}$, que suele escribirse $\mathbb{Z}_{(p)}$, son los racionales $\frac{a}{s}$ cuyo denominador no es múltiplo de $p$. Hay que no confundirlo con $\mathbb{Z}_p$, los enteros módulo $p$. Por ejemplo, $\frac{1}{3} \in \mathbb{Z}_{(2)}$ y $\frac{1}{2} \notin \mathbb{Z}_{(2)}$.

![[conmutativa-localizaciones-de-z.svg|Un rectángulo rotulado Q con dos óvalos que se cortan: el azul, Z de un medio, contiene a tres octavos, un cuarto y menos cinco medios; el naranja, Z sub 2, contiene a un tercio, cinco séptimos y menos dos novenos; en la intersección, rotulada Z, están 1, 0 y menos 3; fuera de ambos óvalos, en gris, están un sexto, cinco doceavos y un décimo|560]]

*En azul, $\mathbb{Z}\left[\frac{1}{2}\right]$, las fracciones cuyo denominador reducido es una potencia de $2$; en naranja, $\mathbb{Z}_{(2)}$, las de denominador impar. Las dos se cortan exactamente en $\mathbb{Z}$, y las fracciones en gris, con denominador par que no es potencia de $2$, quedan fuera de ambas aunque están en $\mathbb{Q}$.*

**Funciones cerca de un punto.** El nombre se entiende mejor con polinomios. Sea $D=\mathbb{C}[x]$, sea $a \in \mathbb{C}$ y sea $P=\langle x-a \rangle$, que es primo porque $\mathbb{C}[x]/\langle x-a \rangle \cong \mathbb{C}$ es un cuerpo: el isomorfismo es evaluar en $a$. Por el **teorema del factor**, de [[Anillos de polinomios]], un polinomio $g$ está en $P$ si y solo si $g(a)=0$. Así,
$$
\mathbb{C}[x]_{\langle x-a \rangle}=\left\{\frac{f}{g} \,\middle|\, f,g \in \mathbb{C}[x],\ g(a) \neq 0\right\}
$$
son las funciones racionales que se pueden evaluar en $a$. Por ejemplo, con $a=0$, la función $\frac{1}{x-1}$ está en el anillo, aunque explota en $x=1$, pero $\frac{1}{x}$ no está. Este anillo no ve lo que pasa lejos de $a$: los polinomios que no se anulan en $a$ se volvieron unidades, y solo importa cuánto se anula una función en el punto $a$.

## Los ideales de una localización

>[!general] Ideales de la localización
>>[!teorema] Teorema
>> Todo ideal $J$ de $S^{-1}D$ está generado, como ideal de $S^{-1}D$, por $J \cap D$. En particular, si $D$ es noetheriano, $S^{-1}D$ también lo es.
>
>>[!demostracion] Demostración
>> Sea $x=\frac{a}{s} \in J$. Entonces $a=s·x \in J$, porque $J$ es un ideal, y $a \in D$. Luego $a \in J \cap D$, y $x=a·\frac{1}{s}$ está en el ideal de $S^{-1}D$ generado por $J \cap D$. La otra inclusión es clara, porque $J \cap D \subseteq J$.
>>
>> Si $D$ es noetheriano, como en [[Anillos noetherianos]], el ideal $J \cap D$ de $D$ está generado por finitos elementos $a_1,\dots,a_k$, y entonces $J$ está generado por los mismos $a_1,\dots,a_k$ en $S^{-1}D$.

En $\mathbb{Z}_{(p)}$, esto da una descripción completa. Un ideal $J \neq 0$ es generado por $J \cap \mathbb{Z}=\langle m \rangle$, con $m=p^kn$ y $p \nmid n$. Como $n$ es invertible en $\mathbb{Z}_{(p)}$, $J=\langle p^k \rangle$. Así, los ideales de $\mathbb{Z}_{(p)}$ forman una sola cadena
$$
\mathbb{Z}_{(p)} \supsetneq \langle p \rangle \supsetneq \langle p^2 \rangle \supsetneq \cdots \supsetneq \{0\},
$$
y en particular hay un único ideal maximal, $\langle p \rangle$. Todos los demás primos de $\mathbb{Z}$ se volvieron unidades: localizar en $p$ "olvida" a los otros primos. En [[Anillos locales y lema de Nakayama]] vemos que esto pasa con cualquier $D_P$.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Es $\frac{5}{12}$ un elemento de $\mathbb{Z}_{(3)}$, de $\mathbb{Z}_{(5)}$ o de $\mathbb{Z}\left[\frac{1}{6}\right]$?
>>[!demostracion]- Solución
>> El denominador $12=2^2·3$ es múltiplo de $3$ y no de $5$. No está en $\mathbb{Z}_{(3)}$, porque la fracción ya está reducida y su denominador es múltiplo de $3$. Sí está en $\mathbb{Z}_{(5)}$. Y está en $\mathbb{Z}\left[\frac{1}{6}\right]$, porque $\frac{5}{12}=\frac{5·18}{216}=\frac{90}{6^3}$.

>[!ejercicio] Ejercicio
> Demuestra que las unidades de $\mathbb{Z}_{(p)}$ son exactamente las fracciones $\frac{a}{s}$ con $p \nmid a$ y $p \nmid s$.
>>[!demostracion]- Solución
>> Si $p \nmid a$, el inverso $\frac{s}{a}$ también tiene denominador no múltiplo de $p$, así que está en $\mathbb{Z}_{(p)}$. Si $p \mid a$, con la fracción reducida, un inverso tendría que ser $\frac{s}{a}$, cuyo denominador reducido es múltiplo de $p$, así que no está en $\mathbb{Z}_{(p)}$.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Z}\left[\frac{1}{2}\right]$ no es un cuerpo, encontrando un ideal propio distinto de $\{0\}$.
>>[!demostracion]- Solución
>> El ideal generado por $3$ es propio: si $1=3·\frac{a}{2^k}$, entonces $2^k=3a$, lo que es imposible porque $3 \nmid 2^k$. Y no es $\{0\}$. Por el teorema **los ideales de un cuerpo**, de [[Subanillos e ideales]], el anillo no es un cuerpo.
