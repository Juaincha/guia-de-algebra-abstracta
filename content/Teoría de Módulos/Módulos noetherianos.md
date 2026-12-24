---
description: "Los módulos noetherianos, en los que todo submódulo es finitamente generado, su caracterización por cadenas ascendentes, cómo pasan a submódulos, cocientes y sumas directas, por qué todo módulo finitamente generado sobre un anillo noetheriano es noetheriano, y los módulos artinianos, con el grupo de Prüfer."
---
Un módulo finitamente generado puede tener submódulos que no lo son. Por ejemplo, el anillo de polinomios en infinitas variables está generado por $1$ como módulo sobre sí mismo, pero el submódulo de los polinomios sin término constante necesita infinitos generadores. Los módulos en los que esto no pasa se llaman noetherianos, y en ellos funcionan los argumentos de "tomar el submódulo más grande con cierta propiedad". En este artículo vemos su definición, cómo se comportan con submódulos y cocientes, y su pariente con las cadenas al revés: los módulos artinianos. En todo el artículo, $R$ es un anillo conmutativo con uno.

## Repaso

Por [[Submódulos y cocientes de módulos]], el **submódulo generado** por $m_1,\dots,m_k \in M$ es $\langle m_1,\dots,m_k \rangle=\{r_1m_1+\cdots+r_km_k \mid r_i \in R\}$, y $M$ es **finitamente generado** si es de esta forma. Para un submódulo $N$, el **cociente** $M/N$ está formado por las clases $m+N$.

Necesitamos una regla sobre los submódulos de un cociente, que es la misma que para grupos.

>[!general] Teorema de correspondencia
>>[!teorema] Teorema
>> Sea $N$ un submódulo de $M$. Los submódulos de $M/N$ son exactamente los $L/N=\{l+N \mid l \in L\}$, con $L$ un submódulo de $M$ que contiene a $N$, y $L \mapsto L/N$ es una biyección que respeta las inclusiones.
>
>>[!demostracion] Demostración
>> Si $N \subseteq L$, entonces $L/N$ es un submódulo de $M/N$, porque $(l+N)+r(l'+N)=(l+rl')+N$. Al revés, si $P$ es un submódulo de $M/N$, sea $L=\{m \in M \mid m+N \in P\}$. Es un submódulo, contiene a $N$ porque $n+N=0+N \in P$, y $L/N=P$. Las dos construcciones son inversas: si $N \subseteq L$ y $m+N \in L/N$, entonces $m+N=l+N$ con $l \in L$, así que $m \in l+N \subseteq L$. Y está claro que $L \subseteq L'$ implica $L/N \subseteq L'/N$, y al revés.

## La definición

>[!definicion] Definición
> Un $R$-módulo $M$ es **noetheriano** si todo submódulo de $M$ es finitamente generado.

**Ejemplos.**
- Un espacio vectorial de dimensión finita sobre un cuerpo $K$ es noetheriano como $K$-módulo: todo subespacio tiene una base finita.
- $\mathbb{Z}$ es noetheriano como $\mathbb{Z}$-módulo: sus submódulos son los $n\mathbb{Z}=\langle n \rangle$.
- Todo grupo abeliano finito es noetheriano como $\mathbb{Z}$-módulo: cada submódulo está generado por sus elementos, que son finitos.
- $\mathbb{Q}$ no es noetheriano como $\mathbb{Z}$-módulo: el submódulo $\mathbb{Q}$ no es finitamente generado, como vimos en [[Submódulos y cocientes de módulos]].
- $R$, como $R$-módulo, es noetheriano exactamente cuando todo ideal es finitamente generado, es decir, cuando el anillo $R$ es noetheriano, como en [[Anillos noetherianos]]. Por ejemplo, $\mathbb{Z}$ y $K[x]$, y en general todo dominio de ideales principales.

>[!general] Condición de cadena ascendente
>>[!teorema] Teorema
>> $M$ es noetheriano si y solo si toda cadena de submódulos $N_1 \subseteq N_2 \subseteq N_3 \subseteq \cdots$ se **estabiliza**: existe $k$ con $N_n=N_k$ para todo $n \geq k$.
>
>>[!demostracion] Demostración
>> _Si $M$ es noetheriano._ La unión $N=\bigcup_n N_n$ es un submódulo: dos elementos de $N$ están en un mismo $N_n$, porque la cadena crece, y allí se pueden sumar y multiplicar por escalares. Luego $N=\langle m_1,\dots,m_j \rangle$, cada $m_i$ está en algún $N_{n_i}$, y si $k$ es el mayor de los $n_i$, todos están en $N_k$. Entonces, para $n \geq k$, $N \subseteq N_k \subseteq N_n \subseteq N$.
>>
>> _Si toda cadena se estabiliza._ Si un submódulo $N$ no fuera finitamente generado, podríamos elegir $m_1 \in N$, luego $m_2 \in N$ fuera de $\langle m_1 \rangle$, luego $m_3 \in N$ fuera de $\langle m_1,m_2 \rangle$, y así para siempre, y la cadena $\langle m_1 \rangle \subsetneq \langle m_1,m_2 \rangle \subsetneq \cdots$ no se estabilizaría.

Igual que para los anillos, la condición de cadena se usa así: en un módulo noetheriano, toda familia no vacía de submódulos tiene un elemento **maximal**, uno que no está contenido estrictamente en otro de la familia. Si no lo tuviera, empezando en cualquier submódulo de la familia se podría subir para siempre, y la cadena no se estabilizaría.

## Submódulos, cocientes y sumas

>[!general] Noetheriano por partes
>>[!teorema] Teorema
>> Sea $N$ un submódulo de $M$. Luego $M$ es noetheriano si y solo si $N$ y $M/N$ son noetherianos.
>
>>[!demostracion] Demostración
>> _Si $M$ es noetheriano._ Los submódulos de $N$ son submódulos de $M$, así que son finitamente generados. Por el **teorema de correspondencia**, un submódulo de $M/N$ es $L/N$ con $L$ un submódulo de $M$, y si $L=\langle l_1,\dots,l_j \rangle$, entonces $L/N=\langle l_1+N,\dots,l_j+N \rangle$.
>>
>> _Si $N$ y $M/N$ son noetherianos._ Sea $L$ un submódulo de $M$. Por un lado, $L \cap N$ es un submódulo de $N$, así que $L \cap N=\langle x_1,\dots,x_a \rangle$. Por otro lado, $(L+N)/N=\{l+N \mid l \in L\}$ es un submódulo de $M/N$, así que está generado por una cantidad finita de clases $y_1+N,\dots,y_b+N$, y podemos elegir los $y_i$ en $L$. Veamos que $L=\langle x_1,\dots,x_a,y_1,\dots,y_b \rangle$. Si $l \in L$, entonces $l+N=\sum r_i(y_i+N)$, así que $l-\sum r_iy_i$ está en $N$, y también en $L$. Luego está en $L \cap N$, y es $\sum s_jx_j$. Así, $l=\sum r_iy_i+\sum s_jx_j$.

La segunda parte es la que más se usa: para ver que un módulo es noetheriano, basta partirlo en un submódulo y un cociente que lo sean.

>[!general] Sumas directas de noetherianos
>>[!teorema] Teorema
>> Si $M_1,\dots,M_k$ son noetherianos, también lo es $M_1 \oplus \cdots \oplus M_k$.
>
>>[!demostracion] Demostración
>> Por inducción en $k$, basta el caso $k=2$. En $M_1 \oplus M_2$, el submódulo $N=\{(m_1,0)\}$ es isomorfo a $M_1$, y el cociente $(M_1 \oplus M_2)/N$ es isomorfo a $M_2$, por el **primer teorema de isomorfía para módulos** de [[Homomorfismos de módulos]] aplicado a $(m_1,m_2) \mapsto m_2$, cuyo núcleo es $N$. Por **noetheriano por partes**, $M_1 \oplus M_2$ es noetheriano.

>[!general] Módulos finitamente generados sobre anillos noetherianos
>>[!teorema] Teorema
>> Si el anillo $R$ es noetheriano, todo $R$-módulo finitamente generado es noetheriano. En particular, todo submódulo de un $R$-módulo finitamente generado es finitamente generado.
>
>>[!demostracion] Demostración
>> $R$ es noetheriano como $R$-módulo, así que $R^n=R \oplus \cdots \oplus R$ lo es, por **sumas directas de noetherianos**. Si $M=\langle m_1,\dots,m_n \rangle$, por la **presentación de un módulo finitamente generado**, de [[Sumas directas y módulos libres]], $M \cong R^n/\ker\pi$, y por **noetheriano por partes**, los cocientes de un noetheriano son noetherianos.

Este teorema generaliza **los submódulos de $R^n$ son finitamente generados**, de [[Teorema de estructura de módulos]], que allí se demostró para un dominio euclidiano, al caso de cualquier anillo noetheriano. Sin la hipótesis sobre $R$ es falso: con $R$ el anillo de polinomios en infinitas variables, $R$ está generado por $1$, y el ideal $\langle x_1,x_2,\dots \rangle$ no es finitamente generado.

El teorema se usa sin nombrarlo en muchas partes de la guía. Por ejemplo, con $R=\mathbb{Z}$: todo subgrupo de un grupo abeliano finitamente generado es finitamente generado. Así, todo ideal de $\mathbb{Z}[\sqrt{-5}]$, que como grupo es un subgrupo de $\mathbb{Z}+\mathbb{Z}\sqrt{-5} \cong \mathbb{Z}^2$, está generado como grupo por una cantidad finita de elementos, que es parte de lo que se usa en [[Ideales y norma]]. Y por el [[Teorema de la base de Hilbert]], los anillos de polinomios $K[x_1,\dots,x_n]$ en una cantidad finita de variables son noetherianos, así que el teorema vale también para los módulos finitamente generados sobre ellos.

## Módulos artinianos

Si en la condición de cadena se invierten las inclusiones, se obtiene otra clase de módulos, que lleva el nombre de Emil Artin.

>[!definicion] Definición
> Un $R$-módulo $M$ es **artiniano** si toda cadena descendente de submódulos $N_1 \supseteq N_2 \supseteq N_3 \supseteq \cdots$ se estabiliza.

Las dos condiciones son independientes. El $\mathbb{Z}$-módulo $\mathbb{Z}$ es noetheriano pero no artiniano, por la cadena $\mathbb{Z} \supsetneq 2\mathbb{Z} \supsetneq 4\mathbb{Z} \supsetneq 8\mathbb{Z} \supsetneq \cdots$. Un ejemplo al revés es el **grupo de Prüfer**.

Fijemos un primo $p$ y sea $\mathbb{Z}(p^\infty)$ el subgrupo de $\mathbb{Q}/\mathbb{Z}$ formado por las clases $\frac{a}{p^k}+\mathbb{Z}$, con $a \in \mathbb{Z}$ y $k \geq 0$. Lo podemos pensar como las fracciones del intervalo $[0,1)$ cuyo denominador es una potencia de $p$, sumadas módulo $1$. Por ejemplo, con $p=2$, $\frac{3}{4}+\frac{1}{2}=\frac{5}{4} \equiv \frac{1}{4}$. Para cada $k$, sea $C_k=\left\langle \frac{1}{p^k}+\mathbb{Z} \right\rangle$, que tiene $p^k$ elementos: las clases de $0,\frac{1}{p^k},\dots,\frac{p^k-1}{p^k}$.

>[!general] Los subgrupos del grupo de Prüfer
>>[!teorema] Teorema
>> Los subgrupos de $\mathbb{Z}(p^\infty)$ son $\mathbb{Z}(p^\infty)$ y los $C_k$, que forman la cadena
>> $$
>> \{0\}=C_0 \subsetneq C_1 \subsetneq C_2 \subsetneq \cdots.
>> $$
>> En particular, $\mathbb{Z}(p^\infty)$ es artiniano y no es noetheriano.
>
>>[!demostracion] Demostración
>> Sea $H$ un subgrupo, y sea $\frac{a}{p^k}+\mathbb{Z} \in H$ con $p \nmid a$. Como $a$ y $p^k$ son coprimos, existe $b$ con $ab \equiv 1 \pmod{p^k}$, y entonces $b\left(\frac{a}{p^k}+\mathbb{Z}\right)=\frac{ab}{p^k}+\mathbb{Z}=\frac{1}{p^k}+\mathbb{Z}$, porque $\frac{ab-1}{p^k}$ es entero. Luego $C_k \subseteq H$. Todo elemento de $H$ se escribe como $\frac{a}{p^k}+\mathbb{Z}$ con $p \nmid a$, o es $0$. Si los $k$ que aparecen no tienen máximo, $H$ contiene a todos los $C_k$, cuya unión es $\mathbb{Z}(p^\infty)$. Si tienen un máximo $k$, entonces $H \subseteq C_k$, porque $\frac{a}{p^j}=\frac{ap^{k-j}}{p^k}$ para $j \leq k$, y por lo anterior $H=C_k$.
>>
>> La cadena $C_1 \subsetneq C_2 \subsetneq \cdots$ no se estabiliza, así que no es noetheriano. En una cadena descendente, si un término es un $C_k$, los siguientes son algunos de los finitos $C_0,\dots,C_k$, así que la cadena solo puede bajar una cantidad finita de veces.

![[modulos-cadenas-z-prufer.svg|Dos columnas de submódulos unidos por líneas. A la izquierda, Z arriba y debajo 2Z, 4Z, 8Z y puntos suspensivos, una cadena que baja sin fin. A la derecha, el grupo de Prüfer arriba, abajo el cero y encima C1, C2, C3 con puntos suspensivos, una cadena que sube sin fin hacia el grupo de Prüfer|520]]

*A la izquierda, $\mathbb{Z}$ tiene una cadena que baja sin detenerse, pero toda cadena que sube se detiene. A la derecha, $\mathbb{Z}(2^\infty)$ es al revés: sus subgrupos propios son los $C_k$, que suben sin detenerse, pero debajo de cada uno solo hay una cantidad finita.*

Los módulos que son a la vez noetherianos y artinianos son los que tienen una **serie de composición**: una cadena $0=M_0 \subsetneq M_1 \subsetneq \cdots \subsetneq M_n=M$ que no se puede refinar, como las de [[Series de composición y teorema de Jordan-Hölder]] para grupos. Por ejemplo, los espacios vectoriales de dimensión finita y los grupos abelianos finitos.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que el $\mathbb{Z}$-módulo $\mathbb{Q}$ no es noetheriano ni artiniano, dando una cadena de cada tipo que no se estabilice.
>>[!demostracion]- Solución
>> La cadena $\langle 1 \rangle \subsetneq \left\langle \frac{1}{2} \right\rangle \subsetneq \left\langle \frac{1}{4} \right\rangle \subsetneq \cdots$ sube sin detenerse: cada $\frac{1}{2^k}=2·\frac{1}{2^{k+1}}$ está en el siguiente, pero $\frac{1}{2^{k+1}}$ no es múltiplo entero de $\frac{1}{2^k}$. La cadena $\mathbb{Z} \supsetneq 2\mathbb{Z} \supsetneq 4\mathbb{Z} \supsetneq \cdots$ baja sin detenerse.

>[!ejercicio] Ejercicio
> Sea $K$ un cuerpo. Demuestra que $K[x]$, como $K[x]$-módulo, es noetheriano pero no artiniano.
>>[!demostracion]- Solución
>> Sus submódulos son los ideales, y por [[Dominios de ideales principales]] cada uno es $\langle f \rangle$, generado por un elemento. La cadena $\langle x \rangle \supsetneq \langle x^2 \rangle \supsetneq \langle x^3 \rangle \supsetneq \cdots$ no se estabiliza, porque $x^k \notin \langle x^{k+1} \rangle$, ya que un múltiplo no nulo de $x^{k+1}$ tiene grado al menos $k+1$.

>[!ejercicio] Ejercicio
> Sea $M$ noetheriano y sea $\varphi: M \to M$ un homomorfismo sobreyectivo. Demuestra que $\varphi$ es inyectivo. _Pista: mira la cadena $\ker\varphi \subseteq \ker\varphi^2 \subseteq \cdots$._
>>[!demostracion]- Solución
>> Si $\varphi^n(m)=0$, entonces $\varphi^{n+1}(m)=0$, así que la cadena crece, y se estabiliza: $\ker\varphi^k=\ker\varphi^{k+1}$ para algún $k$. Sea $m \in \ker\varphi$. Como $\varphi^k$ es sobreyectivo, $m=\varphi^k(m')$ para algún $m'$. Entonces $\varphi^{k+1}(m')=\varphi(m)=0$, así que $m' \in \ker\varphi^{k+1}=\ker\varphi^k$, y $m=\varphi^k(m')=0$.

>[!ejercicio] Ejercicio
> Encuentra un homomorfismo $\mathbb{Z}(p^\infty) \to \mathbb{Z}(p^\infty)$ que sea sobreyectivo y no inyectivo. ¿Por qué no contradice el ejercicio anterior?
>>[!demostracion]- Solución
>> La multiplicación por $p$. Es sobreyectiva, porque $\frac{a}{p^k}+\mathbb{Z}=p\left(\frac{a}{p^{k+1}}+\mathbb{Z}\right)$, y su núcleo es $C_1$, que tiene $p$ elementos. No hay contradicción, porque $\mathbb{Z}(p^\infty)$ no es noetheriano.
