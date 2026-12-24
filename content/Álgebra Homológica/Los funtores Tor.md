---
description: "Los funtores Tor, que miden cuánta exactitud pierde el producto tensorial: su definición con una resolución proyectiva, el cálculo de Tor₁(Z_n,B) como los elementos de B que n anula, de donde viene el nombre, y los módulos planos."
---
El producto tensorial es exacto a la derecha pero no a la izquierda, como vimos en [[Producto tensorial]]. Los funtores $\mathrm{Tor}_n(A,B)$ miden esa falla, del mismo modo que [[Los funtores Ext]] miden la de $\mathrm{Hom}$: se toma una resolución proyectiva de $A$, se le aplica $-\otimes B$, y se calcula la homología. El nombre viene de **torsión**, y el cálculo principal de este artículo explica por qué.

## Definición

Sea $\cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} A \to 0$ una resolución proyectiva, como en [[Resoluciones proyectivas]]. Borramos $A$ y aplicamos $-\otimes B$:
$$
\cdots \to P_2 \otimes B \xrightarrow{\ d_2 \otimes \mathrm{id}\ } P_1 \otimes B \xrightarrow{\ d_1 \otimes \mathrm{id}\ } P_0 \otimes B \to 0.
$$
Ahora las flechas siguen en el mismo sentido que en la resolución. Es un complejo, porque $(d_n \otimes \mathrm{id}) \circ (d_{n+1} \otimes \mathrm{id})=(d_n \circ d_{n+1}) \otimes \mathrm{id}=0$.

>[!definicion] Definición
> El módulo $\mathrm{Tor}_n(A,B)$ es la homología de ese complejo en $P_n \otimes B$:
> $$
> \mathrm{Tor}_n(A,B)=\frac{\ker(d_n \otimes \mathrm{id})}{\mathrm{Im}\,(d_{n+1} \otimes \mathrm{id})},
> $$
> con $d_0 \otimes \mathrm{id}=0$.

Como con $\mathrm{Ext}$, el resultado no depende de la resolución elegida, aunque no lo demostramos aquí.

>[!general] Tor₀ es el producto tensorial
>>[!teorema] Teorema
>> $\mathrm{Tor}_0(A,B) \cong A \otimes B$.
>
>>[!demostracion] Demostración
>> La sucesión $P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} A \to 0$ es exacta. Como el producto tensorial conmuta, en el sentido de que $X \otimes B \cong B \otimes X$ con $x \otimes b \mapsto b \otimes x$, el teorema **el producto tensorial es exacto a la derecha** también vale tensorizando por la derecha, y
>> $$
>> P_1 \otimes B \xrightarrow{\ d_1 \otimes \mathrm{id}\ } P_0 \otimes B \xrightarrow{\ \varepsilon \otimes \mathrm{id}\ } A \otimes B \to 0
>> $$
>> es exacta. Luego $\varepsilon \otimes \mathrm{id}$ es sobreyectivo con núcleo $\mathrm{Im}\,(d_1 \otimes \mathrm{id})$, y por el primer teorema de isomorfía, $A \otimes B \cong (P_0 \otimes B)/\mathrm{Im}\,(d_1 \otimes \mathrm{id})$, que es $\mathrm{Tor}_0(A,B)$.

## La torsión

>[!general] Tor de un grupo cíclico
>>[!teorema] Teorema
>> Sea $B$ un grupo abeliano y sea $n \geq 1$. Entonces $\mathrm{Tor}_1(\mathbb{Z}_n,B) \cong \{b \in B \mid nb=0\}$, y $\mathrm{Tor}_k(\mathbb{Z}_n,B)=0$ para $k \geq 2$.
>
>>[!demostracion] Demostración
>> Usamos la resolución $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z} \to \mathbb{Z}_n \to 0$. Al aplicar $-\otimes B$ queda
>> $$
>> 0 \to \mathbb{Z} \otimes B \xrightarrow{\ (\cdot n) \otimes \mathrm{id}\ } \mathbb{Z} \otimes B \to 0.
>> $$
>> Por el teorema **producto con el anillo**, $\mathbb{Z} \otimes B \cong B$ con $k \otimes b \mapsto kb$, y con esa identificación la flecha manda $1 \otimes b \mapsto n \otimes b=1 \otimes nb$, es decir, es multiplicar por $n$ en $B$. La homología en el primer lugar es su núcleo, $\{b \in B \mid nb=0\}$, y los lugares siguientes son $0$.

Los elementos $b$ con $nb=0$ son los elementos de **torsión** de $B$ cuyo orden divide a $n$. De ahí el nombre: $\mathrm{Tor}_1(\mathbb{Z}_n,B)$ es la parte de la torsión de $B$ que "ve" $\mathbb{Z}_n$. Algunos casos:
- $\mathrm{Tor}_1(\mathbb{Z}_n,\mathbb{Z})=0$ y $\mathrm{Tor}_1(\mathbb{Z}_n,\mathbb{Q})=0$, porque esos grupos no tienen torsión.
- $\mathrm{Tor}_1(\mathbb{Z}_m,\mathbb{Z}_n) \cong \mathbb{Z}_{\mathrm{mcd}(m,n)}$, porque los $b \in \mathbb{Z}_n$ con $mb=0$ forman el subgrupo cíclico de orden $\mathrm{mcd}(m,n)$.
- $\mathrm{Tor}_1(\mathbb{Z}_n,\mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}_n$, porque los elementos de $\mathbb{Q}/\mathbb{Z}$ con $nb=0$ son las clases de $0,\frac{1}{n},\dots,\frac{n-1}{n}$.

La conexión con el ejemplo del final de [[Producto tensorial]] es directa: al tensorizar $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z}$ por $B$, la flecha que queda es multiplicar por $n$ en $B$, y lo que le impide ser inyectiva es exactamente su núcleo, $\mathrm{Tor}_1(\mathbb{Z}_n,B)$.

## Módulos planos

>[!definicion] Definición
> Un módulo $M$ es **plano** si $M \otimes -$ conserva la inyectividad: si $f: A \to B$ es inyectivo, entonces $\mathrm{id} \otimes f: M \otimes A \to M \otimes B$ también lo es.

La definición solo pide conservar la inyectividad, pero eso basta para conservar todas las sucesiones exactas.

>[!general] Los planos conservan la exactitud
>>[!teorema] Teorema
>> Si $M$ es plano y $A \xrightarrow{f} B \xrightarrow{g} C$ es exacta, entonces $M \otimes A \xrightarrow{\mathrm{id} \otimes f} M \otimes B \xrightarrow{\mathrm{id} \otimes g} M \otimes C$ es exacta. En consecuencia, $\mathrm{Tor}_n(A,M)=0$ para todo $A$ y todo $n \geq 1$.
>
>>[!demostracion] Demostración
>> La idea es partir la sucesión en piezas donde ya sabemos qué pasa. Sea $K=\mathrm{Im}\,f=\ker g$ y sea $I=\mathrm{Im}\,g \subseteq C$. Entonces $f$ es la composición de $f_1: A \to K$, que es sobreyectiva, con la inclusión $K \to B$, y $g$ es la composición de $g_1: B \to I$, que es sobreyectiva, con la inclusión $j: I \to C$. Además $0 \to K \to B \xrightarrow{g_1} I \to 0$ es exacta corta.
>>
>> Al tensorizar por $M$, y como $\mathrm{id} \otimes (h \circ k)=(\mathrm{id} \otimes h) \circ (\mathrm{id} \otimes k)$, que se comprueba en los tensores puros:
>> - $\mathrm{id} \otimes f_1$ es sobreyectiva, como en la primera parte de la demostración de **el producto tensorial es exacto a la derecha**.
>> - $0 \to M \otimes K \to M \otimes B \to M \otimes I \to 0$ es exacta: en $M \otimes B$ y en $M \otimes I$ por **el producto tensorial es exacto a la derecha**, y en $M \otimes K$ porque $M$ es plano y $K \to B$ es inyectiva.
>> - $\mathrm{id} \otimes j$ es inyectiva, porque $M$ es plano.
>>
>> Como $\mathrm{id} \otimes f_1$ es sobreyectiva, la imagen de $\mathrm{id} \otimes f$ es la imagen de $M \otimes K \to M \otimes B$, que es el núcleo de $\mathrm{id} \otimes g_1$. Como $\mathrm{id} \otimes j$ es inyectiva, el núcleo de $\mathrm{id} \otimes g=(\mathrm{id} \otimes j) \circ (\mathrm{id} \otimes g_1)$ es el mismo que el de $\mathrm{id} \otimes g_1$. Luego $\mathrm{Im}(\mathrm{id} \otimes f)=\ker(\mathrm{id} \otimes g)$.
>>
>> Para los $\mathrm{Tor}$: la resolución $\cdots \to P_1 \to P_0 \to A \to 0$ es exacta, así que, usando $X \otimes M \cong M \otimes X$, también lo es $\cdots \to P_1 \otimes M \to P_0 \otimes M \to A \otimes M \to 0$. Al borrar $A \otimes M$, la exactitud en cada $P_n \otimes M$ con $n \geq 1$ no cambia, así que la homología ahí, $\mathrm{Tor}_n(A,M)$, es $0$.

Algunos ejemplos:
- **$R$ es plano**, porque $R \otimes A \cong A$, y con esa identificación $\mathrm{id} \otimes f$ es el mismo $f$.
- **$\mathbb{Z}_n$ no es plano** sobre $\mathbb{Z}$, con $n \geq 2$: el ejemplo del final de [[Producto tensorial]] muestra que $\mathbb{Z}_2 \otimes -$ convierte la inyección $\cdot 2: \mathbb{Z} \to \mathbb{Z}$ en la función $0$.
- **$\mathbb{Q}$ es plano** sobre $\mathbb{Z}$. No lo demostramos, pero es coherente con que $\mathrm{Tor}_1(\mathbb{Z}_n,\mathbb{Q})=0$.

Los proyectivos dan muchos más ejemplos.

>[!general] Los proyectivos son planos
>>[!teorema] Teorema
>> Todo módulo proyectivo es plano.
>
>>[!demostracion] Demostración
>> **Libres.** Sea $F$ libre con base $\{e_i\}$, es decir, una suma directa de copias de $R$, y sea $f: A \to B$ inyectivo. Por el teorema **producto de una suma directa** de [[Producto tensorial]] y por **producto con el anillo**, $F \otimes A$ es la suma directa de copias de $A$, una por cada $e_i$, con $e_i \otimes a$ correspondiendo a $a$ en la copia $i$, y lo mismo para $B$. Con esa identificación, $\mathrm{id} \otimes f$ manda $e_i \otimes a$ en $e_i \otimes f(a)$, es decir, aplica $f$ en cada coordenada. Como $f$ es inyectivo, eso es inyectivo.
>>
>> **Proyectivos.** Sea $P$ proyectivo, y sea $Q$ con $F=P \oplus Q$ libre, como en [[Módulos proyectivos]]. Por **producto de una suma directa**, $F \otimes A \cong (P \otimes A) \oplus (Q \otimes A)$, y con esa identificación $\mathrm{id}_F \otimes f$ es $\mathrm{id}_P \otimes f$ en la primera coordenada y $\mathrm{id}_Q \otimes f$ en la segunda. Si $x \in P \otimes A$ cumple $(\mathrm{id}_P \otimes f)(x)=0$, entonces $(x,0)$ va a $0$ por $\mathrm{id}_F \otimes f$, que es inyectivo porque $F$ es libre. Luego $x=0$.

En particular, $\mathrm{Tor}_n(A,P)=0$ para $n \geq 1$ cuando $P$ es proyectivo. El recíproco es falso: $\mathbb{Q}$ es plano y no es proyectivo. Para ver que no es proyectivo, supongamos que $\mathbb{Q} \oplus Q$ es libre, como en la caracterización de [[Módulos proyectivos]], con base $\{e_i\}$. Cada coordenada $\pi_i$ en esa base, restringida a $\mathbb{Q}$, es un homomorfismo $\mathbb{Q} \to \mathbb{Z}$. Pero el único homomorfismo $\varphi: \mathbb{Q} \to \mathbb{Z}$ es $0$: si $\varphi(q)=k \neq 0$, sea $x=\varphi\left(\frac{q}{2k}\right) \in \mathbb{Z}$. Entonces $2k·x=\varphi(q)=k$, así que $2x=1$, lo que es imposible para un entero. Luego todas las coordenadas de cada $(q,0)$ son $0$, así que $(q,0)=0$ para todo $q \in \mathbb{Q}$, una contradicción.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $\mathrm{Tor}_1(\mathbb{Z}_6,\mathbb{Z}_4)$ y $\mathrm{Tor}_1(\mathbb{Z}_6,\mathbb{Z}_2 \oplus \mathbb{Z}_3 \oplus \mathbb{Z})$.
>>[!demostracion]- Solución
>> Los $b \in \mathbb{Z}_4$ con $6b=0$ son los de $2b=0$, es decir, $\{0,2\}$, así que el primero es $\mathbb{Z}_2$. En el segundo, $6b=0$ en cada coordenada: en $\mathbb{Z}_2$ y en $\mathbb{Z}_3$ se cumple siempre, y en $\mathbb{Z}$ solo para $0$. Luego es $\mathbb{Z}_2 \oplus \mathbb{Z}_3 \cong \mathbb{Z}_6$.

>[!ejercicio] Ejercicio
> Demuestra que $\mathrm{Tor}_1(\mathbb{Z}_m,\mathbb{Z}_n)$ y $\mathbb{Z}_m \otimes \mathbb{Z}_n$ son isomorfos.
>>[!demostracion]- Solución
>> Por el teorema **producto de grupos cíclicos**, $\mathbb{Z}_m \otimes \mathbb{Z}_n \cong \mathbb{Z}_d$ con $d=\mathrm{mcd}(m,n)$. Por el cálculo de este artículo, $\mathrm{Tor}_1(\mathbb{Z}_m,\mathbb{Z}_n)$ son los $b \in \mathbb{Z}_n$ con $mb \equiv 0 \pmod n$, es decir, los múltiplos de $n/d$, que forman un grupo cíclico de orden $d$. Los dos son $\mathbb{Z}_d$.

>[!ejercicio] Ejercicio
> Demuestra que si $M$ es plano y $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ es exacta corta, entonces $0 \to M \otimes A \to M \otimes B \to M \otimes C \to 0$ también lo es.
>>[!demostracion]- Solución
>> Por el teorema **el producto tensorial es exacto a la derecha**, la sucesión es exacta en $M \otimes B$ y en $M \otimes C$. Falta que $\mathrm{id} \otimes f$ sea inyectivo, y eso es justo lo que dice que $M$ sea plano, porque $f$ es inyectivo.
