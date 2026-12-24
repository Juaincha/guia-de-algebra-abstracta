---
description: "Por qué un funtor adjunto por la derecha lleva límites en límites, y uno adjunto por la izquierda lleva colímites en colímites: el conjunto subyacente de un producto de grupos es el producto de los conjuntos, el grupo libre de una unión disjunta es un producto libre, y el olvido no puede tener un adjunto por la derecha."
---
En [[Objetos libres y adjunciones]] vimos que el grupo libre $F$ es adjunto por la izquierda del olvido $U: \mathbf{Grp} \to \mathbf{Set}$, y en [[Límites y colímites]] vimos los productos, los igualadores y sus duales. Hay hechos que parecen sueltos: el conjunto subyacente de $G \times H$ es el producto cartesiano de los conjuntos, y el núcleo de un homomorfismo es, como conjunto, la preimagen del neutro. En este artículo vemos que ambos son casos de un solo teorema: los adjuntos por la derecha conservan los límites. Es una de las razones por las que las adjunciones son tan útiles.

En todo el artículo, $F: \mathcal{D} \to \mathcal{C}$ es adjunto por la izquierda de $U: \mathcal{C} \to \mathcal{D}$, con la biyección natural

$$
\mathrm{Hom}_{\mathcal{C}}(F(S),X) \cong \mathrm{Hom}_{\mathcal{D}}(S,U(X)).
$$

Para una flecha $k: F(S) \to X$, escribimos $k^\sharp: S \to U(X)$ para la que le corresponde, y para $s: S \to U(X)$, escribimos $s^\flat: F(S) \to X$. Que la biyección sea natural en $X$ dice que, para una flecha $d: X \to X'$, se tiene $(d \circ k)^\sharp=U(d) \circ k^\sharp$.

## El teorema

>[!general] Los adjuntos por la derecha preservan límites
>>[!teorema] Teorema
>> Si $(L,\ell_D)$ es un límite de un diagrama en $\mathcal{C}$, entonces $(U(L),U(\ell_D))$ es un límite del diagrama que se obtiene aplicando $U$ a todos sus objetos y flechas.
>
>>[!demostracion] Demostración
>> _Es un cono._ Para cada flecha $d: D \to D'$ del diagrama, $d \circ \ell_D=\ell_{D'}$, y aplicando $U$, que respeta composiciones, $U(d) \circ U(\ell_D)=U(\ell_{D'})$.
>>
>> _Todo cono pasa por él._ Sea $(S,s_D)$ un cono sobre el diagrama con $U$ aplicado, es decir, $s_D: S \to U(D)$ con $U(d) \circ s_D=s_{D'}$. Pasando al otro lado de la biyección, las flechas $s_D^\flat: F(S) \to D$ forman un cono sobre el diagrama original: por la naturalidad, $d \circ s_D^\flat$ corresponde a $U(d) \circ s_D=s_{D'}$, así que $d \circ s_D^\flat=s_{D'}^\flat$. Como $L$ es un límite, hay una única $h: F(S) \to L$ con $\ell_D \circ h=s_D^\flat$ para todo $D$. Volviendo, $h^\sharp: S \to U(L)$ cumple $U(\ell_D) \circ h^\sharp=(\ell_D \circ h)^\sharp=s_D$.
>>
>> _De una única manera._ Si $t: S \to U(L)$ también cumple $U(\ell_D) \circ t=s_D$, entonces $(\ell_D \circ t^\flat)^\sharp=U(\ell_D) \circ t=s_D$, así que $\ell_D \circ t^\flat=s_D^\flat$. Por la unicidad de $h$, $t^\flat=h$, y como la biyección es biyectiva, $t=h^\sharp$.

Dualmente, invirtiendo todas las flechas:

>[!general] Los adjuntos por la izquierda preservan colímites
>>[!teorema] Teorema
>> Si $F$ es adjunto por la izquierda de algún funtor, entonces $F$ lleva colímites en colímites.

La demostración es la misma, leyendo cada flecha al revés y usando la naturalidad en $S$ en vez de en $X$.

## Ejemplos

**El olvido y los productos.** $U: \mathbf{Grp} \to \mathbf{Set}$ tiene un adjunto por la izquierda, el grupo libre, así que preserva productos: el conjunto subyacente de $G \times H$ es el producto de los conjuntos $G$ y $H$, que es justamente como se definió el [[Producto directo de grupos]]. También preserva igualadores: el igualador de $f,g: G \to H$ en $\mathbf{Grp}$ es el conjunto $\{x \mid f(x)=g(x)\}$, el mismo que en $\mathbf{Set}$.

**El libre y los coproductos.** El grupo libre $F$ es adjunto por la izquierda, así que preserva coproductos. En $\mathbf{Set}$, el coproducto es la unión disjunta. En $\mathbf{Grp}$, el coproducto de dos grupos es su **producto libre**, el grupo de las palabras alternadas en los dos. El teorema dice que $F(S \sqcup T) \cong F(S) * F(T)$: el grupo libre en $S \sqcup T$ es el producto libre de los grupos libres. Por ejemplo, como el grupo libre en una letra es $\mathbb{Z}$, por [[Grupos libres]], el grupo libre en dos letras es el producto libre $\mathbb{Z} * \mathbb{Z}$.

**El lado importa.** El grupo libre preserva colímites, pero no tiene por qué preservar límites. Con $S=\{a\}$ y $T=\{b\}$, el producto en $\mathbf{Set}$ es $S \times T=\{(a,b)\}$, de un elemento, así que $F(S \times T) \cong \mathbb{Z}$. En cambio, $F(S) \times F(T) \cong \mathbb{Z} \times \mathbb{Z}$, que no es cíclico: si $(m,n)$ lo generara, tendríamos $(1,0)=k(m,n)$ y $(0,1)=k'(m,n)$ para algunos enteros $k,k'$; la primera igualdad da $k \neq 0$ y $n=0$, y la segunda da $k'n=1$, una contradicción. Así, $F$ no lleva el producto de $\mathbf{Set}$ al de $\mathbf{Grp}$, y por el teorema, $F$ no es adjunto por la derecha de ningún funtor.

**Un funtor que no es adjunto.** El teorema también sirve para mostrar que un funtor **no** tiene adjunto. El olvido $U: \mathbf{Ab} \to \mathbf{Set}$ no preserva coproductos: en $\mathbf{Ab}$, el coproducto de $\mathbb{Z}$ consigo mismo es $\mathbb{Z} \oplus \mathbb{Z}$, que tiene infinitos elementos más que la unión disjunta de dos copias de $\mathbb{Z}$; por ejemplo, $(1,1)$ no está en ninguna de las dos copias. Luego $U$ no es adjunto por la izquierda de ningún funtor.

![[categorias-adjuntos-limites.svg|Dos columnas. A la izquierda, el olvido U, de los grupos a los conjuntos, con una flecha que lleva el producto G por H al producto de los conjuntos U de G y U de H. A la derecha, el grupo libre F, de los conjuntos a los grupos, con una flecha que lleva la unión disjunta de S y T al producto libre de F de S y F de T|560]]

*El olvido, adjunto por la derecha, conserva productos; el grupo libre, adjunto por la izquierda, conserva coproductos.*

## Ejercicios

>[!ejercicio] Ejercicio
> Usa el teorema para demostrar que el olvido $U: \mathbf{Grp} \to \mathbf{Set}$ lleva el objeto terminal en el objeto terminal.
>>[!demostracion]- Solución
>> El objeto terminal es el límite del diagrama vacío, por [[Límites y colímites]]. Como $U$ tiene un adjunto por la izquierda, preserva ese límite, así que $U(\{e\})$, un conjunto de un elemento, es terminal en $\mathbf{Set}$, como debía ser.

>[!ejercicio] Ejercicio
> Demuestra que el grupo libre en el conjunto vacío es el grupo trivial, usando el teorema.
>>[!demostracion]- Solución
>> El conjunto vacío es el colímite del diagrama vacío en $\mathbf{Set}$, su objeto inicial. Como $F$ es adjunto por la izquierda, $F(\emptyset)$ es el objeto inicial de $\mathbf{Grp}$, que es el grupo trivial: de él sale exactamente un homomorfismo hacia cada grupo.

>[!ejercicio] Ejercicio
> El abelianizado $G \mapsto G^{\mathrm{ab}}$ es adjunto por la izquierda de la inclusión $\mathbf{Ab} \to \mathbf{Grp}$. ¿Qué dice el teorema del abelianizado de un producto libre?
>>[!demostracion]- Solución
>> El abelianizado preserva coproductos. El coproducto en $\mathbf{Grp}$ es el producto libre, y en $\mathbf{Ab}$ es la suma directa, así que $(G * H)^{\mathrm{ab}} \cong G^{\mathrm{ab}} \oplus H^{\mathrm{ab}}$. Por ejemplo, el abelianizado del grupo libre en dos letras, $\mathbb{Z} * \mathbb{Z}$, es $\mathbb{Z} \oplus \mathbb{Z}$.
