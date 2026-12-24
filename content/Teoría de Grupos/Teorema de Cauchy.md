---
description: El teorema de Cauchy, que dice que si un primo p divide al orden de un grupo finito entonces el grupo tiene un elemento de orden p, demostrado con collares y una acción de Z_p.
---
El **teorema de Lagrange** de [[Clases laterales y teorema de Lagrange]] dice que el orden de un elemento divide al orden del grupo. En [[Signo de una permutación y grupo alternante]] vimos que el recíproco es falso para subgrupos: $A_4$ tiene orden $12$ y no tiene subgrupos de orden $6$. Pero para divisores primos el recíproco sí es cierto, y eso es lo que dice el teorema de Cauchy. La demostración que veremos es de James McKay y usa una acción de grupo muy sencilla: girar un collar. En todo el artículo, $(G,·)$ es un grupo finito con neutro $e$, y $p$ es un número primo.

## Collares cuyo producto es el neutro

Sea $X$ el conjunto de las listas de $p$ elementos de $G$ cuyo producto, en orden, es el neutro:

$$
X=\{(a_1,a_2,\dots,a_p) \in G^p \mid a_1·a_2 \cdots a_p=e\}.
$$

Podemos pensar cada lista como un collar de $p$ cuentas, leídas en orden a partir de una cuenta inicial.

>[!general] Tamaño de X
>>[!teorema] Teorema
>> $|X|=|G|^{p-1}$.
>
>>[!demostracion] Demostración
>> Sean $a_1,\dots,a_{p-1} \in G$ cualesquiera. Luego $a_1 \cdots a_{p-1}·a_p=e$ si y solo si $a_p=(a_1 \cdots a_{p-1})^{-1}$, por la **unicidad del inverso** de [[Propiedades básicas]]. Es decir, por cada elección de las primeras $p-1$ cuentas hay exactamente una última cuenta que completa una lista de $X$. Como hay $|G|^{p-1}$ formas de elegir las primeras $p-1$ cuentas, por lo tanto $|X|=|G|^{p-1}$.

Girar un collar lleva una lista de $X$ a otra lista de $X$:

>[!general] Girar un collar no cambia su producto
>>[!teorema] Teorema
>> Si $(a_1,a_2,\dots,a_p) \in X$, entonces $(a_2,\dots,a_p,a_1) \in X$.
>
>>[!demostracion] Demostración
>> Sea $(a_1,\dots,a_p) \in X$. Multiplicando $a_1·a_2 \cdots a_p=e$ por $a_1^{-1}$ por la izquierda y por $a_1$ por la derecha, obtenemos $a_2 \cdots a_p·a_1=a_1^{-1}·e·a_1=e$. Por lo tanto $(a_2,\dots,a_p,a_1) \in X$.

Sea $\gamma$ la función que gira un collar una posición, $\gamma(a_1,a_2,\dots,a_p)=(a_2,\dots,a_p,a_1)$. Por el teorema anterior, $\gamma$ va de $X$ en $X$, y girar $p$ veces deja cada collar como estaba, así que $\gamma^p=\mathrm{id}$. Luego el grupo $\mathbb{Z}_p$ actúa sobre $X$ con $[k] \star x=\gamma^k(x)$. Esta acción está bien definida, porque si $[k]=[k']$, entonces $k'-k$ es múltiplo de $p$ y $\gamma^{k'}=\gamma^k$. Además, $[0] \star x=x$ y $([j]+[k]) \star x=\gamma^{j+k}(x)=\gamma^j(\gamma^k(x))=[j] \star ([k] \star x)$, así que se cumplen las dos condiciones de una acción.

>[!general] Collares fijos
>>[!teorema] Teorema
>> Una lista $x \in X$ es un punto fijo de la acción de $\mathbb{Z}_p$ si y solo si $x=(a,a,\dots,a)$ para algún $a \in G$ con $a^p=e$.
>
>>[!demostracion] Demostración
>> Si $x=(a,\dots,a)$, girarlo no lo cambia, así que es un punto fijo. Recíprocamente, sea $x=(a_1,\dots,a_p)$ un punto fijo. En particular $\gamma(x)=x$, es decir, $(a_2,\dots,a_p,a_1)=(a_1,a_2,\dots,a_p)$. Comparando posición por posición, $a_2=a_1$, $a_3=a_2$, y así hasta $a_1=a_p$. Luego todas las cuentas son iguales a $a=a_1$, y como $x \in X$, $a^p=e$.

![[cauchy-collares-z3.svg|Nueve collares de tres cuentas con los números 0, 1 y 2; a la izquierda tres collares de un solo color, y a la derecha dos filas de tres collares unidos por flechas, cada uno igual al anterior girado|680]]

*Con $G=\mathbb{Z}_3$ y $p=3$, $X$ tiene $3^2=9$ collares. Los tres de la izquierda no cambian al girar; corresponden a $[0]$, $[1]$ y $[2]$, que cumplen $[a]+[a]+[a]=[0]$. Los otros seis forman dos órbitas de $3$ collares, donde cada collar es el anterior girado.*

## El teorema

La idea de la demostración es la siguiente. Buscamos un $a \neq e$ con $a^p=e$, y por los **collares fijos**, eso es lo mismo que encontrar un collar fijo distinto de $(e,\dots,e)$. Los collares que no son fijos vienen agrupados en órbitas de exactamente $p$ collares, como los dos grupos de tres de la figura, así que al contar módulo $p$ no aportan nada. Como $|X|$ es múltiplo de $p$, la cantidad de collares fijos también lo es, y entonces no puede ser solo uno.

>[!general] Teorema de Cauchy
>>[!teorema] Teorema
>> Si $p$ divide a $|G|$, entonces $G$ tiene un elemento de orden $p$.
>
>>[!demostracion] Demostración
>> Consideremos la acción de $\mathbb{Z}_p$ sobre $X$ que acabamos de definir, y sea $X^{\mathbb{Z}_p}$ su conjunto de puntos fijos. Como $\mathbb{Z}_p$ tiene orden $p$, es un $p$-grupo, y por los **puntos fijos de un p-grupo** de [[Ecuación de clases y centro de un grupo]], $|X^{\mathbb{Z}_p}| \equiv |X| \pmod p$. Por el **tamaño de X**, $|X|=|G|^{p-1}$, y como $p$ divide a $|G|$ y $p-1 \geq 1$, $p$ divide a $|X|$. Luego $p$ divide a $|X^{\mathbb{Z}_p}|$.
>>
>> Por los **collares fijos**, $(e,\dots,e) \in X^{\mathbb{Z}_p}$, así que $|X^{\mathbb{Z}_p}| \geq 1$, y como es múltiplo de $p$, $|X^{\mathbb{Z}_p}| \geq p \geq 2$. Luego hay otro punto fijo, que por los **collares fijos** es de la forma $(a,\dots,a)$ con $a \neq e$ y $a^p=e$. El orden de $a$ divide a $p$ y no es $1$, así que es $p$. Por lo tanto $G$ tiene un elemento de orden $p$.

En el ejemplo de la figura, los puntos fijos son $3$, que es múltiplo de $3$, y los dos que no son el neutro dan los elementos $[1]$ y $[2]$, que son justamente los elementos de orden $3$ de $\mathbb{Z}_3$. En general, la demostración da algo más que la existencia: la cantidad de elementos $a$ con $a^p=e$ es un múltiplo de $p$.

Que $p$ sea primo es esencial. El grupo $\mathbb{Z}_2 \times \mathbb{Z}_2$ tiene orden $4$, pero todos sus elementos distintos del neutro tienen orden $2$, así que no hay elementos de orden $4$. En la demostración, el primo se usa en los **puntos fijos de un p-grupo**: si giráramos collares de $4$ cuentas, una órbita podría tener $2$ collares, como la de $(a,b,a,b)$, que al girar dos veces vuelve a quedar igual, y $2$ no es múltiplo de $4$.

## Consecuencias

>[!general] Caracterización de los p-grupos
>>[!teorema] Teorema
>> $G$ es un $p$-grupo, o es trivial, si y solo si el orden de cada uno de sus elementos es una potencia de $p$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Si $|G|=p^n$, por **el orden de un elemento divide al orden del grupo**, el orden de cada elemento divide a $p^n$, y por la factorización única en primos, es una potencia de $p$.
>> - _Sentido $\Leftarrow$_: Supongamos que $|G|$ no es una potencia de $p$. Luego algún primo $q \neq p$ divide a $|G|$. Por el **teorema de Cauchy**, $G$ tiene un elemento de orden $q$, que no es una potencia de $p$. Por [[Métodos de demostración#Por contrarrecíproca|contrarrecíproca]], si todos los órdenes son potencias de $p$, entonces $|G|$ es una potencia de $p$.

>[!general] Grupos de orden 2p
>>[!teorema] Teorema
>> Sea $p$ un primo impar y sea $|G|=2p$. Luego $G$ tiene un subgrupo normal $N$ de orden $p$ y un elemento $b$ de orden $2$, y $G=N \cup bN$.
>
>>[!demostracion] Demostración
>> Por el **teorema de Cauchy**, existen $a \in G$ de orden $p$ y $b \in G$ de orden $2$. Sea $N=\langle a \rangle$, que tiene $p$ elementos. Como $[G:N]=\frac{2p}{p}=2$ y **los subgrupos de índice 2 son normales**, $N \trianglelefteq G$. Como $b$ tiene orden $2$ y los elementos de $N$ tienen orden $1$ o $p$, que es impar, $b \notin N$. Como hay exactamente dos clases laterales y $bN \neq N$, por lo tanto $G=N \cup bN$.

Este es el mismo esquema que el de $D_p$: $N$ juega el papel de las rotaciones y $bN$ el de las reflexiones. Por ejemplo, para $p=3$, en $D_3$ se tiene $N=\langle r \rangle$ y $b=s$.

## Ejercicios

>[!ejercicio] Ejercicio
> Verifica el teorema de Cauchy en $D_5$: encuentra todos sus elementos de orden $2$ y de orden $5$, y comprueba que la cantidad de elementos $a$ con $a^p=e$ es múltiplo de $p$ para $p=2$ y $p=5$.
>>[!demostracion]- Solución
>> $D_5$ tiene orden $10=2·5$. Las reflexiones $s,rs,r^2s,r^3s,r^4s$ tienen orden $2$, porque $(r^ks)^2=r^k·s·r^k·s=r^k·r^{-k}·s·s=e$, usando que $s·r^k=r^{-k}·s$. Las rotaciones $r,r^2,r^3,r^4$ tienen orden $5$, porque $5$ es primo y ninguna es $e$. Luego los $a$ con $a^2=e$ son $e$ y las cinco reflexiones, que son $6$ elementos, un múltiplo de $2$. Los $a$ con $a^5=e$ son $e$ y las cuatro rotaciones, que son $5$ elementos, un múltiplo de $5$.

>[!ejercicio] Ejercicio
> Demuestra que un grupo de orden $35$ tiene un elemento de orden $5$ y otro de orden $7$, pero que el teorema de Lagrange por sí solo no lo garantiza.
>>[!demostracion]- Solución
>> Como $5$ y $7$ son primos que dividen a $35$, por el **teorema de Cauchy** hay un elemento de orden $5$ y otro de orden $7$. El teorema de Lagrange solo dice que los órdenes posibles de los elementos son $1$, $5$, $7$ y $35$. Por sí solo, no descarta que, por ejemplo, todos los elementos distintos del neutro tengan orden $7$.

>[!ejercicio] Ejercicio
> Sea $G$ abeliano y finito. Demuestra que, si $p$ divide a $|G|$, la cantidad de elementos de orden $p$ en $G$ es $m-1$, donde $m$ es la cantidad de $a \in G$ con $a^p=e$, y concluye que $m$ es múltiplo de $p$ usando que esos elementos forman un subgrupo.
>>[!demostracion]- Solución
>> Sea $H=\{a \in G \mid a^p=e\}$. Un elemento de $H$ distinto de $e$ tiene orden que divide a $p$ y no es $1$, así que tiene orden $p$. Recíprocamente, todo elemento de orden $p$ está en $H$. Luego la cantidad de elementos de orden $p$ es $|H|-1=m-1$.
>>
>> Veamos que $H \leq G$. Como $e^p=e$, $e \in H$. Sean $a,b \in H$. Como $G$ es abeliano, $(a·b^{-1})^p=a^p·(b^p)^{-1}=e·e=e$, así que $a·b^{-1} \in H$, y por el **criterio en un paso**, $H \leq G$. Por el **teorema de Cauchy**, hay un $a \in H$ de orden $p$, y por el **teorema de Lagrange**, el orden de $\langle a \rangle$, que es $p$, divide a $|H|=m$. Por lo tanto $m$ es múltiplo de $p$.
