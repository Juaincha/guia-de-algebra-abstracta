---
description: Las clases de conjugación, el centralizador y la ecuación de clases, con sus consecuencias para los p-grupos, cuyo centro nunca es trivial, y la demostración de que todo grupo de orden p² es abeliano.
---
En [[Acciones de grupo y teorema órbita-estabilizador]] vimos que todo grupo actúa sobre sí mismo por conjugación, con $a \star x=a·x·a^{-1}$. En este artículo estudiamos esa acción en detalle. Sus órbitas dividen al grupo en clases, y contar los elementos clase por clase da una ecuación que dice mucho sobre los grupos cuyo orden es una potencia de un primo. En todo el artículo, $(G,·)$ es un grupo finito con neutro $e$, y $p$ es un número primo.

## Clases de conjugación y centralizador

>[!definicion] Definición
> Sea $x \in G$.
> 1. La **clase de conjugación** de $x$ es su órbita bajo la conjugación: $\mathrm{cl}(x)=\{a·x·a^{-1} \mid a \in G\}$. Dos elementos de la misma clase se llaman **conjugados**.
> 2. El **centralizador** de $x$ es su estabilizador bajo la conjugación: $C_G(x)=\{a \in G \mid a·x·a^{-1}=x\}$.

Como $a·x·a^{-1}=x$ si y solo si $a·x=x·a$, el centralizador de $x$ es el conjunto de los elementos que conmutan con $x$. Por **las órbitas forman una partición** y **el estabilizador es un subgrupo**, las clases de conjugación forman una partición de $G$, y $C_G(x) \leq G$. Además, por el **teorema órbita-estabilizador**:

>[!general] Tamaño de una clase de conjugación
>>[!teorema] Teorema
>> Para todo $x \in G$, $|\mathrm{cl}(x)|=[G:C_G(x)]$. En particular, $|\mathrm{cl}(x)|$ divide a $|G|$.
>
>>[!demostracion] Demostración
>> La clase de $x$ es su órbita y $C_G(x)$ es su estabilizador bajo la conjugación. Por el **teorema órbita-estabilizador**, $|\mathrm{cl}(x)|=[G:C_G(x)]$, y por el **teorema de Lagrange**, $[G:C_G(x)]=\frac{|G|}{|C_G(x)|}$, que divide a $|G|$.

El centro $Z(G)$, que definimos en un ejercicio de [[Subgrupos]], es el conjunto de elementos que conmutan con todos. Estos son justo los elementos que están solos en su clase.

>[!general] El centro son las clases de un elemento
>>[!teorema] Teorema
>> Sea $x \in G$. Luego $x \in Z(G)$ si y solo si $\mathrm{cl}(x)=\{x\}$.
>
>>[!demostracion] Demostración
>> Tenemos que $x \in Z(G)$ si y solo si $a·x=x·a$ para todo $a \in G$, es decir, si y solo si $a·x·a^{-1}=x$ para todo $a \in G$. Esto último dice que todos los conjugados de $x$ son $x$. Por lo tanto $x \in Z(G)$ si y solo si $\mathrm{cl}(x)=\{x\}$.

## La ecuación de clases

>[!general] Ecuación de clases
>>[!teorema] Teorema
>> Sean $\mathrm{cl}(x_1),\dots,\mathrm{cl}(x_k)$ las clases de conjugación distintas de $G$ que tienen más de un elemento. Luego:
>>
>> $$
>> |G|=|Z(G)|+\sum_{i=1}^{k} [G:C_G(x_i)],
>> $$
>>
>> y cada $[G:C_G(x_i)]$ es un divisor de $|G|$ mayor que $1$.
>
>>[!demostracion] Demostración
>> Como las clases de conjugación forman una partición de $G$, $|G|$ es la suma de los tamaños de todas las clases. Por **el centro son las clases de un elemento**, las clases de un elemento son los $\{z\}$ con $z \in Z(G)$, y en total aportan $|Z(G)|$. Las demás clases son $\mathrm{cl}(x_1),\dots,\mathrm{cl}(x_k)$, y por el **tamaño de una clase de conjugación**, cada una aporta $[G:C_G(x_i)]$, que divide a $|G|$ y es mayor que $1$ porque la clase tiene más de un elemento. Por lo tanto $|G|=|Z(G)|+\sum_{i=1}^{k} [G:C_G(x_i)]$.

**Ejemplo.** En $D_4$ usamos que $s·r^k·s=r^{-k}$, de donde $s·r^k=r^{-k}·s$, y que cada reflexión $r^ks$ es su propio inverso, como vimos en [[Grupo diedral]]. Calculemos la clase de cada elemento conjugándolo por las rotaciones $r^k$ y por las reflexiones $r^ks$.
- **Rotaciones.** Conjugar $r$ por una rotación da $r$, porque las rotaciones conmutan entre sí. Conjugarla por una reflexión da $(r^ks)·r·(r^ks)=r^k·(s·r^{k+1}·s)=r^k·r^{-k-1}=r^{-1}=r^3$. Luego $\mathrm{cl}(r)=\{r,r^3\}$. La misma cuenta con $r^2$ da $r^{-2}=r^2$, así que $\mathrm{cl}(r^2)=\{r^2\}$, y por supuesto $\mathrm{cl}(e)=\{e\}$.
- **Reflexiones.** Conjugar $s$ por $r^k$ da $r^k·s·r^{-k}=r^k·r^k·s=r^{2k}s$, y conjugarla por $r^ks$ da $(r^ks)·s·(r^ks)=r^k·r^k·s=r^{2k}s$. Como $r^{2k}$ es $e$ o $r^2$, $\mathrm{cl}(s)=\{s,r^2s\}$. Del mismo modo, los conjugados de $rs$ son de la forma $r^{2k+1}s$ o $r^{2k-1}s$, así que $\mathrm{cl}(rs)=\{rs,r^3s\}$.

Las clases son entonces $\{e\}$, $\{r^2\}$, $\{r,r^3\}$, $\{s,r^2s\}$ y $\{rs,r^3s\}$. Se puede comprobar con el **tamaño de una clase de conjugación**: $s$ conmuta con $e$, $r^2$, $s$ y $r^2s$, así que $|C_{D_4}(s)| \geq 4$ y la clase de $s$ tiene a lo más $\frac{8}{4}=2$ elementos. El centro es $Z(D_4)=\{e,r^2\}$, y la ecuación de clases queda $8=2+2+2+2$.

![[ecuacion-de-clases-d4.svg|Los ocho elementos de D4 en cinco cajas de colores: e y r cuadrado en cajas turquesa marcadas como el centro, y luego r con r al cubo, s con r cuadrado s, y rs con r al cubo s, con sus tamaños 1, 1, 2, 2 y 2 debajo|620]]

*Las clases de conjugación de $D_4$. Las dos clases de un elemento forman el centro, y las otras tres tienen $2$ elementos cada una, que es un divisor de $8$.*

## El centro de un p-grupo

>[!definicion] Definición
> Un **$p$-grupo** es un grupo cuyo orden es $p^n$ para algún $n \in \mathbb{N}$.

Por ejemplo, $D_4$, $\mathbb{Z}_8$ y $\mathbb{Z}_2 \times \mathbb{Z}_2$ son $2$-grupos, y $\mathbb{Z}_9$ es un $3$-grupo. Para ellos, la ecuación de clases tiene una consecuencia fuerte. Antes de verla, demostremos un resultado sobre acciones que usaremos varias veces en esta parte de la guía.

La idea se ve en un ejemplo chico. El grupo $\mathbb{Z}_2$ actúa sobre los cinco vértices de un pentágono con la reflexión $s_A$, que deja fijo $A$ e intercambia los demás de a pares. Las órbitas son $\{A\}$, $\{B,E\}$ y $\{C,D\}$. Las que no son puntos fijos tienen $2$ elementos, porque, por el **teorema órbita-estabilizador**, su tamaño divide a $|\mathbb{Z}_2|=2$ y no es $1$. Así, al contar los $5$ vértices, los que no están fijos vienen de a dos, y $5 \equiv 1 \pmod 2$, donde $1$ es la cantidad de puntos fijos. Con un $p$-grupo pasa lo mismo: toda órbita que no es un punto fijo tiene un tamaño que es una potencia de $p$ mayor que $1$, es decir, un múltiplo de $p$.

>[!general] Puntos fijos de un p-grupo
>>[!teorema] Teorema
>> Sea $P$ un $p$-grupo que actúa sobre un conjunto finito $X$, y sea $X^P=\{x \in X \mid g \star x=x \text{ para todo } g \in P\}$ el conjunto de puntos fijos de la acción. Luego $|X| \equiv |X^P| \pmod p$.
>
>>[!demostracion] Demostración
>> Como **las órbitas forman una partición**, $|X|$ es la suma de los tamaños de las órbitas. Un punto $x$ está en $X^P$ si y solo si su órbita es $\{x\}$, así que las órbitas de un elemento aportan $|X^P|$. Sea ahora una órbita con más de un elemento. Como **el tamaño de una órbita divide al orden del grupo**, su tamaño divide a $p^n$, y por la factorización única en primos, es de la forma $p^j$ con $j \geq 1$, porque es mayor que $1$. Luego cada una de esas órbitas aporta un múltiplo de $p$. Por lo tanto $|X|-|X^P|$ es múltiplo de $p$, es decir, $|X| \equiv |X^P| \pmod p$.

>[!general] El centro de un p-grupo no es trivial
>>[!teorema] Teorema
>> Si $G$ es un $p$-grupo, entonces $Z(G) \neq \{e\}$.
>
>>[!demostracion] Demostración
>> Sea $|G|=p^n$ con $n \geq 1$. Consideremos la acción de $G$ sobre sí mismo por conjugación. Por **el centro son las clases de un elemento**, sus puntos fijos son los elementos del centro. Por los **puntos fijos de un p-grupo**, $|G| \equiv |Z(G)| \pmod p$, y como $p$ divide a $|G|=p^n$, también divide a $|Z(G)|$. Como $e \in Z(G)$, $|Z(G)| \geq 1$, y como es múltiplo de $p$, $|Z(G)| \geq p \geq 2$. Por lo tanto $Z(G) \neq \{e\}$.

En el ejemplo de $D_4$, que es un $2$-grupo, el centro tiene $2$ elementos, que es múltiplo de $2$, como dice la demostración. En cambio, en $D_3$, que tiene orden $6$ y no es un $p$-grupo, el centro es $\{e\}$, ya que la ecuación de clases es $6=1+2+3$.

## Los grupos de orden p² son abelianos

Para la consecuencia más conocida necesitamos un lema sobre el cociente por el centro.

>[!general] Si G/Z(G) es cíclico, G es abeliano
>>[!teorema] Teorema
>> Sea $Z=Z(G)$. Si $G/Z$ es cíclico, entonces $G$ es abeliano.
>
>>[!demostracion] Demostración
>> Como vimos en [[Subgrupos normales y grupos cociente]], $Z \trianglelefteq G$, así que $G/Z$ es un grupo. Supongamos que $G/Z=\langle gZ \rangle$ para algún $g \in G$. Sean $a,b \in G$. Como $aZ \in \langle gZ \rangle$, existe $i \in \mathbb{Z}$ con $aZ=(gZ)^i=g^iZ$, así que $a \in g^iZ$ y $a=g^i·z_1$ para algún $z_1 \in Z$. Del mismo modo, $b=g^j·z_2$ con $j \in \mathbb{Z}$ y $z_2 \in Z$. Luego, usando que $z_1$ y $z_2$ conmutan con todo y que las potencias de $g$ conmutan entre sí:
>>
>> $$
>> a·b=g^i·z_1·g^j·z_2=g^i·g^j·z_1·z_2=g^{i+j}·z_1·z_2=g^j·g^i·z_2·z_1=g^j·z_2·g^i·z_1=b·a.
>> $$
>>
>> Por lo tanto $G$ es abeliano.

>[!general] Grupos de orden p²
>>[!teorema] Teorema
>> Si $|G|=p^2$, entonces $G$ es abeliano.
>
>>[!demostracion] Demostración
>> Sea $Z=Z(G)$. Como **el centro de un p-grupo no es trivial**, $|Z|>1$, y por el **teorema de Lagrange**, $|Z|$ divide a $p^2$. Luego $|Z|=p$ o $|Z|=p^2$. Si $|Z|=p^2$, entonces $Z=G$, así que todos los elementos conmutan y $G$ es abeliano. Si $|Z|=p$, por **el cociente es un grupo**, $|G/Z|=\frac{p^2}{p}=p$, y por **grupos de orden primo** de [[Clases laterales y teorema de Lagrange]], $G/Z$ es cíclico. Por el teorema anterior, $G$ es abeliano, y entonces $Z=G$, lo que contradice $|Z|=p$. Así, este caso no puede ocurrir. Por lo tanto $G$ es abeliano.

Por ejemplo, los grupos de orden $4$ y de orden $9$ son abelianos. Para orden $p^3$ esto ya no es cierto: $D_4$ tiene orden $8=2^3$ y no es abeliano.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra las clases de conjugación de $S_3$ y escribe su ecuación de clases.
>>[!demostracion]- Solución
>> La identidad conmuta con todo, así que $\mathrm{cl}(\mathrm{id})=\{\mathrm{id}\}$. Conjugando $(12)$ por $(13)$, siguiendo a cada elemento de derecha a izquierda, $1 \mapsto 3 \mapsto 3 \mapsto 1$, $2 \mapsto 2 \mapsto 1 \mapsto 3$ y $3 \mapsto 1 \mapsto 2 \mapsto 2$, así que $(13)(12)(13)^{-1}=(23)$. Del mismo modo, $(23)(12)(23)^{-1}=(13)$, así que las tres transposiciones forman una clase. Conjugando $(123)$ por $(12)$ se obtiene $(12)(123)(12)=(132)$, así que $\{(123),(132)\}$ es otra clase. Como estas clases suman $1+3+2=6$ elementos, son todas, y la ecuación de clases es $6=1+2+3$. Notemos que es la misma que la de $D_3$, lo que es esperable si los dos grupos son isomorfos.

>[!ejercicio] Ejercicio
> Demuestra que en un grupo abeliano cada clase de conjugación tiene un solo elemento, y que en ese caso la ecuación de clases dice simplemente $|G|=|G|$.
>>[!demostracion]- Solución
>> Si $G$ es abeliano, para todo $a,x \in G$, $a·x·a^{-1}=x·a·a^{-1}=x$. Luego $\mathrm{cl}(x)=\{x\}$ para todo $x$, y por **el centro son las clases de un elemento**, $Z(G)=G$. Como no hay clases de más de un elemento, la suma de la ecuación de clases es vacía, y la ecuación queda $|G|=|Z(G)|=|G|$.

>[!ejercicio] Ejercicio
> Sea $G$ un grupo de orden $p^n$ con $n \geq 1$. Demuestra que $G$ tiene un elemento de orden $p$.
>>[!demostracion]- Solución
>> Como $n \geq 1$, existe $x \in G$ con $x \neq e$. Por **el orden de un elemento divide al orden del grupo**, el orden de $x$ es $p^j$ para algún $j$ con $1 \leq j \leq n$. Sea $y=x^{p^{j-1}}$. Luego $y^p=x^{p^j}=e$, y $y \neq e$ porque $p^{j-1}<p^j$, que es el orden de $x$. Como el orden de $y$ divide a $p$ y no es $1$, es $p$. Por lo tanto $y$ es un elemento de orden $p$. En [[Teorema de Cauchy]] veremos que esto vale para cualquier grupo cuyo orden sea múltiplo de $p$.
