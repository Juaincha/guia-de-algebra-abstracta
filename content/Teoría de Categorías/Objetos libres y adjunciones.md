---
description: "Los objetos libres, definidos por la propiedad universal de extender funciones a homomorfismos, con los módulos libres, los anillos de polinomios y los grupos libres, y la adjunción entre construir lo libre y olvidar la estructura."
---
Un módulo libre $R^n$ tiene una propiedad muy útil: para definir un homomorfismo desde él basta decir a dónde van los vectores de la base, y cualquier elección sirve. Los anillos de polinomios tienen la misma propiedad con las variables. Esta propiedad universal define los **objetos libres**, y escrita en el lenguaje de los funtores es el ejemplo más importante de una **adjunción**.

## La propiedad universal

>[!definicion] Definición
> Sea $U: \mathcal{C} \to \mathbf{Set}$ un funtor de olvido y sea $S$ un conjunto. Un **objeto libre** sobre $S$ es un objeto $F(S)$ de $\mathcal{C}$ con una función $\iota: S \to U(F(S))$ tal que, para todo objeto $X$ de $\mathcal{C}$ y toda función $f: S \to U(X)$, existe una **única** flecha $\bar{f}: F(S) \to X$ con $U(\bar{f}) \circ \iota=f$.

Dicho de otra manera: cualquier asignación de los elementos de $S$ a elementos de $X$ se extiende de una única manera a un homomorfismo $F(S) \to X$. Como con el producto, la misma cuenta de la **unicidad del producto**, de [[Productos y coproductos]], demuestra que el objeto libre es único salvo un único isomorfismo.

![[categorias-objeto-libre.svg|A la izquierda, bajo Set, un triángulo: una flecha verde iota de S a U de F de S, una flecha azul f de S a U de X, y una flecha naranja punteada U de f barra de U de F de S a U de X. A la derecha, bajo C, una flecha naranja punteada f barra de F de S a X|480]]

*La función $f$, en azul, se extiende a una única flecha $\bar f: F(S) \to X$ de $\mathcal{C}$, en naranjo punteado, tal que el triángulo de la izquierda conmuta: seguir $\iota$, en verde, y luego $U(\bar f)$ es lo mismo que seguir $f$.*

## Ejemplos

**Módulos libres.** Sea $R^S$ el módulo de las funciones $S \to R$ que valen $0$ salvo en una cantidad finita de puntos, con la base $\{e_s\}$, donde $e_s$ vale $1$ en $s$ y $0$ en el resto. Con $\iota(s)=e_s$, es el $R$-módulo libre sobre $S$: dada $f: S \to M$, la única opción es $\bar{f}\left(\sum r_se_s\right)=\sum r_sf(s)$, y es un homomorfismo. Si $S$ tiene $n$ elementos, es el $R^n$ de [[Sumas directas y módulos libres]].

**Anillos de polinomios.** En $\mathbf{Ring}$, el anillo $\mathbb{Z}[x_1,\dots,x_n]$ es el anillo libre sobre $\{x_1,\dots,x_n\}$: dados elementos $a_1,\dots,a_n$ de un anillo $R$, el único homomorfismo $\mathbb{Z}[x_1,\dots,x_n] \to R$ que manda cada $x_i$ en $a_i$ es **evaluar** en $(a_1,\dots,a_n)$, como en [[Teorema de la base de Hilbert]]. Es único porque un homomorfismo de anillos manda $1$ en $1$, y por lo tanto queda determinado en los enteros, en las variables y en sus sumas y productos.

**Grupos libres.** En $\mathbf{Grp}$ también hay objetos libres. El grupo libre sobre $S$ está formado por las **palabras reducidas** en las letras $s$ y $s^{-1}$, con $s \in S$: sucesiones finitas en las que nunca aparece $s$ junto a $s^{-1}$. Se multiplican juntándolas y cancelando los pares $ss^{-1}$ y $s^{-1}s$ que queden juntos. Por ejemplo, con $S=\{a,b\}$, $(ab^{-1})·(ba)=ab^{-1}ba=aa$, y $(ab)·(b^{-1}a^{-1})$ es la palabra vacía, el neutro. Su propiedad universal dice que, eligiendo cualquier par de elementos $x,y$ de un grupo $X$, hay un único homomorfismo que manda $a \mapsto x$ y $b \mapsto y$: el que reemplaza cada letra por su imagen, como $ab^{-1} \mapsto xy^{-1}$. El grupo libre sobre un elemento es isomorfo a $\mathbb{Z}$, y sobre dos elementos ya no es abeliano. Que esta multiplicación esté bien definida y sea asociativa no es evidente, porque se puede cancelar en distinto orden; se demuestra con cuidado en [[Grupos libres]].

**Abelianos.** En $\mathbf{Ab}$, el grupo libre sobre $S$ es el $\mathbb{Z}$-módulo libre $\mathbb{Z}^S$. Por ejemplo, el grupo abeliano libre sobre dos elementos es $\mathbb{Z}^2$.

**Un no-ejemplo: los cuerpos.** En la categoría de los cuerpos, con los homomorfismos de cuerpos, no hay cuerpo libre sobre un elemento $s$. Si lo hubiera, la función $s \mapsto 0$ se extendería a homomorfismos de cuerpos $F(\{s\}) \to \mathbb{Q}$ y $F(\{s\}) \to \mathbb{Z}_2$. Pero un homomorfismo de cuerpos respeta la característica, por [[Característica y cuerpo primo]], así que $F(\{s\})$ tendría característica $0$ y $2$ a la vez. Una manera de pensarlo: los grupos, los anillos y los módulos se definen con ecuaciones que valen para todos los elementos, y eso es lo que permite construir sus objetos libres con palabras o polinomios; los cuerpos piden inversos solo para los elementos no nulos, y esa construcción ya no funciona.

## Adjunciones

Si para todo conjunto $S$ existe el objeto libre $F(S)$, la propiedad universal dice que hay una biyección

$$
\mathrm{Hom}_{\mathcal{C}}(F(S),X) \longleftrightarrow \mathrm{Hom}_{\mathbf{Set}}(S,U(X)), \qquad \bar{f} \mapsto U(\bar{f}) \circ \iota.
$$

Las flechas que **salen** del objeto libre corresponden a las funciones que **salen** del conjunto.

>[!definicion] Definición
> Dos funtores $F: \mathcal{D} \to \mathcal{C}$ y $U: \mathcal{C} \to \mathcal{D}$ son **adjuntos**, con $F$ adjunto por la izquierda de $U$, si para todo $S$ en $\mathcal{D}$ y $X$ en $\mathcal{C}$ hay una biyección $\mathrm{Hom}_{\mathcal{C}}(F(S),X) \cong \mathrm{Hom}_{\mathcal{D}}(S,U(X))$ que es natural en $S$ y en $X$.

Que sea **natural en $X$** quiere decir que, para una flecha $k: X \to Y$, componer con $k$ del lado izquierdo corresponde a componer con $U(k)$ del lado derecho; y **natural en $S$**, que para $u: S' \to S$, componer con $F(u)$ a la izquierda corresponde a componer con $u$ a la derecha. En palabras: la biyección no depende de cómo se llamen las cosas, y se puede trasladar a lo largo de cualquier flecha.

>[!general] Lo libre es adjunto del olvido
>>[!teorema] Teorema
>> Si existe un objeto libre $F(S)$ para cada conjunto $S$, entonces $F$ es un funtor $\mathbf{Set} \to \mathcal{C}$, adjunto por la izquierda del olvido $U$.
>
>>[!demostracion] Demostración
>> _$F$ es un funtor._ Sea $u: S \to T$ una función. La composición $\iota_T \circ u: S \to U(F(T))$ se extiende de una única manera a una flecha $F(u): F(S) \to F(T)$ con $U(F(u)) \circ \iota_S=\iota_T \circ u$. Para $\mathrm{id}_S$, la flecha $\mathrm{id}_{F(S)}$ cumple la ecuación, así que por la unicidad, $F(\mathrm{id}_S)=\mathrm{id}_{F(S)}$. Para $v: T \to W$, tanto $F(v) \circ F(u)$ como $F(v \circ u)$ extienden a $\iota_W \circ v \circ u$, así que son iguales.
>>
>> _La biyección es natural._ La biyección manda $\bar{f}$ en $U(\bar{f}) \circ \iota_S$. Para una flecha $k: X \to Y$, componer con $k$ de un lado corresponde a componer con $U(k)$ del otro, porque $U(k \circ \bar{f}) \circ \iota_S=U(k) \circ (U(\bar{f}) \circ \iota_S)$. Para una función $u: S' \to S$, componer con $F(u)$ corresponde a componer con $u$, porque $U(\bar{f} \circ F(u)) \circ \iota_{S'}=U(\bar{f}) \circ \iota_S \circ u$, por la ecuación que define a $F(u)$.

Hay muchas otras adjunciones en la guía. El abelianizado $\mathbf{Grp} \to \mathbf{Ab}$ es adjunto por la izquierda de la inclusión $\mathbf{Ab} \to \mathbf{Grp}$: los homomorfismos de $G^{\mathrm{ab}}$ a un grupo abeliano $A$ corresponden a los homomorfismos de $G$ a $A$, porque todo homomorfismo de $G$ a un grupo abeliano manda los conmutadores al neutro.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Cuántos homomorfismos hay de $\mathbb{Z}^2$ a $\mathbb{Z}_6$? ¿Y de $\mathbb{Z}[x]$ a $\mathbb{Z}_6$?
>>[!demostracion]- Solución
>> $\mathbb{Z}^2$ es el grupo abeliano libre sobre dos elementos, así que los homomorfismos corresponden a las funciones de un conjunto de dos elementos a $\mathbb{Z}_6$: hay $6^2=36$. $\mathbb{Z}[x]$ es el anillo libre sobre una variable, así que los homomorfismos de anillos corresponden a la elección de la imagen de $x$: hay $6$.

>[!ejercicio] Ejercicio
> Demuestra que el grupo libre sobre un elemento $s$ es isomorfo a $\mathbb{Z}$.
>>[!demostracion]- Solución
>> Las palabras reducidas en $s$ y $s^{-1}$ no tienen $s$ junto a $s^{-1}$, así que son $s^n$ ($n$ letras $s$), $s^{-n}$ ($n$ letras $s^{-1}$) o la palabra vacía. La función que manda $s^n$ a $n$ es una biyección con $\mathbb{Z}$, y multiplicar dos palabras y cancelar corresponde a sumar los exponentes.

>[!ejercicio] Ejercicio
> Usa la adjunción del abelianizado para contar los homomorfismos de $S_3$ a $\mathbb{Z}_4$.
>>[!demostracion]- Solución
>> Corresponden a los homomorfismos de $S_3^{\mathrm{ab}} \cong \mathbb{Z}_2$, de [[Funtores]], a $\mathbb{Z}_4$. Un homomorfismo desde $\mathbb{Z}_2$ manda $1$ a un elemento $x$ con $2x=0$: $x=0$ o $x=2$. Hay $2$.
