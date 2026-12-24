---
description: Las clases laterales de un subgrupo, por qué forman una partición del grupo y cómo eso demuestra el teorema de Lagrange, con sus consecuencias sobre el orden de los elementos.
---
En el ejercicio de [[Biyectividad del producto y orden]] encontramos los órdenes de todos los elementos de $\mathbb{Z}_{12}$, y todos resultaron ser divisores de $12$. En [[Grupos cíclicos]] vimos que los subgrupos de un grupo cíclico de $n$ elementos tienen un número de elementos que divide a $n$. Ninguna de las dos cosas es casualidad: son consecuencias del **teorema de Lagrange**, uno de los resultados más importantes de la teoría de grupos finitos. Para demostrarlo, volveremos a las [[Relaciones de equivalencia]] y las [[Particiones]]. En todo el artículo, $(G,·)$ es un grupo con neutro $e$ y $H \leq G$.

## Clases laterales

>[!definicion] Definición
> Sea $a \in G$. La **clase lateral izquierda** de $H$ que contiene a $a$ es $aH \coloneqq \{a·h \mid h \in H\}$. La **clase lateral derecha** es $Ha \coloneqq \{h·a \mid h \in H\}$. En notación aditiva, se escriben $a+H$ y $H+a$.

Por ejemplo, en $(\mathbb{Z},+)$ con $H=3\mathbb{Z}$, la clase lateral $1+3\mathbb{Z}=\{\dots,-5,-2,1,4,7,\dots\}$ es exactamente la clase de equivalencia $[1]$ de la congruencia módulo $3$. Las clases laterales de $3\mathbb{Z}$ son $0+3\mathbb{Z}$, $1+3\mathbb{Z}$ y $2+3\mathbb{Z}$, que forman la partición de $\mathbb{Z}$ que vimos en [[Particiones]].

En un grupo que no es abeliano, las clases laterales izquierdas y derechas pueden ser distintas. En $D_3$, con $H=\langle s \rangle=\{e,s\}$:

- Izquierdas: $eH=\{e,s\}$, $rH=\{r,rs\}$ y $r^2H=\{r^2,r^2s\}$.
- Derechas: $He=\{e,s\}$, $Hr=\{r,sr\}=\{r,r^2s\}$ y $Hr^2=\{r^2,sr^2\}=\{r^2,rs\}$, usando que $sr^k=r^{-k}s$.

![[lagrange-clases-laterales-d3.svg|Dos columnas con los seis elementos de D3 agrupados de a dos en elipses de colores: a la izquierda r va con rs y r cuadrado con r cuadrado s, y a la derecha r va con r cuadrado s y r cuadrado con rs|620]]

*Las clases laterales izquierdas y derechas de $\langle s \rangle$ en $D_3$. En ambos casos, las tres clases dividen a $D_3$ en partes de dos elementos, pero las partes no son las mismas.*

En los dos casos ocurre lo mismo: las clases no se superponen, cubren todo el grupo y tienen el mismo tamaño que $H$. Eso es lo que demostraremos ahora.

## Las clases laterales forman una partición

>[!general] Las clases laterales son clases de equivalencia
>>[!teorema] Teorema
>> La relación en $G$ definida por $a \sim b \iff a^{-1}·b \in H$ es una relación de equivalencia, y la clase de equivalencia de cada $a \in G$ es $[a]=aH$.
>
>>[!demostracion] Demostración
>> 1. Sea $a \in G$. Como $a^{-1}·a=e \in H$, $a \sim a$. Luego hay **reflexividad**.
>>
>> 2. Sean $a,b \in G$ con $a \sim b$, es decir, $a^{-1}·b \in H$. Como $H$ es subgrupo, $(a^{-1}·b)^{-1} \in H$. Por **inverso del producto** e **inverso del inverso**, $(a^{-1}·b)^{-1}=b^{-1}·(a^{-1})^{-1}=b^{-1}·a$. Luego $b^{-1}·a \in H$, es decir, $b \sim a$. Luego hay **simetría**.
>>
>> 3. Sean $a,b,c \in G$ con $a \sim b$ y $b \sim c$, es decir, $a^{-1}·b \in H$ y $b^{-1}·c \in H$. Por clausura en $H$, $(a^{-1}·b)·(b^{-1}·c)=a^{-1}·c \in H$, es decir, $a \sim c$. Luego hay **transitividad**.
>>
>> Reunidas las tres condiciones, $\sim$ es una relación de equivalencia. Ahora, sea $a \in G$. Si $b \in [a]$, entonces $a^{-1}·b=h$ para algún $h \in H$, y multiplicando por $a$ por la izquierda, $b=a·h \in aH$. Recíprocamente, si $b=a·h \in aH$, entonces $a^{-1}·b=h \in H$, así que $b \in [a]$. Por lo tanto $[a]=aH$.

Por el **teorema de correspondencia** de [[Particiones]], las clases laterales izquierdas de $H$ forman una partición de $G$: cada elemento de $G$ está en exactamente una de ellas. En particular, dos clases laterales $aH$ y $bH$ son iguales o no tienen elementos en común. El mismo argumento, con $a \sim b \iff a·b^{-1} \in H$, funciona para las clases laterales derechas.

>[!general] Todas las clases laterales tienen el mismo tamaño
>>[!teorema] Teorema
>> Para todo $a \in G$, la función $f: H \to aH$ definida por $f(h)=a·h$ es una biyección. En particular, si $H$ es finito, $|aH|=|H|$.
>
>>[!demostracion] Demostración
>> Sean $h_1,h_2 \in H$ con $f(h_1)=f(h_2)$, es decir, $a·h_1=a·h_2$. Por **cancelación por la izquierda**, $h_1=h_2$, así que $f$ es inyectiva. Por definición de $aH$, todo elemento de $aH$ es de la forma $a·h=f(h)$ con $h \in H$, así que $f$ es sobreyectiva. Luego $f$ es una biyección.

## El teorema de Lagrange

>[!definicion] Definición
> El **índice** de $H$ en $G$, que se denota $[G:H]$, es la cantidad de clases laterales izquierdas distintas de $H$ en $G$.

>[!general] Teorema de Lagrange
>>[!teorema] Teorema
>> Sea $G$ un grupo finito y $H \leq G$. Luego $|G|=[G:H]·|H|$. En particular, $|H|$ divide a $|G|$.
>
>>[!demostracion] Demostración
>> Sea $k=[G:H]$ y sean $a_1H,a_2H,\dots,a_kH$ las clases laterales izquierdas distintas de $H$. Como forman una partición de $G$, cada elemento de $G$ está en exactamente una de ellas, así que $|G|=|a_1H|+|a_2H|+\dots+|a_kH|$. Como **todas las clases laterales tienen el mismo tamaño**, cada sumando es igual a $|H|$. Luego $|G|=k·|H|=[G:H]·|H|$, y por lo tanto $|H|$ divide a $|G|$.

En palabras, las clases laterales de $H$ son copias de $H$, todas del mismo tamaño, que cubren $G$ sin superponerse, como baldosas iguales que cubren un piso. Por eso el tamaño de una baldosa tiene que dividir al tamaño del piso. Por ejemplo, un grupo de $10$ elementos solo puede tener subgrupos de $1$, $2$, $5$ o $10$ elementos, y nunca uno de $4$, sin importar cómo sea su operación.

El teorema de Lagrange lleva el nombre de Joseph-Louis Lagrange, que en 1771, mucho antes de que existiera la definición de grupo, estudió cómo cambia un polinomio al permutar sus variables, y encontró una versión de este resultado.

## Consecuencias

>[!general] El orden de un elemento divide al orden del grupo
>>[!teorema] Teorema
>> Sea $G$ un grupo finito y sea $a \in G$. Luego $\mathrm{ord}(a)$ divide a $|G|$, y $a^{|G|}=e$.
>
>>[!demostracion] Demostración
>> Por el **tamaño del subgrupo generado** de [[Subgrupos]], $|\langle a \rangle|=\mathrm{ord}(a)$. Como $\langle a \rangle \leq G$, por el **teorema de Lagrange**, $\mathrm{ord}(a)$ divide a $|G|$. Luego $|G|=\mathrm{ord}(a)·k$ para algún $k \in \mathbb{N}$, y por **producto de exponentes**, $a^{|G|}=(a^{\mathrm{ord}(a)})^k=e^k=e$.

>[!general] Grupos de orden primo
>>[!teorema] Teorema
>> Sea $G$ un grupo con $|G|=p$, donde $p$ es primo. Luego $G$ es cíclico, y todo elemento distinto de $e$ lo genera.
>
>>[!demostracion] Demostración
>> Sea $a \in G$ con $a \neq e$. Por el teorema anterior, $\mathrm{ord}(a)$ divide a $p$, así que $\mathrm{ord}(a)=1$ u $\mathrm{ord}(a)=p$. Como $a \neq e$, $\mathrm{ord}(a) \neq 1$. Luego $\mathrm{ord}(a)=p=|G|$, y por el teorema de los **grupos cíclicos finitos** de [[Grupos cíclicos]], $a$ genera $G$.

Por ejemplo, todo grupo de $5$ elementos es cíclico, y en $\mathbb{Z}_5$ cualquier clase distinta de $[0]$ es un generador.

Hay que tener cuidado con la recíproca: que $d$ divida a $|G|$ **no** garantiza que $G$ tenga un subgrupo de $d$ elementos. En los grupos cíclicos sí pasa, como vimos en [[Grupos cíclicos]], pero hay un grupo de $12$ elementos, formado por las rotaciones del tetraedro de la página de [[Teoría de Grupos/index|Teoría de Grupos]], que no tiene ningún subgrupo de $6$ elementos. Lo demostramos en [[Signo de una permutación y grupo alternante]], donde ese grupo aparece con el nombre de $A_4$.

## Ejercicios

>[!ejercicio] Ejercicio
> Escribe las clases laterales de $H=\langle [4] \rangle$ en $\mathbb{Z}_{12}$ y verifica el teorema de Lagrange.
>>[!demostracion]- Solución
>> $H=\{[0],[4],[8]\}$. Sus clases laterales son:
>> - $[0]+H=\{[0],[4],[8]\}$.
>> - $[1]+H=\{[1],[5],[9]\}$.
>> - $[2]+H=\{[2],[6],[10]\}$.
>> - $[3]+H=\{[3],[7],[11]\}$.
>>
>> Cualquier otra clase lateral coincide con una de estas. Por ejemplo, $[5]+H=\{[5],[9],[1]\}=[1]+H$. Luego $[\mathbb{Z}_{12}:H]=4$, y efectivamente $|\mathbb{Z}_{12}|=12=4·3=[\mathbb{Z}_{12}:H]·|H|$.

>[!ejercicio] Ejercicio
> Demuestra que todo grupo de $4$ elementos es cíclico o cumple $x^2=e$ para todo $x$.
>>[!demostracion]- Solución
>> Sea $G$ con $|G|=4$ y sea $x \in G$. Por el **orden de un elemento divide al orden del grupo**, $\mathrm{ord}(x) \in \{1,2,4\}$. Si algún elemento tiene orden $4$, por el teorema de los **grupos cíclicos finitos**, $G$ es cíclico. Si no, todo elemento tiene orden $1$ o $2$, y en ambos casos $x^2=e$.
>>
>> En el primer caso, $G$ es como $\mathbb{Z}_4$. En el segundo, si $a$ y $b$ son dos elementos distintos de $e$ y distintos entre sí, $a·a=e$ y $b·b=e$, y el ejercicio de [[Tablas de Cayley]] muestra que la tabla de $G$ es la del grupo de Klein. Así se demuestra que todo grupo de orden $4$ es uno de esos dos, salvo el nombre de sus elementos.

>[!ejercicio] Ejercicio
> Sea $p$ primo y sea $G$ un grupo con $|G|=p$. Demuestra que los únicos subgrupos de $G$ son $\{e\}$ y $G$.
>>[!demostracion]- Solución
>> Sea $H \leq G$. Por el **teorema de Lagrange**, $|H|$ divide a $p$, así que $|H|=1$ o $|H|=p$. Si $|H|=1$, como $e \in H$, $H=\{e\}$. Si $|H|=p$, como $H \subseteq G$ y ambos tienen $p$ elementos, $H=G$.
