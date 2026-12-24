---
description: "Las series de composición, que parten un grupo finito en una cadena de cocientes simples, y el teorema de Jordan-Hölder, que dice que esos cocientes no dependen de la serie elegida, como los factores primos de un número; con la relación con los grupos resolubles."
---
Todo entero mayor que $1$ se escribe como un producto de primos, y los primos que aparecen no dependen de cómo se haga la factorización: $12=2·6=2·2·3$ y $12=3·4=3·2·2$ llevan a los mismos factores. Los grupos finitos tienen una versión de esto. Los "primos" son los [[Grupos simples]], y las "factorizaciones" son cadenas de subgrupos en las que cada uno es normal en el anterior.

## Series de composición

>[!definicion] Definición
> Una **serie de composición** de un grupo finito $G$ es una cadena de subgrupos
> $$
> G=G_0 \trianglerighteq G_1 \trianglerighteq G_2 \trianglerighteq \cdots \trianglerighteq G_r=\{e\}
> $$
> en la que cada $G_{i+1}$ es normal en $G_i$ y cada cociente $G_i/G_{i+1}$ es simple. Esos cocientes son los **factores de composición**, y $r$ es el **largo** de la serie.

Cada $G_{i+1}$ solo tiene que ser normal en el anterior, $G_i$, no necesariamente en todo $G$. La condición de que el cociente sea simple dice que la cadena no se puede refinar: si hubiera un subgrupo $M$ normal en $G_i$ estrictamente entre $G_{i+1}$ y $G_i$, su imagen $M/G_{i+1}$ sería un subgrupo normal de $G_i/G_{i+1}$ distinto de los triviales.

>[!general] Existencia de series de composición
>>[!teorema] Teorema
>> Todo grupo finito tiene una serie de composición.
>
>>[!demostracion] Demostración
>> Por inducción sobre $|G|$. Si $G=\{e\}$, la cadena $G_0=\{e\}$ sirve, con largo $0$. Si no, entre los subgrupos normales propios de $G$, que incluyen a $\{e\}$, elegimos uno, $N$, de orden máximo. Entonces $G/N$ es simple. En efecto, si $\bar{M}$ es un subgrupo normal de $G/N$ distinto de los triviales, su preimagen $M=\{g \in G \mid gN \in \bar{M}\}$ por la proyección es un subgrupo normal de $G$, porque la preimagen de un subgrupo normal por un homomorfismo es normal, y está estrictamente entre $N$ y $G$. Eso contradice que $N$ tenga orden máximo. Como $|N|<|G|$, por inducción $N$ tiene una serie de composición, y poniendo $G$ delante se obtiene una para $G$.

**Ejemplos.**
- $\mathbb{Z}_{12} \trianglerighteq \langle 2 \rangle \trianglerighteq \langle 4 \rangle \trianglerighteq \{0\}$, con factores $\mathbb{Z}_2$, $\mathbb{Z}_2$ y $\mathbb{Z}_3$.
- $\mathbb{Z}_{12} \trianglerighteq \langle 3 \rangle \trianglerighteq \langle 6 \rangle \trianglerighteq \{0\}$, con factores $\mathbb{Z}_3$, $\mathbb{Z}_2$ y $\mathbb{Z}_2$.
- $S_4 \trianglerighteq A_4 \trianglerighteq V \trianglerighteq \langle(1\,2)(3\,4)\rangle \trianglerighteq \{e\}$, donde $V$ son la identidad y los tres pares de transposiciones, con factores $\mathbb{Z}_2$, $\mathbb{Z}_3$, $\mathbb{Z}_2$ y $\mathbb{Z}_2$.
- Para $n \geq 5$, $S_n \trianglerighteq A_n \trianglerighteq \{e\}$, con factores $\mathbb{Z}_2$ y $A_n$, que es simple por [[Grupos simples]].

![[estructura-jordan-holder-z12.svg|Dos columnas de subgrupos de Z12: a la izquierda Z12, el subgrupo generado por 2, el generado por 4 y el cero, con cocientes Z2, Z2 y Z3; a la derecha Z12, el generado por 3, el generado por 6 y el cero, con cocientes Z3, Z2 y Z2|420]]

*Las dos series de $\mathbb{Z}_{12}$ de los ejemplos. Los factores aparecen en otro orden, pero son los mismos.*

## El teorema de Jordan-Hölder

>[!definicion] Definición
> Dos series de composición de $G$ son **equivalentes** si tienen el mismo largo y sus factores son los mismos salvo el orden: existe una biyección entre los factores de una y los de la otra que manda cada factor en uno isomorfo.

>[!general] Teorema de Jordan-Hölder
>>[!teorema] Teorema
>> Dos series de composición cualesquiera de un grupo finito son equivalentes.
>
>>[!demostracion] Demostración
>> Por inducción sobre $|G|$. Si $|G|=1$, la única serie es la de largo $0$. Sean
>> $$
>> G \trianglerighteq G_1 \trianglerighteq \cdots \trianglerighteq \{e\}, \qquad G \trianglerighteq H_1 \trianglerighteq \cdots \trianglerighteq \{e\}
>> $$
>> dos series de composición. Si $G_1=H_1$, las dos series a partir de $G_1$ son series de composición de $G_1$, que es más chico que $G$, así que por inducción son equivalentes, y agregando el primer factor $G/G_1$ a ambas, también lo son las de $G$.
>>
>> Supongamos que $G_1 \neq H_1$. Como ambos son normales en $G$, el producto $G_1H_1$ es un subgrupo normal de $G$ que contiene a $G_1$. Su imagen en $G/G_1$ es un subgrupo normal, y como $G/G_1$ es simple, esa imagen es trivial o todo el cociente, así que $G_1H_1$ es $G_1$ o $G$. Si fuera $G_1$, tendríamos $H_1 \subseteq G_1$, y como $H_1 \neq G_1$, la contención sería estricta. Entonces $G_1/H_1$ sería un subgrupo normal de $G/H_1$ distinto del trivial, porque $H_1 \neq G_1$, y distinto de todo el cociente, porque $G_1 \neq G$. Eso contradice que $G/H_1$ es simple. Luego $G_1H_1=G$.
>>
>> Sea $K=G_1 \cap H_1$, que es normal en $G$. Por el [[Segundo y tercer teoremas de isomorfía|segundo teorema de isomorfía]],
>> $$
>> G_1/K \cong G_1H_1/H_1=G/H_1, \qquad H_1/K \cong G_1H_1/G_1=G/G_1,
>> $$
>> que son simples. Sea $K \trianglerighteq \cdots \trianglerighteq \{e\}$ una serie de composición de $K$. Entonces
>> $$
>> G_1 \trianglerighteq K \trianglerighteq \cdots \trianglerighteq \{e\} \quad \text{y} \quad G_1 \trianglerighteq G_2 \trianglerighteq \cdots \trianglerighteq \{e\}
>> $$
>> son dos series de composición de $G_1$, así que por inducción son equivalentes. Lo mismo pasa con $H_1$. Por lo tanto, la serie original que pasa por $G_1$ es equivalente a $G \trianglerighteq G_1 \trianglerighteq K \trianglerighteq \cdots$, con factores $G/G_1$, $G/H_1$ y los de $K$. La que pasa por $H_1$ es equivalente a $G \trianglerighteq H_1 \trianglerighteq K \trianglerighteq \cdots$, con factores $G/H_1$, $G/G_1$ y los de $K$. Son los mismos factores en otro orden.

![[grupos-jordan-holder-diamante.svg|Un rombo con G arriba, G1 a la izquierda, H1 a la derecha y K abajo, y una línea punteada de K a la identidad; los lados de G a G1 y de H1 a K son naranjas, y los de G a H1 y de G1 a K son azules; junto a los lados de abajo dice que G1 sobre K es isomorfo a G sobre H1, y que H1 sobre K es isomorfo a G sobre G1|460]]

*El paso central de la demostración. Los lados paralelos del rombo, del mismo color, tienen cocientes isomorfos: bajar por el lado naranjo de arriba da $G/G_1$, y por el de abajo, $H_1/K \cong G/G_1$; lo mismo con los azules. Bajando por la izquierda o por la derecha hasta $K$ se pasa por los mismos dos factores en distinto orden, y de $K$ hacia $\{e\}$ el camino es común.*

La idea de la demostración es que, cuando las dos series se separan en el primer paso, se pueden volver a juntar en $K=G_1 \cap H_1$. El **segundo teorema de isomorfía** dice que los lados opuestos del rombo dan el mismo cociente, así que los dos caminos de $G$ a $K$ tienen los mismos factores. De ahí hacia abajo se usa la misma serie de $K$, y la hipótesis de inducción se encarga de comparar cada serie original con el camino que pasa por $K$, dentro de $G_1$ y de $H_1$, que son más chicos que $G$.

Así, los factores de composición son un invariante del grupo: la "lista de primos" de $G$. Pero, como en [[Sucesiones exactas]], **los factores no determinan el grupo**: $\mathbb{Z}_6$ y $S_3$ tienen ambos los factores $\mathbb{Z}_2$ y $\mathbb{Z}_3$. Por eso el programa de clasificar los grupos finitos tiene dos partes: clasificar los grupos simples, que se terminó en el siglo XX, y entender cómo se pegan, que es mucho más difícil.

## Grupos resolubles

En [[Grupos resolubles]] definimos los grupos resolubles con cadenas de subgrupos cuyos cocientes son abelianos. Con las series de composición, la definición se vuelve muy concreta.

>[!general] Resolubles y factores de composición
>>[!teorema] Teorema
>> Un grupo finito es resoluble si y solo si todos sus factores de composición son cíclicos de orden primo.
>
>>[!demostracion] Demostración
>> Si todos los factores de una serie de composición son $\mathbb{Z}_p$, que son abelianos, esa serie muestra que $G$ es resoluble. Al revés, si $G$ es resoluble, en [[Grupos resolubles]] vimos que sus subgrupos y cocientes lo son, así que cada factor de composición es un grupo simple resoluble. Un grupo simple resoluble $S$ es abeliano: su cadena resoluble tiene un primer paso $S \trianglerighteq S_1$ con $S/S_1$ abeliano y $S_1 \neq S$, y como $S$ es simple, $S_1=\{e\}$, así que $S$ es abeliano. Un grupo abeliano simple no tiene más subgrupos que los triviales, así que es cíclico de orden primo.

Por ejemplo, $S_4$ es resoluble, porque sus factores son $\mathbb{Z}_2,\mathbb{Z}_3,\mathbb{Z}_2,\mathbb{Z}_2$, y $S_5$ no lo es, porque tiene el factor $A_5$.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra todas las series de composición de $\mathbb{Z}_{30}$ y comprueba que tienen los mismos factores.
>>[!demostracion]- Solución
>> Una serie de composición de $\mathbb{Z}_{30}$ quita un primo en cada paso. Los primos de $30$ son $2,3,5$, que se pueden quitar en $3!=6$ órdenes. Por ejemplo, $\mathbb{Z}_{30} \trianglerighteq \langle 2 \rangle \trianglerighteq \langle 6 \rangle \trianglerighteq \{0\}$ tiene factores $\mathbb{Z}_2,\mathbb{Z}_3,\mathbb{Z}_5$. Las seis series tienen los factores $\mathbb{Z}_2$, $\mathbb{Z}_3$ y $\mathbb{Z}_5$, en distinto orden.

>[!ejercicio] Ejercicio
> Usa el teorema de Jordan-Hölder para demostrar la unicidad de la factorización en primos de un entero $n \geq 2$.
>>[!demostracion]- Solución
>> Si $n=p_1 \cdots p_r$ con primos $p_i$, la cadena $\mathbb{Z}_n \trianglerighteq \langle p_1 \rangle \trianglerighteq \langle p_1p_2 \rangle \trianglerighteq \cdots \trianglerighteq \{0\}$ es una serie de composición de $\mathbb{Z}_n$ con factores $\mathbb{Z}_{p_1},\dots,\mathbb{Z}_{p_r}$. Otra factorización $n=q_1 \cdots q_s$ da otra serie con factores $\mathbb{Z}_{q_j}$. Por Jordan-Hölder tienen el mismo largo y los mismos factores salvo el orden, así que $r=s$ y los $q_j$ son los $p_i$ reordenados.

>[!ejercicio] Ejercicio
> Demuestra que el largo de una serie de composición de un grupo de orden $p^k$, con $p$ primo, es $k$.
>>[!demostracion]- Solución
>> Un $p$-grupo es resoluble, porque su centro no es trivial y se puede aplicar inducción con [[Ecuación de clases y centro de un grupo]] y los teoremas de [[Grupos resolubles]]. Por el teorema anterior, sus factores de composición son cíclicos de orden primo, y como sus órdenes dividen a $p^k$, son todos $\mathbb{Z}_p$. El producto de los órdenes de los factores es $|G|=p^k$, así que hay $k$ factores.
