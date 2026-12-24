---
description: "Los grupos nilpotentes, definidos por la serie central ascendente, que se obtiene sacando el centro una y otra vez: los p-grupos y los productos de p-grupos son nilpotentes, todo nilpotente es resoluble, y S_3 muestra que el recíproco es falso."
---
Los grupos abelianos son los más fáciles de entender. Los [[Grupos resolubles]] están armados con piezas abelianas, pero pegadas de cualquier manera. Entre medio están los grupos nilpotentes: los que se vuelven abelianos "por capas", sacando el centro una y otra vez. Son exactamente los grupos que se parecen a los $p$-grupos.

## La serie central ascendente

Recordemos de [[Ecuación de clases y centro de un grupo]] que el centro $Z(G)$ son los elementos que conmutan con todo, y que es un subgrupo normal. La idea es cocientar por el centro y mirar el centro del cociente.

>[!definicion] Definición
> La **serie central ascendente** de $G$ es la cadena $Z_0 \subseteq Z_1 \subseteq Z_2 \subseteq \cdots$ definida por $Z_0=\{e\}$ y, para cada $i$,
> $$
> Z_{i+1}=\{g \in G \mid gZ_i \in Z(G/Z_i)\}.
> $$
> Es decir, $Z_{i+1}/Z_i$ es el centro de $G/Z_i$. El grupo $G$ es **nilpotente** si $Z_c=G$ para algún $c$.

En particular, $Z_1=Z(G)$. Cada $Z_i$ es normal en $G$, por inducción: $Z_{i+1}$ es la preimagen del centro de $G/Z_i$, que es normal, por la proyección $G \to G/Z_i$.

Para entender qué elementos están en $Z_{i+1}$, notemos que $gZ_i$ conmuta con $xZ_i$ si y solo si $gxZ_i=xgZ_i$, es decir, si $gx=xg·z$ para algún $z \in Z_i$. Así, $Z_{i+1}$ está formado por los $g$ que conmutan con todos los elementos de $G$ **salvo un error que está en $Z_i$**. El centro $Z_1$ son los que conmutan con todo sin error; $Z_2$ son los que conmutan con todo salvo un error central, y así. Por ejemplo, en $D_4$, con $Z_1=\{e,r^2\}$, la rotación $r$ no conmuta con $s$, pero

$$
r·s=s·r^{-1}=(s·r)·r^2,
$$

y el error $r^2$ está en $Z_1$. En $D_4$ pasa lo mismo con cualquier par de elementos, porque $D_4/Z_1$ tiene orden $4$ y es abeliano, y por eso $Z_2=D_4$.

**Ejemplos.**
- Un grupo abeliano es nilpotente con $c=1$, porque $Z_1=Z(G)=G$.
- En $D_4$, el centro es $\{e,r^2\}$, y el cociente $D_4/\{e,r^2\}$ tiene orden $4$, así que es abeliano y su centro es todo. Luego $Z_2=D_4$, y $D_4$ es nilpotente.
- En $S_3$, el centro es $\{e\}$, así que $Z_1=Z_0$, y la serie se queda en $\{e\}$ para siempre. Luego $S_3$ no es nilpotente.

![[estructura-serie-central-d4.svg|Una columna con D4 arriba, el centro de D4 formado por e y r cuadrado al medio, y la identidad abajo; junto al primer tramo, D4 sobre su centro isomorfo a Z2 por Z2, y junto al segundo, el centro isomorfo a Z2|380]]

*La serie central ascendente de $D_4$ llega a todo el grupo en dos pasos. Junto a cada tramo está el cociente, y los dos son abelianos.*

## Los p-grupos

>[!general] Los p-grupos son nilpotentes
>>[!teorema] Teorema
>> Todo grupo de orden $p^k$, con $p$ primo, es nilpotente.
>
>>[!demostracion] Demostración
>> Mientras $Z_i \neq G$, el cociente $G/Z_i$ es un $p$-grupo no trivial, y por [[Ecuación de clases y centro de un grupo]] su centro no es trivial. Luego $Z_{i+1}/Z_i \neq \{e\}$, es decir, $Z_{i+1}$ es estrictamente más grande que $Z_i$. Como $G$ es finito, la cadena no puede crecer para siempre, y llega a $G$.

>[!general] Productos de nilpotentes
>>[!teorema] Teorema
>> Si $G$ y $H$ son nilpotentes, $G \times H$ también lo es. En particular, todo producto directo de $p$-grupos, incluso para primos distintos, es nilpotente.
>
>>[!demostracion] Demostración
>> El centro de $G \times H$ es $Z(G) \times Z(H)$, porque $(g,h)$ conmuta con todo si y solo si $g$ conmuta con todo $G$ y $h$ con todo $H$. Aplicando esto a los cocientes, por inducción se obtiene $Z_i(G \times H)=Z_i(G) \times Z_i(H)$, usando que $(G \times H)/(A \times B) \cong G/A \times H/B$. Si $Z_c(G)=G$ y $Z_d(H)=H$, con $m$ el mayor de $c$ y $d$, se tiene $Z_m(G \times H)=G \times H$.

Un teorema que no demostramos aquí dice que vale el recíproco: **un grupo finito es nilpotente si y solo si es el producto directo de sus subgrupos de Sylow**. Así, los nilpotentes finitos son justamente los que se arman con $p$-grupos sin pegarlos de ninguna forma retorcida.

## Nilpotente implica resoluble

>[!general] Todo nilpotente es resoluble
>>[!teorema] Teorema
>> Todo grupo nilpotente es resoluble.
>
>>[!demostracion] Demostración
>> Si $Z_c=G$, la cadena $\{e\}=Z_0 \trianglelefteq Z_1 \trianglelefteq \cdots \trianglelefteq Z_c=G$ tiene cada $Z_i$ normal en $G$, y por lo tanto en $Z_{i+1}$, y sus cocientes $Z_{i+1}/Z_i=Z(G/Z_i)$ son abelianos, por ser centros. Esa es la definición de resoluble.

El recíproco es falso: $S_3$ es resoluble, con la cadena $\{e\} \trianglelefteq A_3 \trianglelefteq S_3$ de cocientes $\mathbb{Z}_3$ y $\mathbb{Z}_2$, pero no es nilpotente. Entre los grupos de orden $12$ de [[Grupos de orden 12]], todos son resolubles, pero solo los dos abelianos son nilpotentes.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula la serie central ascendente de $Q_8$, el grupo de los cuaterniones de [[Grupos de orden pequeño]].
>>[!demostracion]- Solución
>> El centro de $Q_8$ es $\{\pm\mathbf{1}\}$. El cociente tiene orden $4$, así que es abeliano, y $Z_2=Q_8$. Como en $D_4$, la serie es $\{\mathbf{1}\} \subseteq \{\pm\mathbf{1}\} \subseteq Q_8$. También es consecuencia de que $Q_8$ es un $2$-grupo.

>[!ejercicio] Ejercicio
> Demuestra que todo grupo nilpotente $G \neq \{e\}$ tiene centro no trivial.
>>[!demostracion]- Solución
>> Si $Z(G)=\{e\}$, entonces $Z_1=Z_0$, y por definición $Z_2$ depende solo de $Z_1$, así que $Z_2=Z_1=\{e\}$, y así para siempre. Nunca se llega a $G \neq \{e\}$, así que $G$ no sería nilpotente.

>[!ejercicio] Ejercicio
> Demuestra que $D_6$, de orden $12$, no es nilpotente.
>>[!demostracion]- Solución
>> El centro de $D_6$ es $\{e,r^3\}$, porque $r^3$ es la única rotación no trivial que conmuta con las reflexiones, $sr^3s^{-1}=r^{-3}=r^3$, y ninguna reflexión conmuta con $r$. El cociente $D_6/\{e,r^3\}$ tiene orden $6$ y está generado por las clases de $r$, de orden $3$, y de $s$, que no conmutan, así que es isomorfo a $S_3$, cuyo centro es trivial. Luego $Z_2=Z_1 \neq D_6$, y la serie se detiene.
