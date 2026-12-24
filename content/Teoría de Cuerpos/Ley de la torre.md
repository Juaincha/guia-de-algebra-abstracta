---
description: La ley de la torre, que dice que los grados de extensiones encadenadas se multiplican, con su demostración por bases, sus consecuencias sobre el grado de un elemento, y el ejemplo de Q(√2, √3), de grado 4.
---
Si $K \subseteq F \subseteq L$ son cuerpos, la extensión $L/K$ se puede subir en dos pasos: primero de $K$ a $F$, y luego de $F$ a $L$. La ley de la torre dice que los grados de los pasos se multiplican, igual que el **teorema de Lagrange** de [[Clases laterales y teorema de Lagrange]] multiplica índices de subgrupos. Es la herramienta que más se usa para calcular grados y para demostrar que algo es imposible.

## El teorema

>[!general] Ley de la torre
>>[!teorema] Teorema
>> Sean $K \subseteq F \subseteq L$ cuerpos con $[F:K]=m$ y $[L:F]=n$ finitos. Luego $[L:K]=m·n$. Más precisamente, si $u_1,\dots,u_m$ es una base de $F$ sobre $K$ y $v_1,\dots,v_n$ es una base de $L$ sobre $F$, entonces los $m·n$ productos $u_iv_j$ forman una base de $L$ sobre $K$.
>
>>[!demostracion] Demostración
>> _Generan._ Sea $w \in L$. Como los $v_j$ son una base sobre $F$, $w=\sum_{j} b_jv_j$ con $b_j \in F$. Como los $u_i$ son una base de $F$ sobre $K$, cada $b_j=\sum_i a_{ij}u_i$ con $a_{ij} \in K$. Luego
>>
>> $$
>> w=\sum_{j}\left(\sum_{i} a_{ij}u_i\right)v_j=\sum_{i,j} a_{ij}\,u_iv_j,
>> $$
>>
>> que es una combinación de los $u_iv_j$ con coeficientes en $K$.
>>
>> _Son independientes._ Supongamos que $\sum_{i,j} a_{ij}u_iv_j=0$ con $a_{ij} \in K$. Agrupando, $\sum_j \left(\sum_i a_{ij}u_i\right)v_j=0$, donde cada $\sum_i a_{ij}u_i$ está en $F$. Como los $v_j$ son independientes sobre $F$, $\sum_i a_{ij}u_i=0$ para cada $j$. Como los $u_i$ son independientes sobre $K$, $a_{ij}=0$ para todo $i,j$.
>>
>> Por lo tanto los $u_iv_j$ son una base, y $[L:K]=m·n$.

También vale la versión infinita: $L/K$ es finita si y solo si $L/F$ y $F/K$ lo son, como se pide en un ejercicio.

## Consecuencias

>[!general] El grado de un elemento divide al de la extensión
>>[!teorema] Teorema
>> Sea $L/K$ una extensión finita y sea $\alpha \in L$. Luego $\alpha$ es algebraico sobre $K$ y su grado divide a $[L:K]$.
>
>>[!demostracion] Demostración
>> Por **las extensiones finitas son algebraicas**, de [[Elementos algebraicos y polinomio mínimo]], $\alpha$ es algebraico, y por la **base de $K(\alpha)$**, su grado es $[K(\alpha):K]$. Por la **ley de la torre** aplicada a $K \subseteq K(\alpha) \subseteq L$, $[L:K]=[L:K(\alpha)]·[K(\alpha):K]$, así que el grado de $\alpha$ divide a $[L:K]$.

Esto da una forma rápida de demostrar que un número no está en un cuerpo. Por ejemplo, $\sqrt[3]{2} \notin \mathbb{Q}(\sqrt{2})$: su grado sobre $\mathbb{Q}$ es $3$, que no divide a $[\mathbb{Q}(\sqrt{2}):\mathbb{Q}]=2$.

**Un polinomio que sigue siendo irreducible.** La ley de la torre también sirve para ver que un polinomio no se factoriza sobre un cuerpo más grande, sin buscar factores. Veamos que $x^3-2$, que es irreducible sobre $\mathbb{Q}$, sigue siéndolo sobre $F=\mathbb{Q}(\sqrt{2})$. Sea $E=\mathbb{Q}(\sqrt{2},\sqrt[3]{2})$. Como $E$ contiene a $\mathbb{Q}(\sqrt{2})$ y a $\mathbb{Q}(\sqrt[3]{2})$, de grados $2$ y $3$, por la ley de la torre los dos números dividen a $[E:\mathbb{Q}]$, así que $6 \mid [E:\mathbb{Q}]$. Por otro lado, $E=F(\sqrt[3]{2})$ y $\sqrt[3]{2}$ es raíz de $x^3-2 \in F[x]$, así que su grado sobre $F$ es a lo más $3$, y

$$
[E:\mathbb{Q}]=[E:F]·[F:\mathbb{Q}] \leq 3·2=6.
$$

Luego $[E:\mathbb{Q}]=6$ y $[E:F]=3$. El polinomio mínimo de $\sqrt[3]{2}$ sobre $F$ tiene entonces grado $3$ y divide a $x^3-2$, así que es $x^3-2$, que por lo tanto es irreducible sobre $F$. Hacer esto a mano requeriría ver que $x^3-2$ no tiene raíces de la forma $a+b\sqrt{2}$.

## El ejemplo de Q(√2, √3)

Sea $L=\mathbb{Q}(\sqrt{2},\sqrt{3}) \subseteq \mathbb{R}$, el subcuerpo más pequeño que contiene a $\mathbb{Q}$, a $\sqrt{2}$ y a $\sqrt{3}$. Se puede construir en dos pasos: $L=F(\sqrt{3})$ con $F=\mathbb{Q}(\sqrt{2})$.

**Primer paso.** $[F:\mathbb{Q}]=2$, con base $1,\sqrt{2}$.

**Segundo paso.** $\sqrt{3}$ es raíz de $x^2-3 \in F[x]$. Veamos que no tiene raíces en $F$, es decir, que $\sqrt{3} \notin \mathbb{Q}(\sqrt{2})$. Si $(a+b\sqrt{2})^2=3$ con $a,b \in \mathbb{Q}$, entonces $a^2+2b^2+2ab\sqrt{2}=3$, y por la independencia de $1,\sqrt{2}$, $2ab=0$ y $a^2+2b^2=3$. Si $b=0$, $a^2=3$, imposible porque $\sqrt{3}$ es irracional. Si $a=0$, $2b^2=3$, así que $(2b)^2=6$ y $\sqrt{6}=|2b|$ sería racional, lo cual es falso. Luego $x^2-3$ es irreducible sobre $F$ por el **criterio de las raíces**, es el polinomio mínimo de $\sqrt{3}$ sobre $F$, y $[L:F]=2$, con base $1,\sqrt{3}$.

**Total.** Por la **ley de la torre**, $[L:\mathbb{Q}]=2·2=4$, con base los productos

$$
1,\quad \sqrt{2},\quad \sqrt{3},\quad \sqrt{2}\sqrt{3}=\sqrt{6}.
$$

![[cuerpos-torre-base-de-productos.svg|Una tabla de multiplicar con 1 y raíz de 2 en las filas, 1 y raíz de 3 en las columnas, y en las cuatro casillas los productos 1, raíz de 3, raíz de 2 y raíz de 6|340]]

*La base de la ley de la torre como tabla de multiplicar: las filas, en azul, son la base $1,\sqrt{2}$ de $F$ sobre $\mathbb{Q}$; las columnas, en naranjo, son la base $1,\sqrt{3}$ de $L$ sobre $F$; las cuatro casillas turquesa forman la base de $L$ sobre $\mathbb{Q}$.*

Así, todo elemento de $\mathbb{Q}(\sqrt{2},\sqrt{3})$ se escribe de una única manera como $a+b\sqrt{2}+c\sqrt{3}+d\sqrt{6}$ con $a,b,c,d \in \mathbb{Q}$. Por ejemplo, el elemento $w=(1+\sqrt{2})·1+(3-\sqrt{2})·\sqrt{3}$ tiene coordenadas $1+\sqrt{2}$ y $3-\sqrt{2}$ en la base $1,\sqrt{3}$ sobre $F$; desarrollando cada coordenada en la base $1,\sqrt{2}$, como en la demostración,

$$
w=1+\sqrt{2}+3\sqrt{3}-\sqrt{2}\sqrt{3}=1·1+1·\sqrt{2}+3·\sqrt{3}+(-1)·\sqrt{6},
$$

así que sus coordenadas sobre $\mathbb{Q}$ son $(1,1,3,-1)$.

![[cuerpos-torre-raiz-2-raiz-3.svg|Un diagrama con Q abajo, Q de raíz de 2, Q de raíz de 6 y Q de raíz de 3 en el medio, y Q de raíz de 2 y raíz de 3 arriba; cada línea que une dos cuerpos lleva el número 2|460]]

*Los cuerpos intermedios de $\mathbb{Q}(\sqrt{2},\sqrt{3})/\mathbb{Q}$ que se ven a simple vista. Cada línea es una extensión de grado $2$, y cualquier camino de abajo hacia arriba multiplica $2·2=4$.*

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Q}(\sqrt{2}+\sqrt{3})=\mathbb{Q}(\sqrt{2},\sqrt{3})$.
>>[!demostracion]- Solución
>> Sea $\gamma=\sqrt{2}+\sqrt{3}$. Como $\gamma \in \mathbb{Q}(\sqrt{2},\sqrt{3})$, $\mathbb{Q}(\gamma) \subseteq \mathbb{Q}(\sqrt{2},\sqrt{3})$. Además, $\gamma^{-1}=\frac{1}{\sqrt{3}+\sqrt{2}}=\frac{\sqrt{3}-\sqrt{2}}{3-2}=\sqrt{3}-\sqrt{2}$, que está en $\mathbb{Q}(\gamma)$. Luego $\mathbb{Q}(\gamma)$ contiene a $\frac{\gamma+\gamma^{-1}}{2}=\sqrt{3}$ y a $\frac{\gamma-\gamma^{-1}}{2}=\sqrt{2}$, así que contiene a $\mathbb{Q}(\sqrt{2},\sqrt{3})$. Por ambas inclusiones, son iguales.

>[!ejercicio] Ejercicio
> Usando el ejercicio anterior, demuestra que el polinomio mínimo de $\sqrt{2}+\sqrt{3}$ sobre $\mathbb{Q}$ tiene grado $4$, y encuéntralo.
>>[!demostracion]- Solución
>> Por el ejercicio anterior y la **base de $K(\alpha)$**, el grado de $\gamma$ es $[\mathbb{Q}(\gamma):\mathbb{Q}]=4$. Para encontrarlo, $\gamma^2=5+2\sqrt{6}$, así que $\gamma^2-5=2\sqrt{6}$ y $(\gamma^2-5)^2=24$, es decir, $\gamma^4-10\gamma^2+1=0$. El polinomio $x^4-10x^2+1$ es mónico, tiene grado $4$ y raíz $\gamma$; como el polinomio mínimo lo divide y también tiene grado $4$, son iguales.

>[!ejercicio] Ejercicio
> Sean $K \subseteq F \subseteq L$ cuerpos. Demuestra que si $[L:K]$ es finito, entonces $[L:F]$ y $[F:K]$ también lo son.
>>[!demostracion]- Solución
>> $F$ es un subespacio de $L$ sobre $K$, como en [[Espacios vectoriales sobre un cuerpo]], y en un espacio de dimensión $[L:K]$ no hay más de $[L:K]$ vectores independientes, por el **lema del intercambio**. Tomando en $F$ una lista independiente lo más larga posible, toda otra $u \in F$ es combinación de ella, porque si no, agregando $u$ seguiría siendo independiente. Luego esa lista es una base, y $[F:K] \leq [L:K]$. Además, una base de $L$ sobre $K$ genera $L$ también sobre $F$, porque $K \subseteq F$, y por **de un generador se obtiene una base**, $[L:F] \leq [L:K]$.
