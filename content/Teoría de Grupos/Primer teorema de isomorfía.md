---
description: El primer teorema de isomorfía, que dice que la imagen de un homomorfismo es isomorfa al cociente por su núcleo, con ejemplos en Z_n, D_3 y la recta enrollada en la circunferencia.
---
Un homomorfismo $\varphi: G \to G'$ puede mandar muchos elementos al mismo lugar. En [[Homomorfismos e isomorfismos]] vimos que el núcleo mide cuánta información se pierde, y en [[Subgrupos normales y grupos cociente]] vimos que el núcleo es normal, así que se puede formar el cociente $G/\ker \varphi$. El primer teorema de isomorfía junta estas dos ideas: si en $G$ identificamos los elementos que $\varphi$ no distingue, lo que queda es exactamente la imagen de $\varphi$. En todo el artículo, $(G,·)$ y $(G',*)$ son grupos con neutros $e$ y $e'$, y $\varphi: G \to G'$ es un homomorfismo.

## Cuándo dos elementos tienen la misma imagen

>[!general] Misma imagen, misma clase
>>[!teorema] Teorema
>> Sea $K=\ker \varphi$. Para todo $a,b \in G$, $\varphi(a)=\varphi(b) \iff aK=bK$.
>
>>[!demostracion] Demostración
>> Por las **propiedades de los homomorfismos**, $\varphi(a^{-1}·b)=\varphi(a)^{-1}*\varphi(b)$. Luego $\varphi(a)=\varphi(b) \iff \varphi(a)^{-1}*\varphi(b)=e' \iff \varphi(a^{-1}·b)=e' \iff a^{-1}·b \in K$. Por el teorema de que **las clases laterales son clases de equivalencia** de [[Clases laterales y teorema de Lagrange]], $a^{-1}·b \in K$ si y solo si $a \sim b$, y por el mismo argumento de la **igualdad de clases** de [[Grupo aditivo de enteros mod n]], que solo usa que $\sim$ es una relación de equivalencia, esto ocurre si y solo si $aK=bK$.

Es decir, las clases laterales del núcleo son exactamente los conjuntos de elementos que $\varphi$ manda al mismo lugar.

## El teorema

>[!general] Primer teorema de isomorfía
>>[!teorema] Teorema
>> Sea $K=\ker \varphi$. Luego la función $\overline{\varphi}: G/K \to \mathrm{Im}\,\varphi$ definida por $\overline{\varphi}(aK)=\varphi(a)$ es un isomorfismo. En particular, $G/\ker \varphi \cong \mathrm{Im}\,\varphi$.
>
>>[!demostracion] Demostración
>> Como vimos en [[Subgrupos normales y grupos cociente]], $K \trianglelefteq G$, así que $G/K$ es un grupo.
>>
>> 1. $\overline{\varphi}$ está **bien definida**: si $aK=bK$, por el teorema anterior, $\varphi(a)=\varphi(b)$, así que $\overline{\varphi}(aK)$ no depende del representante.
>> 2. Es un **homomorfismo**: $\overline{\varphi}(aK·bK)=\overline{\varphi}((a·b)K)=\varphi(a·b)=\varphi(a)*\varphi(b)=\overline{\varphi}(aK)*\overline{\varphi}(bK)$.
>> 3. Es **inyectiva**: si $\overline{\varphi}(aK)=\overline{\varphi}(bK)$, entonces $\varphi(a)=\varphi(b)$, y por el teorema anterior, $aK=bK$.
>> 4. Es **sobreyectiva**: todo elemento de $\mathrm{Im}\,\varphi$ es de la forma $\varphi(a)=\overline{\varphi}(aK)$ para algún $a \in G$.
>>
>> Por lo tanto $\overline{\varphi}$ es un isomorfismo, y $G/\ker \varphi \cong \mathrm{Im}\,\varphi$.

Notemos que el teorema anterior se usó dos veces, en sentidos opuestos: la dirección $\Leftarrow$ dice que $\overline{\varphi}$ está bien definida, y la dirección $\Rightarrow$, que es inyectiva.

>[!general] Consecuencia para grupos finitos
>>[!teorema] Teorema
>> Si $G$ es finito, $|G|=|\ker \varphi|·|\mathrm{Im}\,\varphi|$.
>
>>[!demostracion] Demostración
>> Por el **primer teorema de isomorfía**, $|G/\ker \varphi|=|\mathrm{Im}\,\varphi|$, y por **el cociente es un grupo**, $|G/\ker \varphi|=\frac{|G|}{|\ker \varphi|}$. Igualando, $|G|=|\ker \varphi|·|\mathrm{Im}\,\varphi|$.

## Cómo se usa

El teorema sirve sobre todo para identificar cocientes. Si queremos demostrar que $G/N$ es isomorfo a un grupo conocido $Q$, construir a mano una función entre las clases de $N$ y $Q$ obliga a verificar que está bien definida, que es inyectiva y que es un homomorfismo, lo que puede ser engorroso. El teorema reduce el trabajo a tres pasos:

1. Encontrar un homomorfismo $\varphi: G \to Q$, que es una función entre elementos, no entre clases, así que no hay nada que verificar sobre representantes.
2. Ver que $\varphi$ es sobreyectivo, de modo que $\mathrm{Im}\,\varphi=Q$.
3. Ver que $\ker \varphi=N$.

Con esto, el teorema da $G/N \cong Q$. Lo difícil queda en elegir bien el homomorfismo, que suele ser la función que "olvida" justamente lo que $N$ mide.

## Ejemplos

**De $\mathbb{Z}$ a $\mathbb{Z}_n$.** El homomorfismo $\pi: \mathbb{Z} \to \mathbb{Z}_n$, $\pi(k)=[k]$, es sobreyectivo y tiene núcleo $n\mathbb{Z}$. El teorema dice que $\mathbb{Z}/n\mathbb{Z} \cong \mathbb{Z}_n$, lo que ya habíamos visto directamente en [[Subgrupos normales y grupos cociente]].

**Rotaciones y reflexiones.** Sea $\varphi: D_3 \to \mathbb{Z}_2$ la función que manda cada rotación a $[0]$ y cada reflexión a $[1]$. Por la tabla de $D_3$ en bloques de [[Subgrupos normales y grupos cociente]], es un homomorfismo: dos rotaciones o dos reflexiones dan una rotación, y $[0]+[0]=[1]+[1]=[0]$, mientras que una rotación y una reflexión dan una reflexión, y $[0]+[1]=[1]$. Su núcleo son las rotaciones y su imagen es todo $\mathbb{Z}_2$, así que $D_3/\langle r \rangle \cong \mathbb{Z}_2$, y $6=|D_3|=3·2=|\ker \varphi|·|\mathrm{Im}\,\varphi|$.

**La recta enrollada en la circunferencia.** Sea $S^1=\{z \in \mathbb{C} \mid |z|=1\}$, la circunferencia unitaria, con la multiplicación de números complejos. Definimos $\varphi: (\mathbb{R},+) \to (\mathbb{C} \setminus \{0\},·)$ por $\varphi(t)=e^{2\pi i t}$. Es un homomorfismo, porque $e^{2\pi i(s+t)}=e^{2\pi is}·e^{2\pi it}$. Su imagen es $S^1$, porque todo punto de la circunferencia es de la forma $e^{i\theta}=e^{2\pi i(\theta/2\pi)}$. Su núcleo son los $t$ con $e^{2\pi it}=1$, es decir, los enteros. Por el teorema, $\mathbb{R}/\mathbb{Z} \cong S^1$.

![[primer-teorema-recta-y-circunferencia.svg|A la izquierda una recta con los enteros de cero a tres en turquesa y los puntos un cuarto, cinco cuartos y nueve cuartos en naranjo; a la derecha una circunferencia con el punto uno en turquesa y el punto i en naranjo|620]]

*$\varphi(t)=e^{2\pi it}$ enrolla la recta en la circunferencia dando una vuelta por cada unidad. Todos los enteros van a $1$ y todos los $t$ que se diferencian en un entero de $\frac{1}{4}$ van a $i$. El cociente $\mathbb{R}/\mathbb{Z}$ junta justamente esos puntos.*

Una clase lateral $t+\mathbb{Z}$ es el conjunto de reales que se diferencian de $t$ en un entero, es decir, los puntos que caen en el mismo lugar al enrollar la recta. Por eso $\mathbb{R}/\mathbb{Z}$ se puede pensar como "los reales módulo $1$", de la misma forma en que $\mathbb{Z}_n$ son los enteros módulo $n$.

En [[Segundo y tercer teoremas de isomorfía]] usaremos este teorema dos veces más, eligiendo bien el homomorfismo, para relacionar cocientes entre sí.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $\psi: \mathbb{Z}_{12} \to \mathbb{Z}_4$ definida por $\psi([k]_{12})=[k]_4$, donde los subíndices indican el módulo. Demuestra que está bien definida, que es un homomorfismo sobreyectivo y que su núcleo es $\langle [4]_{12} \rangle$. ¿Qué dice el primer teorema de isomorfía?
>>[!demostracion]- Solución
>> Si $[k]_{12}=[k']_{12}$, entonces $k'-k=12m$ para algún $m \in \mathbb{Z}$, y $k'-k=4(3m)$, así que $[k]_4=[k']_4$. Luego $\psi$ está bien definida. Es un homomorfismo porque $\psi([a]_{12}+[b]_{12})=\psi([a+b]_{12})=[a+b]_4=[a]_4+[b]_4$. Es sobreyectivo porque $[k]_4=\psi([k]_{12})$. Su núcleo son las clases $[k]_{12}$ con $4 \mid k$, es decir, $\{[0]_{12},[4]_{12},[8]_{12}\}=\langle [4]_{12} \rangle$.
>>
>> El primer teorema de isomorfía dice que $\mathbb{Z}_{12}/\langle [4]_{12} \rangle \cong \mathbb{Z}_4$, que es lo mismo que obtuvimos en un ejercicio de [[Subgrupos normales y grupos cociente]] buscando un generador.

>[!ejercicio] Ejercicio
> Demuestra que no existe un homomorfismo sobreyectivo de $\mathbb{Z}_6$ en $\mathbb{Z}_4$.
>>[!demostracion]- Solución
>> Supongamos que $\varphi: \mathbb{Z}_6 \to \mathbb{Z}_4$ es un homomorfismo sobreyectivo. Por la **consecuencia para grupos finitos**, $6=|\ker \varphi|·|\mathrm{Im}\,\varphi|=|\ker \varphi|·4$, así que $4$ divide a $6$, lo cual es falso. Por lo tanto no existe tal homomorfismo.
