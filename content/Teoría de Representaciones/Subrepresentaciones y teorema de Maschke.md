---
description: "Las subrepresentaciones, las representaciones irreducibles y la suma directa de representaciones, con el teorema de Maschke: toda representación de un grupo finito sobre los complejos es suma directa de irreducibles."
---
En álgebra lineal, una matriz se entiende partiendo el espacio en pedazos que ella respeta. Con una representación pasa lo mismo, pero los pedazos tienen que ser respetados por todas las matrices $\rho(g)$ a la vez. El teorema de Maschke dice que esos pedazos siempre alcanzan para partir la representación entera en piezas que ya no se pueden partir. En todo el artículo, $G$ es un grupo finito y $\rho: G \to GL(V)$ es una representación, como en [[Definición de representación]].

## Subrepresentaciones

>[!definicion] Definición
> Un subespacio $W$ de $V$ es **invariante** si $\rho(g)(w) \in W$ para todo $g \in G$ y todo $w \in W$. En ese caso, restringir cada $\rho(g)$ a $W$ da una representación de $G$ en $W$, que se llama una **subrepresentación**.
>
> La representación $V$ es **irreducible** si $V \neq \{0\}$ y sus únicos subespacios invariantes son $\{0\}$ y $V$.

Toda representación de grado $1$ es irreducible, porque un espacio de dimensión $1$ no tiene más subespacios que $\{0\}$ y él mismo.

**Ejemplo.** En la representación de permutación de $S_3$ en $\mathbb{C}^3$, cada $\sigma$ permuta las coordenadas.
- La recta $L$ generada por $(1,1,1)$ es invariante, porque permutar las coordenadas de $(c,c,c)$ no lo cambia. En ella, $S_3$ actúa trivialmente.
- El plano $W=\{(x,y,z) \mid x+y+z=0\}$ es invariante, porque permutar las coordenadas no cambia su suma.

Así, la representación de permutación no es irreducible. En el plano $W$, $S_3$ actúa como las simetrías del triángulo con vértices $e_1-\frac{1}{3}(1,1,1)$, $e_2-\frac{1}{3}(1,1,1)$ y $e_3-\frac{1}{3}(1,1,1)$, que es la representación de grado $2$ de $D_3$. Esa representación sí es irreducible, como veremos en [[Relaciones de ortogonalidad]] con una cuenta corta.

## Suma directa de representaciones

>[!definicion] Definición
> Si $\rho: G \to GL(V)$ y $\sigma: G \to GL(W)$ son representaciones, su **suma directa** es la representación en $V \oplus W$ dada por $g·(v,w)=(\rho(g)v,\sigma(g)w)$. En matrices, $g$ actúa por la matriz por bloques $\begin{pmatrix} \rho(g) & 0 \\ 0 & \sigma(g) \end{pmatrix}$.

Si $V=W_1 \oplus W_2$ como espacio vectorial, es decir, todo $v$ se escribe de una única manera como $w_1+w_2$ con $w_i \in W_i$, y ambos $W_i$ son invariantes, entonces $V$ es equivalente a la suma directa de las subrepresentaciones $W_1$ y $W_2$: en una base formada por una base de $W_1$ seguida de una de $W_2$, todas las matrices $\rho(g)$ son diagonales por bloques. En el ejemplo de $S_3$, $\mathbb{C}^3=L \oplus W$, porque $(x,y,z)=c(1,1,1)+(x-c,y-c,z-c)$ con $c=\frac{x+y+z}{3}$ es la única escritura posible.

## El teorema de Maschke

La idea es que todo subespacio invariante tiene un complemento invariante. Para construirlo, se elige cualquier complemento y se lo **promedia** sobre el grupo. Aquí se usa que $G$ es finito y que en $\mathbb{C}$ se puede dividir por $|G|$.

Veamos el promedio en un caso chico antes de la demostración. Sea $\mathbb{Z}_2=\{0,1\}$ actuando en $\mathbb{C}^2$ con $\rho(1)(x,y)=(y,x)$, que intercambia las coordenadas, y sea $W$ la recta generada por $(1,1)$, que es invariante. Un complemento cualquiera es la recta del eje $y$, y la proyección sobre $W$ a lo largo de ella es $P(x,y)=(x,x)$, porque $(x,y)=x(1,1)+(0,y-x)$. Pero el eje $y$ no es invariante, porque el intercambio lo manda en el eje $x$. Promediando $P$ con su versión intercambiada, $\rho(1)P\rho(1)^{-1}(x,y)=\rho(1)P(y,x)=(y,y)$, se obtiene

$$
Q(x,y)=\tfrac{1}{2}\big((x,x)+(y,y)\big)=\left(\tfrac{x+y}{2},\tfrac{x+y}{2}\right),
$$

cuyo núcleo es la recta generada por $(1,-1)$, que sí es invariante. El promedio corrigió la mala elección del complemento.

![[representaciones-maschke-promedio.svg|Un plano con la diagonal generada por 1,1 en turquesa, el eje vertical en gris con trazo discontinuo, una flecha curva morada, rotulada rho de 1, que lo lleva al eje horizontal, también en gris discontinuo, y la antidiagonal generada por 1,-1 en naranja|420]]

*La recta invariante $W$, en turquesa. El primer complemento, el eje vertical en gris, no es invariante: el intercambio de coordenadas $\rho(1)$, la flecha morada, lo manda en el eje horizontal. El promedio de las dos proyecciones tiene como núcleo la recta $W'$ de $(1,-1)$, en naranja, que el intercambio deja en su lugar.*

El nuevo complemento es invariante porque el promedio ya no prefiere ninguno de los dos ejes: el intercambio manda $Q$ en sí misma, así que manda su núcleo en sí mismo. La demostración general hace exactamente esto, con $|G|$ términos en vez de dos.

>[!general] Complemento invariante
>>[!teorema] Teorema
>> Sea $W$ un subespacio invariante de $V$. Luego existe un subespacio invariante $W'$ con $V=W \oplus W'$.
>
>>[!demostracion] Demostración
>> _Un complemento cualquiera._ Sea $w_1,\dots,w_k$ una base de $W$. Agregando vectores de $V$ que no estén en el subespacio generado por la lista, uno a la vez, la lista sigue siendo independiente: si $\sum a_iw_i+bv=0$ con $b \neq 0$, entonces $v$ estaría en el generado. Por el **lema del intercambio**, de [[Espacios vectoriales sobre un cuerpo]], esto termina, y se llega a una base $w_1,\dots,w_k,u_1,\dots,u_l$ de $V$. Sea $P: V \to V$ la función lineal con $P(w_i)=w_i$ y $P(u_j)=0$. Así, $P(V) \subseteq W$ y $P(w)=w$ para todo $w \in W$.
>>
>> _El promedio._ Sea
>>
>> $$
>> Q=\frac{1}{|G|}\sum_{g \in G} \rho(g)\,P\,\rho(g)^{-1}.
>> $$
>>
>> Como $W$ es invariante, $\rho(g)^{-1}=\rho(g^{-1})$ manda $W$ en $W$, $P$ lo fija y $\rho(g)$ lo devuelve a su lugar, así que cada término manda $V$ en $W$ y fija los $w \in W$. Luego $Q(V) \subseteq W$ y $Q(w)=\frac{1}{|G|}\sum_g w=w$ para $w \in W$. Además, $Q$ conmuta con la acción: para $h \in G$,
>>
>> $$
>> \rho(h)\,Q\,\rho(h)^{-1}=\frac{1}{|G|}\sum_{g \in G} \rho(hg)\,P\,\rho(hg)^{-1}=Q,
>> $$
>>
>> porque $g \mapsto hg$ recorre todo $G$ una vez.
>>
>> _El complemento._ Sea $W'=\ker Q$. Es invariante: si $Q(v)=0$, entonces $Q(\rho(h)v)=\rho(h)Q(v)=0$. Todo $v$ se escribe como $v=Q(v)+(v-Q(v))$, con $Q(v) \in W$ y $Q(v-Q(v))=Q(v)-Q(v)=0$, porque $Q$ fija a $Q(v) \in W$. La escritura es única: si $v \in W \cap W'$, entonces $v=Q(v)=0$. Por lo tanto $V=W \oplus W'$.

>[!general] Teorema de Maschke
>>[!teorema] Teorema
>> Toda representación $V \neq \{0\}$ de un grupo finito es suma directa de subrepresentaciones irreducibles.
>
>>[!demostracion] Demostración
>> Por inducción sobre $\dim V$. Si $V$ es irreducible, ya está; esto incluye el caso $\dim V=1$. Si no, tiene un subespacio invariante $W$ con $W \neq \{0\}$ y $W \neq V$. Por el **complemento invariante**, $V=W \oplus W'$ con $W'$ invariante, y ambos tienen dimensión menor que la de $V$. Por la hipótesis de inducción, cada uno es suma directa de irreducibles, y juntando las dos sumas se obtiene la de $V$.

Sin la finitud del grupo, el teorema falla. Por ejemplo, $\mathbb{Z}$ actúa en $\mathbb{C}^2$ con $\rho(n)=\begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$. La recta generada por $e_1$ es invariante, pero no tiene un complemento invariante, porque ningún vector fuera de ella es un vector propio de $\rho(1)$. Aquí no hay cómo promediar: la suma sobre $\mathbb{Z}$ tiene infinitos términos.

También falla si no se puede dividir por $|G|$. Sobre el cuerpo $\mathbb{F}_2=\mathbb{Z}_2$ de dos elementos, de [[Dominios de integridad y cuerpos]], sea el grupo $\mathbb{Z}_2$ actuando en $\mathbb{F}_2^2$ por intercambio de coordenadas. La recta $\{(0,0),(1,1)\}$ es invariante. Las únicas otras rectas de $\mathbb{F}_2^2$ son las generadas por $(1,0)$ y por $(0,1)$, y el intercambio manda una en la otra, así que ninguna es un complemento invariante. En la demostración, el promedio pedía dividir por $|G|=2$, que en $\mathbb{F}_2$ es $0$.

En el lenguaje de [[Módulos semisimples]], el teorema de Maschke dice que las representaciones de un grupo finito son módulos semisimples.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $\mathbb{Z}_2=\{0,1\}$ actuando en $\mathbb{C}^2$ intercambiando las coordenadas. Descompón esta representación en irreducibles.
>>[!demostracion]- Solución
>> Las rectas generadas por $(1,1)$ y $(1,-1)$ son invariantes: el intercambio fija a $(1,1)$ y manda $(1,-1)$ en $-(1,-1)$. Como $(x,y)=\frac{x+y}{2}(1,1)+\frac{x-y}{2}(1,-1)$, de manera única, $\mathbb{C}^2$ es su suma directa. La primera es la representación trivial, y la segunda es la de grado $1$ con $\rho(1)=-1$.

>[!ejercicio] Ejercicio
> Demuestra que si $V$ es irreducible, entonces para todo $v \neq 0$, los vectores $\rho(g)(v)$ con $g \in G$ generan $V$.
>>[!demostracion]- Solución
>> El subespacio generado por los $\rho(g)(v)$ es invariante, porque $\rho(h)\rho(g)(v)=\rho(hg)(v)$, y no es $\{0\}$, porque contiene a $\rho(e)(v)=v$. Como $V$ es irreducible, es todo $V$. En particular, el grado de una irreducible es a lo más $|G|$.

>[!ejercicio] Ejercicio
> En la demostración del **complemento invariante**, verifica que $Q \circ Q=Q$.
>>[!demostracion]- Solución
>> Para todo $v$, $Q(v) \in W$, y $Q$ fija los elementos de $W$, así que $Q(Q(v))=Q(v)$. Una función lineal con $Q \circ Q=Q$ se llama una **proyección**: aquí proyecta sobre $W$ a lo largo de $W'$.
