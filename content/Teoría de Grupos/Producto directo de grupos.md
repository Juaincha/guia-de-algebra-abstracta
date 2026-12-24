---
description: Cómo se combinan dos grupos en uno operando por coordenadas, el orden de sus elementos y cuándo el producto de dos grupos cíclicos vuelve a ser cíclico, con Z_2 × Z_2 y Z_2 × Z_3 como ejemplos.
---
Hasta ahora hemos obtenido grupos nuevos tomando partes de otros, como los [[Subgrupos]], o juntando elementos, como los [[Subgrupos normales y grupos cociente|grupos cociente]]. El producto directo hace lo contrario: arma un grupo más grande a partir de dos grupos, poniéndolos lado a lado. Con él aparecen de nuevo el grupo de Klein y $\mathbb{Z}_6$, ahora construidos a partir de grupos más pequeños. En todo el artículo, $(G,·)$ y $(H,*)$ son grupos con neutros $e_G$ y $e_H$.

## Definición

>[!definicion] Definición
> El **producto directo** de $G$ y $H$ es el conjunto $G \times H=\{(g,h) \mid g \in G, h \in H\}$ con la operación por coordenadas $(g_1,h_1)(g_2,h_2) \coloneqq (g_1·g_2,\ h_1*h_2)$.

Es decir, cada coordenada se opera con la operación de su propio grupo, sin mezclarse con la otra. Si los dos grupos son aditivos, se escribe $(g_1,h_1)+(g_2,h_2)=(g_1+g_2,\ h_1+h_2)$.

>[!general] El producto directo es un grupo
>>[!teorema] Teorema
>> $G \times H$ es un grupo, con neutro $(e_G,e_H)$ y con $(g,h)^{-1}=(g^{-1},h^{-1})$. Además, $G \times H$ es abeliano si y solo si $G$ y $H$ son abelianos, y si ambos son finitos, $|G \times H|=|G|·|H|$.
>
>>[!demostracion] Demostración
>> Sean $(g_1,h_1),(g_2,h_2),(g_3,h_3) \in G \times H$.
>>
>> 1. Por clausura en $G$ y en $H$, $(g_1·g_2,\ h_1*h_2) \in G \times H$, así que hay **clausura**.
>> 2. Por la asociatividad en cada coordenada, $((g_1,h_1)(g_2,h_2))(g_3,h_3)=((g_1·g_2)·g_3,\ (h_1*h_2)*h_3)=(g_1·(g_2·g_3),\ h_1*(h_2*h_3))=(g_1,h_1)((g_2,h_2)(g_3,h_3))$, así que hay **asociatividad**.
>> 3. $(e_G,e_H)(g_1,h_1)=(e_G·g_1,\ e_H*h_1)=(g_1,h_1)$, así que $(e_G,e_H)$ es el **neutro**.
>> 4. $(g_1^{-1},h_1^{-1})(g_1,h_1)=(e_G,e_H)$, así que hay **inverso**.
>>
>> Si $G$ y $H$ son abelianos, $(g_1,h_1)(g_2,h_2)=(g_1·g_2,\ h_1*h_2)=(g_2·g_1,\ h_2*h_1)=(g_2,h_2)(g_1,h_1)$. Recíprocamente, si $G \times H$ es abeliano, comparando las primeras coordenadas de $(g_1,e_H)(g_2,e_H)=(g_2,e_H)(g_1,e_H)$, obtenemos $g_1·g_2=g_2·g_1$, así que $G$ es abeliano, y del mismo modo $H$. Por último, hay $|G|$ opciones para la primera coordenada y $|H|$ para la segunda, así que $|G \times H|=|G|·|H|$.

## El orden de un par

Para calcular el orden de un par, usaremos el **mínimo común múltiplo** de [[Máximo común divisor]]: $\mathrm{mcm}(m,n)$ es el menor natural que es múltiplo de $m$ y de $n$. Necesitamos dos hechos sobre él. El primero es que un entero $k$ es múltiplo de $m$ y de $n$ si y solo si es múltiplo de $L=\mathrm{mcm}(m,n)$. Si $k$ es múltiplo de $L$, es múltiplo de $m$ y de $n$, porque $L$ lo es. Recíprocamente, si $k$ es múltiplo de $m$ y de $n$, por el algoritmo de la división, $k=qL+r$ con $0 \leq r<L$. Como $k$ y $qL$ son múltiplos de $m$ y de $n$, también lo es su resta $r$, y como $L$ es el menor natural con esa propiedad, $r$ no puede ser natural, así que $r=0$. El segundo hecho es que $\mathrm{mcm}(m,n)·\mathrm{mcd}(m,n)=mn$, que se demuestra en un ejercicio de [[Máximo común divisor]].

>[!general] Orden de un par
>>[!teorema] Teorema
>> Sean $g \in G$ y $h \in H$ de orden finito. Luego $\mathrm{ord}((g,h))=\mathrm{mcm}(\mathrm{ord}(g),\mathrm{ord}(h))$.
>
>>[!demostracion] Demostración
>> Sean $m=\mathrm{ord}(g)$ y $n=\mathrm{ord}(h)$. Por inducción, como se opera por coordenadas, $(g,h)^k=(g^k,h^k)$ para todo $k \in \mathbb{N}$. Luego $(g,h)^k=(e_G,e_H) \iff g^k=e_G$ y $h^k=e_H$. Por **potencias que dan el neutro** de [[Biyectividad del producto y orden]], esto ocurre si y solo si $m \mid k$ y $n \mid k$, es decir, si y solo si $\mathrm{mcm}(m,n) \mid k$. El menor natural que cumple esto es $\mathrm{mcm}(m,n)$.

## El grupo de Klein otra vez

En $\mathbb{Z}_2 \times \mathbb{Z}_2$ hay cuatro elementos: $([0],[0])$, $([1],[0])$, $([0],[1])$ y $([1],[1])$. Cada uno sumado consigo mismo da $([0],[0])$, y la suma de dos distintos del neutro es el tercero; por ejemplo, $([1],[0])+([0],[1])=([1],[1])$. Esa es exactamente la tabla del grupo de Klein $V$ de [[Tablas de Cayley]], cambiando $e,a,b,c$ por $([0],[0]),([1],[0]),([0],[1]),([1],[1])$. Por lo tanto, $\mathbb{Z}_2 \times \mathbb{Z}_2 \cong V$. Como $V$ no es cíclico, esto muestra que el producto de dos grupos cíclicos no siempre es cíclico. El teorema siguiente dice exactamente cuándo lo es.

## Cuándo el producto de cíclicos es cíclico

>[!general] Producto de grupos cíclicos
>>[!teorema] Teorema
>> Sean $m,n \in \mathbb{N}$. Luego $\mathbb{Z}_m \times \mathbb{Z}_n \cong \mathbb{Z}_{mn}$ si y solo si $\mathrm{mcd}(m,n)=1$.
>
>>[!demostracion] Demostración
>> El grupo $\mathbb{Z}_m \times \mathbb{Z}_n$ tiene $mn$ elementos. Por los **grupos cíclicos finitos** y la **clasificación de los grupos cíclicos**, es isomorfo a $\mathbb{Z}_{mn}$ si y solo si tiene un elemento de orden $mn$.
>>
>> - _Sentido $\Leftarrow$_: Si $\mathrm{mcd}(m,n)=1$, por el **orden de un par**, $\mathrm{ord}(([1],[1]))=\mathrm{mcm}(m,n)=\frac{mn}{\mathrm{mcd}(m,n)}=mn$. Luego $\mathbb{Z}_m \times \mathbb{Z}_n \cong \mathbb{Z}_{mn}$.
>> - _Sentido $\Rightarrow$_: Supongamos que $d=\mathrm{mcd}(m,n)>1$. Sea $([a],[b]) \in \mathbb{Z}_m \times \mathbb{Z}_n$. Por el ejercicio de [[Grupo aditivo de enteros mod n]], $m[a]=[0]$ y $n[b]=[0]$, así que $\mathrm{ord}([a]) \mid m$ y $\mathrm{ord}([b]) \mid n$. Entonces $\mathrm{mcm}(m,n)$ es múltiplo de ambos órdenes, y por el **orden de un par**, $\mathrm{ord}(([a],[b]))$ divide a $\mathrm{mcm}(m,n)=\frac{mn}{d}<mn$. Luego ningún elemento tiene orden $mn$, y $\mathbb{Z}_m \times \mathbb{Z}_n \not\cong \mathbb{Z}_{mn}$.

Por ejemplo, $\mathbb{Z}_2 \times \mathbb{Z}_3 \cong \mathbb{Z}_6$, porque $\mathrm{mcd}(2,3)=1$, mientras que $\mathbb{Z}_2 \times \mathbb{Z}_2 \not\cong \mathbb{Z}_4$ y $\mathbb{Z}_2 \times \mathbb{Z}_4 \not\cong \mathbb{Z}_8$.

![[producto-directo-z2-por-z3.svg|Los seis pares de Z2 por Z3 en un círculo de nodos de colores, unidos por flechas naranjas que recorren los seis antes de volver al par de ceros|440]]

*En $\mathbb{Z}_2 \times \mathbb{Z}_3$, sumar $([1],[1])$ una y otra vez pasa por los seis elementos antes de volver a $([0],[0])$. Como $([1],[1])$ tiene orden $6$, el grupo es cíclico e isomorfo a $\mathbb{Z}_6$.*

Dentro de $G \times H$ hay copias de los dos factores: $\{(g,e_H) \mid g \in G\}$, que se comporta como $G$, y $\{(e_G,h) \mid h \in H\}$, que se comporta como $H$. Un elemento de una copia conmuta con uno de la otra, y todo par se escribe de una única forma como producto de un elemento de cada una: $(g,h)=(g,e_H)(e_G,h)$. En $\mathbb{Z}_6 \cong \mathbb{Z}_2 \times \mathbb{Z}_3$, esas copias corresponden a los subgrupos $\langle [3] \rangle=\{[0],[3]\}$ y $\langle [2] \rangle=\{[0],[2],[4]\}$, y efectivamente todo elemento de $\mathbb{Z}_6$ es, de una única forma, la suma de uno de cada uno. Por ejemplo, $[1]=[3]+[4]$ y $[5]=[3]+[2]$. En [[Grupos abelianos finitos]] usamos esta idea para reconocer productos directos dentro de un grupo abeliano, y demostramos que todo grupo abeliano finito es un producto de grupos cíclicos como estos. Y en [[Teorema chino del resto]] veremos que, cuando $\mathrm{mcd}(m,n)=1$, el isomorfismo $\mathbb{Z}_{mn} \cong \mathbb{Z}_m \times \mathbb{Z}_n$ respeta también la multiplicación.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra el orden de cada elemento de $\mathbb{Z}_2 \times \mathbb{Z}_4$ y explica por qué no es isomorfo a $\mathbb{Z}_8$.
>>[!demostracion]- Solución
>> Por el **orden de un par**, $\mathrm{ord}(([a],[b]))=\mathrm{mcm}(\mathrm{ord}([a]),\mathrm{ord}([b]))$. En $\mathbb{Z}_2$, $\mathrm{ord}([0])=1$ y $\mathrm{ord}([1])=2$. En $\mathbb{Z}_4$, $\mathrm{ord}([0])=1$, $\mathrm{ord}([2])=2$ y $\mathrm{ord}([1])=\mathrm{ord}([3])=4$. Luego:
>> - $([0],[0])$ tiene orden $1$.
>> - $([1],[0])$, $([0],[2])$ y $([1],[2])$ tienen orden $2$.
>> - $([0],[1])$, $([0],[3])$, $([1],[1])$ y $([1],[3])$ tienen orden $4$.
>>
>> Ningún elemento tiene orden $8$, así que el grupo no es cíclico, y no es isomorfo a $\mathbb{Z}_8$.

>[!ejercicio] Ejercicio
> Sea $N=\{(g,e_H) \mid g \in G\}$. Demuestra que $N \trianglelefteq G \times H$ y que $(G \times H)/N \cong H$.
>>[!demostracion]- Solución
>> Sea $p: G \times H \to H$ la proyección $p((g,h))=h$. Es un homomorfismo, porque $p((g_1,h_1)(g_2,h_2))=h_1*h_2=p((g_1,h_1))*p((g_2,h_2))$. Es sobreyectiva, porque $h=p((e_G,h))$. Su núcleo son los pares con segunda coordenada $e_H$, es decir, $N$. Como el núcleo de un homomorfismo es normal, $N \trianglelefteq G \times H$, y por el **primer teorema de isomorfía**, $(G \times H)/N \cong \mathrm{Im}\,p=H$.
