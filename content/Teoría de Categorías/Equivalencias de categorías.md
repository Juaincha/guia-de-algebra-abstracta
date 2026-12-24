---
description: "Cuándo dos categorías son la misma para todo efecto práctico: las equivalencias de categorías, el ejemplo de los espacios vectoriales de dimensión finita y las matrices, y el criterio de que un funtor es una equivalencia si es pleno, fiel y esencialmente sobreyectivo."
---
En álgebra lineal se dice a menudo que "un espacio de dimensión $n$ es lo mismo que $K^n$" y que "una función lineal es lo mismo que una matriz". Pero no es literalmente cierto: un espacio de polinomios de grado menor que $3$ no es $K^3$, y una función lineal solo se vuelve matriz después de elegir bases. Aun así, todo lo que uno quiere saber sobre los espacios de dimensión finita se puede calcular con matrices. La teoría de categorías tiene un lenguaje preciso para esto: las dos categorías son **equivalentes**. En este artículo vemos la definición, ese ejemplo, y un criterio práctico para reconocer equivalencias.

Usamos las [[Transformaciones naturales]] y los isomorfismos naturales, en los que cada componente es un isomorfismo.

## Isomorfismo no es lo correcto

Dos categorías $\mathcal{C}$ y $\mathcal{D}$ son **isomorfas** si hay funtores $F: \mathcal{C} \to \mathcal{D}$ y $G: \mathcal{D} \to \mathcal{C}$ con $G \circ F=\mathrm{id}$ y $F \circ G=\mathrm{id}$. Es una exigencia demasiado fuerte. Sea $\mathbf{Vect}_{\mathrm{fd}}$ la categoría de los espacios vectoriales de dimensión finita sobre $K$, con las funciones lineales, y sea $\mathbf{Mat}$ la categoría cuyos objetos son los números naturales $0,1,2,\dots$ y cuyas flechas de $n$ a $m$ son las matrices de $m \times n$, compuestas con el producto de matrices. En $\mathbf{Mat}$ hay un solo objeto por cada dimensión, mientras que en $\mathbf{Vect}_{\mathrm{fd}}$ hay infinitos espacios distintos de dimensión $3$, así que no pueden ser isomorfas. Pero esa diferencia no importa: los espacios de dimensión $3$ son todos isomorfos entre sí.

## La definición

>[!definicion] Definición
> Un funtor $F: \mathcal{C} \to \mathcal{D}$ es una **equivalencia de categorías** si existe un funtor $G: \mathcal{D} \to \mathcal{C}$ y dos isomorfismos naturales
>
> $$
> \eta: \mathrm{id}_{\mathcal{C}} \Rightarrow G \circ F, \qquad \varepsilon: F \circ G \Rightarrow \mathrm{id}_{\mathcal{D}}.
> $$
>
> En ese caso, $\mathcal{C}$ y $\mathcal{D}$ son **equivalentes**.

Es decir, en vez de pedir que ir y volver dé exactamente lo mismo, se pide que dé algo isomorfo, y de una manera compatible con las flechas.

**Matrices y espacios.** Sea $F: \mathbf{Mat} \to \mathbf{Vect}_{\mathrm{fd}}$ el funtor que manda $n$ en $K^n$ y una matriz $A$ en la función $v \mapsto Av$. Para el otro sentido, elegimos, para cada espacio $V$ de dimensión finita, una base $\mathcal{B}_V$. Sea $G(V)=\dim V$, y para $T: V \to W$, sea $G(T)$ la matriz de $T$ en las bases elegidas. $G$ es un funtor, porque la matriz de una composición es el producto de las matrices. Ahora:
- $G(F(n))=\dim K^n=n$, así que $G \circ F$ es la identidad en los objetos. Si además elegimos para $K^n$ la base canónica, también en las flechas, y $\eta$ es la identidad.
- $F(G(V))=K^{\dim V}$, que no es $V$, pero hay un isomorfismo $\varepsilon_V: K^{\dim V} \to V$ que manda cada vector de coordenadas en el vector que tiene esas coordenadas en $\mathcal{B}_V$. Que $\varepsilon$ sea natural dice que $T \circ \varepsilon_V=\varepsilon_W \circ G(T)$: aplicar $T$ a un vector es lo mismo que multiplicar sus coordenadas por la matriz de $T$. Es exactamente la definición de la matriz de $T$.

Así, $\mathbf{Vect}_{\mathrm{fd}}$ y $\mathbf{Mat}$ son equivalentes. La equivalencia depende de elegir bases, pero el resultado no.

![[categorias-equivalencia-matrices.svg|A la izquierda, la categoría de espacios vectoriales de dimensión finita, con varios espacios de dimensión 3 dibujados como puntos agrupados en una nube; a la derecha, la categoría de matrices, con un solo punto marcado 3. Una flecha G lleva toda la nube al punto 3, y una flecha F lleva el 3 a K al cubo, uno de los puntos de la nube|560]]

*Una equivalencia puede juntar en un solo objeto a todos los objetos isomorfos entre sí. Los espacios de dimensión $3$ van todos al $3$, y el $3$ vuelve como $K^3$.*

## Un criterio

En el ejemplo, lo que hizo funcionar la equivalencia fue que $F$ es biyectivo en las flechas, porque una matriz es lo mismo que una función lineal entre $K^n$ y $K^m$, y que todo espacio es isomorfo a algún $K^n$. Esto es general.

>[!definicion] Definición
> Un funtor $F: \mathcal{C} \to \mathcal{D}$ es:
> - **fiel** si, para cada par de objetos $X,X'$, la función $\mathrm{Hom}(X,X') \to \mathrm{Hom}(F(X),F(X'))$ es inyectiva;
> - **pleno** si esa función es sobreyectiva;
> - **esencialmente sobreyectivo** si todo objeto de $\mathcal{D}$ es isomorfo a $F(X)$ para algún $X$.

>[!general] Criterio de equivalencia
>>[!teorema] Teorema
>> Un funtor es una equivalencia si y solo si es pleno, fiel y esencialmente sobreyectivo.
>
>>[!demostracion] Demostración
>> _Una equivalencia cumple las tres._ Si $Y$ es un objeto de $\mathcal{D}$, $\varepsilon_Y: F(G(Y)) \to Y$ es un isomorfismo, así que $F$ es esencialmente sobreyectivo. Para ver que es fiel, si $F(f)=F(f')$ con $f,f': X \to X'$, entonces $G(F(f))=G(F(f'))$, y por la naturalidad de $\eta$, $f=\eta_{X'}^{-1} \circ G(F(f)) \circ \eta_X=f'$. Con el mismo argumento, $G$ es fiel. Para ver que $F$ es pleno, dada $g: F(X) \to F(X')$, sea $f=\eta_{X'}^{-1} \circ G(g) \circ \eta_X$. Por la naturalidad de $\eta$, $G(F(f))=\eta_{X'} \circ f \circ \eta_X^{-1}=G(g)$, y como $G$ es fiel, $F(f)=g$.
>>
>> _Las tres dan una equivalencia._ Para cada $Y$ en $\mathcal{D}$, elegimos un objeto $G(Y)$ y un isomorfismo $\varepsilon_Y: F(G(Y)) \to Y$, que existen porque $F$ es esencialmente sobreyectivo. Para $g: Y \to Y'$, la flecha $\varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y: F(G(Y)) \to F(G(Y'))$ es $F$ de una única flecha, porque $F$ es pleno y fiel, y esa flecha es $G(g)$. Así definido, $G$ respeta composiciones: si $g': Y' \to Y''$, entonces
>> $$
>> F(G(g') \circ G(g))=F(G(g')) \circ F(G(g))=(\varepsilon_{Y''}^{-1} \circ g' \circ \varepsilon_{Y'}) \circ (\varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y)=\varepsilon_{Y''}^{-1} \circ (g' \circ g) \circ \varepsilon_Y,
>> $$
>> así que $G(g') \circ G(g)$ es la única flecha cuya imagen es $\varepsilon_{Y''}^{-1} \circ (g' \circ g) \circ \varepsilon_Y$, es decir, $G(g' \circ g)$. Del mismo modo, $G(\mathrm{id}_Y)=\mathrm{id}_{G(Y)}$, porque $F(\mathrm{id}_{G(Y)})=\mathrm{id}=\varepsilon_Y^{-1} \circ \mathrm{id}_Y \circ \varepsilon_Y$. Así, $G$ es un funtor, y la misma ecuación $F(G(g))=\varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y$ dice que $\varepsilon$ es natural. Por último, para $X$ en $\mathcal{C}$, $\varepsilon_{F(X)}^{-1}: F(X) \to F(G(F(X)))$ es $F$ de una única flecha $\eta_X: X \to G(F(X))$. Su inversa es la flecha cuya imagen es $\varepsilon_{F(X)}$, porque $F$ es fiel y respeta composiciones. Falta la naturalidad de $\eta$: para $f: X \to X'$ hay que ver que $G(F(f)) \circ \eta_X=\eta_{X'} \circ f$. Como $F$ es fiel, basta ver que las dos flechas tienen la misma imagen por $F$:
>> $$
>> F(G(F(f))) \circ F(\eta_X)=(\varepsilon_{F(X')}^{-1} \circ F(f) \circ \varepsilon_{F(X)}) \circ \varepsilon_{F(X)}^{-1}=\varepsilon_{F(X')}^{-1} \circ F(f)=F(\eta_{X'}) \circ F(f).
>> $$

Con el criterio, el ejemplo de las matrices es inmediato: $F$ es pleno y fiel porque las funciones lineales $K^n \to K^m$ son exactamente las multiplicaciones por matrices de $m \times n$, y es esencialmente sobreyectivo porque todo espacio de dimensión $n$ es isomorfo a $K^n$.

## Qué conserva una equivalencia

Una propiedad que se define solo con objetos y flechas, como ser un isomorfismo, un producto, un objeto terminal o un límite, se conserva por equivalencias. Por eso, para estudiar los espacios de dimensión finita basta estudiar las matrices, y viceversa. En cambio, "tener exactamente un objeto de cada tamaño" no se conserva, y no es una propiedad interesante desde el punto de vista de las categorías.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $\mathbf{FinSet}$ la categoría de los conjuntos finitos con todas las funciones, y sea $\mathcal{N}$ la categoría con un objeto $[n]=\{1,\dots,n\}$ por cada $n \geq 0$ y las funciones entre ellos. Demuestra que la inclusión $\mathcal{N} \to \mathbf{FinSet}$ es una equivalencia.
>>[!demostracion]- Solución
>> Es plena y fiel, porque las flechas entre $[n]$ y $[m]$ son las mismas funciones en las dos categorías. Es esencialmente sobreyectiva, porque un conjunto finito con $n$ elementos está en biyección con $[n]$, y una biyección es un isomorfismo en $\mathbf{FinSet}$. Por el criterio, es una equivalencia.

>[!ejercicio] Ejercicio
> Demuestra que una equivalencia lleva isomorfismos en isomorfismos y que, si $F(f)$ es un isomorfismo, entonces $f$ también lo es.
>>[!demostracion]- Solución
>> Todo funtor lleva isomorfismos en isomorfismos, por **los funtores conservan los isomorfismos** de [[Funtores]]. Al revés, si $F(f)$, con $f: X \to X'$, tiene inversa $g$, como $F$ es pleno, $g=F(f')$ para alguna $f'$. Entonces $F(f' \circ f)=g \circ F(f)=\mathrm{id}=F(\mathrm{id}_X)$, y como $F$ es fiel, $f' \circ f=\mathrm{id}_X$. Del mismo modo, $f \circ f'=\mathrm{id}_{X'}$.

>[!ejercicio] Ejercicio
> Sea $\mathcal{C}$ la categoría con un solo objeto $\ast$ y una sola flecha, y sea $\mathcal{D}$ la categoría con dos objetos $A$, $B$, sus identidades, y dos flechas $A \to B$ y $B \to A$ inversas entre sí. ¿Son equivalentes? ¿Son isomorfas?
>>[!demostracion]- Solución
>> El funtor que manda $\ast$ en $A$ es fiel y pleno, porque $\mathrm{Hom}(A,A)$ tiene solo la identidad: si tuviera otra flecha, sería la composición de las dos flechas entre $A$ y $B$, que es la identidad. Es esencialmente sobreyectivo, porque $B \cong A$. Luego son equivalentes. No son isomorfas, porque tienen distinta cantidad de objetos.
