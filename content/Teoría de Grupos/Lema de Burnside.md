---
description: "El lema de Burnside, que cuenta órbitas promediando cuántos elementos deja fijos cada simetría: cuántos collares distintos hay si girar un collar no lo cambia, con y sin permitir darlo vuelta."
---
¿Cuántos collares distintos de $4$ cuentas se pueden armar con cuentas blancas y negras? Hay $2^4=16$ maneras de pintar las cuatro posiciones, pero dos pinturas que se obtienen una de otra girando el collar son el mismo collar. La pregunta es entonces cuántas **órbitas** tiene la acción de las rotaciones sobre las $16$ pinturas, en el sentido de [[Acciones de grupo y teorema órbita-estabilizador]]. En este artículo vemos una fórmula que responde este tipo de preguntas sin tener que listar las órbitas, solo contando cuántos elementos deja fijos cada simetría.

En todo el artículo, $G$ es un grupo finito que actúa sobre un conjunto finito $X$, con la notación $g \star x$, y escribimos $G \star x$ para la órbita de $x$ y $G_x$ para su estabilizador.

## Contar a mano

Numeremos las posiciones $1,2,3,4$ en círculo, y escribamos una pintura como una palabra, como $\mathrm{BBNN}$. Las rotaciones forman el grupo cíclico $\{e,r,r^2,r^3\}$, donde $r$ gira una posición. Agrupando las $16$ palabras en órbitas:
- $\mathrm{BBBB}$ y $\mathrm{NNNN}$, cada una sola.
- Una negra: $\mathrm{NBBB},\ \mathrm{BNBB},\ \mathrm{BBNB},\ \mathrm{BBBN}$.
- Una blanca: las cuatro de la forma $\mathrm{BNNN}$.
- Dos negras juntas: $\mathrm{NNBB},\ \mathrm{BNNB},\ \mathrm{BBNN},\ \mathrm{NBBN}$.
- Dos negras separadas: $\mathrm{NBNB}$ y $\mathrm{BNBN}$.

Hay $6$ collares. Las órbitas tienen tamaños distintos, $1$, $1$, $4$, $4$, $4$ y $2$, así que no basta dividir $16$ por $4$.

![[grupos-collares-4.svg|Seis collares circulares de cuatro cuentas cada uno, uno por órbita: todo blanco, todo negro, una negra, una blanca, dos negras juntas y dos negras opuestas; debajo de cada uno, el número de pinturas de su órbita: 1, 1, 4, 4, 4 y 2|560]]

*Los $6$ collares de $4$ cuentas con dos colores. Debajo de cada uno, cuántas de las $16$ pinturas lo representan.*

## El lema

La idea es contar de dos maneras los pares $(g,x)$ con $g \star x=x$. Para cada $g \in G$, sea

$$
\mathrm{Fix}(g)=\{x \in X \mid g \star x=x\},
$$

el conjunto de los elementos que $g$ deja fijos.

>[!general] Lema de Burnside
>>[!teorema] Teorema
>> La cantidad de órbitas de la acción es
>>
>> $$
>> \frac{1}{|G|}\sum_{g \in G}|\mathrm{Fix}(g)|.
>> $$
>
>>[!demostracion] Demostración
>> Sea $F=\{(g,x) \in G \times X \mid g \star x=x\}$. Contando primero por $g$, $|F|=\sum_{g}|\mathrm{Fix}(g)|$. Contando primero por $x$, para cada $x$ los $g$ con $g \star x=x$ forman el estabilizador $G_x$, así que $|F|=\sum_{x}|G_x|$. Por el **teorema órbita-estabilizador**, $|G_x|=\frac{|G|}{|G \star x|}$, y entonces
>>
>> $$
>> \sum_{g \in G}|\mathrm{Fix}(g)|=|G|\sum_{x \in X}\frac{1}{|G \star x|}.
>> $$
>>
>> En la última suma, cada órbita $O$ aparece una vez por cada uno de sus $|O|$ elementos, y cada vez aporta $\frac{1}{|O|}$, así que aporta $1$ en total. Luego la suma es la cantidad de órbitas, y basta dividir por $|G|$.

En palabras: la cantidad de órbitas es el **promedio**, sobre los elementos del grupo, de cuántos puntos deja fijos cada uno. Aunque el lema lleva el nombre de Burnside, ya lo conocían Cauchy y Frobenius.

## Los collares, otra vez

Contemos cuántas pinturas deja fijas cada rotación.
- $e$ no mueve nada: deja fijas las $16$.
- $r$ y $r^3$ mueven cada posición a la siguiente o a la anterior, así que una pintura fija tiene las cuatro cuentas del mismo color: hay $2$.
- $r^2$ intercambia las posiciones opuestas $1 \leftrightarrow 3$ y $2 \leftrightarrow 4$. Una pintura fija tiene la $1$ igual a la $3$ y la $2$ igual a la $4$: hay $2·2=4$.

Por el lema, hay $\frac{16+2+4+2}{4}=6$ collares, como al contar a mano.

En este ejemplo se puede ver la demostración completa. En la tabla siguiente hay una fila por cada rotación, una columna por cada pintura y un punto grande en cada par $(g,x)$ con $g \star x=x$, es decir, en cada elemento del conjunto $F$ de la demostración.

![[grupos-burnside-pares.svg|Una tabla con cuatro filas, e, r, r cuadrado y r al cubo, y dieciséis columnas encabezadas por los collares de cuatro cuentas, agrupadas en seis franjas de colores según su órbita; un punto negro grande marca cada par en que la rotación deja fija la pintura; a la derecha las sumas de las filas, 16, 2, 4 y 2, y abajo las de las columnas, que en cada franja suman 4|720]]

*Los pares $(g,x)$ con $g \star x=x$ para los collares de $4$ cuentas. Cada franja de color es una órbita: turquesa para las dos pinturas de un solo color, azul para una negra, verde para una blanca, naranjo para dos negras juntas y morado para dos negras separadas. A la derecha, la suma de cada fila es $|\mathrm{Fix}(g)|$; abajo, la de cada columna es $|G_x|$.*

Sumando por filas se obtiene $16+2+4+2=24$. Sumando por columnas, cada columna cuenta los elementos del estabilizador de su pintura, y aquí está lo importante: dentro de cada franja, las columnas suman exactamente $4=|G|$. Una órbita con muchas pinturas tiene estabilizadores chicos, y una con pocas los tiene grandes. La órbita azul tiene $4$ pinturas, cada una fija solo por $e$, y la morada tiene $2$, cada una fija por $e$ y por $r^2$. Eso es el **teorema órbita-estabilizador**: $|G \star x|·|G_x|=|G|$. Así, cada órbita aporta $|G|$ puntos a la tabla, la tabla tiene $|G|$ veces la cantidad de órbitas, $24=4·6$, y al dividir por $|G|$ queda la cantidad de órbitas.

Con $3$ colores, sin listar nada: $e$ deja fijas las $3^4=81$ pinturas, $r$ y $r^3$ dejan fijas $3$, y $r^2$ deja fijas $3^2=9$. Hay $\frac{81+3+9+3}{4}=24$ collares.

## Pulseras: se pueden dar vuelta

Una **pulsera** es un collar que además se puede dar vuelta, como si se mirara desde el otro lado. Ahora actúa el grupo diedral $D_4$ de [[Grupo diedral]], con las $4$ rotaciones y $4$ reflexiones del cuadrado. Para $3$ colores, las reflexiones son de dos tipos:
- Las $2$ que pasan por dos cuentas opuestas dejan fijas esas dos e intercambian las otras dos: una pintura fija se elige con $3$ colores para cada una de las dos cuentas fijas y uno para el par, $3^3=27$.
- Las $2$ que pasan por los puntos medios de dos lados intercambian las cuentas de a pares: $3^2=9$.

Por el lema, hay $\frac{81+3+9+3+27+27+9+9}{8}=\frac{168}{8}=21$ pulseras. Son menos que los $24$ collares porque algunos collares distintos son uno el reflejo del otro, como $\mathrm{BNGG}$ y $\mathrm{BGGN}$, con un tercer color $\mathrm{G}$: al dar vuelta, cuentan como una sola pulsera.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Cuántos collares de $6$ cuentas hay con $2$ colores, si solo se permite girar?
>>[!demostracion]- Solución
>> El grupo es $\{e,r,\dots,r^5\}$. $e$ deja fijas $2^6=64$. $r$ y $r^5$ dejan fijas $2$. $r^2$ y $r^4$ separan las posiciones en dos ciclos, $\{1,3,5\}$ y $\{2,4,6\}$, y dejan fijas $2^2=4$. $r^3$ las separa en tres pares opuestos y deja fijas $2^3=8$. El total es $\frac{64+2+4+8+4+2}{6}=\frac{84}{6}=14$.

>[!ejercicio] Ejercicio
> ¿De cuántas maneras se pueden pintar los vértices de un triángulo equilátero con $k$ colores, si dos pinturas que se obtienen una de otra por una simetría del triángulo se consideran iguales?
>>[!demostracion]- Solución
>> El grupo es $D_3$, con $6$ elementos. La identidad deja fijas $k^3$, las dos rotaciones dejan fijas $k$, y cada una de las tres reflexiones fija un vértice e intercambia los otros dos, así que deja fijas $k^2$. El total es $\frac{k^3+3k^2+2k}{6}$. Para $k=2$ da $\frac{8+12+4}{6}=4$: los tres vértices del mismo color, de dos maneras, o dos de un color y uno del otro, de dos maneras.

>[!ejercicio] Ejercicio
> Demuestra que si $G$ actúa sobre $X$ de modo que hay una sola órbita, entonces el promedio de $|\mathrm{Fix}(g)|$ es $1$. Usa esto para demostrar que, si $|X| \geq 2$, hay un $g \in G$ que no deja fijo ningún elemento.
>>[!demostracion]- Solución
>> Por el lema, el promedio es la cantidad de órbitas, que es $1$. La identidad deja fijos los $|X| \geq 2$ elementos, así que está por encima del promedio. Si ningún $g$ tuviera $|\mathrm{Fix}(g)|=0$, todos tendrían al menos $1$, y con la identidad por encima, el promedio sería mayor que $1$. Luego algún $g$ no deja nada fijo.
