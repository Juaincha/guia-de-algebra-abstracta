---
description: Las funciones entre grupos que respetan la operación, su núcleo e imagen, y los isomorfismos, que formalizan la idea de que dos grupos son el mismo con otros nombres, con la clasificación de los grupos cíclicos.
---
Varias veces en esta guía hemos dicho que dos grupos son "el mismo grupo con otros nombres": las rotaciones de $D_n$ y $\mathbb{Z}_n$ en [[Grupo aditivo de enteros mod n]], o $\mathbb{Z}_4$ con sus elementos renombrados en [[Tablas de Cayley]]. Para decir esto con precisión, necesitamos funciones entre grupos que respeten la operación. Esas funciones se llaman homomorfismos, y cuando además son biyectivas, isomorfismos. En todo el artículo, $(G,·)$ y $(G',*)$ son grupos, con neutros $e$ y $e'$.

## Homomorfismos

>[!definicion] Definición
> Una función $\varphi: G \to G'$ es un **homomorfismo** si, para todo $a,b \in G$, $\varphi(a·b)=\varphi(a)*\varphi(b)$.

Es decir, da lo mismo operar en $G$ y después aplicar $\varphi$, o aplicar $\varphi$ y después operar en $G'$. Algunos ejemplos:

- $\pi: \mathbb{Z} \to \mathbb{Z}_n$, con $\pi(k)=[k]$, es un homomorfismo, porque por definición de la suma de clases, $\pi(a+b)=[a+b]=[a]+[b]=\pi(a)+\pi(b)$.
- $\exp: (\mathbb{R},+) \to (\mathbb{R}^+,·)$, con $\exp(x)=e^x$, es un homomorfismo, porque $e^{x+y}=e^x·e^y$. Aquí $e$ es el número de Euler, no el neutro.
- Para cualquier par de grupos, la función que manda todo a $e'$ es un homomorfismo, llamado **trivial**.
- $f: \mathbb{Z} \to \mathbb{Z}$, con $f(x)=x+1$, **no** es un homomorfismo: $f(0+0)=1$, mientras que $f(0)+f(0)=2$.

![[homomorfismos-z-a-z4.svg|Arriba los enteros de menos tres a ocho en círculos de cuatro colores y abajo las cuatro clases de Z4, con una flecha de cada entero a su clase|640]]

*El homomorfismo $\pi: \mathbb{Z} \to \mathbb{Z}_4$ manda cada entero a su clase. Los enteros con borde grueso, los múltiplos de $4$, van a $[0]$.*

## Propiedades

>[!general] Propiedades de los homomorfismos
>>[!teorema] Teorema
>> Sea $\varphi: G \to G'$ un homomorfismo. Luego:
>> 1. $\varphi(e)=e'$.
>> 2. Para todo $a \in G$, $\varphi(a^{-1})=\varphi(a)^{-1}$.
>> 3. Para todo $a \in G$ y $n \in \mathbb{Z}$, $\varphi(a^n)=\varphi(a)^n$.
>
>>[!demostracion] Demostración
>> 1. Como $e·e=e$, $\varphi(e)=\varphi(e·e)=\varphi(e)*\varphi(e)$. Además, $\varphi(e)=e'*\varphi(e)$. Por transitividad, $\varphi(e)*\varphi(e)=e'*\varphi(e)$, y por **cancelación por la derecha** en $G'$, $\varphi(e)=e'$.
>>
>> 2. Sea $a \in G$. Por el punto anterior, $\varphi(a^{-1})*\varphi(a)=\varphi(a^{-1}·a)=\varphi(e)=e'$. Por la **unicidad del inverso** en $G'$, $\varphi(a^{-1})=\varphi(a)^{-1}$.
>>
>> 3. Sea $a \in G$ y sea $P(n): \varphi(a^n)=\varphi(a)^n$. $P(1)$ es verdadera porque $a^1=a$. Si $P(k)$ es verdadera, entonces $\varphi(a^{k+1})=\varphi(a·a^k)=\varphi(a)*\varphi(a^k)=\varphi(a)*\varphi(a)^k=\varphi(a)^{k+1}$, así que $P(k+1)$ es verdadera. Por inducción, la propiedad vale para todo $n \in \mathbb{N}$. Para $n=0$, es el punto 1. Para $n=-m$ con $m \in \mathbb{N}$, por el punto 2, $\varphi(a^{-m})=\varphi((a^m)^{-1})=\varphi(a^m)^{-1}=(\varphi(a)^m)^{-1}=\varphi(a)^{-m}$.

## Núcleo e imagen

>[!definicion] Definición
> Sea $\varphi: G \to G'$ un homomorfismo. El **núcleo** de $\varphi$ es $\ker \varphi \coloneqq \{a \in G \mid \varphi(a)=e'\}$, y la **imagen** de $\varphi$ es $\mathrm{Im}\,\varphi \coloneqq \{\varphi(a) \mid a \in G\}$.

Por ejemplo, el núcleo de $\pi: \mathbb{Z} \to \mathbb{Z}_4$ son los enteros que van a $[0]$, es decir, $4\mathbb{Z}$, y su imagen es todo $\mathbb{Z}_4$.

>[!general] El núcleo y la imagen son subgrupos
>>[!teorema] Teorema
>> Sea $\varphi: G \to G'$ un homomorfismo. Luego $\ker \varphi \leq G$ e $\mathrm{Im}\,\varphi \leq G'$.
>
>>[!demostracion] Demostración
>> Por las **propiedades de los homomorfismos**, $\varphi(e)=e'$, así que $e \in \ker \varphi$ y $e' \in \mathrm{Im}\,\varphi$, y ninguno de los dos es vacío. Usaremos el **criterio en un paso** de [[Subgrupos]].
>>
>> Sean $a,b \in \ker \varphi$. Luego $\varphi(a·b^{-1})=\varphi(a)*\varphi(b)^{-1}=e'*(e')^{-1}=e'$, así que $a·b^{-1} \in \ker \varphi$. Por lo tanto $\ker \varphi \leq G$.
>>
>> Sean $x,y \in \mathrm{Im}\,\varphi$, es decir, $x=\varphi(a)$ e $y=\varphi(b)$ con $a,b \in G$. Luego $x*y^{-1}=\varphi(a)*\varphi(b)^{-1}=\varphi(a·b^{-1})$, así que $x*y^{-1} \in \mathrm{Im}\,\varphi$. Por lo tanto $\mathrm{Im}\,\varphi \leq G'$.

El núcleo mide cuánta información pierde $\varphi$. Si el núcleo es lo más pequeño posible, no se pierde nada:

>[!general] Inyectividad y núcleo
>>[!teorema] Teorema
>> Sea $\varphi: G \to G'$ un homomorfismo. Luego $\varphi$ es inyectivo si y solo si $\ker \varphi=\{e\}$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Supongamos que $\varphi$ es inyectivo y sea $a \in \ker \varphi$. Luego $\varphi(a)=e'=\varphi(e)$, y por inyectividad, $a=e$. Como $e \in \ker \varphi$, $\ker \varphi=\{e\}$.
>> - _Sentido $\Leftarrow$_: Supongamos que $\ker \varphi=\{e\}$ y sean $a,b \in G$ con $\varphi(a)=\varphi(b)$. Luego $\varphi(a·b^{-1})=\varphi(a)*\varphi(b)^{-1}=e'$, así que $a·b^{-1} \in \ker \varphi$, es decir, $a·b^{-1}=e$. Multiplicando por $b$ por la derecha, $a=b$. Por lo tanto $\varphi$ es inyectivo.

## Isomorfismos

>[!definicion] Definición
> Un **isomorfismo** es un homomorfismo biyectivo. Si existe un isomorfismo $\varphi: G \to G'$, decimos que $G$ y $G'$ son **isomorfos** y escribimos $G \cong G'$.

Un isomorfismo es exactamente un cambio de nombres: a cada elemento de $G$ le corresponde un único elemento de $G'$, y la tabla de Cayley de $G$, con los nombres cambiados, es la de $G'$. Por eso, dos grupos isomorfos tienen todas las propiedades que dependen solo de la operación: el mismo orden, los mismos órdenes de elementos, y uno es abeliano o cíclico si y solo si el otro lo es.

>[!general] Los isomorfismos conservan el orden de los elementos
>>[!teorema] Teorema
>> Sea $\varphi: G \to G'$ un isomorfismo. Para todo $a \in G$, $\mathrm{ord}(\varphi(a))=\mathrm{ord}(a)$, incluido el caso en que ambos son infinitos.
>
>>[!demostracion] Demostración
>> Sea $a \in G$ y $n \in \mathbb{N}$. Por las **propiedades de los homomorfismos**, $\varphi(a)^n=\varphi(a^n)$. Si $a^n=e$, entonces $\varphi(a)^n=\varphi(e)=e'$. Si $\varphi(a)^n=e'$, entonces $\varphi(a^n)=e'$, así que $a^n \in \ker \varphi$, y como $\varphi$ es inyectivo, por **inyectividad y núcleo**, $a^n=e$. Luego $a^n=e \iff \varphi(a)^n=e'$ para todo $n \in \mathbb{N}$, y los dos órdenes coinciden.

Esto permite demostrar que dos grupos **no** son isomorfos. Por ejemplo, $\mathbb{Z}_4 \not\cong V$, porque $\mathbb{Z}_4$ tiene un elemento de orden $4$ y $V$ no. Y $\mathbb{Z}_6 \not\cong D_3$, aunque ambos tienen $6$ elementos, porque $\mathbb{Z}_6$ es abeliano y $D_3$ no.

## Las rotaciones y los enteros módulo n

Ahora podemos demostrar lo que anunciamos en [[Grupo aditivo de enteros mod n]].

>[!general] Rotaciones y enteros módulo $n$
>>[!teorema] Teorema
>> Sea $R_n=\langle r \rangle \leq D_n$ el subgrupo de rotaciones. Luego $(\mathbb{Z}_n,+) \cong (R_n,\circ)$.
>
>>[!demostracion] Demostración
>> Definimos $\varphi: \mathbb{Z}_n \to R_n$ por $\varphi([k])=r^k$. Primero hay que ver que está **bien definida**, ya que $[k]$ tiene muchos nombres. Si $[k]=[k']$, por la **igualdad de clases**, $k \equiv k' \pmod{n}$, y como $\mathrm{ord}(r)=n$, por **potencias iguales**, $r^k=r^{k'}$. Luego $\varphi([k])$ no depende del nombre de la clase.
>>
>> Es un homomorfismo: $\varphi([a]+[b])=\varphi([a+b])=r^{a+b}=r^a \circ r^b=\varphi([a]) \circ \varphi([b])$.
>>
>> Es sobreyectivo, porque todo elemento de $R_n$ es de la forma $r^k=\varphi([k])$. Es inyectivo, porque si $[k] \in \ker \varphi$, entonces $r^k=e$, y por **potencias que dan el neutro**, $n \mid k$, así que $[k]=[0]$. Por **inyectividad y núcleo**, $\varphi$ es inyectivo.
>>
>> Por lo tanto $\varphi$ es un isomorfismo, y $\mathbb{Z}_n \cong R_n$.

## Clasificación de los grupos cíclicos

La misma demostración funciona para cualquier grupo cíclico, y nos dice que solo hay un grupo cíclico de cada tamaño:

>[!general] Clasificación de los grupos cíclicos
>>[!teorema] Teorema
>> Sea $G=\langle a \rangle$ un grupo cíclico. Si $|G|=n$, entonces $G \cong \mathbb{Z}_n$. Si $G$ es infinito, entonces $G \cong \mathbb{Z}$.
>
>>[!demostracion] Demostración
>> Si $|G|=n$, por el **tamaño del subgrupo generado**, $\mathrm{ord}(a)=n$. La función $\varphi: \mathbb{Z}_n \to G$ con $\varphi([k])=a^k$ es un isomorfismo con exactamente la misma demostración del teorema anterior, cambiando $r$ por $a$.
>>
>> Si $G$ es infinito, $a$ tiene orden infinito, porque si tuviera orden $n$, $G=\langle a \rangle$ tendría $n$ elementos. Definimos $\psi: \mathbb{Z} \to G$ por $\psi(k)=a^k$. Por **suma de exponentes**, $\psi(j+k)=a^{j+k}=a^j·a^k=\psi(j)·\psi(k)$, así que es un homomorfismo. Es sobreyectivo porque $G=\{a^k \mid k \in \mathbb{Z}\}$. Para la inyectividad, sea $k \in \ker \psi$, es decir, $a^k=e$. Si $k>0$, $a$ tendría orden finito. Si $k<0$, $a^{-k}=(a^k)^{-1}=e$ con $-k>0$, y otra vez $a$ tendría orden finito. Luego $k=0$, y por **inyectividad y núcleo**, $\psi$ es inyectivo. Por lo tanto $G \cong \mathbb{Z}$.

En otras palabras, para conocer un grupo cíclico basta saber cuántos elementos tiene. Todo lo que demostramos en [[Grupos cíclicos]] para $\mathbb{Z}_n$ vale, a través del isomorfismo, para cualquier grupo cíclico de $n$ elementos.

## Homomorfismos que salen de un grupo cíclico

Para definir un homomorfismo desde un grupo cíclico no hay que decir a dónde va cada elemento: basta decir a dónde va el generador, porque todo lo demás son potencias suyas, y por las **propiedades de los homomorfismos**, las potencias van a las potencias. La única condición es que la imagen del generador respete la relación que el generador cumple. En $\mathbb{Z}_n$, esa relación es que sumar $[1]$ consigo mismo $n$ veces da $[0]$.

>[!general] Homomorfismos desde $\mathbb{Z}_n$
>>[!teorema] Teorema
>> Sea $x \in G'$. Existe un homomorfismo $\varphi: \mathbb{Z}_n \to G'$ con $\varphi([1])=x$ si y solo si $x^n=e'$. En ese caso es único, y está dado por $\varphi([k])=x^k$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Sea $\varphi$ un homomorfismo con $\varphi([1])=x$. Por los **múltiplos de $[1]$** de [[Grupo aditivo de enteros mod n]], $[k]=k[1]$ para todo $k \in \mathbb{N}$, y por las **propiedades de los homomorfismos**, escritas en notación aditiva a la izquierda, $\varphi([k])=\varphi(k[1])=\varphi([1])^k=x^k$. Además, $\varphi([0])=e'=x^0$. Luego $\varphi$ está obligado a ser $\varphi([k])=x^k$, así que es único. En particular, $e'=\varphi([0])=\varphi([n])=x^n$.
>> - _Sentido $\Leftarrow$_: Supongamos que $x^n=e'$, y definamos $\varphi([k])=x^k$. Está **bien definida**: si $[k]=[k']$, entonces $k'=k+tn$ para algún $t \in \mathbb{Z}$, y por **suma** y **producto de exponentes**, $x^{k'}=x^k*(x^n)^t=x^k*e'=x^k$. Es un **homomorfismo**: $\varphi([a]+[b])=\varphi([a+b])=x^{a+b}=x^a*x^b=\varphi([a])*\varphi([b])$. Y cumple $\varphi([1])=x$.

Por ejemplo, busquemos los homomorfismos de $\mathbb{Z}_6$ en $\mathbb{Z}_4$. En notación aditiva, la condición es $6x=[0]$ en $\mathbb{Z}_4$. Probando los cuatro elementos: $6[0]=[0]$, $6[1]=[6]=[2]$, $6[2]=[12]=[0]$ y $6[3]=[18]=[2]$. Luego solo sirven $x=[0]$ y $x=[2]$, y hay exactamente dos homomorfismos: el trivial y $\varphi([k])=[2k]$. Ninguno de los dos es sobreyectivo, algo que en [[Primer teorema de isomorfía]] veremos de otra forma.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\cong$ es reflexiva, simétrica y transitiva.
>>[!demostracion]- Solución
>> 1. La identidad $\mathrm{id}: G \to G$ es biyectiva y cumple $\mathrm{id}(a·b)=a·b=\mathrm{id}(a)·\mathrm{id}(b)$, así que $G \cong G$.
>> 2. Sea $\varphi: G \to G'$ un isomorfismo. Como es biyectivo, tiene una función inversa $\varphi^{-1}: G' \to G$, también biyectiva. Sean $x,y \in G'$, con $x=\varphi(a)$ e $y=\varphi(b)$. Luego $\varphi^{-1}(x*y)=\varphi^{-1}(\varphi(a)*\varphi(b))=\varphi^{-1}(\varphi(a·b))=a·b=\varphi^{-1}(x)·\varphi^{-1}(y)$. Así, $\varphi^{-1}$ es un isomorfismo y $G' \cong G$.
>> 3. Sean $\varphi: G \to G'$ y $\psi: G' \to G''$ isomorfismos. La composición de biyecciones es biyectiva, y $\psi(\varphi(a·b))=\psi(\varphi(a)*\varphi(b))=\psi(\varphi(a))\star\psi(\varphi(b))$, donde $\star$ es la operación de $G''$. Luego $\psi \circ \varphi$ es un isomorfismo y $G \cong G''$.
>>
>> Por eso se suele decir que $\cong$ se comporta como una relación de equivalencia entre grupos.

>[!ejercicio] Ejercicio
> Demuestra que $\exp: (\mathbb{R},+) \to (\mathbb{R}^+,·)$ es un isomorfismo.
>>[!demostracion]- Solución
>> Ya vimos que es un homomorfismo. Es inyectivo porque su núcleo es $\{x \in \mathbb{R} \mid e^x=1\}=\{0\}$, que es el neutro de $(\mathbb{R},+)$. Es sobreyectivo porque, para todo $y \in \mathbb{R}^+$, $x=\ln y$ cumple $e^x=y$. Luego $\exp$ es un isomorfismo, y $(\mathbb{R},+) \cong (\mathbb{R}^+,·)$. Su inverso es $\ln$, que convierte productos en sumas: $\ln(xy)=\ln x+\ln y$.

>[!ejercicio] Ejercicio
> Demuestra que la función $\varphi: G \to G$ definida por $\varphi(x)=x^{-1}$ es un homomorfismo si y solo si $G$ es abeliano.
>>[!demostracion]- Solución
>> Por **inverso del producto**, $\varphi(a·b)=(a·b)^{-1}=b^{-1}·a^{-1}$, mientras que $\varphi(a)·\varphi(b)=a^{-1}·b^{-1}$.
>>
>> Si $G$ es abeliano, $b^{-1}·a^{-1}=a^{-1}·b^{-1}$, así que $\varphi$ es un homomorfismo. Recíprocamente, si $\varphi$ es un homomorfismo, para todo $a,b \in G$ se cumple $b^{-1}·a^{-1}=a^{-1}·b^{-1}$. Aplicando esto a $a^{-1}$ y $b^{-1}$, que también son elementos de $G$, y usando **inverso del inverso**, obtenemos $b·a=a·b$. Luego $G$ es abeliano.
