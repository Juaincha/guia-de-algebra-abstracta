---
description: "El grafo de Cayley de un grupo con un conjunto de generadores: un punto por elemento y una flecha por cada multiplicación por un generador, donde las relaciones son exactamente los caminos cerrados, con los ejemplos de D_4, Z^2 y el grupo libre."
---
Una [[Tablas de Cayley|tabla de Cayley]] muestra todos los productos de un grupo, pero con $8$ elementos ya tiene $64$ casillas. Si el grupo está generado por unos pocos elementos, alcanza con mostrar qué hace multiplicar por cada uno de ellos. Eso es un **grafo de Cayley**: un dibujo en el que las relaciones de una presentación se ven como caminos que se cierran.

## Definición

>[!definicion] Definición
> Sea $G$ un grupo y sea $S \subseteq G$ un conjunto de generadores. El **grafo de Cayley** de $G$ con respecto a $S$ tiene un punto por cada elemento de $G$, y una flecha de $g$ a $g·x$ por cada $g \in G$ y cada $x \in S$. Las flechas de cada generador se dibujan de un color distinto.

Recorrer una flecha de color $x$ en su sentido es multiplicar por $x$ a la derecha, y recorrerla en contra es multiplicar por $x^{-1}$. Cuando $x$ tiene orden $2$, ir y volver da lo mismo, así que esas flechas se dibujan como trazos sin punta.

![[presentaciones-cayley-d4.svg|Ocho círculos con los elementos de D4: un cuadrado exterior con e, r, r cuadrado y r al cubo unidos por flechas azules, un cuadrado interior con s, sr al cubo, sr cuadrado y sr, y trazos naranjos que unen cada elemento del exterior con uno del interior|330]]

*El grafo de Cayley de $D_4$ con $S=\{r,s\}$. Las flechas azules van de $g$ a $g·r$ y los trazos naranjos unen $g$ con $g·s$.*

En el cuadrado exterior, las flechas azules recorren $e \to r \to r^2 \to r^3 \to e$. En el interior, como $sr^k·r=sr^{k+1}$, recorren $s \to sr \to sr^2 \to sr^3 \to s$, pero en el sentido contrario al exterior, porque cada trazo naranjo une $r^k$ con $r^ks=sr^{-k}$. Por ejemplo, $r·s=sr^{-1}=sr^3$, así que el trazo naranjo que sale de $r$ llega a $sr^3$.

## Caminos y palabras

Un camino que parte de un punto $g$ se describe con una palabra: por cada tramo, se anota el color, con exponente $-1$ si el tramo se recorre en contra de la flecha. Por ejemplo, en $D_4$, el camino que parte de $e$, recorre dos flechas azules y luego un trazo naranjo se describe con $r^2s$, y termina en $r^2s=sr^2$.

>[!general] Las relaciones son los caminos cerrados
>>[!teorema] Teorema
>> Sea $w=x_1^{\epsilon_1}x_2^{\epsilon_2} \cdots x_k^{\epsilon_k}$ una palabra en los generadores, con $\epsilon_i=\pm1$. El camino que parte de $g$ y sigue $w$ termina en $g·w$, calculando $w$ en $G$. En particular, el camino se cierra, es decir, vuelve a $g$, si y solo si $w=e$ en $G$, y esto no depende del punto de partida $g$.
>
>>[!demostracion] Demostración
>> Después del primer tramo estamos en $g·x_1^{\epsilon_1}$, después del segundo en $g·x_1^{\epsilon_1}x_2^{\epsilon_2}$, y así hasta $g·w$. Luego el camino se cierra si y solo si $g·w=g$, y cancelando $g$ a la izquierda, si y solo si $w=e$.

Así, cada relación de una presentación es un ciclo que aparece **en todos los puntos** del grafo. En $D_4$, la relación $r^4=e$ es el cuadrado de flechas azules, $s^2=e$ es ir y volver por un trazo naranjo, y $srs=r^{-1}$, escrita como la palabra $srsr$, es un cuadrado que alterna trazos naranjos y flechas azules, como $e \to s \to sr \to r^3 \to e$.

![[presentaciones-cayley-z2.svg|Una cuadrícula de puntos con flechas azules hacia la derecha y flechas naranjas hacia arriba; un pequeño cuadrado verde parte de e, va a la derecha, sube, va a la izquierda y baja de vuelta a e|330]]

*Un trozo del grafo de Cayley de $\mathbb{Z}^2=\langle a,b \mid ab=ba \rangle$. Las flechas azules suman $a=(1,0)$ y las naranjas suman $b=(0,1)$. El cuadrado verde es la palabra $aba^{-1}b^{-1}$, que vale $e$.*

Para $\mathbb{Z}^2$, el grafo es una cuadrícula infinita, y la única relación, $aba^{-1}b^{-1}=e$, es cada cuadrado pequeño. Cualquier otro camino cerrado se puede rellenar con cuadrados pequeños, que es la forma visual de decir que toda palabra que vale $e$ es consecuencia de esa sola relación. En cambio, el grafo de Cayley del grupo libre $F_2$ con $S=\{a,b\}$ es el árbol de [[Grupos libres]]: no tiene ningún camino cerrado que no vuelva sobre sus pasos, porque en $F_2$ no hay relaciones.

## Lo que se lee en el grafo

- **Todos los puntos se ven iguales.** Desde cada punto sale exactamente una flecha de cada color y llega exactamente una de cada color: la que sale de $g$ va a $gx$, y la que llega viene de $gx^{-1}$. De hecho, multiplicar a la izquierda por cualquier $h$, la función $g \mapsto hg$, lleva el grafo en sí mismo respetando colores y sentidos, porque manda la flecha $g \to gx$ en la flecha $hg \to hgx$.
- **El grafo es conexo.** Como $S$ genera $G$, todo elemento es una palabra en los generadores, y esa palabra es un camino desde $e$ hasta él.
- **El orden de un generador.** Siguiendo solo las flechas de un color desde $e$ se vuelve a $e$ después de $\mathrm{ord}(x)$ pasos. En $D_4$, el ciclo azul tiene $4$ puntos y el naranjo tiene $2$.
- **Grupos abelianos.** Dos generadores $x$ e $y$ conmutan si y solo si la palabra $xyx^{-1}y^{-1}$ es un camino cerrado, es decir, si en todo punto se forma un cuadrado como el verde de $\mathbb{Z}^2$. En $D_4$, desde $e$, la palabra $rsr^{-1}s^{-1}$ termina en $r^2 \neq e$, así que $r$ y $s$ no conmutan.

## Ejercicios

>[!ejercicio] Ejercicio
> Describe el grafo de Cayley de $\mathbb{Z}_6$ con $S=\{1\}$ y con $S=\{2,3\}$.
>>[!demostracion]- Solución
>> Con $S=\{1\}$ es un hexágono de flechas $0 \to 1 \to 2 \to 3 \to 4 \to 5 \to 0$. Con $S=\{2,3\}$, las flechas de $2$ forman dos triángulos, $0 \to 2 \to 4 \to 0$ y $1 \to 3 \to 5 \to 1$, y como $3$ tiene orden $2$, sus trazos unen $0$ con $3$, $2$ con $5$ y $4$ con $1$. Se puede dibujar como un prisma: dos triángulos unidos por tres trazos. Es el mismo grupo con otro conjunto de generadores, y el dibujo cambia.

>[!ejercicio] Ejercicio
> En el grafo de Cayley de $D_4$, sigue desde $e$ la palabra $srs$ y comprueba que llegas a $r^3=r^{-1}$.
>>[!demostracion]- Solución
>> Desde $e$, el trazo naranjo lleva a $s$. De ahí la flecha azul lleva a $sr$. Por último, el trazo naranjo une $sr$ con $sr·s=s(rs)=s(sr^{-1})=r^{-1}=r^3$. En el dibujo, $sr$ es el círculo interior junto a $r^3$.

>[!ejercicio] Ejercicio
> Sea $G$ un grupo finito generado por $S$. Demuestra que el grafo de Cayley tiene exactamente $|G|·|S|$ flechas.
>>[!demostracion]- Solución
>> Por definición hay una flecha $g \to gx$ por cada par $(g,x)$ con $g \in G$ y $x \in S$, y pares distintos dan flechas distintas, porque la flecha recuerda su punto de partida $g$ y su color $x$. Luego hay $|G|·|S|$ flechas.
