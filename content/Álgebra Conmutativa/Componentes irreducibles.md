---
description: "Los conjuntos algebraicos irreducibles, que son los que no se parten como unión de dos más pequeños, su correspondencia con los ideales primos, y por qué todo conjunto algebraico es una unión finita de irreducibles."
---
La cruz $V(xy)$ es la unión de dos rectas, y cada recta ya no se puede partir. Así como todo entero se factoriza en primos, todo conjunto algebraico se descompone en piezas que no se pueden partir, y del lado algebraico esas piezas corresponden a los ideales primos. En todo el artículo, $A=\mathbb{C}[x_1,\dots,x_n]$.

## Repaso

Un ideal propio $P$ es **primo** si $fg \in P$ implica $f \in P$ o $g \in P$, como en [[Ideales primos y maximales]]. Todo ideal primo es radical: si $f^k \in P$, aplicando la definición a $f·f^{k-1}$ varias veces, $f \in P$. Para conjuntos algebraicos $X$ e $Y$, $X \subseteq Y$ si y solo si $I(Y) \subseteq I(X)$, por **ideales radicales y conjuntos algebraicos**, de [[Teorema de los ceros de Hilbert]].

## Conjuntos irreducibles

>[!definicion] Definición
> Un conjunto algebraico $X \neq \emptyset$ es **irreducible** si no se puede escribir como $X=Y \cup Z$ con $Y$ y $Z$ algebraicos y distintos de $X$.

>[!general] Irreducibles y primos
>>[!teorema] Teorema
>> Un conjunto algebraico $X$ es irreducible si y solo si $I(X)$ es un ideal primo. En consecuencia, los conjuntos algebraicos irreducibles corresponden a los ideales primos de $A$.
>
>>[!demostracion] Demostración
>> $X \neq \emptyset$ si y solo si $I(X) \neq A$, porque $I(\emptyset)=A$ y si $X$ tiene un punto, $1 \notin I(X)$.
>>
>> _Si $X$ es irreducible._ Sea $fg \in I(X)$. Entonces $X=(X \cap V(f)) \cup (X \cap V(g))$, porque en cada punto de $X$ se anula $fg$, y por lo tanto $f$ o $g$. Ambos son algebraicos, así que uno de ellos es $X$; si es el primero, $X \subseteq V(f)$, y $f \in I(X)$.
>>
>> _Si $I(X)$ es primo._ Supongamos que $X=Y \cup Z$ con $Y,Z$ algebraicos distintos de $X$. Como $Y \subsetneq X$, se tiene $I(X) \subsetneq I(Y)$, así que hay $f \in I(Y)$ con $f \notin I(X)$; del mismo modo, hay $g \in I(Z) \setminus I(X)$. Pero $fg$ se anula en $Y$ y en $Z$, así que $fg \in I(X)$, lo que contradice que $I(X)$ sea primo.
>>
>> Como los primos son radicales, la correspondencia de **ideales radicales y conjuntos algebraicos** se restringe a una entre primos e irreducibles.

**Ejemplos.**
- Un punto es irreducible: $\mathfrak{m}_p$ es maximal, y por **todo ideal maximal es primo**, es primo.
- $\mathbb{C}^n=V(0)$ es irreducible, porque $\{0\}$ es primo en $A$, que es un dominio.
- La recta $V(x)$ en $\mathbb{C}^2$ es irreducible: $\mathbb{C}[x,y]/\langle x \rangle \cong \mathbb{C}[y]$, que es un dominio, así que $\langle x \rangle$ es primo por **ideales primos y dominios**.
- La cruz $V(xy)=V(x) \cup V(y)$ no es irreducible.

## La descomposición

>[!general] Descomposición en irreducibles
>>[!teorema] Teorema
>> Todo conjunto algebraico $X \neq \emptyset$ es una unión finita $X=X_1 \cup \cdots \cup X_r$ de conjuntos algebraicos irreducibles. Si se pide que ningún $X_i$ esté contenido en otro, los $X_i$ quedan determinados por $X$, y se llaman sus **componentes irreducibles**.
>
>>[!demostracion] Demostración
>> _Existencia._ Sea $\mathcal{F}$ el conjunto de los conjuntos algebraicos no vacíos que no son uniones finitas de irreducibles, y supongamos que no es vacío. Los ideales $I(Y)$ con $Y \in \mathcal{F}$ forman un conjunto no vacío de ideales de $A$, que es noetheriano, así que por los **elementos maximales**, de [[Anillos noetherianos]], hay un $Y \in \mathcal{F}$ con $I(Y)$ maximal entre ellos, es decir, $Y$ minimal en $\mathcal{F}$, porque las inclusiones se invierten. $Y$ no es irreducible, así que $Y=Y_1 \cup Y_2$ con $Y_i$ algebraicos distintos de $Y$, y por lo tanto $Y_i \subsetneq Y$. Por la minimalidad, los $Y_i$ no están en $\mathcal{F}$: son vacíos o uniones finitas de irreducibles, y no pueden ser ambos vacíos. Luego $Y$ también es una unión finita de irreducibles, una contradicción.
>>
>> _Unicidad._ Sean $X=X_1 \cup \cdots \cup X_r=X'_1 \cup \cdots \cup X'_s$ dos descomposiciones sin inclusiones entre sus piezas. Para cada $i$, $X_i=\bigcup_j(X_i \cap X'_j)$, y cada $X_i \cap X'_j$ es algebraico, por la parte 4 de las **propiedades de V e I**, de [[Conjuntos algebraicos]]. Escribiendo
>> $$
>> X_i=(X_i \cap X'_1) \cup \big((X_i \cap X'_2) \cup \cdots \cup (X_i \cap X'_s)\big),
>> $$
>> con ambos pedazos algebraicos, la irreducibilidad dice que uno de los dos es $X_i$. Si es el primero, $X_i=X_i \cap X'_1$; si es el segundo, se repite el argumento con una pieza menos. Así, $X_i=X_i \cap X'_j$ para algún $j$, es decir, $X_i \subseteq X'_j$. Del mismo modo, $X'_j \subseteq X_k$ para algún $k$, y como $X_i \subseteq X_k$, se tiene $i=k$ y $X_i=X'_j$. Así, cada pieza de una descomposición está en la otra, y viceversa.

Del lado algebraico, esto dice que todo ideal radical de $A$ es la intersección de una cantidad finita de ideales primos: $I(X)=I(X_1) \cap \cdots \cap I(X_r)$. La analogía con los enteros se ve en un ejemplo. El polinomio $x^2y$ se factoriza como $x·x·y$, igual que $12=2·2·3$. Su conjunto de ceros es $V(x^2y)=V(x) \cup V(y)$, la cruz, con dos componentes, una por cada factor irreducible distinto. La repetición de $x$ se pierde, porque $V$ no ve potencias: $I(V(x^2y))=\sqrt{\langle x^2y \rangle}=\langle xy \rangle=\langle x \rangle \cap \langle y \rangle$.

Las componentes de un conjunto no tienen por qué ser del mismo tamaño. En $\mathbb{C}^3$, el conjunto $V(xy,\ xz)$ es la unión del plano $V(x)$ y del eje $V(y,z)$, que lo atraviesa, como se ve en el segundo ejercicio. Ninguna de las dos piezas contiene a la otra, así que las dos son componentes, aunque una sea una superficie y la otra una curva.

![[conmutativa-plano-y-recta.svg|Un plano azul, rotulado V de x, que contiene los ejes y y z, atravesado en el origen por una recta naranja, el eje x, rotulada V de y z; la parte de la recta detrás del plano está punteada|440]]

*La parte real de $V(xy,\ xz)$: el plano $V(x)$, en azul, y la recta $V(y,z)$, en naranja, que lo corta en el origen. Son sus dos componentes irreducibles.*

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra las componentes irreducibles de $V(x^2-y^2)$ en $\mathbb{C}^2$.
>>[!demostracion]- Solución
>> $x^2-y^2=(x-y)(x+y)$, así que $V(x^2-y^2)=V(x-y) \cup V(x+y)$. Cada una es una recta, irreducible porque el cociente por $\langle x-y \rangle$ o por $\langle x+y \rangle$ es isomorfo a $\mathbb{C}[x]$, y ninguna contiene a la otra. Son las dos diagonales.

>[!ejercicio] Ejercicio
> Encuentra las componentes irreducibles de $V(xy,\ xz)$ en $\mathbb{C}^3$.
>>[!demostracion]- Solución
>> Un punto anula a $xy$ y a $xz$ si y solo si $x=0$, o bien $y=z=0$. Así, $V(xy,xz)=V(x) \cup V(y,z)$: el plano $x=0$ y el eje $x$. Ninguno contiene al otro, porque $(1,0,0)$ está en el eje y no en el plano, y $(0,1,0)$ está en el plano y no en el eje. Ambos son irreducibles, porque los cocientes son $\mathbb{C}[y,z]$ y $\mathbb{C}[x]$, que son dominios.

>[!ejercicio] Ejercicio
> Demuestra que si $f \in A$ es irreducible, entonces $V(f)$ es irreducible.
>>[!demostracion]- Solución
>> $A$ es un dominio de factorización única, porque se puede demostrar, con el lema de Gauss de [[Polinomios irreducibles]], que $R[x]$ lo es cuando $R$ lo es. En un dominio de factorización única, un irreducible genera un ideal primo, así que $\langle f \rangle$ es primo, y en particular radical. Por **ideales radicales y conjuntos algebraicos**, $I(V(f))=\sqrt{\langle f \rangle}=\langle f \rangle$, que es primo, y por **irreducibles y primos**, $V(f)$ es irreducible.
