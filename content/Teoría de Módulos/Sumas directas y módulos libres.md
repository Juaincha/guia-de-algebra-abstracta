---
description: "La suma directa de módulos, los módulos libres con sus bases, por qué todo módulo finitamente generado es un cociente de R^n, y por qué el rango de un módulo libre está bien definido sobre un dominio euclidiano."
---
Un espacio vectorial de dimensión $n$ es una copia de $K^n$, porque tiene una base. Los módulos que tienen una base se llaman libres, y se parecen a los espacios vectoriales, pero no todos los módulos son así: $\mathbb{Z}_6$ no tiene base. Lo que sí es cierto es que todo módulo finitamente generado es un cociente de uno libre, y esa es la puerta de entrada al teorema de estructura. En todo el artículo, $R$ es un anillo conmutativo.

## Sumas directas

>[!definicion] Definición
> La **suma directa** de los $R$-módulos $M_1,\dots,M_k$ es $M_1 \oplus \cdots \oplus M_k$, el conjunto de las listas $(m_1,\dots,m_k)$ con $m_i \in M_i$, con la suma y la multiplicación por escalares componente a componente.

Es la versión para módulos del [[Producto directo de grupos]]. Por ejemplo, $R^n=R \oplus \cdots \oplus R$, y el $\mathbb{Z}$-módulo $\mathbb{Z}_2 \oplus \mathbb{Z}_3$ es el grupo $\mathbb{Z}_2 \times \mathbb{Z}_3$.

>[!general] Suma directa interna
>>[!teorema] Teorema
>> Sean $N_1,\dots,N_k$ submódulos de $M$ tales que todo $m \in M$ se escribe de una única manera como $m=n_1+\cdots+n_k$ con $n_i \in N_i$. Luego $M \cong N_1 \oplus \cdots \oplus N_k$.
>
>>[!demostracion] Demostración
>> La función $N_1 \oplus \cdots \oplus N_k \to M$, $(n_1,\dots,n_k) \mapsto n_1+\cdots+n_k$, respeta sumas y escalares, porque la suma de $M$ es conmutativa. Es sobreyectiva porque todo $m$ se escribe así, e inyectiva porque la escritura es única. Luego es un isomorfismo.

En ese caso decimos que $M$ es la **suma directa interna** de los $N_i$, y escribimos $M=N_1 \oplus \cdots \oplus N_k$.

## Módulos libres

>[!definicion] Definición
> Una **base** de un $R$-módulo $M$ es una lista $m_1,\dots,m_n$ que genera $M$ y es **linealmente independiente**: si $r_1m_1+\cdots+r_nm_n=0$, entonces $r_1=\cdots=r_n=0$. Un módulo con una base finita es **libre**.

Como en [[Espacios vectoriales sobre un cuerpo]], una base da coordenadas únicas, y la función $R^n \to M$, $(r_1,\dots,r_n) \mapsto \sum r_im_i$, es un isomorfismo. Así, **un módulo libre con una base de $n$ elementos es isomorfo a $R^n$**, y la base de $R^n$ más simple es $e_1,\dots,e_n$.

**Módulos que no son libres.** El $\mathbb{Z}$-módulo $\mathbb{Z}_6$ no es libre: todo $m \in \mathbb{Z}_6$ cumple $6m=0$ con $6 \neq 0$, así que ningún elemento, ni ninguna lista no vacía, es linealmente independiente, y $\mathbb{Z}_6 \neq \{0\}$ no tiene base. Más en general, un módulo libre sobre un dominio de integridad es libre de torsión, porque una combinación $r\sum c_im_i=0$ con $r \neq 0$ obliga a $rc_i=0$ y a $c_i=0$.

## Todo módulo finitamente generado es un cociente de uno libre

>[!general] Presentación de un módulo finitamente generado
>>[!teorema] Teorema
>> Si $M=\langle m_1,\dots,m_n \rangle$, la función $\pi: R^n \to M$, $\pi(r_1,\dots,r_n)=\sum r_im_i$, es un homomorfismo sobreyectivo, y $M \cong R^n/\ker \pi$.
>
>>[!demostracion] Demostración
>> $\pi$ respeta sumas y escalares, y es sobreyectiva porque los $m_i$ generan. Por el **primer teorema de isomorfía para módulos** de [[Homomorfismos de módulos]], $R^n/\ker \pi \cong M$.

El núcleo $\ker \pi$ son las **relaciones** entre los generadores: las listas $(r_1,\dots,r_n)$ con $\sum r_im_i=0$. Por ejemplo, $\mathbb{Z}_6$ está generado por $m_1=[1]$, y sus relaciones son los múltiplos de $6$, así que $\mathbb{Z}_6 \cong \mathbb{Z}/6\mathbb{Z}$. Así, para entender todos los módulos finitamente generados basta entender los submódulos de $R^n$ y sus cocientes. Eso hacemos en [[Teorema de estructura de módulos]].

## El rango está bien definido

Sobre un cuerpo, todas las bases de un espacio tienen el mismo tamaño, por la **invariancia de la dimensión** de [[Espacios vectoriales sobre un cuerpo]]. Sobre un dominio euclidiano también, y la demostración reduce el problema a un cuerpo.

La idea se ve bien con $R=\mathbb{Z}$. Si $\mathbb{Z}^n \cong \mathbb{Z}^m$, no podemos contar elementos, porque ambos son infinitos. Pero podemos mirar los vectores módulo $2$: en $\mathbb{Z}^n$, dos vectores son equivalentes si su diferencia tiene todas las coordenadas pares, y hay exactamente $2^n$ clases, una por cada patrón de coordenadas pares e impares. Un isomorfismo respeta esa equivalencia, así que $2^n=2^m$ y $n=m$. La demostración que sigue hace lo mismo con un irreducible $p$ cualquiera, y en lugar de contar clases mide la dimensión de un espacio vectorial sobre $R/\langle p \rangle$.

>[!general] Invariancia del rango
>>[!teorema] Teorema
>> Sea $R$ un dominio euclidiano. Si $R^n \cong R^m$, entonces $n=m$.
>
>>[!demostracion] Demostración
>> Si $R$ es un cuerpo, es la **invariancia de la dimensión**. Si no, existe un elemento distinto de $0$ y no unidad, y por la **existencia de la factorización en un DIP** de [[Factorización única]], tiene un factor irreducible $p$. Por **en un DIP, todo irreducible genera un ideal maximal**, de [[Dominios de ideales principales]], $\langle p \rangle$ es maximal, y $F=R/\langle p \rangle$ es un cuerpo.
>>
>> Sea $pR^n=\{pv \mid v \in R^n\}$, que es un submódulo de $R^n$. El cociente $R^n/pR^n$ es un espacio vectorial sobre $F$, con $(r+\langle p \rangle)(v+pR^n)=rv+pR^n$, que está bien definido porque si $r-r'=ps$, entonces $rv-r'v=p(sv) \in pR^n$. Las clases de $e_1,\dots,e_n$ son una base: generan, y si $\sum r_ie_i \in pR^n$, cada $r_i$ es múltiplo de $p$, así que cada coeficiente $r_i+\langle p \rangle$ es $0$. Luego $\dim_F R^n/pR^n=n$.
>>
>> Un isomorfismo $\varphi: R^n \to R^m$ manda $pR^n$ en $pR^m$, porque $\varphi(pv)=p\varphi(v)$, y por lo tanto induce una biyección lineal $R^n/pR^n \to R^m/pR^m$. Luego $n=m$.

>[!definicion] Definición
> El **rango** de un módulo libre sobre un dominio euclidiano es la cantidad de elementos de cualquiera de sus bases.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Z}^2=\langle(1,0)\rangle \oplus \langle(1,1)\rangle$, y encuentra la escritura de $(a,b)$.
>>[!demostracion]- Solución
>> Si $(a,b)=s(1,0)+t(1,1)=(s+t,t)$, entonces $t=b$ y $s=a-b$, así que la escritura existe y es única. Por **suma directa interna**, $\mathbb{Z}^2=\langle(1,0)\rangle \oplus \langle(1,1)\rangle$. En particular, $(1,0),(1,1)$ es otra base de $\mathbb{Z}^2$.

>[!ejercicio] Ejercicio
> Demuestra que $(2,0),(0,1)$ no es una base de $\mathbb{Z}^2$, aunque son linealmente independientes.
>>[!demostracion]- Solución
>> Son independientes: $s(2,0)+t(0,1)=(2s,t)=0$ obliga a $s=t=0$. Pero no generan: toda combinación entera tiene primera coordenada par, así que $(1,0)$ no es combinación de ellos. A diferencia de los espacios vectoriales, en un módulo libre de rango $2$ hay listas independientes de $2$ elementos que no son bases.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Q}$ no es un $\mathbb{Z}$-módulo libre.
>>[!demostracion]- Solución
>> Por [[Submódulos y cocientes de módulos]], $\mathbb{Q}$ no es finitamente generado, así que no tiene una base finita. (Tampoco tiene una base infinita: dos racionales $\frac{a}{b}$ y $\frac{c}{d}$ distintos de $0$ nunca son independientes, porque $cb·\frac{a}{b}-ad·\frac{c}{d}=0$.)
