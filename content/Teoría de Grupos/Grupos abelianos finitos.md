---
description: El teorema fundamental de los grupos abelianos finitos, que dice que todo grupo abeliano finito es un producto directo de grupos cíclicos de orden potencia de un primo, con su demostración y cómo usarlo para listar los grupos abelianos de un orden dado.
---
En [[Producto directo de grupos]] vimos cómo armar grupos abelianos nuevos a partir de grupos cíclicos, como $\mathbb{Z}_2 \times \mathbb{Z}_4$ o $\mathbb{Z}_3 \times \mathbb{Z}_5$. El teorema fundamental de los grupos abelianos finitos dice que así se obtienen todos: cualquier grupo abeliano finito es, salvo isomorfismo, un producto de grupos cíclicos. Esto permite hacer la lista completa de los grupos abelianos de un orden dado. En todo el artículo, $(G,·)$ es un grupo abeliano finito con neutro $e$.

## Productos internos

Para reconocer que un grupo es un producto directo sin construir el isomorfismo a mano, usamos el siguiente criterio.

>[!general] Producto directo interno
>>[!teorema] Teorema
>> Sean $H,K \leq G$ con $H \cap K=\{e\}$ y $HK=G$. Luego $G \cong H \times K$.
>
>>[!demostracion] Demostración
>> Como $G$ es abeliano, $H$ y $K$ son normales y todos sus elementos conmutan. Sea $\varphi: H \times K \to G$ definida por $\varphi(h,k)=h·k$. Es un homomorfismo, porque $\varphi((h,k)·(h',k'))=h·h'·k·k'=h·k·h'·k'=\varphi(h,k)·\varphi(h',k')$. Si $h·k=e$, entonces $h=k^{-1} \in H \cap K=\{e\}$, así que $h=k=e$, y por **inyectividad y núcleo**, $\varphi$ es inyectivo. Como $HK=G$, todo elemento de $G$ es de la forma $h·k=\varphi(h,k)$, así que $\varphi$ es sobreyectivo. Por lo tanto $G \cong H \times K$.

Es el mismo argumento que usamos en [[Teoremas de Sylow]] para los grupos de orden $15$, donde hubo que demostrar que $H$ y $K$ conmutaban. Aquí eso es gratis porque $G$ es abeliano.

## Primer paso: separar por primos

>[!general] Descomposición en subgrupos de Sylow
>>[!teorema] Teorema
>> Sea $|G|=p_1^{k_1} \cdots p_r^{k_r}$, con $p_1,\dots,p_r$ primos distintos, y sea $P_i$ el $p_i$-subgrupo de Sylow de $G$. Luego $G \cong P_1 \times P_2 \times \cdots \times P_r$.
>
>>[!demostracion] Demostración
>> Como $G$ es abeliano, cada $P_i$ es normal, y por **un subgrupo de Sylow es normal si y solo si es el único**, es el único $p_i$-subgrupo de Sylow, así que el enunciado tiene sentido. Lo demostramos por inducción sobre $r$. Si $r=1$, $G=P_1$. Sea $r \geq 2$, y sean $H=P_1$ y $K=P_2 \cdots P_r=\{x_2 \cdots x_r \mid x_i \in P_i\}$, que es un subgrupo por el mismo argumento de **el producto con un subgrupo normal es un subgrupo** de [[Segundo y tercer teoremas de isomorfía]], aplicado varias veces.
>>
>> Sea $m=p_2^{k_2} \cdots p_r^{k_r}$. Todo elemento $x_2 \cdots x_r$ de $K$ cumple $(x_2 \cdots x_r)^m=x_2^m \cdots x_r^m=e$, porque $G$ es abeliano y el orden de cada $x_i$ divide a $p_i^{k_i}$, que divide a $m$. Luego el orden de cada elemento de $K$ divide a $m$. Si un primo $q$ dividiera a $|K|$ sin dividir a $m$, por el **teorema de Cauchy** $K$ tendría un elemento de orden $q$, lo cual es imposible. Como además $|K|$ divide a $|G|$, $|K|$ divide a $m$. Por otro lado, cada $P_i$ con $i \geq 2$ está contenido en $K$, así que, por el **teorema de Lagrange**, $p_i^{k_i}$ divide a $|K|$, y entonces $m$ divide a $|K|$. Luego $|K|=m$.
>>
>> Como $|H \cap K|$ divide a $|H|=p_1^{k_1}$ y a $|K|=m$, que no es múltiplo de $p_1$, $H \cap K=\{e\}$. Por el **tamaño del producto**, $|HK|=\frac{p_1^{k_1}·m}{1}=|G|$, y $HK=G$.
>>
>> Por el **producto directo interno**, $G \cong P_1 \times K$. Por hipótesis de inducción, aplicada al grupo abeliano $K$ de orden $m$, cuyos subgrupos de Sylow son $P_2,\dots,P_r$, $K \cong P_2 \times \cdots \times P_r$. Por lo tanto $G \cong P_1 \times P_2 \times \cdots \times P_r$.

Así, basta entender los $p$-grupos abelianos.

## Segundo paso: los p-grupos abelianos

La idea es separar un subgrupo cíclico lo más grande posible y repetir.

Que el elemento tenga orden máximo es esencial, y un ejemplo muestra por qué. En $\mathbb{Z}_4 \times \mathbb{Z}_2$, el elemento $a=([1],[0])$ tiene orden $4$, el máximo, y se separa: con $K=\langle ([0],[1]) \rangle$ se tiene $\langle a \rangle \cap K=\{e\}$ y $\langle a \rangle K$ tiene $4·2=8$ elementos, todo el grupo. En cambio, $b=([2],[0])$ tiene orden $2$ y no se puede separar. Un complemento tendría que ser un subgrupo de orden $4$ que no contenga a $b$. Pero los subgrupos de orden $4$ son $\langle ([1],[0]) \rangle$, $\langle ([1],[1]) \rangle$ y $\{e,([2],[0]),([0],[1]),([2],[1])\}$, y los tres contienen a $b$, porque $2·([1],[1])=([2],[0])$. Un elemento que es "el doble de otro" queda atrapado dentro de un cíclico más grande.

La demostración del teorema siguiente tiene tres pasos. Primero encuentra un elemento $c$ de orden $p$ fuera de $\langle a \rangle$. Después pasa al cociente por $H=\langle c \rangle$, que es un grupo más chico, y comprueba que ahí $aH$ sigue teniendo orden máximo, así que por inducción se puede separar con un complemento $\overline{K}$. Por último sube ese complemento a $G$ y comprueba que sigue siendo un complemento de $\langle a \rangle$. Que $c$ esté fuera de $\langle a \rangle$ es lo que permite achicar el grupo sin que $a$ pierda orden en el cociente.

>[!general] Separar un cíclico de orden máximo
>>[!teorema] Teorema
>> Sea $G$ un $p$-grupo abeliano y sea $a \in G$ un elemento de orden máximo $p^n$. Luego existe $K \leq G$ con $\langle a \rangle \cap K=\{e\}$ y $\langle a \rangle K=G$. En particular, $G \cong \langle a \rangle \times K$.
>
>>[!demostracion] Demostración
>> Por inducción fuerte sobre $|G|$. Si $G=\langle a \rangle$, basta tomar $K=\{e\}$. Supongamos que $G \neq \langle a \rangle$, y que el teorema vale para los $p$-grupos abelianos de orden menor.
>>
>> Elegimos $b \in G$ con $b \notin \langle a \rangle$ y de orden lo más pequeño posible. Como el orden de $b^p$ es menor que el de $b$, por la elección de $b$, $b^p \in \langle a \rangle$, así que $b^p=a^i$ para algún $i$. Como $p^n$ es el orden máximo, $b^{p^n}=e$, así que $a^{i·p^{n-1}}=(b^p)^{p^{n-1}}=e$, y $p^n$ divide a $i·p^{n-1}$. Luego $p$ divide a $i$, digamos $i=p·j$. Sea $c=a^{-j}·b$. Como $b \notin \langle a \rangle$, $c \notin \langle a \rangle$, y $c^p=a^{-pj}·b^p=a^{-i}·a^i=e$, usando que $G$ es abeliano. Luego $c$ tiene orden $p$. Sea $H=\langle c \rangle$. Como $|H|=p$ y $c \notin \langle a \rangle$, $H \cap \langle a \rangle=\{e\}$.
>>
>> Consideremos $\overline{G}=G/H$, de orden menor que $|G|$. El orden de $aH$ es $p^n$: si $(aH)^{p^{n-1}}=H$, entonces $a^{p^{n-1}} \in H \cap \langle a \rangle=\{e\}$, lo cual contradice que $a$ tiene orden $p^n$. Además, el orden de cada $gH$ divide al de $g$, que es a lo más $p^n$. Luego $aH$ tiene orden máximo en $\overline{G}$, y por hipótesis de inducción existe $\overline{K} \leq \overline{G}$ con $\langle aH \rangle \cap \overline{K}=\{H\}$ y $\langle aH \rangle \overline{K}=\overline{G}$. Sea $K=\{g \in G \mid gH \in \overline{K}\}$, que por los **subgrupos de un cociente** de [[Teoremas de Sylow]] es un subgrupo de $G$ que contiene a $H$.
>>
>> Veamos que $\langle a \rangle \cap K=\{e\}$. Si $a^t \in K$, entonces $a^tH \in \langle aH \rangle \cap \overline{K}=\{H\}$, así que $a^t \in H \cap \langle a \rangle=\{e\}$. Veamos que $\langle a \rangle K=G$. Sea $g \in G$. Como $gH \in \langle aH \rangle \overline{K}$, existen $s \in \mathbb{Z}$ y $kH \in \overline{K}$ con $gH=a^sH·kH=(a^s·k)H$, así que $g=a^s·k·h$ para algún $h \in H$. Como $H \subseteq K$, $k·h \in K$, y $g \in \langle a \rangle K$. Por el **producto directo interno**, por lo tanto $G \cong \langle a \rangle \times K$.

>[!general] Los p-grupos abelianos son productos de cíclicos
>>[!teorema] Teorema
>> Todo $p$-grupo abeliano es isomorfo a un producto $\mathbb{Z}_{p^{n_1}} \times \mathbb{Z}_{p^{n_2}} \times \cdots \times \mathbb{Z}_{p^{n_s}}$.
>
>>[!demostracion] Demostración
>> Por inducción sobre $|G|$. Si $|G|=1$, es el producto vacío. Si no, sea $a$ un elemento de orden máximo $p^{n_1}$. Por el teorema anterior, $G \cong \langle a \rangle \times K$ con $|K|<|G|$, y por la **clasificación de los grupos cíclicos**, $\langle a \rangle \cong \mathbb{Z}_{p^{n_1}}$. Por hipótesis de inducción, $K$ es isomorfo a un producto de grupos $\mathbb{Z}_{p^{n_i}}$. Por lo tanto $G$ también lo es.

## El teorema fundamental

Juntando los dos pasos obtenemos el resultado principal.

>[!general] Teorema fundamental de los grupos abelianos finitos
>>[!teorema] Teorema
>> Todo grupo abeliano finito es isomorfo a un producto directo de grupos cíclicos de orden potencia de un primo:
>>
>> $$
>> G \cong \mathbb{Z}_{p_1^{n_1}} \times \mathbb{Z}_{p_2^{n_2}} \times \cdots \times \mathbb{Z}_{p_s^{n_s}},
>> $$
>>
>> donde los primos $p_i$ no son necesariamente distintos.
>
>>[!demostracion] Demostración
>> Por la **descomposición en subgrupos de Sylow**, $G$ es isomorfo al producto de sus subgrupos de Sylow, que son $p$-grupos abelianos. Por **los p-grupos abelianos son productos de cíclicos**, cada uno de ellos es un producto de grupos $\mathbb{Z}_{p^{n}}$. Por lo tanto $G$ es un producto de grupos cíclicos de orden potencia de un primo.

Se puede demostrar además que esta descomposición es única salvo el orden de los factores. Por ejemplo, $\mathbb{Z}_4 \times \mathbb{Z}_2$ y $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$ no son isomorfos, porque el primero tiene un elemento de orden $4$ y el segundo no.

En la práctica, para ver que dos de estos productos no son isomorfos basta contar elementos, porque un isomorfismo conserva el orden de cada elemento. Por ejemplo, para los cinco grupos abelianos de orden $16=2^4$, contamos cuántos elementos cumplen $2x=0$ y cuántos cumplen $4x=0$, escribiendo los grupos con suma. En $\mathbb{Z}_{2^n}$, con $n \geq 1$, hay $2$ elementos con $2x=0$, y hay $4$ con $4x=0$ si $n \geq 2$, o $2$ si $n=1$. En un producto, $2x=0$ y $4x=0$ se cumplen coordenada a coordenada, así que las cantidades de cada factor se multiplican:

| Grupo | $2x=0$ | $4x=0$ |
| --- | :---: | :---: |
| $\mathbb{Z}_{16}$ | $2$ | $4$ |
| $\mathbb{Z}_8 \times \mathbb{Z}_2$ | $4$ | $8$ |
| $\mathbb{Z}_4 \times \mathbb{Z}_4$ | $4$ | $16$ |
| $\mathbb{Z}_4 \times \mathbb{Z}_2 \times \mathbb{Z}_2$ | $8$ | $16$ |
| $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$ | $16$ | $16$ |

No hay dos filas iguales, así que los cinco grupos son distintos.

## Listar los grupos abelianos de un orden

El teorema convierte una pregunta de grupos en una pregunta de contar. Un $p$-grupo abeliano de orden $p^k$ es $\mathbb{Z}_{p^{n_1}} \times \cdots \times \mathbb{Z}_{p^{n_s}}$ con $n_1+\cdots+n_s=k$. Luego hay tantos $p$-grupos abelianos de orden $p^k$ como formas de escribir $k$ como suma de enteros positivos sin importar el orden, que se llaman **particiones** de $k$.

![[abelianos-particiones-orden-8.svg|Tres diagramas de casillas: una fila de tres casillas azules para Z8, una fila de dos y otra de una casilla verde para Z4 por Z2, y tres filas de una casilla naranja para Z2 por Z2 por Z2|560]]

*Las tres particiones de $3$, dibujadas con una fila por sumando, corresponden a los tres grupos abelianos de orden $2^3=8$.*

**Orden 8.** Las particiones de $3$ son $3$, $2+1$ y $1+1+1$. Luego los grupos abelianos de orden $8$ son $\mathbb{Z}_8$, $\mathbb{Z}_4 \times \mathbb{Z}_2$ y $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$.

**Orden 72.** Como $72=2^3·3^2$, el grupo es el producto de un grupo abeliano de orden $8$ y uno de orden $9$. Hay $3$ opciones para el primero y $2$ para el segundo, $\mathbb{Z}_9$ y $\mathbb{Z}_3 \times \mathbb{Z}_3$, porque las particiones de $2$ son $2$ y $1+1$. Luego hay $3·2=6$ grupos abelianos de orden $72$:

$$
\begin{aligned}
&\mathbb{Z}_8 \times \mathbb{Z}_9, && \mathbb{Z}_4 \times \mathbb{Z}_2 \times \mathbb{Z}_9, && \mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_9,\\
&\mathbb{Z}_8 \times \mathbb{Z}_3 \times \mathbb{Z}_3, && \mathbb{Z}_4 \times \mathbb{Z}_2 \times \mathbb{Z}_3 \times \mathbb{Z}_3, && \mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_3 \times \mathbb{Z}_3.
\end{aligned}
$$

**Orden sin cuadrados.** Si $n=p_1 \cdots p_r$ con primos distintos, cada exponente es $1$, que tiene una sola partición. Luego el único grupo abeliano de orden $n$ es $\mathbb{Z}_{p_1} \times \cdots \times \mathbb{Z}_{p_r}$, que por el **producto de grupos cíclicos** es $\mathbb{Z}_n$. Por ejemplo, todo grupo abeliano de orden $30$ es cíclico.

## Ejercicios

>[!ejercicio] Ejercicio
> Lista los grupos abelianos de orden $36$, salvo isomorfismo, y di cuáles son cíclicos.
>>[!demostracion]- Solución
>> Como $36=2^2·3^2$ y las particiones de $2$ son $2$ y $1+1$, hay $2$ opciones para la parte de orden $4$ y $2$ para la de orden $9$. Los grupos son $\mathbb{Z}_4 \times \mathbb{Z}_9$, $\mathbb{Z}_4 \times \mathbb{Z}_3 \times \mathbb{Z}_3$, $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_9$ y $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_3 \times \mathbb{Z}_3$. Solo el primero es cíclico: por el **producto de grupos cíclicos**, $\mathbb{Z}_4 \times \mathbb{Z}_9 \cong \mathbb{Z}_{36}$, porque $\mathrm{mcd}(4,9)=1$. Los otros tres tienen un factor $\mathbb{Z}_2 \times \mathbb{Z}_2$ o $\mathbb{Z}_3 \times \mathbb{Z}_3$, que no es cíclico, así que ningún elemento tiene orden $36$.

>[!ejercicio] Ejercicio
> Sea $U=\{1,2,4,7,8,11,13,14\}$ con la multiplicación módulo $15$, que es un grupo abeliano de orden $8$. ¿A cuál de los tres grupos abelianos de orden $8$ es isomorfo?
>>[!demostracion]- Solución
>> Calculemos los órdenes, reduciendo módulo $15$. Como $2^2=4$, $2^3=8$ y $2^4=16 \equiv 1$, el $2$ tiene orden $4$. Del mismo modo, $7^2=49 \equiv 4$ y $8^2=64 \equiv 4$, y como $4^2=16 \equiv 1$, el $7$ y el $8$ tienen orden $4$, y el $4$ tiene orden $2$. Como $11^2=121 \equiv 1$ y $14^2=196 \equiv 1$, el $11$ y el $14$ tienen orden $2$, y como $13^2=169 \equiv 4$, el $13$ tiene orden $4$. Luego $U$ tiene elementos de orden $4$ pero ninguno de orden $8$. Como $\mathbb{Z}_8$ tiene un elemento de orden $8$ y $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$ no tiene elementos de orden $4$, y los isomorfismos conservan el orden de los elementos, por lo tanto $U \cong \mathbb{Z}_4 \times \mathbb{Z}_2$.

>[!ejercicio] Ejercicio
> Sea $n$ el número de grupos abelianos de orden $p^5$, con $p$ primo. Calcula $n$.
>>[!demostracion]- Solución
>> Es el número de particiones de $5$: $5$, $4+1$, $3+2$, $3+1+1$, $2+2+1$, $2+1+1+1$ y $1+1+1+1+1$. Luego $n=7$, y no depende de $p$.
