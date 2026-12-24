---
description: "El grupo libre sobre un conjunto de letras: palabras reducidas, su producto, la demostración de que forman un grupo y la propiedad universal que dice que basta elegir a dónde van las letras para definir un homomorfismo."
---
Supongamos que tenemos dos letras, $a$ y $b$, y queremos el grupo "más grande posible" generado por ellas: uno en el que no se cumpla ninguna ecuación que no sea consecuencia de los axiomas de grupo. En $\mathbb{Z}_6$ se cumple $a^6=e$, en un grupo abeliano se cumple $ab=ba$, pero en este grupo no debería cumplirse ninguna de esas. Ese grupo es el **grupo libre** sobre $\{a,b\}$, y sus elementos son simplemente las expresiones que se pueden escribir con $a$, $b$ y sus inversos.

## Palabras

Sea $S$ un conjunto, cuyos elementos llamamos **letras**. Para cada letra $x$ agregamos un símbolo nuevo $x^{-1}$. Una **palabra** es una sucesión finita de símbolos de la forma $x$ o $x^{-1}$, con $x \in S$, como $ab^{-1}ba$. La sucesión vacía también es una palabra, y la escribimos $e$.

Si en el grupo libre queremos que $x^{-1}$ sea el inverso de $x$, entonces $axx^{-1}b$ y $ab$ tienen que representar el mismo elemento. Por eso las palabras se simplifican.

>[!definicion] Definición
> Una palabra es **reducida** si en ella nunca aparece $x$ justo al lado de $x^{-1}$, en ningún orden. **Reducir** una palabra es borrar, una y otra vez, un par $xx^{-1}$ o $x^{-1}x$ que esté junto, hasta que no quede ninguno.

Por ejemplo, $ab^{-1}ba \to aa$ y $abb^{-1}a^{-1} \to aa^{-1} \to e$. Cuando una palabra tiene varios pares para borrar, el orden en que se borran podría cambiar el resultado. Por ejemplo, en $abb^{-1}a^{-1}a$ se puede borrar primero $bb^{-1}$, lo que deja $aa^{-1}a$, o primero $a^{-1}a$, lo que deja $abb^{-1}$. Aquí los dos caminos terminan en $a$, pero no es evidente que eso pase siempre, porque cada borrado junta letras que antes estaban separadas y puede crear pares nuevos. Más abajo demostramos que el resultado nunca depende del orden. Mientras tanto, abreviamos $aa$ como $a^2$, $a^{-1}a^{-1}$ como $a^{-2}$, y así.

>[!definicion] Definición
> Sea $F(S)$ el conjunto de las palabras reducidas en las letras de $S$. El **producto** de dos palabras reducidas $u$ y $v$ es la palabra que resulta de escribir $u$ seguida de $v$ y reducir.

Por ejemplo, con $S=\{a,b\}$:
- $(ab)·(b^{-1}a)=abb^{-1}a \to aa=a^2$.
- $(ab)·(b^{-1}a^{-1})=abb^{-1}a^{-1} \to e$, así que $b^{-1}a^{-1}$ es el inverso de $ab$.
- $(ab)·(ba)=ab^2a$ y $(ba)·(ab)=ba^2b$, que son palabras reducidas distintas. El grupo libre no es abeliano.

Al multiplicar, las cancelaciones solo pasan en la unión de las dos palabras, porque cada una ya estaba reducida: se borra la última letra de $u$ con la primera de $v$ si son inversas, después la nueva última con la nueva primera, y así hasta que dejan de serlo.

## Un dibujo del grupo libre

![[presentaciones-arbol-grupo-libre.svg|Un árbol que parte de un punto central e con cuatro ramas, a la derecha a, a la izquierda a inversa, arriba b y abajo b inversa; desde cada punto salen tres ramas más cortas, y así sucesivamente, sin que ningún camino se cierre|380]]

*Cada punto es una palabra reducida. Avanzar por un tramo azul en el sentido de la flecha agrega una $a$ al final de la palabra, y avanzar en contra agrega una $a^{-1}$. Los tramos naranjos hacen lo mismo con $b$.*

Desde $e$ salen cuatro caminos, uno por cada símbolo $a$, $a^{-1}$, $b$ y $b^{-1}$. Desde cualquier otro punto salen solo tres caminos nuevos, porque el cuarto devuelve al punto anterior: si la palabra termina en $a$, agregarle $a^{-1}$ la acorta. Como ninguna palabra reducida se puede escribir de dos maneras, los caminos nunca se cierran: el dibujo es un árbol. Esta falta de ciclos es la forma visual de decir que en $F(\{a,b\})$ no se cumple ninguna relación.

## Es un grupo

El neutro es la palabra vacía, y el inverso de $x_1x_2 \cdots x_n$ es la palabra al revés con cada símbolo invertido, $x_n^{-1} \cdots x_2^{-1}x_1^{-1}$, porque al juntarlas todo se cancela desde el centro. Lo difícil es la asociatividad: $(u·v)·w$ y $u·(v·w)$ se reducen en órdenes distintos, y no es evidente que den lo mismo. El truco es hacer que cada palabra actúe sobre el conjunto de palabras reducidas, como en [[Teorema de Cayley]], y usar que la composición de funciones sí es asociativa.

>[!general] El grupo libre
>>[!teorema] Teorema
>> Toda palabra se reduce a una única palabra reducida, sin importar el orden en que se borren los pares. Con el producto anterior, $F(S)$ es un grupo.
>
>>[!demostracion] Demostración
>> Sea $W$ el conjunto de las palabras reducidas. Para cada símbolo $x$ (de la forma $s$ o $s^{-1}$) definimos $L_x: W \to W$ así: si la palabra $w$ empieza con el inverso de $x$, $L_x(w)$ es $w$ sin esa primera letra; si no, $L_x(w)=xw$. En ambos casos el resultado es reducido. Es decir, $L_x$ es "multiplicar por $x$ a la izquierda y reducir". Por ejemplo, $L_b(b^{-1}a)=a$ y $L_a(a)=a^2$.
>>
>> Primero, $L_{x^{-1}}$ deshace $L_x$. Si $w$ no empieza con $x^{-1}$, entonces $L_x(w)=xw$, que empieza con $x$, y $L_{x^{-1}}$ le quita esa $x$. Si $w=x^{-1}w'$, entonces $L_x(w)=w'$, y $w'$ no empieza con $x$ porque $w$ era reducida, así que $L_{x^{-1}}(w')=x^{-1}w'=w$. Luego $L_{x^{-1}} \circ L_x$ es la identidad, y por simetría también $L_x \circ L_{x^{-1}}$.
>>
>> Para cualquier palabra $p=x_1x_2 \cdots x_n$, reducida o no, sea $L_p=L_{x_1} \circ L_{x_2} \circ \cdots \circ L_{x_n}$. Borrar un par $xx^{-1}$ de $p$ no cambia $L_p$, porque quita un factor $L_x \circ L_{x^{-1}}$, que es la identidad. Además, si $p$ es reducida, entonces $L_p(e)=p$: aplicando las funciones de derecha a izquierda, se agregan $x_n$, después $x_{n-1}$, y así, sin que ninguna cancele, porque cada $x_i$ no es el inverso de $x_{i+1}$.
>>
>> Ahora, si $p$ se reduce a $r$ por un camino y a $r'$ por otro, entonces $L_r=L_p=L_{r'}$, y evaluando en $e$ obtenemos $r=r'$. Esto demuestra la unicidad. Por lo mismo, para $u,v \in W$, la palabra $u·v$ es la reducción de $uv$, y entonces $L_{u·v}=L_{uv}=L_u \circ L_v$.
>>
>> Finalmente, para $u,v,w \in W$:
>> $$
>> L_{(u·v)·w}=L_{u·v} \circ L_w=L_u \circ L_v \circ L_w=L_u \circ L_{v·w}=L_{u·(v·w)}.
>> $$
>> Evaluando en $e$, $(u·v)·w=u·(v·w)$.

>[!definicion] Definición
> El grupo $F(S)$ es el **grupo libre** sobre $S$. Si $S$ tiene $n$ elementos, escribimos $F_n$, y decimos que $F_n$ tiene **rango** $n$.

El grupo libre sobre una sola letra $a$ tiene como elementos $e$, $a^k$ y $a^{-k}$ con $k \geq 1$, y $a^m·a^k=a^{m+k}$. Luego $F_1 \cong \mathbb{Z}$, con $a^k \mapsto k$. Desde dos letras en adelante, $F_n$ no es abeliano y es infinito.

## La propiedad universal

La razón por la que el grupo libre es tan útil es que los homomorfismos que salen de él son muy fáciles de definir.

>[!general] Propiedad universal del grupo libre
>>[!teorema] Teorema
>> Sea $G$ un grupo y sea $f: S \to G$ cualquier función. Entonces existe un único homomorfismo $\bar{f}: F(S) \to G$ tal que $\bar{f}(x)=f(x)$ para toda letra $x \in S$.
>
>>[!demostracion] Demostración
>> **Unicidad.** Un homomorfismo cumple $\bar{f}(x^{-1})=\bar{f}(x)^{-1}$, y la imagen de un producto es el producto de las imágenes. Como toda palabra reducida es un producto de letras y de sus inversos, $\bar{f}$ queda determinado por los valores $f(x)$.
>>
>> **Existencia.** Para cualquier palabra $p=x_1 \cdots x_n$, sea $\varphi(p)=g_1 \cdots g_n$, donde $g_i=f(s)$ si $x_i=s$ y $g_i=f(s)^{-1}$ si $x_i=s^{-1}$. Borrar un par $ss^{-1}$ o $s^{-1}s$ de $p$ borra un factor $f(s)f(s)^{-1}$ o $f(s)^{-1}f(s)$, que vale $e$, así que $\varphi(p)$ no cambia al reducir. Sea $\bar{f}$ la restricción de $\varphi$ a $F(S)$. Para $u,v \in F(S)$, la palabra $u·v$ es la reducción de $uv$, así que
>> $$
>> \bar{f}(u·v)=\varphi(uv)=\varphi(u)\varphi(v)=\bar{f}(u)\bar{f}(v).
>> $$

Por ejemplo, en $D_4$ elegimos $a \mapsto r$ y $b \mapsto s$. Hay un único homomorfismo $F(\{a,b\}) \to D_4$ con esos valores, y manda $ab^{-1}a^2 \mapsto rs^{-1}r^2=rsr^2$. Lo importante es que la elección de $f$ es completamente libre: podríamos haber mandado $a$ y $b$ a cualquier par de elementos, sin revisar ninguna condición. En [[Objetos libres y adjunciones]] esta misma propiedad aparece para los módulos y los anillos de polinomios.

>[!general] Todo grupo es un cociente de un grupo libre
>>[!teorema] Teorema
>> Si $S$ es un subconjunto de $G$ que genera a $G$, entonces el homomorfismo $\bar{f}: F(S) \to G$ que manda cada letra en sí misma es sobreyectivo, y $G \cong F(S)/\ker \bar{f}$.
>
>>[!demostracion] Demostración
>> La imagen de $\bar{f}$ es un subgrupo de $G$ que contiene a $S$, y el menor subgrupo que contiene a $S$ es todo $G$. Luego $\bar{f}$ es sobreyectivo, y por el [[Primer teorema de isomorfía]], $G \cong F(S)/\ker \bar{f}$.

En particular, todo grupo es un cociente de algún grupo libre: basta tomar $S=G$. El núcleo $\ker \bar{f}$ contiene exactamente las palabras que valen $e$ en $G$, es decir, todas las relaciones que se cumplen en $G$. En [[Generadores y relaciones]] le damos la vuelta a esta idea: elegimos unas pocas relaciones y construimos el grupo en el que se cumplen.

## Ejercicios

>[!ejercicio] Ejercicio
> Reduce la palabra $a^2b^{-1}a^{-1}ab a^{-1}b$ y calcula el inverso del resultado.
>>[!demostracion]- Solución
>> Se cancela $a^{-1}a$, que deja $a^2b^{-1}ba^{-1}b$, y después $b^{-1}b$, que deja $a^2a^{-1}b$. Finalmente $a^2a^{-1}=a$, así que la palabra reducida es $ab$. Su inverso es $b^{-1}a^{-1}$.

>[!ejercicio] Ejercicio
> ¿Cuántos homomorfismos hay de $F_2$ a $\mathbb{Z}_3$? ¿Cuántos de ellos son sobreyectivos?
>>[!demostracion]- Solución
>> Por la propiedad universal, un homomorfismo $F_2 \to \mathbb{Z}_3$ es lo mismo que elegir las imágenes de las dos letras, así que hay $3^2=9$. Solo el que manda las dos letras a $0$ no es sobreyectivo, porque cualquier elemento distinto de $0$ genera $\mathbb{Z}_3$. Hay $8$ sobreyectivos.

>[!ejercicio] Ejercicio
> Demuestra que en $F_2$ el elemento $ab$ tiene orden infinito.
>>[!demostracion]- Solución
>> La palabra $(ab)^k=abab \cdots ab$ ya está reducida, porque nunca aparece una letra junto a su inverso. Tiene $2k$ letras, así que no es la palabra vacía para ningún $k \geq 1$.
