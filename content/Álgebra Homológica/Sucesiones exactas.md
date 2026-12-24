---
description: "Las sucesiones exactas de módulos, donde la imagen de cada flecha es el núcleo de la siguiente, las sucesiones exactas cortas, que describen un módulo armado con un submódulo y un cociente, y el ejemplo de Z_4 y Z_2×Z_2, que tienen las mismas piezas sin ser isomorfos."
---
Cuando $N$ es un submódulo de $M$, el módulo $M$ queda "partido" en dos piezas: $N$ y el cociente $M/N$. En el lenguaje de los homomorfismos, esto es la inclusión $N \to M$, que es inyectiva, seguida de la proyección $M \to M/N$, que es sobreyectiva y cuyo núcleo es exactamente $N$. Las sucesiones exactas son la forma de escribir esta situación, y muchas otras parecidas, con flechas.

## Exactitud

>[!definicion] Definición
> Una sucesión de módulos y homomorfismos
> $$
> A \xrightarrow{\ f\ } B \xrightarrow{\ g\ } C
> $$
> es **exacta en $B$** si $\mathrm{Im}\,f=\ker g$. Una sucesión más larga $M_0 \to M_1 \to \cdots \to M_k$ es **exacta** si es exacta en cada módulo que tiene una flecha que llega y una que sale.

![[homologica-exactitud.svg|Tres óvalos A, B y C; flechas azules f llevan A a una región turquesa dentro de B rotulada imagen de f igual al núcleo de g, y flechas naranjas g llevan esa región al punto 0 de C|500]]

*La región turquesa es a la vez todo lo que llega desde $A$ y todo lo que $g$ manda a $0$.*

La igualdad $\mathrm{Im}\,f=\ker g$ tiene dos partes. La inclusión $\mathrm{Im}\,f \subseteq \ker g$ dice que $g \circ f=0$: lo que viene de $A$ se anula en $C$. La inclusión contraria, $\ker g \subseteq \mathrm{Im}\,f$, es la que tiene contenido: todo lo que se anula en $C$ viene de $A$.

El módulo $0$, con un solo elemento, aparece mucho en los extremos. Hay un único homomorfismo $0 \to B$, que tiene imagen $\{0\}$, y un único homomorfismo $C \to 0$, que tiene núcleo $C$. Con eso, dos casos sencillos ya dicen algo:
- $0 \to A \xrightarrow{f} B$ es exacta si y solo si $\ker f=\{0\}$, es decir, si $f$ es **inyectivo**.
- $B \xrightarrow{g} C \to 0$ es exacta si y solo si $\mathrm{Im}\,g=C$, es decir, si $g$ es **sobreyectivo**.

Juntando los dos, $0 \to A \xrightarrow{f} B \to 0$ es exacta si y solo si $f$ es un **isomorfismo**, y $0 \to A \to 0$ es exacta si y solo si $A=0$. Así, una frase como "$f$ es inyectivo y $g$ es sobreyectivo" se puede escribir como una sola sucesión exacta, y por eso este lenguaje se usa tanto: muchas condiciones distintas quedan como un solo tipo de enunciado.

**Un no-ejemplo.** La sucesión
$$
\mathbb{Z} \xrightarrow{\ \cdot 2\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}_4,
$$
con $\pi$ la reducción módulo $4$, **no** es exacta en el $\mathbb{Z}$ del medio. La imagen de la primera flecha es $2\mathbb{Z}$ y el núcleo de la segunda es $4\mathbb{Z}$. Una de las dos inclusiones se cumple, $4\mathbb{Z} \subseteq 2\mathbb{Z}$: todo lo que se anula en $\mathbb{Z}_4$ viene de la primera flecha. La otra falla: $2$ está en la imagen de multiplicar por $2$, y $\pi(2)=2 \neq 0$, así que ni siquiera se cumple $\pi \circ (\cdot 2)=0$. Para arreglarla hay que cambiar una de las dos flechas: con la reducción módulo $2$ en vez de módulo $4$, o con la multiplicación por $4$ en vez de por $2$, la sucesión sí es exacta.

## Sucesiones exactas cortas

>[!definicion] Definición
> Una **sucesión exacta corta** es una sucesión exacta de la forma
> $$
> 0 \to A \xrightarrow{\ f\ } B \xrightarrow{\ g\ } C \to 0.
> $$
> Es decir, $f$ es inyectivo, $g$ es sobreyectivo y $\mathrm{Im}\,f=\ker g$.

El ejemplo modelo es el del comienzo: si $N$ es un submódulo de $M$, la sucesión
$$
0 \to N \xrightarrow{\ \iota\ } M \xrightarrow{\ \pi\ } M/N \to 0,
$$
con la inclusión $\iota(n)=n$ y la proyección $\pi(m)=m+N$, es exacta corta, porque $\ker \pi=N=\mathrm{Im}\,\iota$. El teorema siguiente dice que toda sucesión exacta corta es esta, con otros nombres.

>[!general] Las piezas de una sucesión exacta corta
>>[!teorema] Teorema
>> Sea $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ exacta. Entonces $f(A)$ es un submódulo de $B$ isomorfo a $A$, y $B/f(A) \cong C$.
>
>>[!demostracion] Demostración
>> $f$ es inyectivo, así que es un isomorfismo de $A$ en su imagen $f(A)$, que es un submódulo por [[Homomorfismos de módulos]]. Por el **primer teorema de isomorfía para módulos**, como $g$ es sobreyectivo, $B/\ker g \cong C$, y $\ker g=f(A)$ por la exactitud.

Así, una sucesión exacta corta dice que $B$ tiene un submódulo que es una copia de $A$, y que al cocientar por él queda $C$. Se dice que $B$ es una **extensión** de $C$ por $A$.

## Ejemplos

**Los múltiplos de $n$.** Con $\mathbb{Z}$ como $\mathbb{Z}$-módulo y $n \geq 1$,
$$
0 \to \mathbb{Z} \xrightarrow{\ \cdot n\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}_n \to 0
$$
es exacta corta: multiplicar por $n$ es inyectivo, la reducción módulo $n$ es sobreyectiva, y su núcleo son los múltiplos de $n$, que son la imagen de multiplicar por $n$. Aquí $A$ y $B$ son el mismo módulo, aunque $f$ no es la identidad.

**Dos extensiones con las mismas piezas.** Las dos sucesiones
$$
0 \to \mathbb{Z}_2 \xrightarrow{\ 1 \mapsto 2\ } \mathbb{Z}_4 \xrightarrow{\ \text{mód } 2\ } \mathbb{Z}_2 \to 0, \qquad 0 \to \mathbb{Z}_2 \xrightarrow{\ 1 \mapsto (1,0)\ } \mathbb{Z}_2 \times \mathbb{Z}_2 \xrightarrow{\ (a,b) \mapsto b\ } \mathbb{Z}_2 \to 0
$$
son exactas cortas. En la primera, la imagen de $1 \mapsto 2$ es $\{0,2\}$, y esos son justo los elementos pares, que se anulan módulo $2$. En la segunda, la imagen es $\{(0,0),(1,0)\}$, que es el núcleo de la segunda coordenada.

![[homologica-z4-y-klein.svg|A la izquierda, los elementos 0, 1, 2 y 3 de Z4 en un ciclo de flechas, con 0 y 2 en turquesa; a la derecha, los elementos 00, 10, 01 y 11 de Z2 por Z2 en un cuadrado, con 00 y 10 en turquesa|460]]

*En los dos grupos, la copia de $\mathbb{Z}_2$ es la mitad turquesa, y el cociente por ella es $\mathbb{Z}_2$. Pero $\mathbb{Z}_4$ tiene un elemento de orden $4$, y $\mathbb{Z}_2 \times \mathbb{Z}_2$ no.*

Los extremos son iguales, y los módulos del medio no son isomorfos. Es decir, **las piezas no determinan el módulo**: saber que $B$ tiene un submódulo isomorfo a $A$ con cociente isomorfo a $C$ no dice quién es $B$. Clasificar todas las formas de armar $B$ con $A$ y $C$ se llama el **problema de la extensión**, y es una de las preguntas que motivan esta sección. En [[Sucesiones exactas que se parten]] vemos cuándo la respuesta es la más simple, $B \cong A \oplus C$.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $\varphi: M \to N$ un homomorfismo, y sea $\mathrm{coker}\,\varphi=N/\mathrm{Im}\,\varphi$, el **conúcleo** de $\varphi$. Demuestra que la sucesión
> $$
> 0 \to \ker \varphi \xrightarrow{\ \iota\ } M \xrightarrow{\ \varphi\ } N \xrightarrow{\ \pi\ } \mathrm{coker}\,\varphi \to 0
> $$
> es exacta, con $\iota$ la inclusión y $\pi$ la proyección.
>>[!demostracion]- Solución
>> En $\ker \varphi$: $\iota$ es inyectiva. En $M$: $\mathrm{Im}\,\iota=\ker \varphi$. En $N$: $\ker \pi=\mathrm{Im}\,\varphi$, por la definición del cociente. En $\mathrm{coker}\,\varphi$: $\pi$ es sobreyectiva.

>[!ejercicio] Ejercicio
> Sea $0 \to A \to B \to C \to 0$ una sucesión exacta corta de grupos abelianos finitos. Demuestra que $|B|=|A|·|C|$.
>>[!demostracion]- Solución
>> Por el teorema de las piezas, $B$ tiene un subgrupo $f(A)$ con $|A|$ elementos y $B/f(A) \cong C$. Por el [[Clases laterales y teorema de Lagrange|teorema de Lagrange]], $|B|=|f(A)|·|B/f(A)|=|A|·|C|$.

>[!ejercicio] Ejercicio
> Si $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ es exacta corta de espacios vectoriales de dimensión finita, demuestra que $\dim B=\dim A+\dim C$.
>>[!demostracion]- Solución
>> Es el teorema de la dimensión del álgebra lineal aplicado a $g$: $\dim B=\dim \ker g+\dim \mathrm{Im}\,g$. Por la exactitud, $\ker g=f(A)$, que tiene la misma dimensión que $A$ porque $f$ es inyectiva, y $\mathrm{Im}\,g=C$ porque $g$ es sobreyectiva.
