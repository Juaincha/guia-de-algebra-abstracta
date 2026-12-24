---
description: "El producto y el coproducto en una categoría, definidos por propiedades universales, con el producto cartesiano, el producto directo de grupos y la suma directa de módulos, y la demostración de que un objeto definido por una propiedad universal es único salvo isomorfismo."
---
El producto cartesiano de conjuntos, el producto directo de grupos y la suma directa de módulos se construyen de la misma manera: con pares ordenados. La teoría de categorías explica por qué. Los tres son el **producto** en su categoría, que se define sin mirar los elementos, solo por cómo se relaciona con las demás flechas. Este tipo de definición, por una **propiedad universal**, es la herramienta central de la teoría.

## El producto

>[!definicion] Definición
> Sean $A$ y $B$ objetos de una categoría. Un **producto** de $A$ y $B$ es un objeto $P$ con dos flechas $p_A: P \to A$ y $p_B: P \to B$, llamadas **proyecciones**, tales que para todo objeto $X$ y todo par de flechas $f: X \to A$, $g: X \to B$, existe una **única** flecha $h: X \to P$ con $p_A \circ h=f$ y $p_B \circ h=g$.

La definición se lee así: $P$ es un objeto que "contiene" información de $A$ y de $B$, porque tiene flechas hacia ambos, y lo hace de la manera más económica posible, porque cualquier otro $X$ con flechas hacia $A$ y $B$ se las arregla pasando por $P$, de una sola forma. Por ejemplo, en conjuntos, si $f$ le asigna a cada estudiante su carrera y $g$ su año de ingreso, la función $h$ le asigna el par (carrera, año), y de ese par se recuperan $f$ y $g$ proyectando.

![[categorias-producto.svg|Un diagrama con X arriba, P al centro y A y B abajo a los lados; flechas f de X a A y g de X a B, la flecha punteada h de X a P, y las proyecciones de P a A y a B|380]]

*La propiedad universal del producto: toda pareja $f,g$ pasa por $P$ de una única manera.*

**En conjuntos.** El producto cartesiano $A \times B$ con las proyecciones $(a,b) \mapsto a$ y $(a,b) \mapsto b$ es un producto en $\mathbf{Set}$: dadas $f$ y $g$, la función $h(x)=(f(x),g(x))$ cumple las ecuaciones, y es la única, porque las dos coordenadas de $h(x)$ están obligadas a ser $f(x)$ y $g(x)$.

**En grupos.** El producto directo $G \times H$ de [[Producto directo de grupos]] es un producto en $\mathbf{Grp}$: las proyecciones son homomorfismos, y si $f$ y $g$ son homomorfismos, $h(x)=(f(x),g(x))$ también lo es, porque $h(xy)=(f(x)f(y),g(x)g(y))=h(x)h(y)$. La unicidad es la misma que en conjuntos.

**En un conjunto ordenado.** Una flecha $h: X \to P$ existe si $X \leq P$, y es única cuando existe. Así, $P$ es un producto de $a$ y $b$ si $P \leq a$, $P \leq b$, y todo $x$ con $x \leq a$ y $x \leq b$ cumple $x \leq P$: el producto es el **ínfimo**. Por ejemplo, en los enteros positivos ordenados por la divisibilidad, el producto de $a$ y $b$ es $\mathrm{mcd}(a,b)$.

**Un objeto con flechas a $A$ y $B$ que no es el producto.** En $\mathbf{Ab}$, sean $p_1=p_2: \mathbb{Z}_4 \to \mathbb{Z}_2$ la reducción módulo $2$. ¿Es $(\mathbb{Z}_4,p_1,p_2)$ un producto de $\mathbb{Z}_2$ y $\mathbb{Z}_2$? Tomemos $X=\mathbb{Z}_2$, con $f=\mathrm{id}$ y $g=0$. Una $h: \mathbb{Z}_2 \to \mathbb{Z}_4$ con $p_1 \circ h=f$ y $p_2 \circ h=g$ tendría que mandar $1$ en un elemento que módulo $2$ es a la vez $1$ y $0$, lo que es imposible. Tener flechas hacia $A$ y $B$ no basta: lo que define al producto es que **todo** par $f,g$ pase por él, y aquí $p_1$ y $p_2$ son iguales, así que solo pasan los pares con $f=g$.

**No siempre existe.** En la categoría de los cuerpos con los homomorfismos de cuerpos, $\mathbb{Q}$ y $\mathbb{Z}_2$ no tienen producto: un producto $P$ tendría flechas hacia $\mathbb{Q}$ y hacia $\mathbb{Z}_2$, pero un homomorfismo de cuerpos respeta la característica, por [[Característica y cuerpo primo]], así que ningún cuerpo tiene flechas hacia los dos. La definición dice qué propiedad tiene el producto **si existe**; en cada categoría hay que construirlo.

## Unicidad

>[!general] Unicidad del producto
>>[!teorema] Teorema
>> Si $(P,p_A,p_B)$ y $(Q,q_A,q_B)$ son productos de $A$ y $B$, existe un único isomorfismo $\varphi: Q \to P$ con $p_A \circ \varphi=q_A$ y $p_B \circ \varphi=q_B$.
>
>>[!demostracion] Demostración
>> Por la propiedad universal de $P$ aplicada a $q_A,q_B$, existe una única $\varphi: Q \to P$ con $p_A \circ \varphi=q_A$ y $p_B \circ \varphi=q_B$. Del mismo modo, existe $\psi: P \to Q$ con $q_A \circ \psi=p_A$ y $q_B \circ \psi=p_B$. Luego $\varphi \circ \psi: P \to P$ cumple $p_A \circ (\varphi \circ \psi)=q_A \circ \psi=p_A$, y lo mismo con $p_B$. Pero $\mathrm{id}_P$ también cumple esas ecuaciones, y por la **unicidad** en la propiedad universal de $P$, aplicada a $p_A,p_B$, se tiene $\varphi \circ \psi=\mathrm{id}_P$. Del mismo modo, $\psi \circ \varphi=\mathrm{id}_Q$.

Por eso se habla de **el** producto y se escribe $A \times B$: cualquier construcción que cumpla la propiedad sirve, y todas son isomorfas de una única manera compatible.

## El coproducto

Invirtiendo todas las flechas se obtiene la noción dual.

>[!definicion] Definición
> Un **coproducto** de $A$ y $B$ es un objeto $C$ con flechas $i_A: A \to C$ e $i_B: B \to C$, llamadas **inclusiones**, tales que para todo $X$ y todo par $f: A \to X$, $g: B \to X$, existe una única $h: C \to X$ con $h \circ i_A=f$ y $h \circ i_B=g$.

La demostración de la **unicidad del producto**, con las flechas al revés, demuestra que el coproducto también es único salvo un único isomorfismo.

**En conjuntos.** El coproducto es la **unión disjunta**: el conjunto $A \sqcup B=(\{1\} \times A) \cup (\{2\} \times B)$, que contiene una copia de cada uno sin que se mezclen, y $h$ es $f$ en la copia de $A$ y $g$ en la de $B$.

**En módulos.** En $R\text{-}\mathbf{Mod}$, la suma directa $M \oplus N$ de [[Sumas directas y módulos libres]] es a la vez producto y coproducto. Como coproducto, con $i_M(m)=(m,0)$ e $i_N(n)=(0,n)$: dados $f: M \to X$ y $g: N \to X$, la única opción es $h(m,n)=h(m,0)+h(0,n)=f(m)+g(n)$, y es un homomorfismo. Aquí se usa que la suma de $X$ es conmutativa.

**En grupos.** En $\mathbf{Grp}$, $G \times H$ no es el coproducto: si $f: G \to X$ y $g: H \to X$, la fórmula $h(a,b)=f(a)g(b)$ no es un homomorfismo cuando las imágenes de $f$ y $g$ no conmutan. El coproducto de grupos existe, pero es otro grupo, más grande: el **producto libre**, cuyos elementos son las palabras que alternan elementos de $G$ y de $H$.

## Ejercicios

>[!ejercicio] Ejercicio
> En los enteros positivos ordenados por divisibilidad, ¿cuál es el coproducto de $a$ y $b$?
>>[!demostracion]- Solución
>> Invirtiendo el razonamiento del producto, el coproducto es un $C$ con $a \mid C$ y $b \mid C$, tal que todo $x$ con $a \mid x$ y $b \mid x$ cumple $C \mid x$. Ese es $\mathrm{mcm}(a,b)$.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Z}_6$, con las inclusiones $i_1(a)=3a$ desde $\mathbb{Z}_2$ e $i_2(b)=2b$ desde $\mathbb{Z}_3$, es un coproducto de $\mathbb{Z}_2$ y $\mathbb{Z}_3$ en $\mathbf{Ab}$, y deduce que $\mathbb{Z}_6 \cong \mathbb{Z}_2 \oplus \mathbb{Z}_3$.
>>[!demostracion]- Solución
>> Las inclusiones están bien definidas porque $3·2$ y $2·3$ son múltiplos de $6$. Dados homomorfismos $f: \mathbb{Z}_2 \to X$ y $g: \mathbb{Z}_3 \to X$, sea $h(c)=f(c)+g(2c)$, donde $f(c)$ usa la clase de $c$ módulo $2$ y $g(2c)$ la de $2c$ módulo $3$, que dependen solo de $c$ módulo $6$. Es un homomorfismo, y $h(3a)=f(3a)+g(6a)=f(a)$, $h(2b)=f(2b)+g(4b)=g(b)$. Es la única: todo $c$ es $3a+2b$ para algunos $a,b$, porque $3·1+2·1=5$ genera $\mathbb{Z}_6$, así que $h$ queda determinada por $f$ y $g$. Como $\mathbb{Z}_2 \oplus \mathbb{Z}_3$ también es un coproducto, por la **unicidad del producto** con las flechas al revés, son isomorfos.

>[!ejercicio] Ejercicio
> Demuestra que en $\mathbf{Set}$, el conjunto $\{\ast\}$ de un elemento cumple que de todo conjunto $X$ hay una única función $X \to \{\ast\}$, y que el conjunto vacío cumple que hay una única función $\emptyset \to X$.
>>[!demostracion]- Solución
>> Una función $X \to \{\ast\}$ tiene que mandar todo a $\ast$, así que hay exactamente una. Una función $\emptyset \to X$ no tiene que asignar nada, y la función vacía es la única. Estos son el **objeto final** y el **objeto inicial** de $\mathbf{Set}$, que son el producto y el coproducto de una familia vacía de objetos.
