---
description: "Los automorfismos de un grupo, los internos, que son las conjugaciones, el isomorfismo entre los automorfismos internos y el cociente por el centro, y los grupos de automorfismos de S_3, D_4 y el grupo de Klein."
---
Un automorfismo de un grupo es una forma de renombrar sus elementos sin cambiar la tabla de multiplicación. En [[Productos semidirectos]] usamos los automorfismos de $\mathbb{Z}_n$ para armar grupos nuevos. En este artículo vemos que todo grupo trae algunos automorfismos de fábrica, las conjugaciones, cuántos son, y cómo se compara eso con todos los automorfismos en tres ejemplos.

En todo el artículo, $(G,·)$ es un grupo con neutro $e$.

## Repaso

- Un **automorfismo** de $G$ es un isomorfismo $G \to G$. Los automorfismos de $G$ forman un grupo con la composición, $\mathrm{Aut}(G)$.
- El **centro** $Z(G)$ es el conjunto de los elementos que conmutan con todos, y es un subgrupo normal.
- El **primer teorema de isomorfía**, de [[Primer teorema de isomorfía]]: si $\varphi:G \to G'$ es un homomorfismo, $G/\ker\varphi \cong \mathrm{Im}\,\varphi$.

## La conjugación es un automorfismo

>[!definicion] Definición
> Para $a \in G$, la **conjugación por $a$** es la función $c_a:G \to G$, $c_a(x)=a·x·a^{-1}$.

>[!general] La conjugación es un automorfismo
>>[!teorema] Teorema
>> Para todo $a \in G$, $c_a$ es un automorfismo de $G$, y $c_a \circ c_b=c_{a·b}$ para todo $a,b \in G$.
>
>>[!demostracion] Demostración
>> Es un homomorfismo: $c_a(x·y)=a·x·y·a^{-1}=(a·x·a^{-1})·(a·y·a^{-1})=c_a(x)·c_a(y)$, intercalando $a^{-1}·a=e$. Además,
>> $$
>> c_a(c_b(x))=a·(b·x·b^{-1})·a^{-1}=(a·b)·x·(a·b)^{-1}=c_{a·b}(x).
>> $$
>> En particular, $c_a \circ c_{a^{-1}}=c_e=\mathrm{id}$ y $c_{a^{-1}} \circ c_a=\mathrm{id}$, así que $c_a$ es biyectiva, con inversa $c_{a^{-1}}$.

>[!definicion] Definición
> Los automorfismos de la forma $c_a$ se llaman **internos**, y forman el conjunto $\mathrm{Inn}(G)=\{c_a : a \in G\}$.

La conjugación ya apareció varias veces: en la definición de subgrupo normal, en [[Subgrupos normales y grupos cociente]], que dice que $a·N·a^{-1}=N$ para todo $a$, y en las clases de conjugación de [[Ecuación de clases y centro de un grupo]]. Lo nuevo es mirar cada $c_a$ como un objeto en sí mismo.

## Cuántos automorfismos internos hay

Elementos distintos pueden dar la misma conjugación. En un grupo abeliano, $c_a(x)=a·x·a^{-1}=x$ para todo $a$, así que todas las conjugaciones son la identidad. El teorema siguiente dice exactamente cuántas hay.

>[!general] Automorfismos internos y centro
>>[!teorema] Teorema
>> La función $c:G \to \mathrm{Aut}(G)$, $a \mapsto c_a$, es un homomorfismo con núcleo $Z(G)$ e imagen $\mathrm{Inn}(G)$. En consecuencia, $\mathrm{Inn}(G)$ es un subgrupo de $\mathrm{Aut}(G)$, y
>> $$
>> \mathrm{Inn}(G) \cong G/Z(G).
>> $$
>
>>[!demostracion] Demostración
>> Por **la conjugación es un automorfismo**, $c_{a·b}=c_a \circ c_b$, así que $c$ es un homomorfismo. Su núcleo son los $a$ con $c_a=\mathrm{id}$, es decir, con $a·x·a^{-1}=x$ para todo $x$, que son los elementos de $Z(G)$. Su imagen es $\mathrm{Inn}(G)$, que por lo tanto es un subgrupo. Por el **primer teorema de isomorfía**, $G/Z(G) \cong \mathrm{Inn}(G)$.

>[!general] Los automorfismos internos forman un subgrupo normal
>>[!teorema] Teorema
>> Para todo $\varphi \in \mathrm{Aut}(G)$ y $a \in G$, $\varphi \circ c_a \circ \varphi^{-1}=c_{\varphi(a)}$. En particular, $\mathrm{Inn}(G)$ es normal en $\mathrm{Aut}(G)$.
>
>>[!demostracion] Demostración
>> Para $x \in G$, como $\varphi$ es un homomorfismo,
>> $$
>> \varphi\big(c_a(\varphi^{-1}(x))\big)=\varphi(a)·\varphi(\varphi^{-1}(x))·\varphi(a^{-1})=\varphi(a)·x·\varphi(a)^{-1}=c_{\varphi(a)}(x).
>> $$
>> Así, conjugar un automorfismo interno por cualquier automorfismo da otro automorfismo interno.

El cociente $\mathrm{Out}(G)=\mathrm{Aut}(G)/\mathrm{Inn}(G)$ se llama el grupo de **automorfismos externos**. Mide cuántos automorfismos hay "además" de las conjugaciones.

## Tres ejemplos

**El grupo de Klein.** Sea $V=\{e,a,b,c\}$, donde cada elemento distinto de $e$ tiene orden $2$ y el producto de dos distintos es el tercero, como en [[Grupos de orden pequeño]]. Como $V$ es abeliano, $\mathrm{Inn}(V)$ es trivial. Pero hay muchos automorfismos:

>[!general] Los automorfismos del grupo de Klein
>>[!teorema] Teorema
>> $\mathrm{Aut}(V) \cong S_3$: cada permutación de $\{a,b,c\}$, dejando fijo a $e$, es un automorfismo, y no hay otros.
>
>>[!demostracion] Demostración
>> Un automorfismo deja fijo a $e$ y lleva elementos de orden $2$ en elementos de orden $2$, así que permuta $\{a,b,c\}$. Además, queda determinado por esa permutación, así que $\mathrm{Aut}(V)$ es a lo más $S_3$. Al revés, sea $\sigma$ una permutación de $\{a,b,c\}$, extendida con $\sigma(e)=e$. Para ver que es un homomorfismo, hay que revisar $\sigma(x·y)=\sigma(x)·\sigma(y)$. Si $x$ o $y$ es $e$, o si $x=y$, es inmediato, porque $x·x=e$ y $\sigma(x)·\sigma(x)=e$. Si $x$ e $y$ son distintos y distintos de $e$, $x·y$ es el tercero, $z$, y $\sigma(x),\sigma(y)$ son dos distintos, cuyo producto es el tercero, que es $\sigma(z)$, porque $\sigma$ es biyectiva. Luego toda permutación es un automorfismo, y la composición de automorfismos es la composición de permutaciones.

![[grupos-automorfismos-klein.svg|El grupo de Klein dibujado con e al centro y a, b y c en los vértices de un triángulo; una flecha naranja lleva c hacia a, como en un giro de los tres vértices, y una flecha azul de dos puntas intercambia a y b dejando c fijo|420]]

*Los automorfismos de $V$ son las simetrías del triángulo $a,b,c$: tres rotaciones y tres reflexiones, que forman $S_3$.*

Así, el grupo de Klein, que es abeliano y muy pequeño, tiene un grupo de automorfismos no abeliano, y $\mathrm{Out}(V) \cong S_3$.

**El grupo simétrico $S_3$.** Su centro es trivial, porque ninguna permutación distinta de la identidad conmuta con todas. Por **automorfismos internos y centro**, $\mathrm{Inn}(S_3) \cong S_3$, con $6$ elementos. Un automorfismo lleva las tres transposiciones, que son los elementos de orden $2$, en sí mismas, y como generan $S_3$, queda determinado por cómo las permuta. Así, $|\mathrm{Aut}(S_3)| \leq 3!=6$, y como ya hay $6$ internos, $\mathrm{Aut}(S_3)=\mathrm{Inn}(S_3) \cong S_3$: todos los automorfismos de $S_3$ son conjugaciones.

**El grupo diedral $D_4$.** Su centro es $\{e,r^2\}$: la rotación de media vuelta conmuta con todo, y los demás elementos no. Por **automorfismos internos y centro**, $\mathrm{Inn}(D_4) \cong D_4/\{e,r^2\}$, que tiene orden $4$. Ese cociente no es cíclico, porque el cuadrado de cada elemento de $D_4$ está en $\{e,r^2\}$, así que es el grupo de Klein. En este caso sí hay automorfismos externos: la función que fija $r$ y manda $s$ en $s·r$ es un automorfismo que no es interno, como se ve en los ejercicios.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que si $G/Z(G)$ es cíclico, entonces $\mathrm{Inn}(G)$ es trivial, y deduce el resultado **si G/Z(G) es cíclico, G es abeliano** de [[Ecuación de clases y centro de un grupo]].
>>[!demostracion]- Solución
>> $\mathrm{Inn}(G) \cong G/Z(G)$ es cíclico, generado por algún $c_g$. Para $a,b \in G$, $c_a=c_g^m=c_{g^m}$ y $c_b=c_{g^k}$, así que $a=g^m·z$ y $b=g^k·w$ con $z,w \in Z(G)$, porque el núcleo de $c$ es $Z(G)$. Entonces $a$ y $b$ conmutan, porque $g^m$ y $g^k$ conmutan y $z,w$ conmutan con todo. Luego $G$ es abeliano, $Z(G)=G$, y $\mathrm{Inn}(G) \cong G/G$ es trivial.

>[!ejercicio] Ejercicio
> Demuestra que la función $\varphi:D_4 \to D_4$ con $\varphi(r^k)=r^k$ y $\varphi(s·r^k)=s·r^{k+1}$ es un automorfismo que no es interno.
>>[!demostracion]- Solución
>> Las imágenes $\varphi(r)=r$ y $\varphi(s)=s·r$ cumplen las mismas relaciones que $r$ y $s$: $r^4=e$, $(s·r)^2=e$, porque $s·r$ es una reflexión, y $(s·r)·r·(s·r)=s·r·r·s·r=s·r^2·s·r=r^{-2}·r=r^{-1}$, usando $s·r^2·s=r^{-2}$. Con eso, $\varphi$ es un homomorfismo, y es biyectiva porque solo desplaza las reflexiones. No es interno: una conjugación lleva cada elemento a uno de su misma clase de conjugación, y en $D_4$ las clases de $s$ y de $s·r$ son distintas, $\{s,s·r^2\}$ y $\{s·r,s·r^3\}$. Pero $\varphi(s)=s·r$.

>[!ejercicio] Ejercicio
> Calcula $|\mathrm{Inn}(G)|$ para $G=Q_8$, el grupo de los cuaterniones, sabiendo que $Z(Q_8)=\{\pm 1\}$.
>>[!demostracion]- Solución
>> Por **automorfismos internos y centro**, $|\mathrm{Inn}(Q_8)|=|Q_8|/|Z(Q_8)|=8/2=4$. Como el cuadrado de cada elemento de $Q_8$ es $\pm 1$, el cociente tiene todos sus elementos de orden a lo más $2$, así que $\mathrm{Inn}(Q_8)$ es el grupo de Klein.
