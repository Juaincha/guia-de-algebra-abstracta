---
description: El teorema de Cayley, que dice que todo grupo es isomorfo a un grupo de permutaciones, con su demostración a partir de la multiplicación por un elemento fijo y ejemplos en Z_4 y D_3.
---
En [[Biyectividad del producto y orden]] vimos que multiplicar todos los elementos de un grupo por un elemento fijo $a$ solo los cambia de lugar: la función $L_a(x)=a·x$ es una permutación del grupo. En 1854, Arthur Cayley se dio cuenta de que esto basta para ver **cualquier** grupo como un grupo de permutaciones. Es decir, los grupos de permutaciones, como los de [[Grupo simétrico]], contienen en su interior a todos los demás grupos. En todo el artículo, $(G,·)$ es un grupo con neutro $e$.

## El grupo de permutaciones de un conjunto

En [[Grupo simétrico]] trabajamos con las permutaciones de $\{1,2,\dots,n\}$. Ahora necesitamos las permutaciones de un conjunto cualquiera, como el propio $G$.

>[!definicion] Definición
> Sea $X$ un conjunto no vacío. Una **permutación** de $X$ es una función biyectiva $\sigma: X \to X$. El conjunto de todas las permutaciones de $X$ se denota $S_X$.

>[!general] Grupo de permutaciones de un conjunto
>>[!teorema] Teorema
>> Sea $X$ un conjunto no vacío. Luego $(S_X,\circ)$ es un grupo.
>
>>[!demostracion] Demostración
>> Sean $\alpha,\beta,\gamma \in S_X$.
>>
>> 1. La composición de dos biyecciones es una biyección, así que $\alpha \circ \beta \in S_X$. Por lo tanto hay **clausura**.
>> 2. La composición de funciones es asociativa: $(\alpha \circ \beta) \circ \gamma=\alpha \circ (\beta \circ \gamma)$. Por lo tanto hay **asociatividad**.
>> 3. La identidad $\mathrm{id}(x)=x$ es una biyección y cumple $\mathrm{id} \circ \alpha=\alpha$. Por lo tanto hay **neutro**.
>> 4. Como $\alpha$ es biyectiva, tiene una función inversa $\alpha^{-1}: X \to X$, que también es biyectiva y cumple $\alpha^{-1} \circ \alpha=\mathrm{id}$. Por lo tanto hay **inverso**.
>>
>> Reunidos los cuatro axiomas, $(S_X,\circ)$ es un grupo.

Cuando $X=\{1,2,\dots,n\}$, $S_X$ es el grupo $S_n$ de [[Grupo simétrico]].

## El teorema

>[!general] Teorema de Cayley
>>[!teorema] Teorema
>> Todo grupo $G$ es isomorfo a un subgrupo de $S_G$.
>
>>[!demostracion] Demostración
>> Definimos $\lambda: G \to S_G$ por $\lambda(a)=L_a$, donde $L_a(x)=a·x$. Por la **biyectividad del producto**, cada $L_a$ es una biyección de $G$ en $G$, así que $\lambda(a) \in S_G$ y $\lambda$ está bien definida.
>>
>> Veamos que $\lambda$ es un homomorfismo. Sean $a,b \in G$. Para todo $x \in G$, $L_{a·b}(x)=a·b·x=L_a(b·x)=L_a(L_b(x))=(L_a \circ L_b)(x)$. Como las dos funciones coinciden en todo $x$, $L_{a·b}=L_a \circ L_b$, es decir, $\lambda(a·b)=\lambda(a) \circ \lambda(b)$.
>>
>> Veamos que $\lambda$ es inyectivo. Sea $a \in \ker \lambda$, es decir, $L_a=\mathrm{id}$. Evaluando en $e$, $a=a·e=L_a(e)=\mathrm{id}(e)=e$. Luego $\ker \lambda=\{e\}$, y por **inyectividad y núcleo**, $\lambda$ es inyectivo.
>>
>> Por lo tanto $\lambda$ es una biyección entre $G$ y $\mathrm{Im}\,\lambda$. Por **el núcleo y la imagen son subgrupos**, $\mathrm{Im}\,\lambda \leq S_G$, y $\lambda$, vista como función de $G$ en $\mathrm{Im}\,\lambda$, es un isomorfismo. Luego $G \cong \mathrm{Im}\,\lambda$, un subgrupo de $S_G$.

Las referencias a **inyectividad y núcleo** y a **el núcleo y la imagen son subgrupos** son teoremas de [[Homomorfismos e isomorfismos]]. En [[Acciones de grupo y teorema órbita-estabilizador]] veremos que $\lambda$ es un caso particular de una idea más general, la de un grupo que actúa sobre un conjunto.

## Una tabla de Cayley son sus permutaciones

El teorema tiene una lectura muy concreta. La permutación $L_a$ manda cada $x$ a $a·x$, que es exactamente lo que aparece en la fila de $a$ de la [[Tablas de Cayley|tabla de Cayley]]. Es decir, cada fila de la tabla, leída como "el encabezado de la columna va a lo que está en la casilla", es una permutación del grupo, y el teorema de Cayley dice que esas permutaciones forman un grupo isomorfo al original.

Por ejemplo, en $\mathbb{Z}_4$, sumar $[1]$ mueve cada clase a la siguiente, así que $L_{[1]}$ es el ciclo $([0]\,[1]\,[2]\,[3])$. Del mismo modo:

![[cayley-permutaciones-z4.svg|Cuatro diagramas con las clases de Z4 en un círculo: el primero con cada clase fija, el segundo con flechas que avanzan una posición, el tercero con flechas entre opuestos y el cuarto con flechas que retroceden una posición|640]]

*Las cuatro permutaciones $L_{[0]}$, $L_{[1]}$, $L_{[2]}$ y $L_{[3]}$ de $\mathbb{Z}_4$, con su notación de ciclos. Por el teorema de Cayley, estas cuatro permutaciones forman un grupo isomorfo a $\mathbb{Z}_4$.*

En $D_3$, con los elementos $e,r,r^2,s,rs,r^2s$ de la tabla de [[Tablas de Cayley]], la fila de $r$ da $L_r=(e\ r\ r^2)(s\ rs\ r^2s)$, como en la figura de [[Biyectividad del producto y orden]], y la fila de $s$ da $L_s=(e\ s)(r\ r^2s)(r^2\ rs)$.

## Consecuencia para los grupos finitos

Si $G$ tiene $n$ elementos, $S_G$ es "el mismo" grupo que $S_n$: basta numerar los elementos de $G$.

>[!general] Todo grupo finito vive dentro de $S_n$
>>[!teorema] Teorema
>> Si $|G|=n$, entonces $G$ es isomorfo a un subgrupo de $S_n$.
>
>>[!demostracion] Demostración
>> Como $|G|=n$, existe una biyección $f: G \to \{1,2,\dots,n\}$, que numera los elementos de $G$. Definimos $\Phi: S_G \to S_n$ por $\Phi(\sigma)=f \circ \sigma \circ f^{-1}$. Como composición de biyecciones, $\Phi(\sigma)$ es una biyección de $\{1,\dots,n\}$, así que $\Phi(\sigma) \in S_n$. Es un homomorfismo: $\Phi(\sigma \circ \tau)=f \circ \sigma \circ \tau \circ f^{-1}=(f \circ \sigma \circ f^{-1}) \circ (f \circ \tau \circ f^{-1})=\Phi(\sigma) \circ \Phi(\tau)$, usando que $f^{-1} \circ f=\mathrm{id}$. Es biyectivo, porque $\Psi(\pi)=f^{-1} \circ \pi \circ f$ es su función inversa. Luego $S_G \cong S_n$.
>>
>> Por el **teorema de Cayley**, $G \cong H$ para algún $H \leq S_G$. Componiendo con $\Phi$, $G \cong \Phi(H)$, y $\Phi(H)=\mathrm{Im}\,(\Phi \circ \lambda) \leq S_n$. Por lo tanto $G$ es isomorfo a un subgrupo de $S_n$.

El teorema es importante en la teoría, pero no es muy eficiente: $S_n$ tiene $n!$ elementos, muchísimos más que $G$. Por ejemplo, $\mathbb{Z}_6$ queda dentro de $S_6$, que tiene $720$ elementos, aunque en realidad ya cabe dentro de $S_5$, que tiene $120$: la permutación $\sigma=(12)(345)$ tiene orden $6$ y genera una copia de $\mathbb{Z}_6$. En efecto, $(12)$ y $(345)$ no comparten elementos, así que conmutan, y $\sigma^k=(12)^k(345)^k$. El primer factor mueve solo el $1$ y el $2$, y el segundo solo el $3$, el $4$ y el $5$, así que $\sigma^k=\mathrm{id}$ si y solo si $(12)^k=\mathrm{id}$ y $(345)^k=\mathrm{id}$, es decir, si $2 \mid k$ y $3 \mid k$. El menor $k$ natural que cumple ambas cosas es $6$.

## Ejercicios

>[!ejercicio] Ejercicio
> Escribe las permutaciones $L_e$, $L_a$, $L_b$ y $L_c$ del grupo de Klein $V$ de [[Tablas de Cayley]], en notación de ciclos.
>>[!demostracion]- Solución
>> Leyendo las filas de la tabla de $V$: $L_e=\mathrm{id}$, $L_a=(e\ a)(b\ c)$, $L_b=(e\ b)(a\ c)$ y $L_c=(e\ c)(a\ b)$. Por ejemplo, en la fila de $a$, $a·e=a$, $a·a=e$, $a·b=c$ y $a·c=b$, así que $L_a$ intercambia $e$ con $a$ y $b$ con $c$. Notemos que cada una es su propia inversa, como cada elemento de $V$.

>[!ejercicio] Ejercicio
> Cada simetría del triángulo equilátero mueve sus vértices $1$, $2$ y $3$. Demuestra que esto da un isomorfismo $D_3 \cong S_3$.
>>[!demostracion]- Solución
>> Para cada $g \in D_3$, sea $\rho(g) \in S_3$ la permutación de $\{1,2,3\}$ que dice a dónde manda $g$ cada vértice. Hacer $h$ y después $g$ mueve los vértices como $\rho(g) \circ \rho(h)$, así que $\rho(g \circ h)=\rho(g) \circ \rho(h)$ y $\rho$ es un homomorfismo. Si $\rho(g)=\mathrm{id}$, $g$ deja los tres vértices en su lugar, y la única simetría que hace eso es $e$. Luego $\ker \rho=\{e\}$, y por **inyectividad y núcleo**, $\rho$ es inyectivo. Como $|D_3|=6=3!=|S_3|$, una función inyectiva entre conjuntos de $6$ elementos también es sobreyectiva. Por lo tanto $\rho$ es un isomorfismo, y $D_3 \cong S_3$. Para $n \geq 4$ esto ya no pasa: $|D_n|=2n$ es menor que $|S_n|=n!$.
