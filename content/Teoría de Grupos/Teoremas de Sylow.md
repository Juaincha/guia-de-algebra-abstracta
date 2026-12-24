---
description: Los tres teoremas de Sylow, que garantizan subgrupos de orden igual a la mayor potencia de un primo que divide al orden del grupo, dicen que todos son conjugados y restringen cuántos hay, con aplicaciones a A_4 y a los grupos de orden 15.
---
Los teoremas de Sylow son el recíproco parcial más importante del **teorema de Lagrange**. Lagrange dice que el orden de un subgrupo divide al orden del grupo, y en [[Signo de una permutación y grupo alternante]] vimos que el recíproco es falso. El [[Teorema de Cauchy]] da un recíproco para los primos, y los teoremas de Sylow lo extienden a la mayor potencia de un primo que divide al orden del grupo. Además dicen cuántos de esos subgrupos hay, lo que muchas veces basta para saber si uno de ellos es normal. En todo el artículo, $(G,·)$ es un grupo finito con neutro $e$, $p$ es un número primo y $|G|=p^k·m$, con $k \geq 0$ y $p$ que no divide a $m$.

## Subgrupos de Sylow

>[!definicion] Definición
> 1. Un **$p$-subgrupo** de $G$ es un subgrupo de $G$ cuyo orden es una potencia de $p$.
> 2. Un **$p$-subgrupo de Sylow** de $G$ es un subgrupo de orden $p^k$, es decir, de la mayor potencia de $p$ que divide a $|G|$.
>
> Denotamos por $\mathrm{Syl}_p(G)$ al conjunto de los $p$-subgrupos de Sylow de $G$, y por $n_p$ a su cantidad.

Por ejemplo, $|A_4|=12=2^2·3$. Sus $2$-subgrupos de Sylow son los de orden $4$, y sus $3$-subgrupos de Sylow son los de orden $3$.

Antes de los teoremas necesitamos dos herramientas. La primera permite subir un subgrupo de un cociente al grupo original.

>[!general] Subgrupos de un cociente
>>[!teorema] Teorema
>> Sea $N \trianglelefteq G$ y sea $\overline{H} \leq G/N$. Sea $H=\{g \in G \mid gN \in \overline{H}\}$. Luego $H \leq G$ y $|H|=|\overline{H}|·|N|$.
>
>>[!demostracion] Demostración
>> Como $eN$ es el neutro de $G/N$ y $\overline{H}$ es subgrupo, $eN \in \overline{H}$, así que $e \in H$. Sean $g,h \in H$. Luego $(g·h^{-1})N=gN·(hN)^{-1} \in \overline{H}$, porque $\overline{H}$ es subgrupo, así que $g·h^{-1} \in H$. Por el **criterio en un paso** de [[Subgrupos]], $H \leq G$.
>>
>> Además, $H$ es la unión de las clases laterales $gN$ que pertenecen a $\overline{H}$, porque $g \in H$ si y solo si la clase que contiene a $g$ está en $\overline{H}$. Hay $|\overline{H}|$ de esas clases, son disjuntas y, por **todas las clases laterales tienen el mismo tamaño**, cada una tiene $|N|$ elementos. Por lo tanto $|H|=|\overline{H}|·|N|$.

La segunda es que conjugar un subgrupo da otro subgrupo del mismo tamaño.

>[!general] Conjugar un subgrupo
>>[!teorema] Teorema
>> Sean $H \leq G$ y $g \in G$. Luego $gHg^{-1}=\{g·h·g^{-1} \mid h \in H\}$ es un subgrupo de $G$ con $|gHg^{-1}|=|H|$.
>
>>[!demostracion] Demostración
>> Sea $c_g: G \to G$ definida por $c_g(x)=g·x·g^{-1}$. Es un homomorfismo, porque $c_g(x·y)=g·x·y·g^{-1}=g·x·g^{-1}·g·y·g^{-1}=c_g(x)·c_g(y)$. Es inyectivo, porque $g·x·g^{-1}=g·y·g^{-1}$ implica $x=y$ multiplicando por $g^{-1}$ a la izquierda y por $g$ a la derecha. Como $gHg^{-1}=c_g(H)$ es la imagen de $H$ por un homomorfismo, por el mismo argumento de **el núcleo y la imagen son subgrupos** de [[Homomorfismos e isomorfismos]], aplicado a $c_g$ restringido a $H$, es un subgrupo. Como $c_g$ es inyectivo, $|gHg^{-1}|=|H|$.

En particular, si $P$ es un $p$-subgrupo de Sylow, todos sus conjugados $gPg^{-1}$ también lo son.

## Primer teorema de Sylow: existencia

>[!general] Primer teorema de Sylow
>>[!teorema] Teorema
>> $G$ tiene un $p$-subgrupo de Sylow. Es decir, existe $P \leq G$ con $|P|=p^k$.
>
>>[!demostracion] Demostración
>> Lo demostramos por inducción fuerte sobre $|G|$. Si $k=0$, $\{e\}$ tiene orden $p^0=1$, y no hay nada que demostrar. Esto cubre el caso $|G|=1$. Sea $k \geq 1$, y supongamos que el teorema vale para todos los grupos de orden menor que $|G|$. Separamos dos casos.
>>
>> _Caso 1: $p$ divide a $|Z(G)|$._ Por el **teorema de Cauchy**, existe $z \in Z(G)$ de orden $p$. Sea $N=\langle z \rangle$. Como $z$ conmuta con todo, $g·z^i·g^{-1}=z^i$ para todo $g \in G$ e $i \in \mathbb{Z}$, así que $N \trianglelefteq G$. Por **el cociente es un grupo**, $|G/N|=\frac{p^k·m}{p}=p^{k-1}·m<|G|$, y la mayor potencia de $p$ que divide a $|G/N|$ es $p^{k-1}$. Por hipótesis de inducción, existe $\overline{H} \leq G/N$ con $|\overline{H}|=p^{k-1}$. Por los **subgrupos de un cociente**, existe $H \leq G$ con $|H|=p^{k-1}·p=p^k$.
>>
>> _Caso 2: $p$ no divide a $|Z(G)|$._ Por la **ecuación de clases** de [[Ecuación de clases y centro de un grupo]], $|G|=|Z(G)|+\sum_{i=1}^{r} [G:C_G(x_i)]$. Como $p$ divide a $|G|$ y no divide a $|Z(G)|$, no puede dividir a todos los $[G:C_G(x_i)]$. Sea $C=C_G(x_i)$ con $p$ que no divide a $[G:C]$. Como $[G:C]>1$, $|C|=\frac{|G|}{[G:C]}<|G|$. Además, $p^k·m=|G|=[G:C]·|C|$, y como $p$ no divide a $[G:C]$, por la factorización única en primos, $p^k$ divide a $|C|$. Como $|C|$ divide a $|G|$, $p^k$ es la mayor potencia de $p$ que divide a $|C|$. Por hipótesis de inducción, existe $P \leq C$ con $|P|=p^k$, y como $C \leq G$, también $P \leq G$.
>>
>> En ambos casos $G$ tiene un subgrupo de orden $p^k$. Por lo tanto el teorema vale para todo grupo finito.

## Segundo teorema de Sylow: conjugación

Para el segundo teorema usamos una acción sobre las clases laterales. Si $Q \leq G$ y $P \leq G$, $Q$ actúa sobre el conjunto de clases laterales izquierdas de $P$ con $q \star gP=(q·g)P$. Está bien definida porque si $gP=g'P$, entonces $g^{-1}·g' \in P$, y $(q·g)^{-1}·(q·g')=g^{-1}·g' \in P$, así que $(q·g)P=(q·g')P$. Las dos condiciones de una acción se cumplen porque $e·g=g$ y por la asociatividad.

>[!general] Segundo teorema de Sylow
>>[!teorema] Teorema
>> Sea $P \in \mathrm{Syl}_p(G)$ y sea $Q$ un $p$-subgrupo de $G$. Luego existe $g \in G$ con $Q \subseteq gPg^{-1}$. En particular, si $Q$ también es un $p$-subgrupo de Sylow, entonces $Q=gPg^{-1}$, es decir, todos los $p$-subgrupos de Sylow son conjugados.
>
>>[!demostracion] Demostración
>> Sea $X$ el conjunto de clases laterales izquierdas de $P$, y consideremos la acción de $Q$ sobre $X$ por la izquierda. Por el **teorema de Lagrange**, $|X|=[G:P]=\frac{p^k·m}{p^k}=m$, que no es múltiplo de $p$. Como $Q$ es un $p$-grupo, por los **puntos fijos de un p-grupo**, el número de puntos fijos es congruente con $m$ módulo $p$, así que no es $0$. Sea $gP$ un punto fijo.
>>
>> Luego, para todo $q \in Q$, $(q·g)P=gP$, es decir, $g^{-1}·q·g \in P$, y entonces $q=g·(g^{-1}·q·g)·g^{-1} \in gPg^{-1}$. Por lo tanto $Q \subseteq gPg^{-1}$.
>>
>> Si además $|Q|=p^k$, por **conjugar un subgrupo**, $|gPg^{-1}|=|P|=p^k=|Q|$. Como $Q \subseteq gPg^{-1}$ y ambos tienen la misma cantidad de elementos, por lo tanto $Q=gPg^{-1}$.

>[!general] Un subgrupo de Sylow es normal si y solo si es el único
>>[!teorema] Teorema
>> Sea $P \in \mathrm{Syl}_p(G)$. Luego $P \trianglelefteq G$ si y solo si $n_p=1$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Si $P \trianglelefteq G$, entonces $gPg^{-1}=P$ para todo $g \in G$. Por el **segundo teorema de Sylow**, todo $Q \in \mathrm{Syl}_p(G)$ es de la forma $gPg^{-1}=P$. Luego $n_p=1$.
>> - _Sentido $\Leftarrow$_: Si $n_p=1$, como cada $gPg^{-1}$ es un $p$-subgrupo de Sylow por **conjugar un subgrupo**, $gPg^{-1}=P$ para todo $g \in G$. Por el **criterio de normalidad**, $P \trianglelefteq G$.

## Tercer teorema de Sylow: cuántos hay

Para contar los subgrupos de Sylow usamos que $G$ los mueve al conjugar, y miramos cuáles elementos dejan quieto a uno de ellos. Esos elementos forman un subgrupo que tiene nombre propio.

>[!definicion] Definición
> Sea $H \leq G$. El **normalizador** de $H$ es $N_G(H)=\{g \in G \mid gHg^{-1}=H\}$.

$G$ actúa por conjugación sobre el conjunto $\mathrm{Syl}_p(G)$, con $g \star Q=gQg^{-1}$, por **conjugar un subgrupo** y por las mismas cuentas de la acción por conjugación sobre $G$. El normalizador de $Q$ es su estabilizador, así que, por **el estabilizador es un subgrupo**, $N_G(Q) \leq G$. Además, $Q \subseteq N_G(Q)$, porque $q·Q·q^{-1}=Q$ para todo $q \in Q$, y por la definición, $Q \trianglelefteq N_G(Q)$.

>[!general] Tercer teorema de Sylow
>>[!teorema] Teorema
>> $n_p$ divide a $m$ y $n_p \equiv 1 \pmod p$.
>
>>[!demostracion] Demostración
>> Por el **primer teorema de Sylow**, existe $P \in \mathrm{Syl}_p(G)$.
>>
>> Para la primera parte, consideremos la acción de $G$ sobre $\mathrm{Syl}_p(G)$ por conjugación. Por el **segundo teorema de Sylow**, la órbita de $P$ es todo $\mathrm{Syl}_p(G)$, y por el **teorema órbita-estabilizador**, $n_p=[G:N_G(P)]$. Como $P \leq N_G(P)$, por el **teorema de Lagrange**, $p^k$ divide a $|N_G(P)|$. Luego $n_p=\frac{p^k·m}{|N_G(P)|}$ divide a $\frac{p^k·m}{p^k}=m$.
>>
>> Para la segunda parte, restringimos la acción a $P$, que actúa por conjugación sobre $\mathrm{Syl}_p(G)$. $P$ es un punto fijo, porque $x·P·x^{-1}=P$ para todo $x \in P$. Sea $Q$ otro punto fijo. Luego $x·Q·x^{-1}=Q$ para todo $x \in P$, es decir, $P \subseteq N_G(Q)$. Sea $N=N_G(Q)$. Como $|N|$ divide a $|G|$ y $Q \leq N$ tiene orden $p^k$, $P$ y $Q$ son $p$-subgrupos de Sylow de $N$. Por el **segundo teorema de Sylow** aplicado a $N$, existe $n \in N$ con $P=n·Q·n^{-1}$, y como $n \in N_G(Q)$, $n·Q·n^{-1}=Q$. Luego $P=Q$, y el único punto fijo es $P$. Por los **puntos fijos de un p-grupo**, $n_p \equiv 1 \pmod p$.

## Aplicaciones

En resumen, si $|G|=p^k·m$ con $p$ primo que no divide a $m$:
1. Hay subgrupos de orden $p^k$.
2. Todos ellos son conjugados entre sí. En particular, son isomorfos, porque la conjugación $c_g$ es un isomorfismo de cada uno en el otro.
3. Su cantidad $n_p$ es $[G:N_G(P)]$, divide a $m$ y deja resto $1$ al dividirla por $p$.

La tercera parte es la que más se usa en la práctica, porque deja a $n_p$ en una lista corta de posibilidades que solo depende de $|G|$. Cuando esa lista es $\{1\}$, el subgrupo de Sylow es normal sin necesidad de conocer el grupo.

**Los subgrupos de Sylow de $S_4$.** Como $|S_4|=24=2^3·3$, el tercer teorema dice que $n_3$ divide a $8$ y $n_3 \equiv 1 \pmod 3$, así que $n_3 \in \{1,4\}$, y que $n_2$ divide a $3$ y es impar, así que $n_2 \in \{1,3\}$. Los subgrupos de orden $3$ están generados por $3$-ciclos. Hay ocho $3$-ciclos y cada subgrupo de orden $3$ contiene dos, así que $n_3=4$. Los $2$-subgrupos de Sylow tienen orden $8$. Uno de ellos es el grupo de simetrías de un cuadrado con los vértices $1,2,3,4$ en ese orden:

$$
\{\mathrm{id},\ (1\,2\,3\,4),\ (1\,3)(2\,4),\ (1\,4\,3\,2),\ (1\,3),\ (2\,4),\ (1\,2)(3\,4),\ (1\,4)(2\,3)\},
$$

que es una copia de $D_4$: tres rotaciones, dos reflexiones por las diagonales y dos por los ejes que pasan por la mitad de los lados. Poniendo los números en el cuadrado en otro orden se obtienen otras copias. Según cuál número quede opuesto al $1$, hay tres copias, que son distintas porque contienen $4$-ciclos distintos, como $(1\,2\,3\,4)$ y $(1\,3\,2\,4)$. Como $n_2 \in \{1,3\}$ y ya hay tres, $n_2=3$.

**Los subgrupos de Sylow de $A_4$.** Como $|A_4|=4·3$, el tercer teorema dice que $n_3$ divide a $4$ y $n_3 \equiv 1 \pmod 3$, así que $n_3 \in \{1,4\}$, y que $n_2$ divide a $3$ y es impar, así que $n_2 \in \{1,3\}$. Los subgrupos $\langle(123)\rangle$, $\langle(124)\rangle$, $\langle(134)\rangle$ y $\langle(234)\rangle$ son distintos y tienen orden $3$, así que $n_3=4$. Por otro lado, un subgrupo de orden $4$ solo puede tener elementos de orden $1$, $2$ o $4$. En $A_4$ no hay elementos de orden $4$, y los de orden $2$ son los tres productos de dos transposiciones disjuntas. Luego todo subgrupo de orden $4$ está contenido en $V=\{\mathrm{id},(12)(34),(13)(24),(14)(23)\}$, que tiene $4$ elementos, así que es $V$. Por lo tanto $n_2=1$, y $V \trianglelefteq A_4$.

![[sylow-subgrupos-a4.svg|Diagrama de subgrupos de A4: arriba A4, abajo la identidad; a la izquierda V en naranjo sobre tres subgrupos azules de orden 2, y a la derecha cuatro subgrupos verdes de orden 3|680]]

*Los subgrupos de $A_4$ ordenados por inclusión. $V$, en naranjo, es el único $2$-subgrupo de Sylow, y los cuatro subgrupos verdes son los $3$-subgrupos de Sylow, uno por cada vértice del tetraedro. No hay ningún subgrupo entre los de orden $3$ y $A_4$, lo que vuelve a mostrar que $A_4$ no tiene subgrupos de orden $6$.*

Para la siguiente aplicación necesitamos un lema sobre subgrupos normales que solo comparten el neutro.

>[!general] Subgrupos normales disjuntos conmutan
>>[!teorema] Teorema
>> Sean $H,K \trianglelefteq G$ con $H \cap K=\{e\}$. Luego $h·k=k·h$ para todo $h \in H$ y $k \in K$.
>
>>[!demostracion] Demostración
>> Sean $h \in H$ y $k \in K$, y sea $c=h·k·h^{-1}·k^{-1}$. Como $K$ es normal, $h·k·h^{-1} \in K$, y por clausura, $c=(h·k·h^{-1})·k^{-1} \in K$. Como $H$ es normal, $k·h^{-1}·k^{-1} \in H$, y por clausura, $c=h·(k·h^{-1}·k^{-1}) \in H$. Luego $c \in H \cap K=\{e\}$, así que $h·k·h^{-1}·k^{-1}=e$. Multiplicando por $k·h$ a la derecha, por lo tanto $h·k=k·h$.

>[!general] Los grupos de orden 15 son cíclicos
>>[!teorema] Teorema
>> Si $|G|=15$, entonces $G \cong \mathbb{Z}_{15}$.
>
>>[!demostracion] Demostración
>> Como $15=3·5$, por el **tercer teorema de Sylow**, $n_3$ divide a $5$ y $n_3 \equiv 1 \pmod 3$, así que $n_3=1$, porque $5 \not\equiv 1 \pmod 3$. Del mismo modo, $n_5$ divide a $3$ y $n_5 \equiv 1 \pmod 5$, así que $n_5=1$. Sean $P$ y $Q$ el $3$-subgrupo y el $5$-subgrupo de Sylow. Como **un subgrupo de Sylow es normal si y solo si es el único**, $P,Q \trianglelefteq G$. Por el **teorema de Lagrange**, el orden de $P \cap Q$ divide a $3$ y a $5$, así que $P \cap Q=\{e\}$.
>>
>> Sea $\varphi: P \times Q \to G$ definida por $\varphi(x,y)=x·y$. Como **los subgrupos normales disjuntos conmutan**, $\varphi((x,y)·(x',y'))=x·x'·y·y'=x·y·x'·y'=\varphi(x,y)·\varphi(x',y')$, así que $\varphi$ es un homomorfismo. Si $x·y=e$, entonces $x=y^{-1} \in P \cap Q$, así que $x=y=e$, y por **inyectividad y núcleo**, $\varphi$ es inyectivo. Como $|P \times Q|=15=|G|$, $\varphi$ también es sobreyectivo, y $G \cong P \times Q$.
>>
>> Por **grupos de orden primo**, $P \cong \mathbb{Z}_3$ y $Q \cong \mathbb{Z}_5$, así que $G \cong \mathbb{Z}_3 \times \mathbb{Z}_5$. Como $\mathrm{mcd}(3,5)=1$, por el **producto de grupos cíclicos** de [[Producto directo de grupos]], por lo tanto $G \cong \mathbb{Z}_{15}$.

Es decir, salvo isomorfismo, hay un solo grupo de orden $15$. El mismo argumento funciona para cualquier orden $p·q$ con $p<q$ primos y $q \not\equiv 1 \pmod p$, como $33=3·11$ o $35=5·7$. En [[Grupos simples]] usaremos estas mismas cuentas para descartar que un grupo de cierto orden sea simple, y en [[Grupos de orden pequeño]] haremos la lista de todos los grupos de orden hasta $10$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que todo grupo de orden $20$ tiene un subgrupo normal de orden $5$.
>>[!demostracion]- Solución
>> Como $20=2^2·5$, por el **tercer teorema de Sylow**, $n_5$ divide a $4$ y $n_5 \equiv 1 \pmod 5$. Los divisores de $4$ son $1$, $2$ y $4$, y de ellos solo $1$ es congruente con $1$ módulo $5$. Luego $n_5=1$, y como **un subgrupo de Sylow es normal si y solo si es el único**, el $5$-subgrupo de Sylow, que tiene orden $5$, es normal.

>[!ejercicio] Ejercicio
> Sea $G$ un grupo de orden $12$. Demuestra que $n_3=1$ o $n_2=1$, es decir, que $G$ tiene un subgrupo de Sylow normal.
>>[!demostracion]- Solución
>> Por el **tercer teorema de Sylow**, $n_3 \in \{1,4\}$. Si $n_3=1$, terminamos. Supongamos que $n_3=4$. Dos $3$-subgrupos de Sylow distintos tienen orden $3$, así que, por el **teorema de Lagrange**, su intersección tiene orden $1$ o $3$, y como son distintos, es $\{e\}$. Cada uno tiene $2$ elementos de orden $3$, y por lo anterior no los comparte con otro. Luego $G$ tiene $4·2=8$ elementos de orden $3$. Quedan $12-8=4$ elementos que no tienen orden $3$. Un $2$-subgrupo de Sylow tiene $4$ elementos y ninguno tiene orden $3$, porque sus órdenes dividen a $4$. Luego todo $2$-subgrupo de Sylow está formado exactamente por esos $4$ elementos, así que hay uno solo y $n_2=1$.

>[!ejercicio] Ejercicio
> Encuentra los $3$-subgrupos de Sylow de $S_3$ y sus $2$-subgrupos de Sylow, y verifica el tercer teorema de Sylow.
>>[!demostracion]- Solución
>> Como $|S_3|=6=2·3$, los $3$-subgrupos de Sylow tienen orden $3$ y los $2$-subgrupos de Sylow tienen orden $2$. Los únicos elementos de orden $3$ son $(123)$ y $(132)$, que generan el mismo subgrupo $A_3=\{\mathrm{id},(123),(132)\}$, así que $n_3=1$, que divide a $2$ y es congruente con $1$ módulo $3$. Los subgrupos de orden $2$ son $\langle(12)\rangle$, $\langle(13)\rangle$ y $\langle(23)\rangle$, así que $n_2=3$, que divide a $3$ y es impar. Como $n_3=1$, $A_3 \trianglelefteq S_3$, lo que ya sabíamos porque tiene índice $2$. Como $n_2=3$, ningún $2$-subgrupo de Sylow es normal.
