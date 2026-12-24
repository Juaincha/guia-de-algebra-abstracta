---
description: Los grupos generados por un solo elemento, por qué son abelianos, cómo son sus subgrupos y cuáles de sus elementos los generan, con ejemplos en Z y Z_n.
---
En [[Grupo aditivo de enteros mod n]] vimos que todo elemento de $\mathbb{Z}_n$ se obtiene sumando $[1]$ consigo mismo, y en [[Grupo diedral]], que todas las rotaciones son potencias de $r$. En [[Subgrupos]] le dimos nombre a esta idea: el subgrupo generado $\langle a \rangle=\{a^k \mid k \in \mathbb{Z}\}$. Los grupos que son generados por uno solo de sus elementos se llaman cíclicos, y son los grupos más simples que existen. En todo el artículo, $(G,·)$ es un grupo con neutro $e$.

## Definición

>[!definicion] Definición
> Un grupo $G$ es **cíclico** si existe un $a \in G$ tal que $G=\langle a \rangle$. En ese caso, decimos que $a$ es un **generador** de $G$.

Algunos ejemplos:

- $(\mathbb{Z},+)$ es cíclico, porque todo entero es un múltiplo de $1$: $\mathbb{Z}=\langle 1 \rangle$. También $\mathbb{Z}=\langle -1 \rangle$, así que un grupo cíclico puede tener más de un generador.
- $(\mathbb{Z}_n,+)$ es cíclico, porque $k[1]=[k]$, así que $\mathbb{Z}_n=\langle [1] \rangle$.
- Las rotaciones $R_n=\{e,r,\dots,r^{n-1}\}$ de $D_n$ forman un grupo cíclico, $R_n=\langle r \rangle$.
- El grupo de Klein $V$ de [[Tablas de Cayley]] no es cíclico: todo elemento cumple $x^2=e$, así que cada $\langle x \rangle$ tiene a lo más $2$ elementos, y $V$ tiene $4$.

## Propiedades básicas

>[!general] Los grupos cíclicos son abelianos
>>[!teorema] Teorema
>> Todo grupo cíclico es abeliano.
>
>>[!demostracion] Demostración
>> Sea $G=\langle a \rangle$ y sean $x,y \in G$. Luego $x=a^i$ e $y=a^j$ con $i,j \in \mathbb{Z}$. Por **suma de exponentes**, $x·y=a^i·a^j=a^{i+j}=a^{j+i}=a^j·a^i=y·x$. Por lo tanto $G$ es abeliano.

Por lo tanto, ningún grupo que no sea abeliano puede ser cíclico. Por ejemplo, $D_3$ no es cíclico. La recíproca es falsa: el grupo de Klein es abeliano y no es cíclico.

>[!general] Grupos cíclicos finitos
>>[!teorema] Teorema
>> Sea $G$ un grupo finito con $|G|=n$. Luego $G$ es cíclico si y solo si tiene un elemento de orden $n$. En ese caso, los generadores de $G$ son exactamente sus elementos de orden $n$.
>
>>[!demostracion] Demostración
>> Por el **tamaño del subgrupo generado** de [[Subgrupos]], para todo $a \in G$, $|\langle a \rangle|=\mathrm{ord}(a)$. Si $\mathrm{ord}(a)=n$, entonces $\langle a \rangle \subseteq G$ y los dos conjuntos tienen $n$ elementos, así que $\langle a \rangle=G$ y $a$ es un generador. Recíprocamente, si $G=\langle a \rangle$, entonces $\mathrm{ord}(a)=|\langle a \rangle|=|G|=n$.

![[grupos-ciclicos-generadores-z8.svg|Dos círculos con las clases de cero a siete: a la izquierda, flechas azules de tres en tres que pasan por las ocho clases formando una estrella, y a la derecha, flechas naranjas de dos en dos que solo pasan por cuatro clases|620]]

*En $\mathbb{Z}_8$, sumar $[3]$ una y otra vez pasa por las ocho clases antes de volver a $[0]$, así que $[3]$ es un generador. Sumar $[2]$ solo pasa por cuatro, así que $\langle [2] \rangle$ es un subgrupo propio.*

## Subgrupos de un grupo cíclico

La idea de este resultado se ve en $\mathbb{Z}$. Tomemos un subgrupo, como $H=\{\dots,-12,-6,0,6,12,\dots\}$, y miremos su menor elemento positivo, que es $6$. Todo elemento de $H$ tiene que ser múltiplo de $6$: si hubiera uno que no lo es, digamos $t$, el resto $r$ de dividir $t$ por $6$ cumpliría $0<r<6$, y como $r=t-6q$ es una resta de elementos de $H$, también estaría en $H$. Eso contradice que $6$ sea el menor positivo. La demostración general es la misma, cambiando "múltiplos de $m$" por "potencias de $a^m$".

>[!general] Los subgrupos de un cíclico son cíclicos
>>[!teorema] Teorema
>> Sea $G=\langle a \rangle$ y sea $H \leq G$. Luego $H$ es cíclico.
>
>>[!demostracion] Demostración
>> Si $H=\{e\}$, entonces $H=\langle e \rangle$. Si no, existe un $a^k \in H$ con $a^k \neq e$, así que $k \neq 0$. Como $H$ es subgrupo, también $a^{-k}=(a^k)^{-1} \in H$, y uno de los dos exponentes, $k$ o $-k$, es natural. Luego el conjunto $\{m \in \mathbb{N} \mid a^m \in H\}$ no es vacío, y por el **principio del buen orden** tiene un mínimo, al que llamaremos $m$. Demostraremos que $H=\langle a^m \rangle$.
>>
>> Como $a^m \in H$, por el teorema del **subgrupo generado**, $\langle a^m \rangle \subseteq H$. Ahora, sea $h \in H$. Como $h \in G$, $h=a^t$ para algún $t \in \mathbb{Z}$. Por el algoritmo de la división, $t=qm+r$ con $0 \leq r \leq m-1$. Luego $a^r=a^{t-qm}=a^t·(a^m)^{-q}$. Como $a^t \in H$ y $a^m \in H$, por el **criterio del subgrupo**, $a^r \in H$. Como $m$ es el menor natural con $a^m \in H$ y $0 \leq r<m$, $r$ no puede ser natural, así que $r=0$. Luego $h=a^{qm}=(a^m)^q \in \langle a^m \rangle$. Por lo tanto $H \subseteq \langle a^m \rangle$, y por ambas inclusiones, $H=\langle a^m \rangle$.

Por ejemplo, los subgrupos de $\mathbb{Z}$ son exactamente los $n\mathbb{Z}=\langle n \rangle$, con $n \in \mathbb{N}_0$.

## El orden de las potencias

Para estudiar los generadores de un grupo cíclico finito, usaremos dos hechos de aritmética. El primero es la **identidad de Bézout**, que dice que para todo $a,b \in \mathbb{Z}$, no ambos cero, existen $x,y \in \mathbb{Z}$ tales que $ax+by=\mathrm{mcd}(a,b)$. Su demostración está en [[Máximo común divisor]]. El segundo se desprende del primero:

>[!general] Lema de Euclides
>>[!teorema] Teorema
>> Sean $d,b,c \in \mathbb{Z}$ con $\mathrm{mcd}(d,b)=1$. Si $d \mid bc$, entonces $d \mid c$.
>
>>[!demostracion] Demostración
>> Por la **identidad de Bézout**, existen $x,y \in \mathbb{Z}$ tales que $dx+by=1$. Multiplicando por $c$, obtenemos $dxc+byc=c$. Como $d \mid dxc$ y $d \mid bc$, $d$ divide a la suma, es decir, $d \mid c$.

>[!general] Orden de una potencia
>>[!teorema] Teorema
>> Sea $a \in G$ con $\mathrm{ord}(a)=n$ y sea $k \in \mathbb{Z}$. Luego $\mathrm{ord}(a^k)=\frac{n}{\mathrm{mcd}(n,k)}$.
>
>>[!demostracion] Demostración
>> Sea $d=\mathrm{mcd}(n,k)$, y escribamos $n=dn'$ y $k=dk'$, donde $\mathrm{mcd}(n',k')=1$. Sea $m \in \mathbb{N}$. Por **producto de exponentes**, $(a^k)^m=a^{km}$, y por **potencias que dan el neutro** de [[Biyectividad del producto y orden]], $a^{km}=e \iff n \mid km$. Ahora, $n \mid km \iff dn' \mid dk'm \iff n' \mid k'm$. Como $\mathrm{mcd}(n',k')=1$, por el **lema de Euclides**, $n' \mid k'm \iff n' \mid m$. Luego $(a^k)^m=e \iff n' \mid m$, y el menor natural que cumple esto es $m=n'$. Por lo tanto $\mathrm{ord}(a^k)=n'=\frac{n}{\mathrm{mcd}(n,k)}$.

La fórmula se entiende en el reloj de $\mathbb{Z}_{12}$: tomar $a^k$ con $k=8$ es avanzar de $8$ en $8$. Se vuelve al $0$ la primera vez que el total recorrido es múltiplo de $12$, y el menor múltiplo de $8$ que también es múltiplo de $12$ es $24=\mathrm{mcm}(8,12)$, que se alcanza en $3$ pasos. Por eso $\mathrm{ord}([8])=3=\frac{12}{\mathrm{mcd}(12,8)}$. Este teorema explica la tabla de órdenes de $\mathbb{Z}_{12}$ del ejercicio de [[Biyectividad del producto y orden]]: en notación aditiva, $\mathrm{ord}(k[1])=\frac{12}{\mathrm{mcd}(12,k)}$. Juntándolo con el teorema de los **grupos cíclicos finitos**, obtenemos los generadores de $\mathbb{Z}_n$:

>[!general] Generadores de $\mathbb{Z}_n$
>>[!teorema] Teorema
>> Sea $n \in \mathbb{N}$ y $k \in \mathbb{Z}$. Luego $[k]$ genera $\mathbb{Z}_n$ si y solo si $\mathrm{mcd}(n,k)=1$.
>
>>[!demostracion] Demostración
>> Por el teorema de los **grupos cíclicos finitos**, $[k]$ genera $\mathbb{Z}_n$ si y solo si $\mathrm{ord}([k])=n$. Como $[k]=k[1]$ y $\mathrm{ord}([1])=n$, por el **orden de una potencia**, $\mathrm{ord}([k])=\frac{n}{\mathrm{mcd}(n,k)}$. Esto es igual a $n$ si y solo si $\mathrm{mcd}(n,k)=1$.

Por ejemplo, los generadores de $\mathbb{Z}_8$ son $[1]$, $[3]$, $[5]$ y $[7]$, que son las clases de los números impares menores que $8$.

## Un subgrupo para cada divisor

>[!general] Subgrupos de un cíclico finito
>>[!teorema] Teorema
>> Sea $G=\langle a \rangle$ con $|G|=n$. Para cada divisor positivo $d$ de $n$, $G$ tiene exactamente un subgrupo de $d$ elementos, que es $\langle a^{n/d} \rangle$. Además, $G$ no tiene otros subgrupos.
>
>>[!demostracion] Demostración
>> Sea $d$ un divisor positivo de $n$. Por el **orden de una potencia**, $\mathrm{ord}(a^{n/d})=\frac{n}{\mathrm{mcd}(n,n/d)}=\frac{n}{n/d}=d$, así que $\langle a^{n/d} \rangle$ tiene $d$ elementos.
>>
>> Ahora, sea $H \leq G$ con $d$ elementos. Como **los subgrupos de un cíclico son cíclicos**, $H$ es cíclico, así que $H=\langle a^m \rangle$ para algún $m \in \mathbb{Z}$, y $\mathrm{ord}(a^m)=d$. Por el **orden de una potencia**, $\frac{n}{\mathrm{mcd}(n,m)}=d$, es decir, $\mathrm{mcd}(n,m)=\frac{n}{d}$. Por la **identidad de Bézout**, existen $x,y \in \mathbb{Z}$ tales que $nx+my=\frac{n}{d}$. Luego $a^{n/d}=a^{nx}·a^{my}=(a^n)^x·(a^m)^y=(a^m)^y \in H$. Por el teorema del **subgrupo generado**, $\langle a^{n/d} \rangle \subseteq H$, y como los dos tienen $d$ elementos, $H=\langle a^{n/d} \rangle$.
>>
>> Por último, todo subgrupo de $G$ tiene un número de elementos $d$ que divide a $n$, porque $H=\langle a^m \rangle$ tiene $\mathrm{ord}(a^m)=\frac{n}{\mathrm{mcd}(n,m)}$ elementos, que divide a $n$. Luego no hay otros subgrupos.

Esto explica por qué el diagrama de subgrupos de $\mathbb{Z}_{12}$ en [[Subgrupos]] tiene la forma del diagrama de los divisores de $12$: hay un subgrupo por cada divisor. En el capítulo de [[Clases laterales y teorema de Lagrange]] veremos que, en **cualquier** grupo finito, el número de elementos de un subgrupo divide al del grupo, aunque ya no tiene por qué haber un subgrupo para cada divisor.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra todos los generadores de $\mathbb{Z}_{10}$.
>>[!demostracion]- Solución
>> Por los **generadores de $\mathbb{Z}_n$**, $[k]$ genera $\mathbb{Z}_{10}$ si y solo si $\mathrm{mcd}(10,k)=1$. Entre $0$ y $9$, los números sin factores comunes con $10$ son $1$, $3$, $7$ y $9$. Por lo tanto los generadores son $[1]$, $[3]$, $[7]$ y $[9]$.

>[!ejercicio] Ejercicio
> Escribe todos los subgrupos de $\mathbb{Z}_{12}$ con sus elementos.
>>[!demostracion]- Solución
>> Por los **subgrupos de un cíclico finito**, hay uno por cada divisor $d$ de $12$, que es $\langle \frac{12}{d}[1] \rangle$:
>> - $d=1$: $\langle [0] \rangle=\{[0]\}$.
>> - $d=2$: $\langle [6] \rangle=\{[0],[6]\}$.
>> - $d=3$: $\langle [4] \rangle=\{[0],[4],[8]\}$.
>> - $d=4$: $\langle [3] \rangle=\{[0],[3],[6],[9]\}$.
>> - $d=6$: $\langle [2] \rangle=\{[0],[2],[4],[6],[8],[10]\}$.
>> - $d=12$: $\langle [1] \rangle=\mathbb{Z}_{12}$.

>[!ejercicio] Ejercicio
> Demuestra que $(\mathbb{Q},+)$ no es cíclico.
>>[!demostracion]- Solución
>> Supongamos que $\mathbb{Q}=\langle x \rangle=\{kx \mid k \in \mathbb{Z}\}$ para algún $x \in \mathbb{Q}$. Si $x=0$, $\langle x \rangle=\{0\} \neq \mathbb{Q}$. Si $x \neq 0$, $\frac{x}{2} \in \mathbb{Q}$, así que $\frac{x}{2}=kx$ para algún $k \in \mathbb{Z}$. Dividiendo por $x$, $k=\frac{1}{2}$, que no es entero. En ambos casos llegamos a una contradicción, así que $(\mathbb{Q},+)$ no es cíclico.
