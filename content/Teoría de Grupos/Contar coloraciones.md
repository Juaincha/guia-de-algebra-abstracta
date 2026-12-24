---
description: "Cómo contar coloraciones que se consideran iguales si una simetría lleva una en otra: una simetría deja fija una coloración cuando cada ciclo tiene un solo color, así que basta contar los ciclos de cada simetría. Los ejemplos son los collares de n cuentas y las caras del cubo."
---
En [[Lema de Burnside]] contamos collares calculando, para cada rotación, cuántas pinturas deja fijas. En todos los casos la cuenta fue la misma idea: una simetría deja fija una pintura cuando las posiciones que mezcla tienen el mismo color. En este artículo convertimos esa idea en una fórmula que solo depende de cómo se descompone cada simetría en ciclos, y la usamos para pintar las caras de un cubo. En todo el artículo, un grupo finito $G$ actúa sobre un conjunto finito $P$ de **posiciones**, como las cuentas de un collar o las caras de un cubo, y tenemos $k$ colores.

## Pintar con k colores

Una **coloración** es una función $c: P \to \{1,\dots,k\}$, y hay $k^{|P|}$. El grupo actúa sobre las coloraciones moviendo los colores junto con las posiciones: $(g \star c)(p)=c(g^{-1} \star p)$, es decir, $g \star c$ pone en $g \star p$ el color que $c$ ponía en $p$. Dos coloraciones son **equivalentes** si están en la misma órbita.

Por ejemplo, en un collar de $4$ cuentas, sea $r$ la rotación que lleva cada posición a la siguiente, $1 \mapsto 2 \mapsto 3 \mapsto 4 \mapsto 1$. La coloración $\mathrm{NBBB}$ tiene la cuenta negra en la posición $1$, y $r \star \mathrm{NBBB}$ la tiene en $r \star 1=2$: es $\mathrm{BNBB}$. Es decir, $g \star c$ es la coloración que se ve después de mover el objeto con $g$.

El $g^{-1}$ de la fórmula es lo que hace que esto sea una acción. Es claro que $e \star c=c$, y para $g,h \in G$ y $p \in P$,

$$
(g \star (h \star c))(p)=(h \star c)(g^{-1} \star p)=c\big(h^{-1} \star (g^{-1} \star p)\big)=c\big((gh)^{-1} \star p\big)=((gh) \star c)(p),
$$

usando que $(gh)^{-1}=h^{-1}g^{-1}$. Si en cambio se definiera $(g \star c)(p)=c(g \star p)$, la misma cuenta daría $c(h \star (g \star p))=((hg) \star c)(p)$, con $g$ y $h$ en el orden contrario, y en un grupo no abeliano, como el de las rotaciones del cubo, eso no es una acción.

Cada $g \in G$ es una permutación de $P$, y como en [[Grupo simétrico]], se escribe como un producto de ciclos disjuntos, contando los puntos fijos como ciclos de largo $1$. Sea $\mathrm{cic}(g)$ la cantidad de ciclos.

>[!general] Coloraciones fijas
>>[!teorema] Teorema
>> Una coloración $c$ queda fija por $g$ si y solo si $c$ es constante en cada ciclo de $g$. En particular, $g$ deja fijas exactamente $k^{\mathrm{cic}(g)}$ coloraciones.
>
>>[!demostracion] Demostración
>> $g \star c=c$ significa $c(g^{-1} \star p)=c(p)$ para todo $p$, o, cambiando $p$ por $g \star p$, $c(p)=c(g \star p)$. Así, $c$ tiene el mismo color en $p$, $g \star p$, $g^2 \star p$, etc., que son los puntos del ciclo de $p$. Recíprocamente, si $c$ es constante en cada ciclo, $c(g \star p)=c(p)$. Una coloración constante en cada ciclo se elige con un color por ciclo, de $k^{\mathrm{cic}(g)}$ maneras.

Juntando esto con el **lema de Burnside**:

>[!general] Cantidad de coloraciones
>>[!teorema] Teorema
>> La cantidad de coloraciones no equivalentes con $k$ colores es
>>
>> $$
>> \frac{1}{|G|}\sum_{g \in G}k^{\mathrm{cic}(g)}.
>> $$

La fórmula es un polinomio en $k$, que vale para todos los $k$ a la vez. Para usarla basta saber, para cada $s$, cuántos elementos de $G$ tienen $s$ ciclos.

## Collares de n cuentas

Las rotaciones de un collar de $n$ cuentas forman el grupo cíclico $\{e,r,\dots,r^{n-1}\}$. La rotación $r^j$ avanza $j$ posiciones. Por el **orden de una potencia** de [[Grupos cíclicos]], el orden de $r^j$ es $\frac{n}{\mathrm{mcd}(j,n)}$, así que cada ciclo de $r^j$ tiene ese largo, y hay $\mathrm{mcd}(j,n)$ ciclos. Para $n=6$ y $j=2$, los ciclos son $\{1,3,5\}$ y $\{2,4,6\}$, y $\mathrm{mcd}(2,6)=2$. La cantidad de collares es

$$
\frac{1}{n}\sum_{j=0}^{n-1}k^{\mathrm{mcd}(j,n)}.
$$

Para $n=p$ primo, todos los $j \neq 0$ tienen $\mathrm{mcd}(j,p)=1$, y la fórmula da $\frac{k^p+(p-1)k}{p}=\frac{k^p-k}{p}+k$. Como la cantidad de collares es un entero, $p$ divide a $k^p-k$: es el **pequeño teorema de Fermat**, obtenido contando collares.

## Las caras de un cubo

Pintemos las $6$ caras de un cubo, considerando iguales dos cubos que se obtienen uno de otro girando. En [[Acciones de grupo y teorema órbita-estabilizador]] vimos que el cubo tiene $24$ rotaciones. Se agrupan según su eje.

![[grupos-ejes-cubo.svg|Tres cubos dibujados en perspectiva. En el primero, un eje vertical atraviesa los centros de dos caras opuestas; en el segundo, un eje une dos vértices opuestos; en el tercero, un eje une los puntos medios de dos aristas opuestas. Debajo de cada uno, los ángulos de giro y la cantidad de rotaciones de ese tipo|560]]

*Los tres tipos de ejes de rotación del cubo: por los centros de dos caras, por dos vértices opuestos y por los puntos medios de dos aristas opuestas. Debajo de cada cubo, los ángulos de giro y la cuenta de rotaciones, ejes por giros en cada eje: $3 \times 3=9$, $4 \times 2=8$ y $6 \times 1=6$.*

| Rotación | Cantidad | Ciclos en las caras | $\mathrm{cic}(g)$ |
| --- | --- | --- | --- |
| Identidad | $1$ | seis ciclos de largo $1$ | $6$ |
| $90°$ o $270°$, eje por caras | $6$ | las dos caras del eje fijas y un ciclo de $4$ | $3$ |
| $180°$, eje por caras | $3$ | las dos del eje fijas y dos pares | $4$ |
| $120°$ o $240°$, eje por vértices | $8$ | dos ciclos de $3$ | $2$ |
| $180°$, eje por aristas | $6$ | tres pares | $3$ |

Las cantidades salen de contar ejes: hay $3$ ejes por caras opuestas, cada uno con dos giros de $90°$ o $270°$ y uno de $180°$; hay $4$ ejes por vértices opuestos, con dos giros cada uno; y hay $6$ ejes por aristas opuestas, con un giro cada uno. En total, $1+6+3+8+6=24$. En un giro de $120°$ en torno a un vértice, las tres caras que tocan ese vértice se mueven en ciclo, y lo mismo las tres del vértice opuesto.

Por la **cantidad de coloraciones**,

$$
\frac{k^6+3k^4+12k^3+8k^2}{24}.
$$

Con $k=2$ da $\frac{64+48+96+32}{24}=10$ cubos, y con $k=3$, $\frac{729+243+324+72}{24}=57$.

## Con una cantidad fija de cada color

A veces la pregunta pone condiciones: ¿cuántos cubos hay con $3$ caras rojas y $3$ azules? El lema de Burnside sigue sirviendo, con $X$ el conjunto de las $\binom{6}{3}=20$ coloraciones con exactamente tres caras rojas. Las rotaciones actúan sobre $X$, porque mover las caras no cambia cuántas son rojas. Una de ellas queda fija por $g$ si es constante en los ciclos, así que las caras rojas deben ser una unión de ciclos con $3$ caras en total.
- La identidad deja fijas las $20$.
- Un giro de $90°$ tiene ciclos de largos $1$, $1$ y $4$, y ninguna unión de ellos suma $3$: deja fijas $0$.
- Un giro de $180°$ por caras tiene ciclos $1,1,2,2$, y las uniones que suman $3$ son una cara del eje y un par: $2·2=4$.
- Un giro por vértices tiene ciclos $3,3$: hay $2$.
- Un giro por aristas tiene ciclos $2,2,2$: ninguna.

El total es $\frac{20+3·4+8·2}{24}=\frac{48}{24}=2$: las tres caras rojas se juntan en un vértice, o forman una "U" alrededor del cubo.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Cuántos collares de $5$ cuentas hay con $3$ colores, si solo se permite girar?
>>[!demostracion]- Solución
>> Como $5$ es primo, la fórmula da $\frac{3^5+4·3}{5}=\frac{243+12}{5}=51$.

>[!ejercicio] Ejercicio
> ¿De cuántas maneras se pueden pintar las $4$ casillas de un tablero de $2 \times 2$ con $k$ colores, si se consideran iguales dos tableros que se obtienen uno de otro girando el tablero?
>>[!demostracion]- Solución
>> Las casillas forman un ciclo de $4$, igual que las cuentas de un collar de $4$, así que la respuesta es la de los collares: $\frac{k^4+k^2+2k}{4}$. Para $k=2$ da $\frac{16+4+4}{4}=6$.

>[!ejercicio] Ejercicio
> ¿Cuántos cubos hay con $2$ caras rojas y $4$ azules?
>>[!demostracion]- Solución
>> Hay $\binom{6}{2}=15$ coloraciones. La identidad deja fijas $15$. Un giro de $90°$ (ciclos $1,1,4$): las rojas deben ser las dos caras del eje, $1$. Un giro de $180°$ por caras (ciclos $1,1,2,2$): las dos caras del eje o uno de los dos pares, $3$. Por vértices (ciclos $3,3$): $0$. Por aristas (ciclos $2,2,2$): uno de los tres pares, $3$. El total es $\frac{15+6·1+3·3+0+6·3}{24}=\frac{48}{24}=2$: las dos caras rojas son opuestas o vecinas.
