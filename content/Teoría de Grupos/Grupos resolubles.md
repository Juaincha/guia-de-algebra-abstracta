---
description: "Los grupos resolubles, que se construyen por pasos abelianos, los ejemplos S_3 y S_4, por qué los subgrupos y los cocientes de un resoluble son resolubles, y por qué S_n no es resoluble para n mayor o igual que 5."
---
Para saber cuándo una ecuación se resuelve con raíces, Galois necesitó una propiedad de grupos que hoy se llama ser resoluble. La idea es que un grupo resoluble se puede armar por pasos, donde cada paso es un grupo abeliano.

¿Por qué pasos abelianos? Resolver una ecuación con radicales es ir agregando raíces una a la vez: primero $\sqrt{d}$, después $\sqrt[3]{\cdots}$, y así. En [[Resolubilidad por radicales]] veremos que agregar una sola raíz $\sqrt[n]{a}$ produce una extensión cuyo grupo de Galois es abeliano, de hecho cíclico. Por el [[Teorema fundamental de Galois]], una torre de cuerpos corresponde a una cadena de subgrupos, así que una fórmula con radicales da una cadena de subgrupos con pasos abelianos. La definición que sigue captura exactamente eso.

## Definición

>[!definicion] Definición
> Un grupo $G$ es **resoluble** si existe una cadena de subgrupos
>
> $$
> \{e\}=G_0 \trianglelefteq G_1 \trianglelefteq \cdots \trianglelefteq G_n=G
> $$
>
> en la que cada $G_{i-1}$ es normal en $G_i$ y cada cociente $G_i/G_{i-1}$ es abeliano.

No se pide que $G_{i-1}$ sea normal en todo $G$, solo en el siguiente de la cadena.

**Ejemplos.**
- Todo grupo abeliano es resoluble, con la cadena $\{e\} \trianglelefteq G$.
- $S_3$ es resoluble, con $\{e\} \trianglelefteq A_3 \trianglelefteq S_3$: $A_3$ es normal por tener índice $2$, $A_3 \cong \mathbb{Z}_3$ es abeliano y $S_3/A_3 \cong \mathbb{Z}_2$ es abeliano.
- $S_4$ es resoluble, con $\{e\} \trianglelefteq V \trianglelefteq A_4 \trianglelefteq S_4$, donde $V=\{e,(1\,2)(3\,4),(1\,3)(2\,4),(1\,4)(2\,3)\}$ es el grupo de Klein. $V$ es abeliano y es normal en $A_4$, porque conjugar un producto de dos transposiciones disjuntas da otro producto así, por **conjugar un ciclo es renombrar sus elementos** de [[Grupos simples]]. El cociente $A_4/V$ tiene orden $3$, así que es cíclico, y $S_4/A_4$ tiene orden $2$.

![[grupos-resoluble-s4.svg|Una columna con S4 arriba, luego A4, V y la identidad abajo, con sus órdenes 24, 12, 4 y 1 a la izquierda; junto a cada tramo, en una caja de color, el cociente: S4 sobre A4 isomorfo a Z2, A4 sobre V isomorfo a Z3, y V isomorfo a Z2 por Z2|440]]

*La cadena de $S_4$. Cada tramo es un paso abeliano: el cociente de cada grupo por el siguiente, en las cajas turquesa, naranja y verde, es $\mathbb{Z}_2$, $\mathbb{Z}_3$ o $\mathbb{Z}_2 \times \mathbb{Z}_2$. Los órdenes, a la izquierda, se dividen en cada paso por el orden del cociente.*

La cadena se puede alargar: $\{e\} \trianglelefteq \langle(1\,2)(3\,4)\rangle \trianglelefteq V \trianglelefteq A_4 \trianglelefteq S_4$ también cumple la definición, porque $V$ es abeliano y todos sus subgrupos son normales en él. Pero $\langle(1\,2)(3\,4)\rangle$ no es normal en $S_4$: conjugando $(1\,2)(3\,4)$ por $(1\,3)$ se obtiene $(3\,2)(1\,4)$, que no está en ese subgrupo. Por eso la definición solo pide normalidad en el paso siguiente.

## Subgrupos y cocientes

>[!general] Los subgrupos de un resoluble son resolubles
>>[!teorema] Teorema
>> Si $G$ es resoluble y $H \leq G$, entonces $H$ es resoluble.
>
>>[!demostracion] Demostración
>> Sea $\{e\}=G_0 \trianglelefteq \cdots \trianglelefteq G_n=G$ una cadena como en la definición, y sea $H_i=H \cap G_i$. Si $h \in H_{i}$ y $x \in H_{i-1}$, entonces $hxh^{-1} \in H$ y, como $G_{i-1}$ es normal en $G_i$, $hxh^{-1} \in G_{i-1}$, así que $H_{i-1} \trianglelefteq H_i$. Para ver que $H_i/H_{i-1}$ es abeliano, consideremos el homomorfismo $H_i \to G_i/G_{i-1}$, $h \mapsto hG_{i-1}$. Su núcleo es $H_i \cap G_{i-1}=H_{i-1}$, así que, por el [[Primer teorema de isomorfía]], $H_i/H_{i-1}$ es isomorfo a un subgrupo de $G_i/G_{i-1}$, que es abeliano. Por lo tanto $H$ es resoluble.

>[!general] Los cocientes de un resoluble son resolubles
>>[!teorema] Teorema
>> Si $G$ es resoluble y $N \trianglelefteq G$, entonces $G/N$ es resoluble. Más en general, la imagen de un grupo resoluble por un homomorfismo es resoluble.
>
>>[!demostracion] Demostración
>> Sea $\varphi: G \to Q$ un homomorfismo sobreyectivo, y sea $Q_i=\varphi(G_i)$. Si $\varphi(g) \in Q_i$ y $\varphi(x) \in Q_{i-1}$ con $g \in G_i$ y $x \in G_{i-1}$, entonces $\varphi(g)\varphi(x)\varphi(g)^{-1}=\varphi(gxg^{-1}) \in Q_{i-1}$, así que $Q_{i-1} \trianglelefteq Q_i$. La función $G_i/G_{i-1} \to Q_i/Q_{i-1}$, $gG_{i-1} \mapsto \varphi(g)Q_{i-1}$, está bien definida, porque si $gG_{i-1}=g'G_{i-1}$, entonces $g^{-1}g' \in G_{i-1}$ y $\varphi(g)^{-1}\varphi(g')=\varphi(g^{-1}g') \in Q_{i-1}$. Es un homomorfismo porque $\varphi$ lo es, y es sobreyectiva porque $Q_i=\varphi(G_i)$, así que $Q_i/Q_{i-1}$ es una imagen de un grupo abeliano, y es abeliano. Con $\varphi$ la proyección $G \to G/N$ se obtiene el caso del cociente.

>[!general] Resoluble por partes
>>[!teorema] Teorema
>> Sea $N \trianglelefteq G$. Si $N$ y $G/N$ son resolubles, entonces $G$ es resoluble.
>
>>[!demostracion] Demostración
>> Sea $\{e\}=N_0 \trianglelefteq \cdots \trianglelefteq N_k=N$ una cadena para $N$, y sea $\{N\}=Q_0 \trianglelefteq \cdots \trianglelefteq Q_m=G/N$ una cadena para $G/N$, cuyo primer término es el neutro $N$ de $G/N$. Sea $\pi: G \to G/N$ la proyección y sea $H_j=\{g \in G \mid \pi(g) \in Q_j\}$, de modo que $H_0=N$ y $H_m=G$. Cada $H_j$ es un subgrupo, y $H_{j-1} \trianglelefteq H_j$: si $g \in H_j$ y $x \in H_{j-1}$, entonces $\pi(gxg^{-1})=\pi(g)\pi(x)\pi(g)^{-1} \in Q_{j-1}$, porque $Q_{j-1} \trianglelefteq Q_j$. La función $H_j \to Q_j/Q_{j-1}$, $h \mapsto \pi(h)Q_{j-1}$, es un homomorfismo sobreyectivo, porque $\pi(H_j)=Q_j$, y su núcleo es $H_{j-1}$. Por el [[Primer teorema de isomorfía]], $H_j/H_{j-1} \cong Q_j/Q_{j-1}$, que es abeliano. La cadena $\{e\}=N_0 \trianglelefteq \cdots \trianglelefteq N_k=N=H_0 \trianglelefteq H_1 \trianglelefteq \cdots \trianglelefteq H_m=G$ muestra que $G$ es resoluble.

## Los grupos simétricos grandes no son resolubles

>[!general] S_n no es resoluble para n ≥ 5
>>[!teorema] Teorema
>> Para $n \geq 5$, el grupo $S_n$ no es resoluble.
>
>>[!demostracion] Demostración
>> Por **$A_5$ es simple**, de [[Grupos simples]], los únicos subgrupos normales de $A_5$ son $\{e\}$ y $A_5$. En una cadena para $A_5$, cada paso donde el grupo cambia va de $\{e\}$ a $A_5$, con cociente $A_5$, que no es abeliano. Luego $A_5$ no es resoluble. Como $A_5 \leq S_5$, por **los subgrupos de un resoluble son resolubles**, $S_5$ no es resoluble. Para $n \geq 5$, las permutaciones de $\{1,\dots,n\}$ que dejan fijos a $6,\dots,n$ forman una copia de $S_5$ dentro de $S_n$, así que $S_n$ tampoco es resoluble.

Este es el hecho de teoría de grupos detrás de que no exista una fórmula con raíces para las ecuaciones de grado $5$, como se ve en [[Resolubilidad por radicales]].

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que el grupo diedral $D_n$ es resoluble para todo $n$.
>>[!demostracion]- Solución
>> Sea $R=\langle r \rangle$ el subgrupo de las rotaciones, que es cíclico de orden $n$ y tiene índice $2$ en $D_n$, así que es normal. La cadena $\{e\} \trianglelefteq R \trianglelefteq D_n$ tiene cocientes $R \cong \mathbb{Z}_n$ y $D_n/R \cong \mathbb{Z}_2$, ambos abelianos.

>[!ejercicio] Ejercicio
> Demuestra que todo grupo de orden $pq$, con $p<q$ primos, es resoluble.
>>[!demostracion]- Solución
>> Por los [[Teoremas de Sylow]], el número de $q$-subgrupos de Sylow divide a $p$ y es congruente con $1$ módulo $q$. Como $p<q$, ese número es $1$, así que el $q$-subgrupo de Sylow $Q$ es normal. $Q$ tiene orden $q$ y $G/Q$ tiene orden $p$, así que ambos son cíclicos, y por **resoluble por partes**, $G$ es resoluble.

>[!ejercicio] Ejercicio
> Demuestra que todo $p$-grupo finito es resoluble. (Usa que el centro de un $p$-grupo no trivial no es trivial, de [[Ecuación de clases y centro de un grupo]].)
>>[!demostracion]- Solución
>> Por inducción sobre $|G|=p^k$. Si $k=0$ es trivial. Si $k \geq 1$, el centro $Z(G)$ no es trivial, es abeliano y es normal. Luego $Z(G)$ es resoluble, y $G/Z(G)$ es un $p$-grupo de orden menor, resoluble por la hipótesis de inducción. Por **resoluble por partes**, $G$ es resoluble.
