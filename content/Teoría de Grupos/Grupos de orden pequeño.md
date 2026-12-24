---
description: La lista completa de los grupos de orden 1 a 10 salvo isomorfismo, con el grupo de los cuaterniones Q_8 y la demostración de que los grupos de orden 2p son Z_2p o D_p y de que los no abelianos de orden 8 son D_4 o Q_8.
---
Con todas las herramientas de esta parte de la guía podemos responder una pregunta concreta: ¿cuántos grupos distintos hay de cada orden? En este artículo hacemos la lista completa de los grupos de orden $1$ a $10$, salvo isomorfismo. Los abelianos salen del teorema de [[Grupos abelianos finitos]], y para los no abelianos usamos el [[Teorema de Cauchy]] y un criterio para reconocer un grupo a partir de unas pocas reglas. En todo el artículo, $(G,·)$ es un grupo finito con neutro $e$.

## Reconocer un grupo por sus reglas

En [[Grupo diedral]] vimos que todo $D_n$ queda determinado por $r$ y $s$ con las reglas $r^n=e$, $s^2=e$ y $s·r·s^{-1}=r^{-1}$. El siguiente teorema dice que cualquier grupo con reglas de ese tipo queda determinado por ellas.

>[!general] Grupos con las mismas reglas
>>[!teorema] Teorema
>> Sea $|G|=2n$, y sean $a,b \in G$ tales que $a$ tiene orden $n$, $b \notin \langle a \rangle$, $b·a·b^{-1}=a^u$ y $b^2=a^t$, con $u,t \in \mathbb{Z}$. Luego todo elemento de $G$ se escribe de forma única como $a^i·b^j$ con $0 \leq i<n$ y $j \in \{0,1\}$, y el producto de dos de ellos queda determinado por $n$, $u$ y $t$. En particular, si $G'$ es otro grupo de orden $2n$ con elementos $a',b'$ que cumplen las mismas reglas con los mismos $u$ y $t$, entonces $G \cong G'$.
>
>>[!demostracion] Demostración
>> El subgrupo $\langle a \rangle$ tiene $n$ elementos. Las clases laterales derechas $\langle a \rangle$ y $\langle a \rangle b$ son distintas, porque $b \notin \langle a \rangle$, y como cada una tiene $n$ elementos y $|G|=2n$, son las únicas. Luego cada elemento de $G$ es exactamente uno de los $a^i$ o de los $a^i·b$ con $0 \leq i<n$.
>>
>> Para el producto, primero, de $b·a·b^{-1}=a^u$ obtenemos $b·a^k·b^{-1}=(b·a·b^{-1})^k=a^{uk}$, es decir, $b·a^k=a^{uk}·b$. Luego:
>> - $a^i·a^k·b^l=a^{i+k}·b^l$.
>> - $a^i·b·a^k=a^{i+uk}·b$.
>> - $a^i·b·a^k·b=a^{i+uk}·b^2=a^{i+uk+t}$.
>>
>> En los tres casos, el resultado se escribe en la forma $a^{i'}·b^{j'}$ reduciendo el exponente de $a$ módulo $n$, y solo depende de $n$, $u$ y $t$. Por lo tanto, la función $\varphi(a^i·b^j)=a'^i·b'^j$ está bien definida, es biyectiva y conserva los productos, así que es un isomorfismo.

## El grupo de los cuaterniones

Para los grupos de orden $8$ aparece un grupo nuevo. Consideremos las matrices complejas

$$
\mathbf{1}=\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix},\quad I=\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix},\quad J=\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix},\quad K=\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}.
$$

Multiplicando matrices se obtiene $I^2=J^2=K^2=-\mathbf{1}$, y también $IJ=K$, $JK=I$, $KI=J$, mientras que $JI=-K$, $KJ=-I$ e $IK=-J$. Por ejemplo,

$$
IJ=\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}=\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}=K, \qquad JI=\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}=\begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix}=-K.
$$

Los seis productos se recuerdan con un dibujo.

![[grupos-cuaterniones-ciclo.svg|Las letras I, J y K en los vértices de un triángulo, unidas por flechas naranjas curvas que van de I a J, de J a K y de K a I|300]]

*Multiplicar dos de $I$, $J$ y $K$ en el sentido de las flechas naranjas da el tercero, y en contra da el tercero con signo menos: $IJ=K$ y $JI=-K$, $JK=I$ y $KJ=-I$, $KI=J$ e $IK=-J$.*

>[!definicion] Definición
> El **grupo de los cuaterniones** es $Q_8=\{\pm\mathbf{1},\pm I,\pm J,\pm K\}$ con la multiplicación de matrices.

Por las reglas anteriores, el producto de dos elementos de $Q_8$ está en $Q_8$, así que hay clausura. La multiplicación de matrices es asociativa, $\mathbf{1}$ es el neutro, y cada elemento tiene inverso en $Q_8$: $(-\mathbf{1})(-\mathbf{1})=\mathbf{1}$, $I·(-I)=-I^2=\mathbf{1}$, y lo mismo con $J$ y $K$. Luego $Q_8$ es un grupo de orden $8$. No es abeliano, porque $IJ=K \neq -K=JI$.

En $Q_8$, el único elemento de orden $2$ es $-\mathbf{1}$, porque los seis elementos $\pm I,\pm J,\pm K$ tienen cuadrado $-\mathbf{1}$ y entonces tienen orden $4$. En cambio, $D_4$ tiene cinco elementos de orden $2$: $r^2$ y las cuatro reflexiones. Como los isomorfismos conservan el orden de los elementos, $Q_8 \not\cong D_4$.

## Grupos de orden 2p

>[!general] Grupos de orden 2p
>>[!teorema] Teorema
>> Sea $p$ un primo impar y sea $|G|=2p$. Luego $G \cong \mathbb{Z}_{2p}$ o $G \cong D_p$.
>
>>[!demostracion] Demostración
>> Por el teorema de **grupos de orden 2p** de [[Teorema de Cauchy]], existen $a \in G$ de orden $p$ y $b \in G$ de orden $2$, con $N=\langle a \rangle \trianglelefteq G$ y $b \notin N$. Como $N$ es normal, $b·a·b^{-1} \in N$. Además tiene el mismo orden que $a$, porque conjugar por $b$ es un isomorfismo, así que no es $e$ y es $a^u$ con $1 \leq u \leq p-1$. Como $b^2=e$, $a=b^2·a·b^{-2}=b·a^u·b^{-1}=(b·a·b^{-1})^u=a^{u^2}$. Luego $a^{u^2-1}=e$, y $p$ divide a $u^2-1=(u-1)(u+1)$. Como $p$ es primo, divide a $u-1$ o a $u+1$, y como $1 \leq u \leq p-1$, $u=1$ o $u=p-1$.
>>
>> Si $u=1$, $a$ y $b$ conmutan. Como todo elemento de $G$ es de la forma $a^i·b^j$, $G$ es abeliano, y como $2p$ no tiene factores repetidos, por lo visto en [[Grupos abelianos finitos]], $G \cong \mathbb{Z}_{2p}$.
>>
>> Si $u=p-1$, entonces $b·a·b^{-1}=a^{-1}$ y $b^2=e$, que son las reglas de $D_p$ con $a=r$ y $b=s$. Por **grupos con las mismas reglas**, $G \cong D_p$.

Para $p=3$, esto dice que los grupos de orden $6$ son $\mathbb{Z}_6$ y $D_3$. Como $S_3$ no es abeliano, $S_3 \cong D_3$, algo que ya habíamos intuido al comparar sus ecuaciones de clases en [[Ecuación de clases y centro de un grupo]].

## Grupos de orden 8

Los abelianos son, por [[Grupos abelianos finitos]], $\mathbb{Z}_8$, $\mathbb{Z}_4 \times \mathbb{Z}_2$ y $\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$. Para los no abelianos necesitamos un lema.

>[!general] Si todo elemento es su propio inverso, el grupo es abeliano
>>[!teorema] Teorema
>> Si $x^2=e$ para todo $x \in G$, entonces $G$ es abeliano.
>
>>[!demostracion] Demostración
>> Si $x^2=e$, entonces $x=x^{-1}$. Sean $a,b \in G$. Luego $a·b=(a·b)^{-1}=b^{-1}·a^{-1}=b·a$, usando el **inverso del producto** de [[Propiedades básicas]]. Por lo tanto $G$ es abeliano.

>[!general] Grupos no abelianos de orden 8
>>[!teorema] Teorema
>> Si $|G|=8$ y $G$ no es abeliano, entonces $G \cong D_4$ o $G \cong Q_8$.
>
>>[!demostracion] Demostración
>> Si $G$ tuviera un elemento de orden $8$, sería cíclico y abeliano. Si todos sus elementos cumplieran $x^2=e$, sería abeliano por el teorema anterior. Luego hay un $a \in G$ de orden $4$. Sea $N=\langle a \rangle$, que tiene índice $2$, así que es normal. Sea $b \notin N$.
>>
>> Como $N$ es normal, $b·a·b^{-1} \in N$ tiene orden $4$, así que es $a$ o $a^3$. Si fuera $a$, $a$ y $b$ conmutarían, y como todo elemento es de la forma $a^i·b^j$, $G$ sería abeliano. Luego $b·a·b^{-1}=a^3=a^{-1}$.
>>
>> Como $G/N$ tiene orden $2$, $(bN)^2=N$, así que $b^2 \in N$. Además, $b^2$ conmuta con $b$, así que $b^2=b·b^2·b^{-1}$. Si $b^2=a^k$, esto dice que $a^k=b·a^k·b^{-1}=a^{-k}$, es decir, $a^{2k}=e$, así que $k$ es $0$ o $2$. Luego $b^2=e$ o $b^2=a^2$.
>>
>> Si $b^2=e$, $G$ cumple las reglas de $D_4$ con $u=-1$ y $t=0$. Si $b^2=a^2$, $G$ cumple las reglas de $Q_8$ con $a=I$, $b=J$, $u=-1$ y $t=2$: en efecto, $J^2=-\mathbf{1}=I^2$, y $JIJ^{-1}=(-K)(-J)=KJ=-I=I^{-1}$. Por **grupos con las mismas reglas**, por lo tanto $G \cong D_4$ o $G \cong Q_8$.

## La lista hasta orden 10

Juntando todo lo anterior:

- **Orden 1:** solo el grupo trivial.
- **Órdenes 2, 3, 5 y 7:** por **grupos de orden primo** de [[Clases laterales y teorema de Lagrange]], solo $\mathbb{Z}_p$.
- **Órdenes 4 y 9:** son de la forma $p^2$, así que, por **grupos de orden p²** de [[Ecuación de clases y centro de un grupo]], son abelianos, y por [[Grupos abelianos finitos]], son $\mathbb{Z}_{p^2}$ o $\mathbb{Z}_p \times \mathbb{Z}_p$.
- **Órdenes 6 y 10:** son de la forma $2p$, así que son $\mathbb{Z}_{2p}$ o $D_p$.
- **Orden 8:** los tres abelianos, $D_4$ y $Q_8$.

![[orden-pequeno-grupos-hasta-10.svg|Diez columnas numeradas del 1 al 10 con los grupos de cada orden en cajas: azules los abelianos y naranjas los no abelianos D3, D4, Q8 y D5|680]]

*Los grupos de orden $1$ a $10$, salvo isomorfismo. Las cajas azules son abelianas y las naranjas no. $\mathbb{Z}_2^2$ abrevia $\mathbb{Z}_2 \times \mathbb{Z}_2$, y del mismo modo $\mathbb{Z}_2^3$ y $\mathbb{Z}_3^2$.*

Notemos que el grupo no abeliano más pequeño tiene orden $6$, y que el orden $8$ es el primero con más de dos grupos. Siguiendo con estas técnicas se puede llegar más lejos: por ejemplo, hay $5$ grupos de orden $12$ y $14$ de orden $16$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que todo grupo de orden $14$ es isomorfo a $\mathbb{Z}_{14}$ o a $D_7$.
>>[!demostracion]- Solución
>> Como $14=2·7$ y $7$ es un primo impar, por **grupos de orden 2p**, $G \cong \mathbb{Z}_{14}$ o $G \cong D_7$.

>[!ejercicio] Ejercicio
> Demuestra que todo subgrupo de $Q_8$ es normal, aunque $Q_8$ no es abeliano.
>>[!demostracion]- Solución
>> Por el **teorema de Lagrange**, los subgrupos de $Q_8$ tienen orden $1$, $2$, $4$ u $8$. Los de orden $1$ y $8$ son $\{\mathbf{1}\}$ y $Q_8$, que son normales. Como $-\mathbf{1}$ es el único elemento de orden $2$, el único subgrupo de orden $2$ es $\{\pm\mathbf{1}\}$, y es normal porque $-\mathbf{1}=(-1)·\mathbf{1}$ conmuta con todas las matrices. Un subgrupo de orden $4$ tiene índice $2$, así que es normal porque **los subgrupos de índice 2 son normales**. Por lo tanto todo subgrupo de $Q_8$ es normal.

>[!ejercicio] Ejercicio
> Calcula el centro de $Q_8$ y comprueba que su ecuación de clases es $8=2+2+2+2$, igual que la de $D_4$.
>>[!demostracion]- Solución
>> $\pm\mathbf{1}$ conmutan con todo. En cambio, $I$ no conmuta con $J$, porque $IJ=K$ y $JI=-K$, y del mismo modo ninguno de $\pm I,\pm J,\pm K$ conmuta con todos. Luego $Z(Q_8)=\{\pm\mathbf{1}\}$. Conjugando $I$ por $J$ se obtiene $JIJ^{-1}=-I$, así que $\{I,-I\}$ está en una clase, y como el centralizador de $I$ contiene a $\langle I \rangle$, que tiene $4$ elementos, la clase de $I$ tiene a lo más $\frac{8}{4}=2$ elementos. Luego $\mathrm{cl}(I)=\{\pm I\}$, y del mismo modo $\mathrm{cl}(J)=\{\pm J\}$ y $\mathrm{cl}(K)=\{\pm K\}$. La ecuación de clases es $8=2+2+2+2$. Esto muestra que dos grupos no isomorfos pueden tener la misma ecuación de clases.
