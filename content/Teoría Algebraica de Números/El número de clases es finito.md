---
description: "Por qué el grupo de clases de un cuerpo cuadrático es finito: todo ideal contiene un elemento de norma pequeña, así que cada clase tiene un ideal de norma acotada. Con esa cota se calcula el número de clases de Z[√-2] y de Z[√-5]."
---
En [[Factorización de ideales]] definimos el grupo de clases, que mide cuánto se aleja un anillo de enteros de la factorización única, y afirmamos sin demostración que es finito y que el de $\mathbb{Z}[\sqrt{-5}]$ tiene $2$ elementos. En este artículo vemos por qué es finito, y el argumento da también un método para calcularlo: basta revisar los ideales de norma pequeña. En todo el artículo, $\mathcal{O}=\mathbb{Z}+\mathbb{Z}\theta$ es el anillo de enteros de un cuerpo cuadrático $\mathbb{Q}(\sqrt{d})$, como en [[Ideales y norma]], y $N(I)=|\mathcal{O}/I|$ es la norma de un ideal.

## Un elemento de norma pequeña

Un ideal $I$ de norma $N(I)$ tiene "densidad" $\frac{1}{N(I)}$ dentro de $\mathcal{O}$: de cada $N(I)$ clases del cociente, solo una es $I$. Por eso uno espera encontrar en $I$ un elemento no muy grande, y su norma, que es un número, no muy lejos de $N(I)$. El argumento es el mismo principio del palomar de [[La ecuación de Pell]].

Sea $M$ la constante

$$
M=\begin{cases} 1+|d| & \text{si } \theta=\sqrt{d}, \\[4pt] 2+\dfrac{|1-d|}{4} & \text{si } \theta=\dfrac{1+\sqrt{d}}{2}. \end{cases}
$$

>[!general] Todo ideal tiene un elemento de norma pequeña
>>[!teorema] Teorema
>> Todo ideal $I \neq \{0\}$ de $\mathcal{O}$ contiene un $\alpha \neq 0$ con $|N(\alpha)| \leq M·N(I)$.
>
>>[!demostracion] Demostración
>> Sea $s=\lfloor \sqrt{N(I)} \rfloor$, el entero más grande con $s^2 \leq N(I)$. Consideremos los $(s+1)^2$ elementos $a+b\theta$ con $0 \leq a,b \leq s$. Como $(s+1)^2>N(I)$ y el cociente $\mathcal{O}/I$ tiene $N(I)$ clases, dos de ellos están en la misma clase, y su diferencia $\alpha=a+b\theta$ está en $I$, con $|a|,|b| \leq s$ y $(a,b) \neq (0,0)$. Como $1,\theta$ es una base, $\alpha \neq 0$.
>>
>> Si $\theta=\sqrt{d}$, entonces $|N(\alpha)|=|a^2-db^2| \leq a^2+|d|b^2 \leq (1+|d|)s^2$. Si $\theta=\frac{1+\sqrt{d}}{2}$, entonces $N(a+b\theta)=a^2+ab+\frac{1-d}{4}b^2$, y del mismo modo $|N(\alpha)| \leq \left(2+\frac{|1-d|}{4}\right)s^2$. En ambos casos $|N(\alpha)| \leq M s^2 \leq M·N(I)$.

![[numeros-palomar-p.svg|Los puntos a más b raíz de menos 5 dibujados como una red, coloreados en dos colores según si están o no en el ideal P; un rectángulo marca los cuatro puntos con a y b entre 0 y 1, y dos de ellos tienen el mismo color|520]]

*En $\mathbb{Z}[\sqrt{-5}]$, con $I=P=\langle 2,1+\sqrt{-5} \rangle$ y $N(P)=2$, se toma $s=1$. Los puntos naranjos están en $P$ y los azules no. Los cuatro puntos del rectángulo caen en solo dos clases, y dos con el mismo color, como $0$ y $1+\sqrt{-5}$, dan un elemento de $P$ con norma $6 \leq 6·2$.*

## Dos hechos que usamos

Para pasar de elementos a clases usamos el **ideal conjugado** $\bar{I}=\{\bar{\alpha} \mid \alpha \in I\}$, que es un ideal porque la conjugación es un automorfismo de $\mathcal{O}$. Por la misma razón, la conjugación da una biyección $\mathcal{O}/I \to \mathcal{O}/\bar{I}$, así que $N(\bar{I})=N(I)$. Usamos sin demostración el siguiente hecho, que generaliza lo que vimos con $P$ y $Q$ en [[Factorización de ideales]]:

>[!general] Un ideal por su conjugado
>>[!teorema] Teorema
>> Para todo ideal $I \neq \{0\}$ de $\mathcal{O}$, $I\bar{I}=\langle N(I) \rangle$.

En $\mathbb{Z}[\sqrt{-5}]$, $\bar{P}=P$ y $P^2=\langle 2 \rangle$, y $\bar{Q}=Q'$ y $QQ'=\langle 3 \rangle$, de acuerdo con el teorema. Una consecuencia es que el producto de ideales sí define un grupo en las clases: el producto respeta la equivalencia, porque si $\alpha I=\beta I'$ entonces $\alpha IJ=\beta I'J$, y la clase de $\bar{I}$ es la inversa de la de $I$, porque $I\bar{I}$ es principal.

El segundo hecho sí se demuestra en dos líneas.

>[!general] Norma de un múltiplo de un ideal
>>[!teorema] Teorema
>> Si $\beta \in \mathcal{O}$ no es $0$ e $I \neq \{0\}$ es un ideal, entonces $N(\beta I)=|N(\beta)|·N(I)$.
>
>>[!demostracion] Demostración
>> Tenemos $\mathcal{O} \supseteq \beta\mathcal{O} \supseteq \beta I$. Contando clases laterales, como en el **teorema de Lagrange**, $|\mathcal{O}/\beta I|=|\mathcal{O}/\beta\mathcal{O}|·|\beta\mathcal{O}/\beta I|$. El primer factor es $|N(\beta)|$, por la **norma de un ideal principal** de [[Ideales y norma]]. Para el segundo, multiplicar por $\beta$ es un isomorfismo de grupos $\mathcal{O}/I \to \beta\mathcal{O}/\beta I$: es sobreyectivo, y es inyectivo porque $\beta x \in \beta I$ implica $x \in I$, ya que $\mathcal{O}$ es un dominio. Luego el segundo factor es $N(I)$.

## Cada clase tiene un ideal pequeño

La idea es la siguiente. Dentro de una clase podemos cambiar un ideal $I$ por $\frac{\alpha}{\beta}I$, siempre que el resultado siga dentro de $\mathcal{O}$, y por el teorema anterior la norma se multiplica por $\frac{|N(\alpha)|}{|N(\beta)|}$. Para achicarla conviene que $\alpha$ tenga norma pequeña y $\beta$ norma grande. Tomaremos $\beta=N(I)$, un entero cuya norma como elemento es $N(I)^2$, y $\alpha$ en $\bar{I}$: por $\bar{I}I=\langle N(I) \rangle$, eso garantiza que dividir $\alpha I$ por $N(I)$ no se sale de $\mathcal{O}$. Si además $|N(\alpha)| \leq M·N(I)$, que es lo que da el teorema del palomar, la nueva norma es $N(I)·\frac{|N(\alpha)|}{N(I)^2} \leq M$, sin importar qué tan grande era $I$.

>[!general] Cota para las clases
>>[!teorema] Teorema
>> Toda clase de ideales contiene un ideal $J$ con $N(J) \leq M$.
>
>>[!demostracion] Demostración
>> Sea $I$ un ideal de la clase. Por **todo ideal tiene un elemento de norma pequeña**, aplicado a $\bar{I}$, hay un $\alpha \in \bar{I}$, distinto de $0$, con $|N(\alpha)| \leq M·N(\bar{I})=M·N(I)$.
>>
>> Como $\alpha \in \bar{I}$, por **un ideal por su conjugado**, $\alpha I \subseteq \bar{I}I=N(I)\mathcal{O}$. Así, todo elemento de $\alpha I$ es múltiplo de $N(I)$, y $J=\frac{\alpha}{N(I)}I$ está contenido en $\mathcal{O}$. Es un ideal, porque $\alpha I$ lo es, y es equivalente a $I$, porque $N(I)·J=\alpha·I$.
>>
>> Por la **norma de un múltiplo de un ideal**, aplicada a los dos lados de $N(I)·J=\alpha·I$, $N(I)^2·N(J)=|N(\alpha)|·N(I)$, así que $N(J)=\frac{|N(\alpha)|}{N(I)} \leq M$.

>[!general] El número de clases es finito
>>[!teorema] Teorema
>> El grupo de clases de $\mathcal{O}$ es finito.
>
>>[!demostracion] Demostración
>> Por la **cota para las clases**, basta ver que hay finitos ideales de norma a lo más $M$. Sea $J$ un ideal con $N(J)=n$. En el grupo $\mathcal{O}/J$, que tiene $n$ elementos, la clase de $1$ cumple $n·(1+J)=0$, por **el orden de un elemento divide al orden del grupo**. Luego $n \in J$, y $J \supseteq n\mathcal{O}$. Los ideales que contienen a $n\mathcal{O}$ están determinados por su imagen en $\mathcal{O}/n\mathcal{O}$, que es un conjunto finito con $n^2$ elementos, así que hay finitos para cada $n \leq M$.

## Dos cálculos

**$\mathbb{Z}[\sqrt{-2}]$.** Aquí $\theta=\sqrt{-2}$ y $M=3$, así que toda clase contiene un ideal de norma $1$, $2$ o $3$. El de norma $1$ es $\mathcal{O}$. Un ideal $J$ de norma $p \in \{2,3\}$ tiene cociente con $p$ elementos, que es $\mathbb{Z}_p$, un cuerpo, así que $J$ es maximal y por lo tanto primo. Además contiene a $p$, por el argumento de la demostración anterior.
- Si $p=2$: $2=-\sqrt{-2}^{\,2} \in J$, y como $J$ es primo, $\sqrt{-2} \in J$. Así $J \supseteq \langle \sqrt{-2} \rangle$, que tiene norma $2$ y es maximal, de modo que $J=\langle \sqrt{-2} \rangle$.
- Si $p=3$: $3=(1+\sqrt{-2})(1-\sqrt{-2}) \in J$, así que $J$ contiene a $1+\sqrt{-2}$ o a $1-\sqrt{-2}$, que tienen norma $3$. Igual que antes, $J=\langle 1 \pm \sqrt{-2} \rangle$.

Todos son principales, así que hay una sola clase: $h=1$. Es decir, todo ideal de $\mathbb{Z}[\sqrt{-2}]$ es principal, $\mathbb{Z}[\sqrt{-2}]$ es un DIP, y por **todo DIP es un DFU**, de [[Factorización única]], tiene factorización única.

**$\mathbb{Z}[\sqrt{-5}]$.** Aquí $M=6$. Para listar los ideales de norma a lo más $6$ usamos, sin demostración, que todo ideal es un producto de ideales primos, por el teorema de Dedekind de [[Factorización de ideales]], y que $N(IJ)=N(I)N(J)$. Los primos que aparecen tienen norma a lo más $6$, así que, por **los primos son maximales** de [[Ideales y norma]], contienen a $2$, a $3$ o a $5$.
- Un primo que contiene a $2$ contiene a $\langle 2 \rangle=P^2$. Si no contuviera a $P$, tomando $x \in P$ fuera de él, $x^2 \in P^2$ estaría dentro, lo cual contradice que sea primo. Así que contiene a $P$, y como $P$ es maximal, es $P$.
- Un primo que contiene a $3$ contiene a $QQ'=\langle 3 \rangle$, y con el mismo argumento contiene a $Q$ o a $Q'$, así que es uno de ellos.
- Un primo que contiene a $5=-\sqrt{-5}^{\,2}$ contiene a $\sqrt{-5}$, y es $\langle \sqrt{-5} \rangle$, que tiene norma $5$.

Los productos de estos primos con norma a lo más $6$ son $P$, $Q$, $Q'$, $P^2=\langle 2 \rangle$, $\langle \sqrt{-5} \rangle$, $PQ=\langle 1+\sqrt{-5} \rangle$ y $PQ'=\langle 1-\sqrt{-5} \rangle$. Los últimos cuatro son principales. $P$ no lo es. Como $PQ$ es principal, la clase de $Q$ es la inversa de la de $P$, y como $P^2$ es principal, la inversa de la clase de $P$ es ella misma. Así, $Q$, y del mismo modo $Q'$, están en la clase de $P$. Hay exactamente dos clases, la de los principales y la de $P$, y $h=2$.

## Ejercicios

>[!ejercicio] Ejercicio
> Usa la cota para demostrar que $\mathbb{Z}[i]$ tiene número de clases $1$, sin usar que es euclidiano.
>>[!demostracion]- Solución
>> Con $d=-1$, $M=2$. Un ideal de norma $2$ es maximal y contiene a $2=-i(1+i)^2$, así que contiene a $1+i$, y como $\langle 1+i \rangle$ tiene norma $2$, es igual a él. Toda clase contiene a $\mathcal{O}$ o a $\langle 1+i \rangle$, que son principales, así que $h=1$.

>[!ejercicio] Ejercicio
> Calcula $M$ para $\mathbb{Q}(\sqrt{-7})$ y demuestra que su anillo de enteros tiene número de clases $1$.
>>[!demostracion]- Solución
>> Como $-7 \equiv 1 \pmod 4$, $\theta=\frac{1+\sqrt{-7}}{2}$ y $M=2+\frac{8}{4}=4$. Un ideal de norma $2$ o $3$ es maximal y contiene a $2$ o a $3$. Como $N(\theta)=\frac{1+7}{4}=2$, se tiene $2=\theta\bar{\theta}$, y un primo que contiene a $2$ contiene a $\theta$ o a $\bar{\theta}$, que generan ideales de norma $2$, así que es $\langle \theta \rangle$ o $\langle \bar{\theta} \rangle$. Ningún ideal tiene norma $3$: un primo que contiene a $3$ tiene norma $3$ o $9$, y si fuera $3$, el cociente $\mathbb{Z}_3$ tendría una raíz de $x^2-x+2$, el polinomio mínimo de $\theta$, pero $x^2-x+2$ vale $2$, $2$ y $1$ en $0$, $1$ y $2$. Por último, por el teorema de Dedekind, un ideal de norma $4$ es un producto de primos que contienen a $2$, así que es $\langle \theta \rangle^2$, $\langle \theta \rangle\langle \bar{\theta} \rangle=\langle 2 \rangle$ o $\langle \bar{\theta} \rangle^2$, todos principales. Luego $h=1$.

>[!ejercicio] Ejercicio
> Demuestra que en $\mathbb{Z}[\sqrt{-5}]$ el producto de dos ideales no principales cualesquiera es principal.
>>[!demostracion]- Solución
>> El grupo de clases tiene dos elementos, así que es $\mathbb{Z}_2$. Si $I$ y $J$ no son principales, ambos están en la clase no trivial, y su producto está en la clase de $[P]^2$, que es la de los principales.
