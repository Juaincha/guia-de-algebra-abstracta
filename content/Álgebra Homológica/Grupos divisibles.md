---
description: "Los grupos abelianos divisibles, como Q, Q/Z y el grupo de Prüfer, que sobre los enteros son los inyectivos; sus cocientes, y la demostración de que todo grupo abeliano vive dentro de un grupo divisible."
---
Un grupo abeliano $D$ es **divisible** si para todo $x \in D$ y todo entero $n \geq 1$ existe $y \in D$ con $ny=x$: en $D$ siempre se puede "dividir por $n$", aunque el resultado no tiene por qué ser único. En [[Módulos inyectivos]] vimos que, sobre $\mathbb{Z}$, divisible es lo mismo que inyectivo. Este artículo estudia los ejemplos, que tienen una forma muy concreta.

## Ejemplos

- **$\mathbb{Q}$ es divisible.** Dado $x$ y $n$, basta tomar $y=\frac{x}{n}$. Lo mismo vale para $\mathbb{R}$ y para todo espacio vectorial sobre $\mathbb{Q}$.
- **$\mathbb{Z}$ no es divisible.** No hay ningún entero $y$ con $2y=1$.
- **Ningún grupo finito distinto de $0$ es divisible.** Si $|G|=n$, entonces $ny=0$ para todo $y$, por el [[Clases laterales y teorema de Lagrange|teorema de Lagrange]], y un $x \neq 0$ no es $n$ veces nada.

El ejemplo más importante es $\mathbb{Q}/\mathbb{Z}$, el grupo de los racionales donde dos números son iguales si difieren en un entero. Cada clase tiene un único representante en $[0,1)$, y sumar es sumar y quitar la parte entera, así que se puede dibujar como un círculo, como un reloj en el que una vuelta completa vale $1$.

![[homologica-q-sobre-z.svg|Dos círculos. El de la izquierda, Q sobre Z, tiene el 0 a la derecha y puntos de colores en un medio, en los tercios, en los cuartos y en los sextos. El de la derecha, Z de 2 infinito, tiene el 0 a la derecha y puntos en un medio, en los cuartos, en los octavos y en los dieciseisavos|520]]

*A la izquierda, algunos elementos de $\mathbb{Q}/\mathbb{Z}$: los de orden $2$ en turquesa, $3$ en naranja, $4$ en azul y $6$ en gris. A la derecha, los elementos de orden $2$, $4$, $8$ y $16$ del grupo de Prüfer, cuyos órdenes son todos potencias de $2$.*

En $\mathbb{Q}/\mathbb{Z}$ todo elemento tiene orden finito: la clase de $\frac{a}{n}$ cumple $n·\frac{a}{n}=a \equiv 0$. Y para cada $n$, los elementos con $ny=0$ son las clases de $0,\frac{1}{n},\dots,\frac{n-1}{n}$, que forman una copia de $\mathbb{Z}_n$. Así, $\mathbb{Q}/\mathbb{Z}$ contiene una copia de cada grupo cíclico finito.

>[!general] Los cocientes de divisibles son divisibles
>>[!teorema] Teorema
>> Si $D$ es divisible y $K$ es un subgrupo de $D$, entonces $D/K$ es divisible.
>
>>[!demostracion] Demostración
>> Sea $x+K \in D/K$ y $n \geq 1$. Como $D$ es divisible, existe $y \in D$ con $ny=x$, y entonces $n(y+K)=ny+K=x+K$.

En particular $\mathbb{Q}/\mathbb{Z}$ es divisible, por ser un cociente de $\mathbb{Q}$. Eso también se ve en el círculo: dividir un punto por $n$ es tomar un punto que, dando $n$ pasos de su tamaño, llega al original, y siempre hay $n$ opciones.

**El grupo de Prüfer.** Sea $p$ un primo, y sea $\mathbb{Z}(p^\infty)$ el subgrupo de $\mathbb{Q}/\mathbb{Z}$ formado por las clases de las fracciones $\frac{a}{p^k}$, con $a \in \mathbb{Z}$ y $k \geq 0$. Es divisible, aunque no basta con que $\mathbb{Q}/\mathbb{Z}$ lo sea: hay que encontrar la "división" dentro de $\mathbb{Z}(p^\infty)$. Sea $x$ la clase de $\frac{a}{p^k}$.
- **Dividir por $p$.** La clase de $\frac{a}{p^{k+1}}$ está en $\mathbb{Z}(p^\infty)$ y $p·\frac{a}{p^{k+1}}=\frac{a}{p^k}$.
- **Dividir por un $m$ coprimo con $p$.** Como $\mathrm{mcd}(m,p^k)=1$, hay un entero $u$ con $mu \equiv 1 \pmod{p^k}$, digamos $mu=1+tp^k$. Sea $y$ la clase de $\frac{ua}{p^k}$. Entonces $my$ es la clase de $\frac{mua}{p^k}=\frac{a}{p^k}+ta$, y como $ta$ es entero, $my=x$.
- **Dividir por cualquier $n$.** Se escribe $n=p^jm$ con $m$ coprimo con $p$, y se divide $j$ veces por $p$ y una vez por $m$.

Por ejemplo, con $p=2$, para dividir la clase de $\frac{1}{4}$ por $3$ se toma $u=3$, porque $3·3=9 \equiv 1 \pmod 4$, y la clase de $\frac{3}{4}$ cumple $3·\frac{3}{4}=\frac{9}{4}=\frac{1}{4}+2$. Sus subgrupos son muy simples: los elementos con $p^ky=0$ forman una copia de $\mathbb{Z}_{p^k}$, y estas copias están una dentro de la otra, $\mathbb{Z}_p \subseteq \mathbb{Z}_{p^2} \subseteq \mathbb{Z}_{p^3} \subseteq \cdots$.

Un teorema que no demostramos aquí dice que todo grupo divisible es una suma directa de copias de $\mathbb{Q}$ y de grupos de Prüfer $\mathbb{Z}(p^\infty)$, del mismo modo que el teorema de [[Grupos abelianos finitamente generados]] describe los grupos finitamente generados con copias de $\mathbb{Z}$ y de $\mathbb{Z}_{p^k}$.

## Todo grupo vive dentro de un divisible

Para los proyectivos, todo módulo es un cociente de un libre, que es proyectivo. Para los inyectivos vale la versión con las flechas al revés: todo módulo está dentro de uno inyectivo. Sobre $\mathbb{Z}$ la demostración es corta.

>[!general] Inmersión en un grupo divisible
>>[!teorema] Teorema
>> Todo grupo abeliano $G$ es isomorfo a un subgrupo de un grupo divisible, y por lo tanto de un grupo inyectivo.
>
>>[!demostracion] Demostración
>> Sea $F$ el grupo abeliano libre con una base $\{e_g\}$ indexada por los elementos de $G$. El homomorfismo $F \to G$ que manda $e_g$ en $g$ es sobreyectivo, así que $G \cong F/K$ para algún subgrupo $K$. Ahora sea $V$ el espacio vectorial sobre $\mathbb{Q}$ con base $\{e_g\}$, formado por las combinaciones finitas con coeficientes racionales. Entonces $F \subseteq V$, porque las combinaciones enteras también son racionales, y $V$ es divisible, porque dividir $v$ por $n$ es multiplicarlo por el escalar $\frac{1}{n}$. Como $K \subseteq F \subseteq V$, la función $F/K \to V/K$, $x+K \mapsto x+K$, es un homomorfismo, y es inyectiva: si $x \in F$ cumple $x+K=0$ en $V/K$, entonces $x \in K$, así que $x+K=0$ en $F/K$. Luego
>> $$
>> G \cong F/K \subseteq V/K,
>> $$
>> y $V/K$ es divisible por ser un cociente de un divisible.

Juntando con el segundo ejercicio de [[Módulos inyectivos]]: como todo grupo $G$ vive dentro de un inyectivo $I$, hay una sucesión exacta $0 \to G \to I \to I/G \to 0$, y como $I/G$ también es divisible, se puede seguir. Así se construyen las **resoluciones inyectivas**, que son la versión con las flechas al revés de las [[Resoluciones proyectivas]], y con ellas también se puede calcular $\mathrm{Ext}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que la división en $\mathbb{Q}/\mathbb{Z}$ no es única: encuentra todos los $y$ con $3y=\frac{1}{2}$.
>>[!demostracion]- Solución
>> Si $3y \equiv \frac{1}{2} \pmod 1$, entonces $3y=\frac{1}{2}+k$ con $k$ entero, así que $y=\frac{1}{6}+\frac{k}{3}$. Módulo $1$ hay tres opciones: $y=\frac{1}{6}$, $\frac{1}{2}$ y $\frac{5}{6}$. Comprobando, $3·\frac{5}{6}=\frac{5}{2} \equiv \frac{1}{2}$.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Q}$ no tiene subgrupos de índice finito distintos de $\mathbb{Q}$.
>>[!demostracion]- Solución
>> Si $H$ es un subgrupo con $[\mathbb{Q}:H]=n$ finito, entonces $\mathbb{Q}/H$ es un grupo finito de orden $n$, y es divisible por ser cociente de $\mathbb{Q}$. Pero el único grupo finito divisible es $0$, así que $\mathbb{Q}/H=0$ y $H=\mathbb{Q}$.

>[!ejercicio] Ejercicio
> Encuentra un grupo divisible que contenga una copia de $\mathbb{Z}_6$ y uno que contenga una copia de $\mathbb{Z}$.
>>[!demostracion]- Solución
>> Las clases de $0,\frac{1}{6},\dots,\frac{5}{6}$ en $\mathbb{Q}/\mathbb{Z}$ forman una copia de $\mathbb{Z}_6$. Y $\mathbb{Z} \subseteq \mathbb{Q}$, que es divisible.
