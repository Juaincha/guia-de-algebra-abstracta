---
description: Cómo se construye la tabla de Cayley de un grupo finito, qué se puede leer en ella (neutro, inversos, conmutatividad) y por qué cada elemento aparece una sola vez en cada fila y columna.
---
Un grupo finito queda completamente descrito si sabemos el resultado de operar cada par de sus elementos. La forma más ordenada de escribir todos esos resultados es una tabla, como las de sumar y multiplicar del colegio. Estas tablas se llaman **tablas de Cayley**, en honor a Arthur Cayley, que las usó en 1854 en uno de los primeros artículos sobre grupos abstractos. Ya vimos una en la portada, la de $D_3$, y otra en [[Grupo aditivo de enteros mod n]], la de $\mathbb{Z}_5$.

## Construcción

>[!definicion] Definición
> Sea $(G,·)$ un grupo finito con elementos $g_1,g_2,\dots,g_n$. La **tabla de Cayley** de $G$ es la tabla de $n \times n$ que tiene en la fila $i$ y la columna $j$ el producto $g_i·g_j$.

Es importante respetar la convención: el elemento de la fila va a la izquierda y el de la columna, a la derecha. En un grupo abeliano da lo mismo, pero en uno que no lo es, cambiar la convención cambia la tabla. Por ejemplo, la tabla de $D_3$, con los elementos $e,r,r^2,s,rs,r^2s$:

![[portada-tabla-de-cayley-d3.svg|Una tabla de seis por seis con los elementos e, r, r cuadrado, s, rs y r cuadrado s en casillas de seis colores|410]]

*La tabla de Cayley de $D_3$. Por ejemplo, en la fila de $r$ y la columna de $s$ está $r·s=rs$, mientras que en la fila de $s$ y la columna de $r$ está $s·r=r^2s$.*

Para llenarla basta con las tres propiedades de [[Grupo diedral]], $r^3=e$, $s^2=e$ y $srs=r^{-1}$, de las que sale $sr^k=r^{-k}s$. Por ejemplo, $s·rs=(sr)s=(r^{-1}s)s=r^{-1}s^2=r^{-1}=r^2$, que es lo que aparece en la fila de $s$ y la columna de $rs$.

## Lo que se lee en una tabla

Una vez construida la tabla, varias propiedades del grupo se ven a simple vista:

1. **El neutro.** La fila de $e$ repite los encabezados de las columnas, porque $e·g_j=g_j$, y la columna de $e$ repite los encabezados de las filas.
2. **Los inversos.** Si en la fila de $a$ y la columna de $b$ está $e$, entonces $a·b=e$, y por la **bilateralidad del inverso** y la **unicidad del inverso** de [[Propiedades básicas]], $b=a^{-1}$. En la tabla de $D_3$, la $e$ de la fila de $r$ está en la columna de $r^2$, así que $r^{-1}=r^2$. Las $e$ de la diagonal marcan los elementos que son su propio inverso: en $D_3$, las tres reflexiones.
3. **La conmutatividad.** El grupo es abeliano si y solo si la tabla es simétrica respecto a la diagonal principal, es decir, si lo que está en la fila $i$ y la columna $j$ es igual a lo que está en la fila $j$ y la columna $i$. Esto es así porque en esas dos casillas están $g_i·g_j$ y $g_j·g_i$. La tabla de $\mathbb{Z}_5$ es simétrica y la de $D_3$ no lo es, ya que $r·s=rs$ pero $s·r=r^2s$.

## Cuadrados latinos

En todas las tablas que hemos visto, cada elemento aparece exactamente una vez en cada fila y en cada columna, como en un sudoku. Una tabla con esta propiedad se llama **cuadrado latino**.

>[!general] Las tablas de Cayley son cuadrados latinos
>>[!teorema] Teorema
>> En la tabla de Cayley de un grupo finito, cada elemento del grupo aparece exactamente una vez en cada fila y exactamente una vez en cada columna.
>
>>[!demostracion] Demostración
>> Sea $G=\{g_1,\dots,g_n\}$ y sea $a=g_i$. La fila de $a$ contiene $a·g_1,a·g_2,\dots,a·g_n$, es decir, $L_a(g_1),L_a(g_2),\dots,L_a(g_n)$, donde $L_a$ es la multiplicación por la izquierda por $a$. Por la **biyectividad del producto** de [[Biyectividad del producto y orden]], $L_a$ es una biyección. Como es inyectiva, los $n$ resultados de la fila son distintos, así que ningún elemento aparece dos veces. Como es sobreyectiva, todo elemento de $G$ es alguno de ellos, así que todo elemento aparece. Por lo tanto cada elemento aparece exactamente una vez en la fila de $a$.
>>
>> Para la columna de $a$, que contiene $g_1·a,\dots,g_n·a$, el argumento es el mismo, usando la multiplicación por la derecha $R_a$.

Gracias a esto, una tabla parcialmente llena se puede completar como un sudoku, como haremos en el ejercicio del final. Pero hay que tener cuidado: no todo cuadrado latino es la tabla de un grupo. Por ejemplo, la resta en $\mathbb{Z}_3$, definida como $[a]-[b] \coloneqq [a-b]$, tiene la siguiente tabla:

$$
\begin{array}{c|ccc}
- & [0] & [1] & [2] \\
\hline
[0] & [0] & [2] & [1] \\
[1] & [1] & [0] & [2] \\
[2] & [2] & [1] & [0]
\end{array}
$$

Es un cuadrado latino, pero no es un grupo. Por un lado, la resta no es asociativa: $([0]-[1])-[1]=[2]-[1]=[1]$, mientras que $[0]-([1]-[1])=[0]-[0]=[0]$. Por otro lado, no hay neutro por la izquierda: la columna de $[0]$ muestra que $[e]-[0]=[0]$ solo si $[e]=[0]$, pero $[0]-[1]=[2] \neq [1]$. La tabla de un grupo siempre es un cuadrado latino, pero además tiene que cumplir la asociatividad, que no se ve a simple vista en la tabla.

## Dos grupos de orden 4

Con las tablas podemos comparar grupos fácilmente. Veamos dos grupos de orden $4$, con elementos que llamaremos $e,a,b,c$:

![[tablas-de-cayley-z4-y-klein.svg|Dos tablas de cuatro por cuatro con los elementos e, a, b y c en casillas de colores, en la de la izquierda cada fila es la anterior corrida un lugar y en la de la derecha la diagonal tiene solo e|600]]

*A la izquierda, $\mathbb{Z}_4$, con $e=[0]$, $a=[1]$, $b=[2]$ y $c=[3]$. A la derecha, el grupo de Klein $V$, en el que todo elemento es su propio inverso.*

La tabla de la izquierda es la de $(\mathbb{Z}_4,+)$ con sus elementos renombrados. En ella, $a$ tiene orden $4$, porque $a^2=b$, $a^3=c$ y $a^4=e$. La de la derecha es la del **grupo de Klein** $V$, en el que $a^2=b^2=c^2=e$ y el producto de dos elementos distintos de $e$ es el tercero. Este grupo aparece, por ejemplo, como el grupo de simetrías de un rectángulo que no es cuadrado: no hacer nada, la reflexión horizontal, la reflexión vertical y la rotación de 180°.

Los dos grupos son abelianos, ya que sus tablas son simétricas, pero no son el mismo grupo con otros nombres: en $V$ todos los elementos tienen orden $1$ o $2$, mientras que $\mathbb{Z}_4$ tiene elementos de orden $4$. Todo grupo de orden $4$ es uno de estos dos, salvo el nombre de sus elementos, como demostramos en un ejercicio de [[Clases laterales y teorema de Lagrange]].

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Puede la tabla de Cayley de un grupo tener dos filas iguales?
>>[!demostracion]- Solución
>> No. Si las filas de $a$ y de $b$ fueran iguales, en particular coincidirían en la columna de $e$, así que $a·e=b·e$, es decir, $a=b$. Luego dos filas de elementos distintos siempre son distintas. Lo mismo ocurre con las columnas.

>[!ejercicio] Ejercicio
> Sea $G=\{e,a,b,c\}$ un grupo de orden $4$ con neutro $e$ tal que $a·a=e$ y $b·b=e$. Completa su tabla de Cayley.
>>[!demostracion]- Solución
>> La fila y la columna de $e$ ya están llenas. En la fila de $a$ tenemos $a·e=a$ y $a·a=e$, así que $a·b$ y $a·c$ son $b$ y $c$ en algún orden. Si $a·b=b$, entonces $a·b=e·b$, y por **cancelación por la derecha**, $a=e$, lo cual es falso. Luego $a·b=c$ y $a·c=b$.
>>
>> En la fila de $b$ tenemos $b·e=b$ y $b·b=e$, así que $b·a$ y $b·c$ son $a$ y $c$ en algún orden. Si $b·a=a$, entonces $b·a=e·a$, y por **cancelación por la derecha**, $b=e$, lo cual es falso. Luego $b·a=c$ y $b·c=a$.
>>
>> Por último, la fila de $c$ empieza con $c·e=c$, y el resto sale de que cada columna es un cuadrado latino. En la columna de $a$ ya están $a$, $e$ y $c$, así que $c·a=b$. En la columna de $b$ ya están $b$, $c$ y $e$, así que $c·b=a$. En la columna de $c$ ya están $c$, $b$ y $a$, así que $c·c=e$.
>>
>> La tabla que resulta es exactamente la del grupo de Klein $V$. Notemos que no tuvimos que elegir nada: los datos $a·a=e$ y $b·b=e$ obligan a que la tabla sea esa.
