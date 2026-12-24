---
description: Qué números se pueden construir con regla y compás, por qué forman un cuerpo cerrado bajo raíces cuadradas, por qué su grado sobre Q es siempre una potencia de 2, y la demostración de que es imposible duplicar el cubo y trisecar un ángulo de 60 grados.
---
Los geómetras griegos se preguntaron si, usando solo una regla sin marcas y un compás, se podía construir un cubo del doble de volumen que uno dado, o dividir cualquier ángulo en tres partes iguales. Nadie lo logró en más de dos mil años, y la respuesta llegó recién en 1837, con Pierre Wantzel: es imposible. La demostración no es geométrica, sino algebraica, y usa el grado de [[Extensiones y grado]], el polinomio mínimo de [[Elementos algebraicos y polinomio mínimo]] y la [[Ley de la torre]].

## Las reglas

Empezamos con dos puntos del plano, $(0,0)$ y $(1,0)$, y vamos construyendo puntos nuevos. Con los puntos ya construidos se permite:

1. **Regla:** trazar la recta que pasa por dos puntos construidos.
2. **Compás:** trazar la circunferencia con centro en un punto construido y radio igual a la distancia entre dos puntos construidos.

Un punto nuevo queda **construido** si es la intersección de dos rectas, de una recta y una circunferencia, o de dos circunferencias, trazadas así. Un número real $a$ es **construible** si el punto $(a,0)$ se puede construir en una cantidad finita de pasos.

Con estas reglas se hacen las construcciones de la geometría escolar, que usaremos varias veces. Recordemos cómo se hacen, para ver que solo usan las dos reglas:

- **Copiar un segmento.** Para llevar el largo $|PQ|$ a una recta que pasa por un punto construido $A$, se traza la circunferencia de centro $A$ y radio $|PQ|$, que la regla del compás permite directamente, y se corta con la recta. Se obtienen dos puntos, uno a cada lado de $A$.
- **La mediatriz.** Dados dos puntos construidos $P \neq Q$, las circunferencias de centro $P$ y radio $|PQ|$ y de centro $Q$ y radio $|PQ|$ se cortan en dos puntos. La recta que los une es la mediatriz de $PQ$: los puntos que están a la misma distancia de $P$ y de $Q$, perpendicular a $PQ$ por su punto medio.
- **La perpendicular por un punto.** Sean $\ell$ una recta trazada y $P$ un punto construido. Se toma un punto construido $A \in \ell$, distinto de $P$, y la circunferencia de centro $P$ y radio $|PA|$, que corta a $\ell$ en $A$ y en otro punto $A'$. Como $P$ está a la misma distancia de $A$ y de $A'$, la mediatriz de $AA'$ pasa por $P$, y es la perpendicular a $\ell$ por $P$. Si la circunferencia toca a $\ell$ solo en $A$, la recta $PA$ ya es perpendicular a $\ell$.
- **La paralela por un punto.** Se traza la perpendicular $m$ a $\ell$ por $P$, y después la perpendicular a $m$ por $P$.

En particular, si $a$ y $b$ son construibles, también lo es el punto $(a,b)$: el eje vertical es la perpendicular al eje horizontal por $(0,0)$, copiando $|b|$ sobre él se obtiene $(0,b)$, y las perpendiculares a los ejes por $(a,0)$ y por $(0,b)$ se cortan en $(a,b)$. Recíprocamente, si el punto $(a,b)$ es construible, la perpendicular al eje horizontal por él lo corta en $(a,0)$, así que $a$ es construible, y del mismo modo $b$.

## Lo que se puede construir

>[!general] Los construibles forman un cuerpo
>>[!teorema] Teorema
>> El conjunto de los números reales construibles es un subcuerpo de $\mathbb{R}$, y si $a>0$ es construible, también lo es $\sqrt{a}$.
>
>>[!demostracion] Demostración
>> Usemos el **criterio del subcuerpo** de [[Subcuerpos y homomorfismos de cuerpos]]. El $1$ es construible por definición. Sean $a,b$ construibles.
>> - _Resta._ La circunferencia de centro $(a,0)$ y radio $|b|$, que es la distancia entre $(0,0)$ y $(b,0)$, corta al eje horizontal en $(a-b,0)$ y en $(a+b,0)$.
>> - _División._ Sea $b \neq 0$. Construyamos los puntos $(0,b)$ y $(0,a)$ en el eje vertical, copiando los largos con el compás. La recta que une $(0,b)$ con $(1,0)$ tiene ecuación $x+\frac{y}{b}=1$, y su paralela por $(0,a)$ tiene ecuación $x+\frac{y}{b}=\frac{a}{b}$. Esta última corta al eje horizontal, donde $y=0$, en el punto $\left(\frac{a}{b},0\right)$, así que $\frac{a}{b}$ es construible.
>> - _Raíz cuadrada._ Sea $a>0$. Sobre el eje horizontal, marquemos $(-1,0)$ y $(a,0)$, y tracemos la circunferencia que tiene ese segmento como diámetro, cuyo centro $\left(\frac{a-1}{2},0\right)$ es construible. La perpendicular al eje por $(0,0)$ la corta en un punto $(0,h)$. El triángulo con vértices $(-1,0)$, $(a,0)$ y $(0,h)$ está inscrito en una semicircunferencia, así que es rectángulo en $(0,h)$, y su altura cumple $h^2=1·a$. Luego $h=\sqrt{a}$, y copiando ese segmento sobre el eje horizontal, $\sqrt{a}$ es construible.
>>
>> Por el **criterio del subcuerpo**, los construibles forman un subcuerpo de $\mathbb{R}$, cerrado bajo raíces cuadradas de números positivos.

![[cuerpos-division-con-paralelas.svg|Dos rectas paralelas que bajan de izquierda a derecha: la azul une b en el eje vertical con 1 en el eje horizontal, y la naranja une a en el eje vertical con a partido por b en el eje horizontal; los dos triángulos que forman con los ejes están sombreados|340]]

*La división con paralelas. El triángulo azul, de catetos $1$ y $b$, y el naranjo, de catetos $\frac{a}{b}$ y $a$, son semejantes porque sus hipotenusas son paralelas, así que sus catetos son proporcionales: $\frac{a/b}{1}=\frac{a}{b}$. Es el teorema de Tales.*

![[cuerpos-raiz-con-compas.svg|Una semicircunferencia sobre el segmento que va de menos 1 a a en el eje horizontal; la perpendicular en el origen la corta a altura raíz de a, formando un triángulo rectángulo inscrito|460]]

*La construcción de $\sqrt{a}$. El triángulo inscrito en la semicircunferencia es rectángulo, y la altura sobre la hipotenusa divide la base en segmentos de largos $1$ y $a$, así que mide $\sqrt{a}$.*

Así, todo número que se escriba con enteros, sumas, restas, productos, divisiones y raíces cuadradas anidadas es construible, como $\sqrt{2}$, $\frac{1+\sqrt{5}}{2}$ o $\sqrt{3+\sqrt{2}}$.

## Lo que no se puede construir

El recíproco también es cierto: las raíces cuadradas son lo único que se agrega en cada paso. Eso limita el grado.

>[!general] El grado de un construible
>>[!teorema] Teorema
>> Si $\alpha \in \mathbb{R}$ es construible, entonces $[\mathbb{Q}(\alpha):\mathbb{Q}]$ es una potencia de $2$.
>
>>[!demostracion] Demostración
>> Sean $P_1,\dots,P_N$ los puntos construidos, en orden, para llegar a $(\alpha,0)$, empezando por $P_1=(0,0)$ y $P_2=(1,0)$. Sea $F_k$ el subcuerpo de $\mathbb{R}$ generado por $\mathbb{Q}$ y las coordenadas de $P_1,\dots,P_k$, de modo que $\mathbb{Q}=F_2 \subseteq F_3 \subseteq \cdots \subseteq F_N$.
>>
>> Una recta por dos puntos de coordenadas en $F_{k-1}$ tiene una ecuación $ux+vy=w$ con $u,v,w \in F_{k-1}$, y una circunferencia con centro y radio así tiene una ecuación $x^2+y^2+ux+vy=w$ con $u,v,w \in F_{k-1}$, porque el cuadrado del radio es una suma de cuadrados de diferencias de coordenadas. Veamos que las coordenadas de $P_k$ están en $F_{k-1}$ o en una extensión $F_{k-1}(\sqrt{d})$ con $d \in F_{k-1}$:
>> - _Dos rectas._ Resolver un sistema de dos ecuaciones lineales con coeficientes en $F_{k-1}$ solo requiere sumar, restar, multiplicar y dividir, así que las coordenadas están en $F_{k-1}$.
>> - _Recta y circunferencia._ Despejando una variable en la ecuación de la recta y reemplazando en la de la circunferencia, queda una ecuación de grado $2$ con coeficientes en $F_{k-1}$, cuyas soluciones, por la fórmula de la ecuación cuadrática, están en $F_{k-1}(\sqrt{d})$, con $d$ el discriminante. La otra coordenada se obtiene de la recta, en el mismo cuerpo.
>> - _Dos circunferencias._ Restando sus ecuaciones desaparecen $x^2+y^2$, y queda la ecuación de una recta, lo que nos lleva al caso anterior.
>>
>> Luego $F_k=F_{k-1}$ o $F_k=F_{k-1}(\sqrt{d})$, y en el segundo caso, $\sqrt{d}$ es raíz de $x^2-d$, así que su grado es $1$ o $2$. En todo caso, $[F_k:F_{k-1}] \in \{1,2\}$, y por la **ley de la torre**, $[F_N:\mathbb{Q}]$ es una potencia de $2$. Como $\alpha \in F_N$, por **el grado de un elemento divide al de la extensión**, de [[Ley de la torre]], $[\mathbb{Q}(\alpha):\mathbb{Q}]$ divide a una potencia de $2$, así que es una potencia de $2$.

Para ver el teorema funcionando, tomemos $\alpha=\sqrt{3+\sqrt{2}}$, que es construible porque se obtiene con dos raíces cuadradas. La cadena de cuerpos es $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt{2}) \subseteq \mathbb{Q}(\sqrt{2},\alpha)$, y cada paso agrega la raíz cuadrada de un elemento del anterior, así que tiene grado $1$ o $2$. Luego el último cuerpo tiene grado $1$, $2$ o $4$ sobre $\mathbb{Q}$, y el grado de $\alpha$ divide a ese número. De hecho, $\alpha^2=3+\sqrt{2}$ da $(\alpha^2-3)^2=2$, así que $\alpha$ es raíz de $x^4-6x^2+7$, un polinomio de grado $4$, de acuerdo con lo anterior.

El recíproco del teorema no es cierto: que el grado sea una potencia de $2$ no basta para ser construible. Por ejemplo, $x^4-4x+2$ es irreducible por el **criterio de Eisenstein** con $p=2$, de [[Polinomios irreducibles]], y tiene una raíz real entre $0$ y $1$, porque vale $2$ en $0$ y $-1$ en $1$; esa raíz tiene grado $4$, pero no es construible. Demostrarlo requiere saber si se puede llegar a ella con pasos de grado $2$, y eso lo decide la [[Teoría de Galois/index|Teoría de Galois]], como en [[Polígonos regulares construibles]]. Para demostrar que algo **no** se puede construir, en cambio, el teorema basta, como vemos a continuación.

## Duplicar el cubo

Un cubo de arista $1$ tiene volumen $1$. Un cubo de volumen $2$ tiene arista $\sqrt[3]{2}$. Duplicar el cubo con regla y compás significa construir $\sqrt[3]{2}$.

>[!general] Es imposible duplicar el cubo
>>[!teorema] Teorema
>> El número $\sqrt[3]{2}$ no es construible.
>
>>[!demostracion] Demostración
>> En [[Elementos algebraicos y polinomio mínimo]] vimos que el polinomio mínimo de $\sqrt[3]{2}$ sobre $\mathbb{Q}$ es $x^3-2$, así que $[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3$. Como $3$ no es una potencia de $2$, por **el grado de un construible**, $\sqrt[3]{2}$ no es construible.

## Trisecar un ángulo

El ángulo de $60°$ se puede construir: las circunferencias de radio $1$ centradas en $(0,0)$ y en $(1,0)$ se cortan en $\left(\frac{1}{2},\frac{\sqrt{3}}{2}\right)$, que forma con el eje un ángulo de $60°$. Trisecarlo significa construir un ángulo de $20°$, y eso permitiría construir $\cos 20°$, cortando con la circunferencia de radio $1$ y bajando una perpendicular.

![[cuerpos-trisecar-60.svg|La circunferencia unitaria con un ángulo de 60 grados en azul y su tercera parte, un ángulo de 20 grados, en naranjo; la proyección del punto de 20 grados sobre el eje marca coseno de 20 grados|440]]

*El ángulo de $60°$ es construible, pero su tercera parte no lo es: si lo fuera, $\cos 20°$, el largo naranjo sobre el eje, sería construible.*

>[!general] Es imposible trisecar el ángulo de 60 grados
>>[!teorema] Teorema
>> El número $\cos 20°$ no es construible. En particular, el ángulo de $60°$ no se puede trisecar con regla y compás.
>
>>[!demostracion] Demostración
>> Primero, la fórmula del triple de un ángulo. Con $c=\cos\theta$ y $s=\sin\theta$, por las fórmulas de la suma y del ángulo doble,
>>
>> $$
>> \cos 3\theta=\cos 2\theta\cos\theta-\sin 2\theta\sin\theta=(2c^2-1)c-2s^2c=(2c^2-1)c-2(1-c^2)c=4c^3-3c.
>> $$
>>
>> Con $\theta=20°$ y $c=\cos 20°$, como $\cos 60°=\frac{1}{2}$, se tiene $4c^3-3c=\frac{1}{2}$, y con $y=2c$:
>>
>> $$
>> y^3-3y-1=0.
>> $$
>>
>> Veamos que $y^3-3y-1$ no tiene raíces racionales. Si $\frac{p}{q}$ con $\mathrm{mcd}(p,q)=1$ y $q>0$ fuera raíz, multiplicando por $q^3$, $p^3-3pq^2-q^3=0$, así que $q \mid p^3$. Como $q$ y $p$ no tienen factores primos comunes, $q=1$, y entonces $p \mid 1$, es decir, $p=\pm 1$. Pero $1-3-1=-3$ y $-1+3-1=1$, así que ni $1$ ni $-1$ son raíces. Por el **criterio de las raíces** de [[Polinomios sobre un cuerpo]], $y^3-3y-1$ es irreducible en $\mathbb{Q}[x]$, así que es el polinomio mínimo de $2c$, y $[\mathbb{Q}(2c):\mathbb{Q}]=3$. Como $\mathbb{Q}(c)=\mathbb{Q}(2c)$, $[\mathbb{Q}(c):\mathbb{Q}]=3$, que no es una potencia de $2$. Por **el grado de un construible**, $\cos 20°$ no es construible.

Algunos ángulos sí se pueden trisecar, como el de $90°$, porque $\cos 30°=\frac{\sqrt{3}}{2}$ es construible. Lo que el teorema dice es que no hay un método que sirva para todos los ángulos.

El tercer problema clásico, la **cuadratura del círculo**, pide construir un cuadrado del mismo área que un círculo de radio $1$, es decir, construir $\sqrt{\pi}$. También es imposible, pero la razón es más profunda: Lindemann demostró en 1882 que $\pi$ es trascendente, así que ni siquiera tiene un polinomio mínimo.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\sqrt[4]{2}$ es construible.
>>[!demostracion]- Solución
>> Como $2$ es construible, por **los construibles forman un cuerpo**, $\sqrt{2}$ es construible, y aplicando otra vez la raíz cuadrada, $\sqrt{\sqrt{2}}=\sqrt[4]{2}$ también. Es consistente con el grado: $\sqrt[4]{2}$ es raíz de $x^4-2$, de grado $4=2^2$.

>[!ejercicio] Ejercicio
> Demuestra que $\sqrt[6]{2}$ no es construible. (Usa el **criterio de Eisenstein** de [[Polinomios irreducibles]].)
>>[!demostracion]- Solución
>> Por el criterio de Eisenstein con $p=2$, $x^6-2$ es irreducible en $\mathbb{Q}[x]$, así que es el polinomio mínimo de $\sqrt[6]{2}$, y su grado es $6$, que no es una potencia de $2$. Por **el grado de un construible**, no es construible.

>[!ejercicio] Ejercicio
> Demuestra que el hexágono regular es construible, es decir, que se pueden construir los puntos $\left(\cos(60°k),\sin(60°k)\right)$ para $k=0,\dots,5$.
>>[!demostracion]- Solución
>> Los cosenos y senos de los múltiplos de $60°$ son $\pm 1$, $\pm\frac{1}{2}$, $0$ y $\pm\frac{\sqrt{3}}{2}$. Todos están en el cuerpo de los construibles, porque $\frac{1}{2}$ y $\sqrt{3}$ lo están. Como se pueden construir los puntos con coordenadas construibles, los seis vértices son construibles.
