---
description: "Los funtores, que son las flechas entre categorías: mandan objetos en objetos y flechas en flechas respetando la composición, con los ejemplos del olvido, las unidades de un anillo, el abelianizado y el grupo de Galois, que invierte las flechas."
---
Una categoría es un universo de objetos y flechas. Un funtor es una manera de traducir un universo a otro: manda cada objeto a un objeto y cada flecha a una flecha, sin romper las composiciones. Muchas construcciones de la guía, como el grupo de unidades de un anillo o el grupo de Galois de una extensión, resultan ser funtores, y eso explica por qué se comportan bien con los homomorfismos.

## La definición

>[!definicion] Definición
> Sean $\mathcal{C}$ y $\mathcal{D}$ categorías. Un **funtor** $F: \mathcal{C} \to \mathcal{D}$ asigna:
> 1. A cada objeto $A$ de $\mathcal{C}$, un objeto $F(A)$ de $\mathcal{D}$.
> 2. A cada flecha $f: A \to B$ de $\mathcal{C}$, una flecha $F(f): F(A) \to F(B)$ de $\mathcal{D}$.
>
> de modo que $F(g \circ f)=F(g) \circ F(f)$ y $F(\mathrm{id}_A)=\mathrm{id}_{F(A)}$.

>[!general] Los funtores conservan los isomorfismos
>>[!teorema] Teorema
>> Si $f: A \to B$ es un isomorfismo y $F$ es un funtor, $F(f)$ es un isomorfismo, con $F(f)^{-1}=F(f^{-1})$. En particular, si $A \cong B$, entonces $F(A) \cong F(B)$.
>
>>[!demostracion] Demostración
>> $F(f^{-1}) \circ F(f)=F(f^{-1} \circ f)=F(\mathrm{id}_A)=\mathrm{id}_{F(A)}$, y del mismo modo en el otro orden.

Este teorema es la manera más común de demostrar que dos objetos **no** son isomorfos: basta encontrar un funtor que los mande a objetos que no lo son.

## Ejemplos

- **Funtores de olvido.** $U: \mathbf{Grp} \to \mathbf{Set}$ manda cada grupo a su conjunto de elementos y cada homomorfismo a la misma función, olvidando la estructura. Hay olvidos parecidos de $\mathbf{Ring}$ a $\mathbf{Ab}$, que olvida la multiplicación, y de $R\text{-}\mathbf{Mod}$ a $\mathbf{Ab}$.
- **Las unidades de un anillo.** $(\,)^{\times}: \mathbf{Ring} \to \mathbf{Grp}$ manda $R$ a su grupo de unidades $R^{\times}$, de [[Definición de anillo]], y un homomorfismo $\varphi: R \to S$ a su restricción $R^{\times} \to S^{\times}$, que tiene sentido porque si $uv=1$, entonces $\varphi(u)\varphi(v)=1$. Las restricciones se componen como los homomorfismos. Por ejemplo, la reducción módulo $5$, $\mathbb{Z} \to \mathbb{Z}_5$, manda las unidades $\{\pm 1\}$ de $\mathbb{Z}$ en $\{[1],[4]\}$, un subgrupo de $\mathbb{Z}_5^{\times}=\{[1],[2],[3],[4]\}$.
- **Matrices invertibles.** Para cada $n$, $GL_n: \mathbf{Ring} \to \mathbf{Grp}$ manda $R$ al grupo de las matrices invertibles de $n \times n$ con entradas en $R$, y $\varphi$ a la función que aplica $\varphi$ a cada entrada.
- **El abelianizado.** Para un grupo $G$, sea $[G,G]$ el subgrupo generado por los **conmutadores** $aba^{-1}b^{-1}$. Es normal, porque conjugar un conmutador da otro conmutador,
$$
g\,(aba^{-1}b^{-1})\,g^{-1}=(gag^{-1})(gbg^{-1})(gag^{-1})^{-1}(gbg^{-1})^{-1},
$$
y como conjugar respeta productos, conjugar un producto de conmutadores da un producto de conmutadores. El cociente $G^{\mathrm{ab}}=G/[G,G]$ es abeliano: en el cociente, $ab=ba$ porque $aba^{-1}b^{-1}$ es el neutro. Un homomorfismo $f: G \to H$ manda conmutadores en conmutadores, porque $f(aba^{-1}b^{-1})=f(a)f(b)f(a)^{-1}f(b)^{-1}$, así que $f([G,G]) \subseteq [H,H]$ e induce $G^{\mathrm{ab}} \to H^{\mathrm{ab}}$, $a[G,G] \mapsto f(a)[H,H]$. Esto da un funtor $\mathbf{Grp} \to \mathbf{Ab}$.
- **Un homomorfismo de grupos.** Si $G$ y $H$ son grupos vistos como categorías de un objeto, un funtor $G \to H$ es exactamente un homomorfismo: la condición $F(g \circ f)=F(g) \circ F(f)$ dice $F(gf)=F(g)F(f)$.
- **Una representación.** Del mismo modo, una representación de un grupo $G$, de [[Definición de representación]], es un funtor de la categoría de un objeto $G$ a $\mathbf{Vect}_{\mathbb{C}}$: manda el único objeto a un espacio $V$, y cada $g$ a una función lineal $V \to V$.

No toda construcción natural es un funtor. Para que lo sea, tiene que saber qué hacer con **todas** las flechas, no solo con los objetos. El centro $Z(G)$ de un grupo no lo es con la restricción de los homomorfismos: un homomorfismo $G \to H$ puede mandar un elemento central de $G$ a uno que no es central en $H$, como se ve en un ejercicio de [[Transformaciones naturales]]. En cambio, el grupo de unidades sí funciona, porque un homomorfismo de anillos siempre manda unidades en unidades.

## Funtores que invierten las flechas

>[!definicion] Definición
> Un **funtor contravariante** $F: \mathcal{C} \to \mathcal{D}$ manda cada $f: A \to B$ a una flecha $F(f): F(B) \to F(A)$, en sentido contrario, de modo que $F(g \circ f)=F(f) \circ F(g)$ y $F(\mathrm{id}_A)=\mathrm{id}_{F(A)}$.

- **El espacio dual.** Para un espacio vectorial $V$ sobre $K$, su **dual** $V^{\ast}$ es el espacio de las funciones lineales $V \to K$. Una función lineal $T: V \to W$ induce $T^{\ast}: W^{\ast} \to V^{\ast}$, $T^{\ast}(\lambda)=\lambda \circ T$, en sentido contrario. Se cumple $(S \circ T)^{\ast}(\lambda)=\lambda \circ S \circ T=T^{\ast}(S^{\ast}(\lambda))$.
- **Galois.** El **teorema fundamental de Galois**, de [[Teorema fundamental de Galois]], manda cada cuerpo intermedio $M$ al subgrupo $\mathrm{Gal}(L/M)$ e invierte las inclusiones. Viendo los cuerpos intermedios y los subgrupos como conjuntos ordenados, es decir, como categorías, esa correspondencia es un funtor contravariante, y como tiene un inverso que también lo es, las dos categorías son "la misma, al revés".

## Ejercicios

>[!ejercicio] Ejercicio
> Usa el funtor de unidades para demostrar que los anillos $\mathbb{Z}[x]$ y $\mathbb{Z}[i]$ no son isomorfos.
>>[!demostracion]- Solución
>> Si lo fueran, por **los funtores conservan los isomorfismos**, sus grupos de unidades serían isomorfos. Pero $\mathbb{Z}[x]^{\times}=\{\pm 1\}$, porque el grado de un producto es la suma de los grados, y $\mathbb{Z}[i]^{\times}=\{\pm 1,\pm i\}$, por [[Enteros de Gauss]]. Tienen $2$ y $4$ elementos.

>[!ejercicio] Ejercicio
> Calcula el abelianizado de $S_3$.
>>[!demostracion]- Solución
>> Los conmutadores son pares: $aba^{-1}b^{-1}$ tiene signo $\mathrm{sgn}(a)^2\mathrm{sgn}(b)^2=1$, así que $[S_3,S_3] \subseteq A_3$. Y $(1\,2)(1\,3)(1\,2)^{-1}(1\,3)^{-1}=(1\,2)(1\,3)(1\,2)(1\,3)$, que es un $3$-ciclo y genera $A_3$. Luego $[S_3,S_3]=A_3$ y $S_3^{\mathrm{ab}}=S_3/A_3 \cong \mathbb{Z}_2$.

>[!ejercicio] Ejercicio
> Demuestra que el funtor de olvido $U: \mathbf{Grp} \to \mathbf{Set}$ no tiene por qué reflejar isomorfismos de objetos: da dos grupos con el mismo conjunto de elementos que no sean isomorfos.
>>[!demostracion]- Solución
>> El conjunto $\{0,1,2,3\}$ con la suma módulo $4$ es $\mathbb{Z}_4$, y con la operación $(a,b) \mapsto$ la suma coordenada a coordenada de sus escrituras en base $2$, módulo $2$, es el grupo de Klein. Tienen el mismo conjunto, así que $U$ los manda al mismo objeto, pero no son isomorfos: $\mathbb{Z}_4$ tiene un elemento de orden $4$ y el grupo de Klein no.
