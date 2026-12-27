---
description: "La clasificación de los cinco grupos de orden 12: los abelianos Z_12 y Z_6×Z_2, y los no abelianos A_4, D_6 y el producto semidirecto Z_3⋊Z_4, usando los teoremas de Sylow y los productos semidirectos."
---
En [[Grupos de orden pequeño]] se clasificaron los grupos de orden $1$ a $10$. El orden $11$ es primo, así que el siguiente caso interesante es $12=2^2·3$. Ya conocemos varios grupos de orden $12$: $\mathbb{Z}_{12}$, $\mathbb{Z}_6 \times \mathbb{Z}_2$, el grupo alternante $A_4$ y el grupo diedral $D_6$. El teorema de este artículo dice que hay exactamente uno más, y que esos cinco son todos.

## El enunciado

>[!general] Grupos de orden 12
>>[!teorema] Teorema
>> Todo grupo de orden $12$ es isomorfo a exactamente uno de
>> $$
>> \mathbb{Z}_{12}, \qquad \mathbb{Z}_6 \times \mathbb{Z}_2, \qquad A_4, \qquad D_6, \qquad \mathbb{Z}_3 \rtimes \mathbb{Z}_4,
>> $$
>> donde en el último el generador de $\mathbb{Z}_4$ actúa sobre $\mathbb{Z}_3$ como $k \mapsto -k$.

La demostración separa dos casos según cuántos $3$-subgrupos de Sylow tiene $G$. Por los [[Teoremas de Sylow]], esa cantidad $n_3$ divide a $4$ y es $\equiv 1 \pmod 3$, así que $n_3 \in \{1,4\}$.

## Caso con cuatro 3-subgrupos de Sylow

>[!general] El caso n₃=4
>>[!teorema] Teorema
>> Si $|G|=12$ y $n_3=4$, entonces $G \cong A_4$.
>
>>[!demostracion] Demostración
>> $G$ actúa por conjugación sobre el conjunto de sus cuatro $3$-subgrupos de Sylow $P_1,\dots,P_4$, porque conjugar un $3$-subgrupo de Sylow da otro. Así, cada $g \in G$ permuta los cuatro subgrupos, y $\psi(g)$ es la permutación de $\{1,2,3,4\}$ que manda $i$ en $j$ cuando $gP_ig^{-1}=P_j$. Como conjugar por $gh$ es conjugar por $h$ y después por $g$, $\psi$ es un homomorfismo $G \to S_4$, como en [[Acciones de grupo y teorema órbita-estabilizador]]. Un elemento está en el núcleo si deja fijo cada $P_i$ al conjugar, es decir, si está en cada normalizador $N_G(P_i)=\{g \mid gP_ig^{-1}=P_i\}$. Por el teorema órbita-estabilizador, $|N_G(P_i)|=12/4=3$, y como $P_i \subseteq N_G(P_i)$, $N_G(P_i)=P_i$. Luego el núcleo está en $P_1 \cap P_2=\{e\}$, y $\psi$ es inyectivo: $G$ es isomorfo a un subgrupo $H$ de $S_4$ de orden $12$.
>>
>> Falta ver que $H=A_4$. Como $H$ tiene índice $2$ en $S_4$, el cociente $S_4/H$ tiene orden $2$, así que $g^2 \in H$ para todo $g$. Todo $3$-ciclo $c$ cumple $c=c^4=(c^2)^2$, así que está en $H$. Entonces $H \cap A_4$ contiene los ocho $3$-ciclos y la identidad, así que tiene al menos $9$ elementos. Como es un subgrupo de $H$, su orden divide a $12$, y debe ser $12$: $H=A_4$.

## Caso con un 3-subgrupo de Sylow

Si $n_3=1$, el $3$-subgrupo de Sylow $P \cong \mathbb{Z}_3$ es normal. Sea $Q$ un $2$-subgrupo de Sylow, de orden $4$, así que $Q \cong \mathbb{Z}_4$ o $Q \cong \mathbb{Z}_2 \times \mathbb{Z}_2$. Como $|P \cap Q|$ divide a $3$ y a $4$, $P \cap Q=\{e\}$, y $|PQ|=12$. Luego $G \cong \mathbb{Z}_3 \rtimes_\varphi Q$, con $\varphi: Q \to \mathrm{Aut}(\mathbb{Z}_3) \cong \mathbb{Z}_2$, por [[Productos semidirectos]]. Basta revisar los homomorfismos posibles.

**Si $Q \cong \mathbb{Z}_4$.** Un homomorfismo $\mathbb{Z}_4 \to \mathbb{Z}_2$ queda determinado por la imagen de $1$, así que hay dos:
- El trivial da $\mathbb{Z}_3 \times \mathbb{Z}_4 \cong \mathbb{Z}_{12}$.
- El que manda $1$ en $k \mapsto -k$ da $\mathbb{Z}_3 \rtimes \mathbb{Z}_4$, que no es abeliano.

**Si $Q \cong \mathbb{Z}_2 \times \mathbb{Z}_2$.** El trivial da $\mathbb{Z}_3 \times \mathbb{Z}_2 \times \mathbb{Z}_2 \cong \mathbb{Z}_6 \times \mathbb{Z}_2$. Un no trivial tiene como núcleo uno de los tres subgrupos de orden $2$ de $Q$, y hay uno para cada uno. Pero cualquier permutación de los tres elementos no nulos de $\mathbb{Z}_2 \times \mathbb{Z}_2$ es un automorfismo, porque la suma de dos distintos es siempre el tercero. Así, dos homomorfismos no triviales se obtienen uno del otro componiendo con un automorfismo de $Q$, y por **cambiar la acción por un automorfismo**, de [[Grupos de orden pq]], dan grupos isomorfos. Queda un solo grupo, que es $D_6$: en $D_6$, el subgrupo $\langle r^2 \rangle \cong \mathbb{Z}_3$ es normal, $\{e,r^3,s,r^3s\} \cong \mathbb{Z}_2 \times \mathbb{Z}_2$ lo complementa, y $s$ actúa invirtiendo $r^2$.

![[grupos-orden-12-arbol.svg|Un árbol que parte de un grupo de orden 12 y se divide según si hay cuatro o un 3-subgrupo de Sylow; la primera rama termina en A4 y la segunda se divide según el 2-subgrupo de Sylow y según si la acción es trivial, terminando en Z12, Z3 semidirecto Z4, Z6 por Z2 y D6|680]]

*El recorrido de la demostración. Cada rama termina en uno de los cinco grupos: los verdes son abelianos, porque vienen de la acción trivial, y los naranjos no lo son.*

## Son distintos

Los cinco grupos no son isomorfos entre sí:
- $\mathbb{Z}_{12}$ y $\mathbb{Z}_6 \times \mathbb{Z}_2$ son abelianos, y solo el primero tiene un elemento de orden $12$.
- $A_4$ tiene cuatro $3$-subgrupos de Sylow, y los otros dos no abelianos tienen uno.
- $\mathbb{Z}_3 \rtimes \mathbb{Z}_4$ tiene elementos de orden $4$, el generador de $\mathbb{Z}_4$, y $D_6$ no, porque sus rotaciones tienen orden $1$, $2$, $3$ o $6$ y sus reflexiones tienen orden $2$.

Una forma de tener los cinco grupos a la vista es contar cuántos elementos de cada orden tiene cada uno. Como un isomorfismo conserva el orden de los elementos, dos grupos con filas distintas no son isomorfos.

| Grupo | orden $1$ | orden $2$ | orden $3$ | orden $4$ | orden $6$ | orden $12$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| $\mathbb{Z}_{12}$ | $1$ | $1$ | $2$ | $2$ | $2$ | $4$ |
| $\mathbb{Z}_6 \times \mathbb{Z}_2$ | $1$ | $3$ | $2$ | $0$ | $6$ | $0$ |
| $A_4$ | $1$ | $3$ | $8$ | $0$ | $0$ | $0$ |
| $D_6$ | $1$ | $7$ | $2$ | $0$ | $2$ | $0$ |
| $\mathbb{Z}_3 \rtimes \mathbb{Z}_4$ | $1$ | $1$ | $2$ | $6$ | $2$ | $0$ |

En $\mathbb{Z}_3 \rtimes \mathbb{Z}_4$, con $a=(1,0)$ y $b=(0,1)$, los elementos son los $a^ib^j$ con $0 \leq i<3$ y $0 \leq j<4$, y $bab^{-1}=a^{-1}$. Los seis con $j$ impar tienen orden $4$: su cuadrado es $a^ib^j·a^ib^j=a^i·a^{-i}·b^{2j}=b^2$, que tiene orden $2$. El único elemento de orden $2$ es $b^2$, y los de orden $6$ son $ab^2$ y $a^2b^2$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $A_4$ no tiene ningún subgrupo de orden $6$, aunque $6$ divide a $12$.
>>[!demostracion]- Solución
>> Un subgrupo $H$ de orden $6$ tendría índice $2$, así que, como en la demostración del caso $n_3=4$, contendría el cuadrado de todo elemento de $A_4$, y en particular los ocho $3$-ciclos. Pero $8>6$. Es el ejemplo clásico de que el recíproco del teorema de Lagrange es falso.

>[!ejercicio] Ejercicio
> En $\mathbb{Z}_3 \rtimes \mathbb{Z}_4$, sean $a=(1,0)$ y $b=(0,1)$. Calcula el orden de $b^2$ y demuestra que $b^2$ conmuta con $a$.
>>[!demostracion]- Solución
>> $b$ tiene orden $4$, así que $b^2$ tiene orden $2$. La acción de $b^2$ es la de $b$ aplicada dos veces, $k \mapsto -(-k)=k$, que es la identidad. Luego $b^2ab^{-2}=a$, es decir, $b^2$ conmuta con $a$. De hecho $b^2$ está en el centro del grupo.

>[!ejercicio] Ejercicio
> ¿Cuál de los cinco grupos de orden $12$ es el grupo de rotaciones del tetraedro regular?
>>[!demostracion]- Solución
>> Las rotaciones del tetraedro tienen ocho rotaciones de orden $3$, alrededor de los ejes que pasan por un vértice, como en la figura de [[Teoría de Grupos/index|Teoría de Grupos]]. Cada eje da un subgrupo de orden $3$, y hay cuatro ejes, así que hay cuatro $3$-subgrupos de Sylow. Por el caso $n_3=4$, es $A_4$.
