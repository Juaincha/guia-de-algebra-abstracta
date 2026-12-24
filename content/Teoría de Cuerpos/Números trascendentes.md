---
description: "Dos maneras de ver que existen números trascendentes: contando, porque los algebraicos son numerables y los reales no, y construyendo uno, el número de Liouville, que se aproxima demasiado bien por racionales para ser algebraico."
---
Un número es **trascendente** si no es raíz de ningún polinomio distinto de $0$ con coeficientes racionales, como en [[Elementos algebraicos y polinomio mínimo]]. Ahí dijimos que $\pi$ y $e$ lo son, y en [[Construcciones con regla y compás]] usamos que $\pi$ es trascendente para ver que no se puede cuadrar el círculo. Pero demostrar que $\pi$ es trascendente es difícil. En este artículo vemos dos maneras más sencillas de saber que existen números trascendentes: una cuenta que muestra que casi todos los números lo son, sin dar ninguno, y una construcción explícita.

## Contando

La idea de Cantor es que hay "más" números reales que algebraicos. Un conjunto es **numerable** si sus elementos se pueden poner en una lista $a_1,a_2,a_3,\dots$, que puede repetir elementos, como en [[Conjuntos numerables]].

>[!general] Los números algebraicos son numerables
>>[!teorema] Teorema
>> El conjunto $\overline{\mathbb{Q}}$ de los números algebraicos es numerable.
>
>>[!demostracion] Demostración
>> Todo número algebraico es raíz de un polinomio con coeficientes enteros: basta multiplicar su polinomio mínimo por el producto de los denominadores. Para cada $N \geq 1$, sea $P_N$ el conjunto de los polinomios $a_0+a_1x+\cdots+a_dx^d$ distintos de $0$ con $d \leq N$ y todos los $|a_i| \leq N$. Es finito, porque hay a lo más $(2N+1)^{N+1}$ elecciones de coeficientes, y cada uno de sus polinomios tiene a lo más $N$ raíces, por la **cantidad de raíces** de [[Polinomios sobre un cuerpo]]. Así, las raíces de los polinomios de $P_N$ forman un conjunto finito $R_N$. Listando primero los elementos de $R_1$, después los de $R_2$, y así, se obtiene una lista de todos los números algebraicos, porque cada polinomio con coeficientes enteros está en algún $P_N$.

>[!general] Los reales no son numerables
>>[!teorema] Teorema
>> El intervalo $[0,1)$ no es numerable.
>
>>[!demostracion] Demostración
>> Supongamos que $a_1,a_2,a_3,\dots$ es una lista de todos los números de $[0,1)$. Escribamos cada uno en decimal, $a_n=0{,}d_{n1}d_{n2}d_{n3}\dots$, sin colas infinitas de nueves. Construyamos $b=0{,}b_1b_2b_3\dots$ con $b_n=5$ si $d_{nn} \neq 5$ y $b_n=4$ si $d_{nn}=5$. Entonces $b \in [0,1)$, y $b$ difiere de cada $a_n$ en el decimal $n$-ésimo. Eso basta para que $b \neq a_n$, porque un número de $[0,1)$ tiene una sola escritura decimal sin colas infinitas de nueves: dos escrituras distintas solo dan el mismo número en casos como $0{,}4999\ldots=0{,}5$, donde una de ellas termina en nueves. La escritura de $b$ solo usa los dígitos $4$ y $5$, así que no termina en nueves, y la de $a_n$ tampoco, por cómo la elegimos. Luego $b$ no está en la lista. Esto contradice que la lista tuviera todos los números.

Juntando los dos teoremas: si todos los números de $[0,1)$ fueran algebraicos, serían numerables. Luego **existen números reales trascendentes**, y de hecho son la gran mayoría, en el sentido de que los algebraicos caben en una lista y los reales no. Pero el argumento no dice cuál número es trascendente.

## Aproximar por racionales

Para construir un trascendente, Liouville usó una propiedad de los algebraicos: no se pueden aproximar "demasiado bien" por fracciones. Todo número real se puede aproximar por fracciones $\frac{p}{q}$, pero para acercarse mucho hace falta un denominador $q$ grande. El teorema de Liouville dice cuánto.

>[!general] Teorema de Liouville
>>[!teorema] Teorema
>> Sea $\alpha$ un número real algebraico de grado $n$ sobre $\mathbb{Q}$. Existe una constante $c>0$ tal que
>>
>> $$
>> \left|\alpha-\frac{p}{q}\right| \geq \frac{c}{q^n}
>> $$
>>
>> para todas las fracciones $\frac{p}{q} \neq \alpha$ con $q \geq 1$.
>
>>[!demostracion] Demostración
>> Sea $f \in \mathbb{Z}[x]$ el polinomio mínimo de $\alpha$ multiplicado por un entero para que sus coeficientes sean enteros. Tiene grado $n$, es irreducible y $f(\alpha)=0$.
>>
>> _$f(\frac{p}{q})$ no es muy chico._ Si $n=1$, $\alpha$ es la única raíz de $f$, y como $\frac{p}{q} \neq \alpha$, $f(\frac{p}{q}) \neq 0$. Si $n \geq 2$, $f$ no tiene raíces racionales, porque una raíz racional $r$ daría un factor $x-r$. En ambos casos $f(\frac{p}{q}) \neq 0$, y $q^nf(\frac{p}{q})$ es un entero, porque cada término $a_kp^kq^{n-k}$ lo es. Un entero distinto de $0$ tiene valor absoluto al menos $1$, así que $|f(\frac{p}{q})| \geq \frac{1}{q^n}$.
>>
>> _$f$ no cambia muy rápido._ Sea $M$ el máximo de $|f'|$ en el intervalo $[\alpha-1,\alpha+1]$. Si $|\alpha-\frac{p}{q}| \leq 1$, por el teorema del valor medio hay un $\xi$ entre $\alpha$ y $\frac{p}{q}$ con $f(\frac{p}{q})-f(\alpha)=f'(\xi)(\frac{p}{q}-\alpha)$, así que
>>
>> $$
>> \frac{1}{q^n} \leq \left|f\left(\frac{p}{q}\right)\right| \leq M\left|\frac{p}{q}-\alpha\right|.
>> $$
>>
>> Con $c=\min(1,\frac{1}{M})$: si $|\alpha-\frac{p}{q}| \leq 1$, queda $|\alpha-\frac{p}{q}| \geq \frac{1}{Mq^n} \geq \frac{c}{q^n}$, y si $|\alpha-\frac{p}{q}|>1$, entonces $|\alpha-\frac{p}{q}|>1 \geq \frac{c}{q^n}$.

Para entender qué dice el teorema, pensemos en $\sqrt{2}$, de grado $2$. Sus mejores aproximaciones, como $\frac{3}{2}$, $\frac{7}{5}$, $\frac{17}{12}$ y $\frac{41}{29}$, tienen errores $\left|\sqrt{2}-\frac{p}{q}\right|$ de aproximadamente $\frac{0{,}34}{q^2}$, $\frac{0{,}36}{q^2}$, $\frac{0{,}35}{q^2}$ y $\frac{0{,}35}{q^2}$. El denominador crece, y el error baja, pero siempre como una constante dividida por $q^2$: nunca baja de $\frac{c}{q^2}$ con $c=\frac{1}{4}$, como se pide demostrar en un ejercicio. La intuición de la demostración es que $f\left(\frac{p}{q}\right)$ es una fracción con denominador $q^n$ que no es $0$, así que no puede ser más chica que $\frac{1}{q^n}$; y si $\frac{p}{q}$ estuviera demasiado cerca de la raíz $\alpha$, $f\left(\frac{p}{q}\right)$ estaría demasiado cerca de $f(\alpha)=0$. Para construir un trascendente, entonces, basta un número que se pueda aproximar mejor que $\frac{c}{q^n}$, para todo $n$.

## El número de Liouville

El número de Liouville tiene un $1$ en los decimales de posiciones $1!=1$, $2!=2$, $3!=6$, $4!=24$, y así, y $0$ en las demás:

$$
L=\sum_{k=1}^{\infty}10^{-k!}=0{,}110001000000000000000001000\ldots
$$

![[cuerpos-liouville.svg|Una fila de casillas con los primeros cuarenta decimales del número de Liouville; las casillas de las posiciones 1, 2, 6 y 24 tienen un 1 y están coloreadas, y el resto tiene ceros; los tramos de ceros se alargan cada vez más|560]]

*Los primeros decimales de $L$. Los unos están en las posiciones $1$, $2$, $6$, $24$, $120,\dots$, y los tramos de ceros entre ellos crecen tan rápido que cortar la suma en un uno da una fracción muy cercana a $L$.*

Por ejemplo, cortando después del segundo uno se obtiene $\frac{11}{100}$, con $q=100$, y el error es $L-0{,}11=0{,}000001000\ldots$, cerca de $10^{-6}=\frac{1}{q^3}$. Cortando después del tercero se obtiene $\frac{110001}{10^6}$, con $q=10^6$, y el error está cerca de $10^{-24}=\frac{1}{q^4}$. Cada corte da un error del orden de $\frac{1}{q^{m+1}}$, con un exponente cada vez mayor. Un número algebraico de grado $n$ no puede hacer eso más allá del exponente $n$.

>[!general] El número de Liouville es trascendente
>>[!teorema] Teorema
>> $L$ es trascendente.
>
>>[!demostracion] Demostración
>> _Las aproximaciones._ Para cada $m$, sea $\frac{p_m}{q_m}=\sum_{k=1}^{m}10^{-k!}$, con $q_m=10^{m!}$. Como $L$ tiene más unos después, $\frac{p_m}{q_m} \neq L$, y
>>
>> $$
>> 0<L-\frac{p_m}{q_m}=\sum_{k>m}10^{-k!}<2·10^{-(m+1)!}=\frac{2}{q_m^{m+1}},
>> $$
>>
>> porque $10^{-(m+1)!}$ es el primer término y los siguientes son mucho más pequeños. Más precisamente, los exponentes $k!$ con $k>m$ son enteros distintos y mayores o iguales que $(m+1)!$, así que la suma es a lo más la de todos los $10^{-j}$ con $j \geq (m+1)!$:
>>
>> $$
>> \sum_{k>m}10^{-k!} \leq \sum_{j \geq (m+1)!}10^{-j}=10^{-(m+1)!}\left(1+\tfrac{1}{10}+\tfrac{1}{100}+\cdots\right)=\tfrac{10}{9}·10^{-(m+1)!}<2·10^{-(m+1)!}.
>> $$
>>
>> Además, $10^{-(m+1)!}=\left(10^{m!}\right)^{-(m+1)}=q_m^{-(m+1)}$, porque $(m+1)!=(m+1)·m!$.
>>
>> _La contradicción._ Si $L$ fuera algebraico de grado $n$, por el **teorema de Liouville** habría un $c>0$ con $\frac{c}{q_m^n} \leq \frac{2}{q_m^{m+1}}$ para todo $m$, es decir, $c \leq 2\,q_m^{\,n-m-1}$. Para $m>n$, el exponente es negativo, y como $q_m \to \infty$, el lado derecho tiende a $0$. Eso contradice que $c>0$.

Hoy se sabe mucho más: Hermite demostró en 1873 que $e$ es trascendente y Lindemann en 1882 que $\pi$ lo es, pero sus demostraciones usan integrales y no caben aquí. Para números como $e+\pi$ ni siquiera se sabe si son racionales.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que el conjunto de los números reales trascendentes no es numerable.
>>[!demostracion]- Solución
>> Si lo fuera, juntando una lista de los trascendentes con una de los algebraicos reales, alternando sus elementos, se tendría una lista de todos los reales, y en particular de $[0,1)$, lo cual contradice que **los reales no son numerables**.

>[!ejercicio] Ejercicio
> Para $\alpha=\sqrt{2}$, de grado $2$, encuentra una constante $c$ que sirva en el teorema de Liouville.
>>[!demostracion]- Solución
>> Si $\frac{p}{q} \neq \sqrt{2}$, entonces $|p^2-2q^2| \geq 1$, porque es un entero distinto de $0$. Luego $|\sqrt{2}-\frac{p}{q}|·|\sqrt{2}+\frac{p}{q}|=\frac{|2q^2-p^2|}{q^2} \geq \frac{1}{q^2}$. Si $|\sqrt{2}-\frac{p}{q}| \leq 1$, entonces $|\sqrt{2}+\frac{p}{q}| \leq 2\sqrt{2}+1<4$, y $|\sqrt{2}-\frac{p}{q}| \geq \frac{1}{4q^2}$. Si $|\sqrt{2}-\frac{p}{q}|>1$, la desigualdad $|\sqrt{2}-\frac{p}{q}| \geq \frac{1}{4q^2}$ es clara. Así sirve $c=\frac{1}{4}$.

>[!ejercicio] Ejercicio
> Demuestra que $2L$, $L+\sqrt{2}$ y $L^2$ también son trascendentes.
>>[!demostracion]- Solución
>> Si $2L$ fuera algebraico, $L=\frac{2L}{2}$ lo sería, por **sumas y productos de algebraicos** de [[Los números algebraicos]]. Si $L+\sqrt{2}$ lo fuera, $L=(L+\sqrt{2})-\sqrt{2}$ también. Si $L^2$ fuera algebraico, $L$ sería raíz de $x^2-L^2$, un polinomio con coeficientes algebraicos, y por **algebraico sobre algebraicos es algebraico**, sería algebraico. En los tres casos se contradice el teorema.
