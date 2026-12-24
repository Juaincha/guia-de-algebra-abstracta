---
description: El signo de una permutación, que separa las permutaciones pares de las impares, el grupo alternante A_n como su núcleo y el grupo A_4, que no tiene subgrupos de orden 6.
---
En [[Grupo simétrico]] vimos que toda permutación se escribe como composición de ciclos disjuntos. En este artículo veremos que, además, toda permutación se puede escribir con ciclos de solo dos elementos, y que, aunque hay muchas formas de hacerlo, la cantidad de esos ciclos es siempre par o siempre impar. Eso divide a $S_n$ en dos mitades, y la mitad de las permutaciones pares es un subgrupo muy importante: el grupo alternante. En todo el artículo, las permutaciones actúan sobre $\{1,2,\dots,n\}$ y se componen de derecha a izquierda.

## Transposiciones

>[!definicion] Definición
> Una **transposición** es un ciclo de dos elementos, $(ab)$ con $a \neq b$. Es decir, una permutación que intercambia $a$ con $b$ y deja fijos todos los demás elementos.

Como $(ab) \circ (ab)=\mathrm{id}$, toda transposición es su propio inverso.

>[!general] Todo ciclo es producto de transposiciones
>>[!teorema] Teorema
>> Sean $a_1,a_2,\dots,a_k$ elementos distintos, con $k \geq 2$. Luego $(a_1a_2\cdots a_k)=(a_1a_k) \circ (a_1a_{k-1}) \circ \dots \circ (a_1a_3) \circ (a_1a_2)$, que es una composición de $k-1$ transposiciones.
>
>>[!demostracion] Demostración
>> Sigamos a cada elemento de derecha a izquierda. Los elementos que no son ninguno de los $a_i$ no se mueven en ningún paso, igual que en el ciclo. El $a_1$ va a $a_2$ en el primer paso, y como las demás transposiciones no contienen a $a_2$, se queda ahí. Sea $2 \leq i \leq k-1$. Las transposiciones anteriores a $(a_1a_i)$ no contienen a $a_i$, así que $a_i$ llega intacto a $(a_1a_i)$, que lo manda a $a_1$, y luego $(a_1a_{i+1})$ lo manda a $a_{i+1}$. Las transposiciones restantes no contienen a $a_{i+1}$, así que $a_i$ termina en $a_{i+1}$. Por último, $a_k$ solo aparece en la última transposición, que lo manda a $a_1$. Luego la composición manda $a_1 \mapsto a_2$, $a_i \mapsto a_{i+1}$ y $a_k \mapsto a_1$, igual que el ciclo. Por lo tanto ambas permutaciones son iguales.

Por ejemplo, $(123)=(13) \circ (12)$ y $(1234)=(14) \circ (13) \circ (12)$. Juntando esto con el **teorema de descomposición fundamental** de [[Grupo simétrico]], toda permutación distinta de la identidad es una composición de transposiciones: primero se separa en ciclos disjuntos y luego cada ciclo se separa en transposiciones. La identidad también lo es, porque $\mathrm{id}=(12) \circ (12)$ cuando $n \geq 2$.

La descomposición no es única. Por ejemplo, $(123)=(13) \circ (12)=(12) \circ (23)$, y también $(123)=(13) \circ (12) \circ (23) \circ (23)$, con cuatro transposiciones. Lo que sí se mantiene es que en las tres descomposiciones la cantidad de transposiciones es par. Para demostrar que esto siempre ocurre, necesitamos una forma de medir la paridad que no dependa de la descomposición.

## Inversiones y signo

>[!definicion] Definición
> Sea $\sigma \in S_n$. Una **inversión** de $\sigma$ es un par $(i,j)$ con $1 \leq i<j \leq n$ y $\sigma(i)>\sigma(j)$. El **signo** de $\sigma$ es $\mathrm{sgn}(\sigma)=(-1)^{N(\sigma)}$, donde $N(\sigma)$ es la cantidad de inversiones de $\sigma$. Decimos que $\sigma$ es **par** si $\mathrm{sgn}(\sigma)=1$ e **impar** si $\mathrm{sgn}(\sigma)=-1$.

Las inversiones se pueden contar con un dibujo. Escribimos $1,2,\dots,n$ en una fila arriba y otra abajo, y unimos cada $i$ de arriba con $\sigma(i)$ de abajo. Dos líneas que salen de $i<j$ se cruzan exactamente cuando $\sigma(i)>\sigma(j)$, así que la cantidad de cruces es la cantidad de inversiones.

![[signo-cruces-s3.svg|Seis diagramas de líneas que unen los números 1, 2 y 3 de arriba con los de abajo; los tres primeros en azul con 2, 2 y 0 cruces y los tres últimos en naranjo con 1, 3 y 1 cruces|640]]

*Las seis permutaciones de $S_3$ dibujadas como líneas, con su cantidad de cruces debajo. Las azules tienen una cantidad par de cruces y son pares; las naranjas tienen una cantidad impar y son impares. En $(13)$ las tres líneas pasan por el mismo punto, pero cada par de líneas se cruza una vez, así que hay tres cruces.*

Para demostrar las propiedades del signo conviene escribirlo como un producto. La idea es comparar cada diferencia $j-i$ con la diferencia $\sigma(j)-\sigma(i)$ de las imágenes. Por ejemplo, para $\sigma=(12)$ en $S_3$, que manda $1 \mapsto 2$, $2 \mapsto 1$ y $3 \mapsto 3$:

$$
\frac{\sigma(2)-\sigma(1)}{2-1}·\frac{\sigma(3)-\sigma(1)}{3-1}·\frac{\sigma(3)-\sigma(2)}{3-2}=\frac{1-2}{1}·\frac{3-2}{2}·\frac{3-1}{1}=(-1)·\frac{1}{2}·2=-1.
$$

Los numeradores son las mismas diferencias que los denominadores, $1$, $2$ y $1$, solo que en otro orden y con un signo menos por cada inversión. Por eso el producto siempre da $\pm 1$, y el signo cuenta las inversiones.

>[!general] Fórmula del producto
>>[!teorema] Teorema
>> Para todo $\sigma \in S_n$, $\mathrm{sgn}(\sigma)=\displaystyle\prod_{1 \leq i<j \leq n} \frac{\sigma(j)-\sigma(i)}{j-i}$.
>
>>[!demostracion] Demostración
>> Sea $P$ el producto de la derecha. Cada factor es negativo exactamente cuando $\sigma(i)>\sigma(j)$, es decir, cuando $(i,j)$ es una inversión. Luego $P$ tiene el signo de $(-1)^{N(\sigma)}$, y basta ver que $|P|=1$. El denominador es el producto de $|j-i|$ sobre todos los pares $\{i,j\}$ de elementos distintos. Como $\sigma$ es biyectiva, cuando $\{i,j\}$ recorre todos esos pares, $\{\sigma(i),\sigma(j)\}$ también los recorre todos, cada uno una vez. Luego el valor absoluto del numerador es el producto de $|l-k|$ sobre todos los pares $\{k,l\}$, que es igual al denominador. Por lo tanto $|P|=1$ y $P=(-1)^{N(\sigma)}=\mathrm{sgn}(\sigma)$.

>[!general] El signo es un homomorfismo
>>[!teorema] Teorema
>> La función $\mathrm{sgn}: (S_n,\circ) \to (\{1,-1\},·)$ es un homomorfismo. Es decir, para todo $\sigma,\tau \in S_n$, $\mathrm{sgn}(\tau \circ \sigma)=\mathrm{sgn}(\tau)·\mathrm{sgn}(\sigma)$.
>
>>[!demostracion] Demostración
>> Sean $\sigma,\tau \in S_n$. Por la **fórmula del producto**, multiplicando y dividiendo cada factor por $\sigma(j)-\sigma(i)$, que no es cero porque $\sigma$ es inyectiva:
>>
>> $$
>> \mathrm{sgn}(\tau \circ \sigma)=\prod_{i<j} \frac{\tau(\sigma(j))-\tau(\sigma(i))}{j-i}=\prod_{i<j} \frac{\tau(\sigma(j))-\tau(\sigma(i))}{\sigma(j)-\sigma(i)} \cdot \prod_{i<j} \frac{\sigma(j)-\sigma(i)}{j-i}.
>> $$
>> El segundo producto es $\mathrm{sgn}(\sigma)$. En el primero, cada factor es de la forma $\frac{\tau(l)-\tau(k)}{l-k}$ con $k=\sigma(i)$ y $l=\sigma(j)$, y esta expresión no cambia si se intercambian $k$ y $l$. Luego cada factor depende solo del par $\{k,l\}$, y como $\sigma$ es biyectiva, cuando $\{i,j\}$ recorre todos los pares, $\{\sigma(i),\sigma(j)\}$ también. Así, el primer producto es $\prod_{k<l} \frac{\tau(l)-\tau(k)}{l-k}=\mathrm{sgn}(\tau)$. Por lo tanto $\mathrm{sgn}(\tau \circ \sigma)=\mathrm{sgn}(\tau)·\mathrm{sgn}(\sigma)$.

>[!general] Las transposiciones son impares
>>[!teorema] Teorema
>> Sean $a<b$. Luego $\mathrm{sgn}((ab))=-1$.
>
>>[!demostracion] Demostración
>> Sea $\tau=(ab)$. Contemos sus inversiones. Si un par $(i,j)$ no contiene ni a $a$ ni a $b$, $\tau$ no mueve a ninguno de los dos, así que no es inversión. El par $(a,b)$ sí lo es, porque $\tau(a)=b>a=\tau(b)$. Sea $c$ con $a<c<b$. Los pares $(a,c)$ y $(c,b)$ son inversiones, porque $\tau(a)=b>c=\tau(c)$ y $\tau(c)=c>a=\tau(b)$. Sea $c<a$ o $c>b$. Si $c<a$, $\tau(c)=c$ es menor que $\tau(a)=b$ y que $\tau(b)=a$, así que $(c,a)$ y $(c,b)$ no son inversiones, y si $c>b$, del mismo modo, $(a,c)$ y $(b,c)$ tampoco lo son. Luego hay $1+2(b-a-1)$ inversiones, que es un número impar. Por lo tanto $\mathrm{sgn}((ab))=-1$.

Juntando los dos teoremas obtenemos lo que buscábamos.

>[!general] La paridad no depende de la descomposición
>>[!teorema] Teorema
>> Si $\sigma=\tau_1 \circ \tau_2 \circ \dots \circ \tau_m$ con cada $\tau_i$ una transposición, entonces $\mathrm{sgn}(\sigma)=(-1)^m$. En particular, si $\sigma$ se escribe como composición de $m$ transposiciones y también de $m'$ transposiciones, entonces $m$ y $m'$ tienen la misma paridad.
>
>>[!demostracion] Demostración
>> Como **el signo es un homomorfismo**, $\mathrm{sgn}(\sigma)=\mathrm{sgn}(\tau_1)·\mathrm{sgn}(\tau_2) \cdots \mathrm{sgn}(\tau_m)$, y como **las transposiciones son impares**, esto es $(-1)^m$. Si además $\sigma$ es composición de $m'$ transposiciones, por el mismo argumento $(-1)^m=\mathrm{sgn}(\sigma)=(-1)^{m'}$. Por lo tanto $m$ y $m'$ son ambos pares o ambos impares.

En particular, como **todo ciclo es producto de transposiciones**, un ciclo de $k$ elementos tiene signo $(-1)^{k-1}$: los ciclos de largo impar son pares y los de largo par son impares. Por ejemplo, $(123)$ es par y $(1234)$ es impar.

## El grupo alternante

>[!definicion] Definición
> El **grupo alternante** $A_n$ es el conjunto de las permutaciones pares de $S_n$, es decir, $A_n=\ker(\mathrm{sgn})$.

>[!general] Orden del grupo alternante
>>[!teorema] Teorema
>> Sea $n \geq 2$. Luego $A_n \trianglelefteq S_n$ y $|A_n|=\frac{n!}{2}$.
>
>>[!demostracion] Demostración
>> Como $A_n$ es el núcleo del homomorfismo $\mathrm{sgn}$, por lo visto en [[Subgrupos normales y grupos cociente]], $A_n \trianglelefteq S_n$. Como $n \geq 2$, la transposición $(12)$ existe y $\mathrm{sgn}((12))=-1$. Además $\mathrm{sgn}(\mathrm{id})=1$. Luego la imagen de $\mathrm{sgn}$ es todo $\{1,-1\}$. Por la **consecuencia para grupos finitos** del [[Primer teorema de isomorfía]], $n!=|S_n|=|A_n|·2$. Por lo tanto $|A_n|=\frac{n!}{2}$.

Por ejemplo, $A_3=\{\mathrm{id},(123),(132)\}$, las tres permutaciones azules de la figura. Es el subgrupo cíclico $\langle (123) \rangle$, así que $A_3 \cong \mathbb{Z}_3$.

## El grupo $A_4$

$A_4$ tiene $\frac{4!}{2}=12$ elementos. Para encontrarlos, separamos las permutaciones de $S_4$ según su descomposición en ciclos disjuntos y usamos que el signo de un ciclo de largo $k$ es $(-1)^{k-1}$:

- La identidad es par.
- Las transposiciones, como $(12)$, son impares.
- Los ciclos de tres elementos, como $(123)$, son pares. Hay $8$: se eligen los tres elementos de $4$ maneras, y con cada elección hay $2$ ciclos.
- Los productos de dos transposiciones disjuntas, como $(12)(34)$, son pares, porque su signo es $(-1)·(-1)=1$. Hay $3$: $(12)(34)$, $(13)(24)$ y $(14)(23)$.
- Los ciclos de cuatro elementos, como $(1234)$, son impares.

Luego $A_4$ está formado por la identidad, los $8$ ciclos de tres elementos y los $3$ productos de dos transposiciones disjuntas, que suman $12$.

Este grupo tiene una interpretación geométrica. Tomemos un tetraedro regular, como el de la figura de la [[Teoría de Grupos/index|portada de la sección]], y numeremos sus vértices con $1$, $2$, $3$ y $4$. Cada rotación que deja igual al tetraedro permuta sus vértices, así que es un elemento de $S_4$. Una rotación de $120°$ en torno a un eje que pasa por un vértice deja ese vértice fijo y mueve los otros tres en ciclo, así que es un ciclo de tres elementos. Una rotación de $180°$ en torno a un eje que une los puntos medios de dos aristas opuestas intercambia los extremos de cada arista, así que es un producto de dos transposiciones disjuntas. Como hay cuatro ejes del primer tipo con dos rotaciones cada uno, tres ejes del segundo tipo y la rotación que no mueve nada, estas son exactamente las $12$ permutaciones de $A_4$, y componer rotaciones es componer permutaciones. Es decir, $A_4$ es el grupo de rotaciones del tetraedro. Las reflexiones del tetraedro, en cambio, intercambian dos vértices, así que son transposiciones y quedan fuera de $A_4$.

## El recíproco de Lagrange es falso

El **teorema de Lagrange** de [[Clases laterales y teorema de Lagrange]] dice que el orden de un subgrupo divide al orden del grupo. Uno podría preguntarse si, al revés, para cada divisor $d$ de $|G|$ hay un subgrupo de orden $d$. Esto es cierto en los [[Grupos cíclicos]], pero en general es falso, y $A_4$ es el contraejemplo más pequeño.

>[!general] $A_4$ no tiene subgrupos de orden 6
>>[!teorema] Teorema
>> No existe $H \leq A_4$ con $|H|=6$, aunque $6$ divide a $12$.
>
>>[!demostracion] Demostración
>> Supongamos que existe $H \leq A_4$ con $|H|=6$. Por el **teorema de Lagrange**, $[A_4:H]=\frac{12}{6}=2$, y como **los subgrupos de índice 2 son normales**, $H \trianglelefteq A_4$. Luego, por **el cociente es un grupo**, $A_4/H$ es un grupo de orden $2$. Sea $g \in A_4$. Por **el orden de un elemento divide al orden del grupo**, el orden de $gH$ en $A_4/H$ divide a $2$, así que $(gH)^2=H$, es decir, $g^2H=H$ y $g^2 \in H$.
>>
>> Sea $\sigma$ un ciclo de tres elementos. Como $\sigma^3=\mathrm{id}$, $\sigma=\sigma^4=(\sigma^2)^2$. Aplicando lo anterior con $g=\sigma^2$, obtenemos $\sigma \in H$. Luego $H$ contiene a los $8$ ciclos de tres elementos y a la identidad, así que $|H| \geq 9>6$, lo cual es una contradicción. Por lo tanto no existe tal $H$.

En [[Teorema de Cauchy]] y [[Teoremas de Sylow]] veremos qué parte del recíproco sí es cierta: hay subgrupos de orden $p$ para cada primo $p$ que divide al orden del grupo, y también de orden igual a la mayor potencia de $p$ que lo divide.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula el signo de $\sigma=\begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 3 & 5 & 4 & 1 & 2 \end{pmatrix}$ de dos maneras: contando sus inversiones y descomponiéndola en ciclos disjuntos.
>>[!demostracion]- Solución
>> Las inversiones son los pares $(i,j)$ con $i<j$ y $\sigma(i)>\sigma(j)$. Como $\sigma(1)=3$, los pares $(1,4)$ y $(1,5)$ son inversiones. Como $\sigma(2)=5$, lo son $(2,3)$, $(2,4)$ y $(2,5)$. Como $\sigma(3)=4$, lo son $(3,4)$ y $(3,5)$. Como $\sigma(4)=1<2=\sigma(5)$, $(4,5)$ no lo es. Luego hay $7$ inversiones y $\mathrm{sgn}(\sigma)=(-1)^7=-1$.
>>
>> Por ciclos, $1 \mapsto 3 \mapsto 4 \mapsto 1$ y $2 \mapsto 5 \mapsto 2$, así que $\sigma=(134)(25)$. El ciclo $(134)$ tiene signo $(-1)^2=1$ y $(25)$ tiene signo $-1$, así que $\mathrm{sgn}(\sigma)=1·(-1)=-1$. Por lo tanto $\sigma$ es impar, y ambos métodos coinciden.

>[!ejercicio] Ejercicio
> Demuestra que, para todo $\sigma,\tau \in S_n$, $\mathrm{sgn}(\tau \circ \sigma \circ \tau^{-1})=\mathrm{sgn}(\sigma)$.
>>[!demostracion]- Solución
>> Como **el signo es un homomorfismo**, $\mathrm{sgn}(\tau^{-1})·\mathrm{sgn}(\tau)=\mathrm{sgn}(\tau^{-1} \circ \tau)=\mathrm{sgn}(\mathrm{id})=1$, así que $\mathrm{sgn}(\tau^{-1})=\mathrm{sgn}(\tau)$, ya que ambos valen $1$ o $-1$. Luego $\mathrm{sgn}(\tau \circ \sigma \circ \tau^{-1})=\mathrm{sgn}(\tau)·\mathrm{sgn}(\sigma)·\mathrm{sgn}(\tau)=\mathrm{sgn}(\tau)^2·\mathrm{sgn}(\sigma)$. Como $\mathrm{sgn}(\tau)^2=1$, por lo tanto $\mathrm{sgn}(\tau \circ \sigma \circ \tau^{-1})=\mathrm{sgn}(\sigma)$.

>[!ejercicio] Ejercicio
> Sea $V=\{\mathrm{id},(12)(34),(13)(24),(14)(23)\}$. Demuestra que $V \leq A_4$ y que $V$ es isomorfo al grupo de Klein de [[Tablas de Cayley]].
>>[!demostracion]- Solución
>> Sean $a=(12)(34)$, $b=(13)(24)$ y $c=(14)(23)$. Cada uno intercambia dos pares de elementos, así que $a^2=b^2=c^2=\mathrm{id}$. Calculemos $a \circ b$ siguiendo a cada elemento de derecha a izquierda: $1 \mapsto 3 \mapsto 4$, $2 \mapsto 4 \mapsto 3$, $3 \mapsto 1 \mapsto 2$ y $4 \mapsto 2 \mapsto 1$. Luego $a \circ b=(14)(23)=c$. Del mismo modo se obtiene que el producto de dos elementos distintos de $\{a,b,c\}$ es siempre el tercero. Luego $V$ es cerrado bajo la composición, contiene a $\mathrm{id}$ y cada elemento es su propio inverso, así que $V \leq A_4$.
>>
>> Su tabla tiene la misma forma que la del grupo de Klein: un neutro, y tres elementos de orden $2$ tales que el producto de dos distintos es el tercero. Por lo tanto, cambiando el nombre de cada elemento por el del elemento correspondiente del grupo de Klein, se obtiene un isomorfismo, y $V \cong \mathbb{Z}_2 \times \mathbb{Z}_2$, como vimos en [[Producto directo de grupos]].
