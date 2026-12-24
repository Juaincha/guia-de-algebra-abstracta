---
description: Las acciones de grupo, que formalizan la idea de un grupo moviendo los elementos de un conjunto, con las órbitas, los estabilizadores y el teorema órbita-estabilizador.
---
Los primeros grupos que vimos, como [[Grupo diedral|el grupo diedral]] y [[Grupo simétrico|el grupo simétrico]], aparecieron moviendo cosas: los vértices de un polígono o los elementos de un conjunto. Una acción de grupo es la definición general de esa idea. Sirve para estudiar un conjunto usando un grupo, y también al revés, para estudiar un grupo viendo cómo mueve un conjunto. En todo el artículo, $(G,·)$ es un grupo con neutro $e$ y $X$ es un conjunto no vacío.

## Acciones de grupo

>[!definicion] Definición
> Una **acción** de $G$ sobre $X$ es una función $G \times X \to X$, que escribimos $(g,x) \mapsto g \star x$, tal que:
> 1. Para todo $x \in X$, $e \star x=x$.
> 2. Para todo $a,b \in G$ y $x \in X$, $(a·b) \star x=a \star (b \star x)$.
>
> Decimos entonces que $G$ **actúa** sobre $X$.

La primera condición dice que el neutro no mueve nada, y la segunda, que mover con $b$ y después con $a$ es lo mismo que mover con $a·b$, igual que en la composición de simetrías.

**Ejemplos.**
- $S_n$ actúa sobre $\{1,2,\dots,n\}$ con $\sigma \star i=\sigma(i)$. La primera condición se cumple porque $\mathrm{id}(i)=i$, y la segunda porque $(\tau \circ \sigma)(i)=\tau(\sigma(i))$.
- $D_n$ actúa sobre los vértices del $n$-gono: $g \star x$ es el vértice al que la simetría $g$ lleva al vértice $x$. También actúa sobre los lados del polígono, sobre sus diagonales o sobre los puntos del plano.
- Todo grupo actúa sobre sí mismo **por la izquierda**, con $X=G$ y $a \star x=a·x$. Las dos condiciones son $e·x=x$ y la asociatividad.
- Todo grupo actúa sobre sí mismo **por conjugación**, con $X=G$ y $a \star x=a·x·a^{-1}$. Se cumple que $e·x·e^{-1}=x$ y que $(a·b)·x·(a·b)^{-1}=a·(b·x·b^{-1})·a^{-1}$, porque $(a·b)^{-1}=b^{-1}·a^{-1}$.

No toda fórmula razonable es una acción. Si definimos $a \star x=x·a$, multiplicando por la derecha, la primera condición se cumple, pero la segunda pide que $(a·b) \star x=x·a·b$ sea igual a $a \star (b \star x)=a \star (x·b)=x·b·a$, y en un grupo que no es abeliano esto puede fallar. Por ejemplo, en $D_3$, con $a=r$, $b=s$ y $x=e$, el primer lado es $rs$ y el segundo es $sr=r^2s$. El problema es que, al multiplicar por la derecha, el último elemento en actuar queda a la derecha, al revés de lo que pide la segunda condición. Se arregla con $a \star x=x·a^{-1}$, que sí es una acción, porque $(a·b) \star x=x·(a·b)^{-1}=x·b^{-1}·a^{-1}=a \star (x·b^{-1})=a \star (b \star x)$.

Una acción es lo mismo que un homomorfismo de $G$ en el grupo de permutaciones de $X$ que vimos en [[Teorema de Cayley]].

>[!general] Una acción es un homomorfismo a $S_X$
>>[!teorema] Teorema
>> Sea $\star$ una acción de $G$ sobre $X$. Para cada $a \in G$, sea $\rho_a: X \to X$ definida por $\rho_a(x)=a \star x$. Luego $\rho_a \in S_X$, y la función $\rho: G \to S_X$ definida por $\rho(a)=\rho_a$ es un homomorfismo.
>
>>[!demostracion] Demostración
>> Sean $a,b \in G$. Para todo $x \in X$, por la segunda condición, $\rho_{a·b}(x)=(a·b) \star x=a \star (b \star x)=\rho_a(\rho_b(x))$. Luego $\rho_{a·b}=\rho_a \circ \rho_b$. Por la primera condición, $\rho_e(x)=e \star x=x$, así que $\rho_e=\mathrm{id}$. Luego $\rho_{a^{-1}} \circ \rho_a=\rho_{a^{-1}·a}=\rho_e=\mathrm{id}$, y del mismo modo $\rho_a \circ \rho_{a^{-1}}=\mathrm{id}$. Así, $\rho_a$ tiene función inversa $\rho_{a^{-1}}$, por lo que es biyectiva y $\rho_a \in S_X$. Por lo tanto $\rho$ está bien definida, y como $\rho_{a·b}=\rho_a \circ \rho_b$, es un homomorfismo.

Por ejemplo, para la acción de $G$ sobre sí mismo por la izquierda, $\rho_a$ es la función $L_a(x)=a·x$, y $\rho$ es exactamente el homomorfismo $\lambda$ de la demostración del [[Teorema de Cayley]]. Allí vimos que es inyectivo porque $a \star e=a$, así que el teorema de Cayley dice que esta acción no pierde información sobre $G$.

## Órbitas y estabilizadores

>[!definicion] Definición
> Sea $\star$ una acción de $G$ sobre $X$ y sea $x \in X$.
> 1. La **órbita** de $x$ es el conjunto de los lugares a los que se puede mover $x$: $G \star x=\{g \star x \mid g \in G\}$.
> 2. El **estabilizador** de $x$ es el conjunto de elementos que no mueven a $x$: $G_x=\{g \in G \mid g \star x=x\}$.

La órbita es un subconjunto de $X$, mientras que el estabilizador es un subconjunto de $G$. Veamos primero que las órbitas dividen a $X$ en partes.

>[!general] Las órbitas forman una partición
>>[!teorema] Teorema
>> Sea $\sim$ la relación en $X$ definida por $x \sim y$ si existe $g \in G$ con $y=g \star x$. Luego $\sim$ es una relación de equivalencia, y la clase de equivalencia de $x$ es su órbita $G \star x$.
>
>>[!demostracion] Demostración
>> Sean $x,y,z \in X$.
>> 1. **Reflexiva**: $x=e \star x$, así que $x \sim x$.
>> 2. **Simétrica**: si $y=g \star x$, aplicando $g^{-1}$ a ambos lados, $g^{-1} \star y=g^{-1} \star (g \star x)=(g^{-1}·g) \star x=e \star x=x$. Luego $y \sim x$.
>> 3. **Transitiva**: si $y=g \star x$ y $z=h \star y$, entonces $z=h \star (g \star x)=(h·g) \star x$. Luego $x \sim z$.
>>
>> Por lo tanto $\sim$ es una relación de equivalencia. La clase de $x$ es el conjunto de los $y$ con $x \sim y$, es decir, de los $y=g \star x$ con $g \in G$, que es $G \star x$.

Como vimos en [[Particiones]], las clases de equivalencia forman una partición, así que cada elemento de $X$ está en exactamente una órbita.

>[!general] El estabilizador es un subgrupo
>>[!teorema] Teorema
>> Para todo $x \in X$, $G_x \leq G$.
>
>>[!demostracion] Demostración
>> Como $e \star x=x$, $e \in G_x$, así que $G_x$ no es vacío. Sean $a,b \in G_x$. Como $b \star x=x$, por la simetría del teorema anterior, $b^{-1} \star x=x$. Luego $(a·b^{-1}) \star x=a \star (b^{-1} \star x)=a \star x=x$, así que $a·b^{-1} \in G_x$. Por el **criterio en un paso** de [[Subgrupos]], $G_x \leq G$.

## El teorema órbita-estabilizador

En un cuadrado, ningún vértice es especial: las rotaciones llevan cualquier vértice a cualquier otro. Lo mismo pasa con los puntos medios de los lados. Las órbitas y los estabilizadores de estos puntos se pueden leer en la figura.

![[acciones-orbitas-cuadrado.svg|Un cuadrado apoyado en una esquina con los vértices A, B, C y D en turquesa, los puntos medios de los lados en naranjo y un eje vertical punteado que pasa por A y C|360]]

*$D_4$ actuando sobre el cuadrado. Los cuatro vértices turquesa forman una órbita, y los cuatro puntos medios naranjos forman otra. El único elemento distinto del neutro que deja fijo a $A$ es la reflexión $s_A$ por el eje punteado.*

En $D_4$, que tiene $8$ elementos, la órbita de $A$ son los $4$ vértices, y su estabilizador es $\{e,s_A\}$, con $2$ elementos. La órbita del punto medio de $AB$ son los $4$ puntos medios, y su estabilizador es $\{e,s_{AB}\}$, donde $s_{AB}$ es la reflexión por el eje que pasa por los puntos medios de $AB$ y de $CD$. La órbita del centro del cuadrado es solo el centro, y su estabilizador es todo $D_4$. En los tres casos se cumple que $8=4·2=4·2=1·8$. Esto no es casualidad.

>[!general] Teorema órbita-estabilizador
>>[!teorema] Teorema
>> Sea $\star$ una acción de $G$ sobre $X$ y sea $x \in X$. Luego la función $f$ que va de las clases laterales izquierdas de $G_x$ a la órbita $G \star x$, definida por $f(gG_x)=g \star x$, es una biyección. En particular, si $G$ es finito, $|G \star x|=[G:G_x]$ y $|G|=|G \star x|·|G_x|$.
>
>>[!demostracion] Demostración
>> Sean $g,h \in G$. Tenemos que:
>>
>> $$
>> g \star x=h \star x \iff g^{-1} \star (h \star x)=x \iff (g^{-1}·h) \star x=x \iff g^{-1}·h \in G_x,
>> $$
>> donde en la primera equivalencia se aplicó $g^{-1}$ a ambos lados en un sentido y $g$ en el otro. Por el teorema de que **las clases laterales son clases de equivalencia** de [[Clases laterales y teorema de Lagrange]], $g^{-1}·h \in G_x$ si y solo si $gG_x=hG_x$. Luego $g \star x=h \star x \iff gG_x=hG_x$.
>>
>> La dirección $\Leftarrow$ dice que $f$ está **bien definida**, porque $f(gG_x)$ no depende del representante. La dirección $\Rightarrow$ dice que $f$ es **inyectiva**. Además, todo elemento de $G \star x$ es de la forma $g \star x=f(gG_x)$, así que $f$ es **sobreyectiva**. Por lo tanto $f$ es una biyección.
>>
>> Si $G$ es finito, la cantidad de clases laterales de $G_x$ es igual a la cantidad de elementos de la órbita, es decir, $[G:G_x]=|G \star x|$. Por el **teorema de Lagrange**, $[G:G_x]=\frac{|G|}{|G_x|}$. Por lo tanto $|G|=|G \star x|·|G_x|$.

La demostración tiene la misma forma que la del [[Primer teorema de isomorfía]]: una equivalencia se usa en un sentido para ver que la función está bien definida y en el otro para ver que es inyectiva.

>[!general] El tamaño de una órbita divide al orden del grupo
>>[!teorema] Teorema
>> Si $G$ es finito, para todo $x \in X$, $|G \star x|$ divide a $|G|$.
>
>>[!demostracion] Demostración
>> Por el **teorema órbita-estabilizador**, $|G|=|G \star x|·|G_x|$, y $|G_x|$ es un entero positivo. Por lo tanto $|G \star x|$ divide a $|G|$.

## Contar simetrías

El teorema también sirve para contar cuántas simetrías tiene una figura sin tener que encontrarlas todas. Basta saber cuántos lugares puede ocupar un punto y cuántas simetrías lo dejan fijo.

**Las rotaciones del tetraedro.** Sea $G$ el grupo de rotaciones de un tetraedro regular, como el de la [[Teoría de Grupos/index|portada de la sección]], actuando sobre sus vértices. Girando, cualquier vértice se puede llevar a cualquier otro, así que la órbita de un vértice $v$ tiene $4$ elementos. Las rotaciones que dejan fijo a $v$ son las que giran en torno al eje que pasa por $v$ y el centro de la cara opuesta: las de $0°$, $120°$ y $240°$. Luego $|G_v|=3$ y $|G|=4·3=12$. Se obtiene lo mismo actuando sobre las $6$ aristas: el estabilizador de una arista tiene $2$ elementos, la rotación que no mueve nada y la de $180°$ en torno al eje que une su punto medio con el de la arista opuesta, y $12=6·2$. En [[Signo de una permutación y grupo alternante]] vimos que este grupo es $A_4$.

**Las rotaciones del cubo.** Sea $G$ el grupo de rotaciones de un cubo, actuando sobre sus $6$ caras. Toda cara se puede llevar a cualquier otra girando, así que la órbita de una cara tiene $6$ elementos. Las rotaciones que dejan fija una cara son los giros de $0°$, $90°$, $180°$ y $270°$ en torno al eje perpendicular a ella. Luego el cubo tiene $6·4=24$ rotaciones.

En [[Lema de Burnside]] usaremos el teorema para contar órbitas, como cuántos collares distintos se pueden armar. En [[Ecuación de clases y centro de un grupo]] estudiaremos en detalle la acción por conjugación, y en [[Teoremas de Sylow]] usaremos acciones para demostrar resultados sobre el grupo mismo.

## Ejercicios

>[!ejercicio] Ejercicio
> Considera la acción de $D_3$ sobre sí mismo por conjugación, $a \star x=a·x·a^{-1}$. Encuentra la órbita y el estabilizador de $r$ y de $s$, y verifica el teorema órbita-estabilizador.
>>[!demostracion]- Solución
>> Usaremos que $s·r^k·s=r^{-k}$, que vimos en [[Grupo diedral]], y que $r^3=s^2=e$. Para $r$: conjugar por una rotación no cambia a $r$, porque las rotaciones conmutan entre sí. Conjugar por una reflexión $r^ks$ da $r^ks·r·(r^ks)^{-1}=r^k·(s·r·s)·r^{-k}=r^k·r^{-1}·r^{-k}=r^{-1}=r^2$, usando que $(r^ks)^{-1}=s^{-1}·r^{-k}=s·r^{-k}$. Luego la órbita de $r$ es $\{r,r^2\}$ y su estabilizador es $\{e,r,r^2\}$, y $6=2·3$.
>>
>> Para $s$: conjugar por $r^k$ da $r^k·s·r^{-k}=r^k·r^k·s=r^{2k}s$, usando que $s·r^{-k}=r^k·s$. Con $k=0,1,2$ se obtiene $s$, $r^2s$ y $r^4s=rs$. Conjugar por una reflexión no da nada nuevo, porque conjugar por $r^ks$ es lo mismo que conjugar primero por $s$, que deja fijo a $s$, y luego por $r^k$. Luego la órbita de $s$ es $\{s,rs,r^2s\}$ y su estabilizador es $\{e,s\}$, y $6=3·2$.

>[!ejercicio] Ejercicio
> Sea $\star$ una acción de $G$ sobre $X$, y sean $x \in X$ y $g \in G$. Demuestra que $G_{g \star x}=g·G_x·g^{-1}$, es decir, que los estabilizadores de dos puntos de la misma órbita son conjugados.
>>[!demostracion]- Solución
>> Sea $y=g \star x$. Sea $h \in G_x$. Luego $(g·h·g^{-1}) \star y=g \star (h \star (g^{-1} \star (g \star x)))=g \star (h \star x)=g \star x=y$, así que $g·h·g^{-1} \in G_y$. Luego $g·G_x·g^{-1} \subseteq G_y$.
>>
>> Sea ahora $k \in G_y$. Como $x=g^{-1} \star y$, por el mismo argumento con $g^{-1}$ en vez de $g$ y los papeles de $x$ e $y$ intercambiados, $g^{-1}·k·g \in G_x$. Luego $k=g·(g^{-1}·k·g)·g^{-1} \in g·G_x·g^{-1}$, así que $G_y \subseteq g·G_x·g^{-1}$. Por lo tanto $G_{g \star x}=g·G_x·g^{-1}$.

>[!ejercicio] Ejercicio
> Sea $G$ un grupo finito que actúa sobre un conjunto $X$ con $|X|=7$, y supongamos que $|G|=15$. Demuestra que existe un $x \in X$ que ningún elemento de $G$ mueve.
>>[!demostracion]- Solución
>> Como **el tamaño de una órbita divide al orden del grupo**, cada órbita tiene $1$, $3$, $5$ o $15$ elementos. Como $|X|=7$, ninguna tiene $15$. Como **las órbitas forman una partición**, $7$ es la suma de los tamaños de las órbitas. Si ninguna órbita tuviera $1$ elemento, $7$ sería una suma de treses y cincos, pero $3$, $5$, $6$, $8$, $9$, $10$, $\dots$ nunca dan $7$: con solo treses se obtienen múltiplos de $3$, con un cinco se obtiene $5$ más un múltiplo de $3$, que no da $7$ porque $2$ no es múltiplo de $3$, y con dos o más cincos se pasa de $7$. Luego hay una órbita $\{x\}$ de un elemento. Por lo tanto $g \star x=x$ para todo $g \in G$.
