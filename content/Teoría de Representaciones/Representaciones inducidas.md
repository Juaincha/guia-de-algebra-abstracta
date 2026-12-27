---
description: "Cómo construir representaciones de un grupo a partir de las de un subgrupo: la representación inducida, la fórmula de su carácter y la reciprocidad de Frobenius, con los ejemplos de la representación de permutación de las clases laterales y de la representación de grado 2 de S_3 inducida desde Z_3."
---
Una representación de $G$ se puede **restringir** a un subgrupo $H$: basta mirar solo las matrices $\rho(h)$ con $h \in H$. El camino contrario es menos obvio y mucho más útil: a partir de una representación de un subgrupo $H$, que suele ser más fácil de entender, se construye una de todo $G$. Esa construcción, la **inducción**, junto con la reciprocidad de Frobenius, es una de las herramientas principales para encontrar las representaciones irreducibles de un grupo.

Todos los grupos son finitos, y las representaciones son sobre $\mathbb{C}$, como en el resto de la sección. Sea $H \leq G$ con índice $k=[G:H]$, y sean $g_1,\dots,g_k$ representantes de las clases laterales izquierdas $g_iH$, como en [[Clases laterales y teorema de Lagrange]].

## La construcción

Sea $\sigma: H \to GL(W)$ una representación de $H$. La idea es tomar una copia de $W$ por cada clase lateral, y hacer que $G$ permute las copias como permuta las clases.

>[!definicion] Definición
> La **representación inducida** $\mathrm{Ind}_H^G W$ es el espacio $V=W_1 \oplus \cdots \oplus W_k$, con $k$ copias de $W$, donde escribimos $g_iw$ para el vector $w$ de la copia $W_i$. Para $g \in G$ y cada $i$, se escribe $gg_i=g_jh$ con $h \in H$ y $j$ único, y se define
> $$
> g·(g_iw)=g_j\big(\sigma(h)w\big).
> $$

El índice $j$ es el de la clase lateral que contiene a $gg_i$, y $h=g_j^{-1}gg_i$. Así, $g$ manda la copia $W_i$ en la copia $W_j$, aplicando de paso la matriz $\sigma(h)$. Se comprueba que es una representación: si $g'g_j=g_lh'$, entonces $(g'g)g_i=g_l(h'h)$, y aplicar $g$ y después $g'$ da $g_l(\sigma(h')\sigma(h)w)=g_l(\sigma(h'h)w)$, que es lo mismo que aplicar $g'g$. Su grado es $k·\dim W$.

**La representación de permutación de las clases.** Si $W=\mathbb{C}$ es la trivial de $H$, cada copia es una recta, y $g$ manda la recta de $g_iH$ en la de $gg_iH$ sin multiplicar por nada. Es la representación de $G$ que permuta las clases laterales de $H$. Por ejemplo, con $H=\{e\}$ se obtiene la [[La representación regular|representación regular]].

## El carácter inducido

>[!general] Fórmula del carácter inducido
>>[!teorema] Teorema
>> Si $\psi$ es el carácter de $\sigma$, el carácter de $\mathrm{Ind}_H^G W$ es
>> $$
>> \mathrm{Ind}\,\psi(g)=\sum_{\substack{i=1 \\ g_i^{-1}gg_i \in H}}^k \psi(g_i^{-1}gg_i)=\frac{1}{|H|}\sum_{\substack{x \in G \\ x^{-1}gx \in H}} \psi(x^{-1}gx).
>> $$
>
>>[!demostracion] Demostración
>> En una base formada por bases de cada copia $W_i$, la matriz de $g$ está hecha de bloques: $g$ manda $W_i$ en $W_j$. La traza solo recibe aportes de los bloques de la diagonal, es decir, de los $i$ con $j=i$. Eso pasa cuando $gg_i=g_ih$, es decir, cuando $h=g_i^{-1}gg_i \in H$, y en ese caso el bloque es $\sigma(h)$, con traza $\psi(g_i^{-1}gg_i)$. Esto da la primera fórmula.
>>
>> Para la segunda, cada $x \in G$ se escribe como $x=g_ih'$ con $h' \in H$. Entonces $x^{-1}gx=h'^{-1}(g_i^{-1}gg_i)h'$, que está en $H$ si y solo si $g_i^{-1}gg_i$ lo está, y en ese caso $\psi(x^{-1}gx)=\psi(g_i^{-1}gg_i)$, porque un carácter es constante en las clases de conjugación de $H$. Así, cada $i$ aparece $|H|$ veces en la suma sobre $x$.

La construcción usa representantes $g_1,\dots,g_k$ elegidos de alguna manera, y otra elección da matrices distintas. Pero la segunda fórmula no menciona a los $g_i$, así que el carácter es el mismo, y por las **multiplicidades** de [[Relaciones de ortogonalidad]], dos representaciones con el mismo carácter son equivalentes. Por eso se habla de **la** representación inducida.

## La reciprocidad de Frobenius

>[!general] Reciprocidad de Frobenius
>>[!teorema] Teorema
>> Sea $\psi$ un carácter de $H$ y $\chi$ un carácter de $G$. Entonces
>> $$
>> \langle \mathrm{Ind}\,\psi,\chi \rangle_G=\langle \psi,\chi|_H \rangle_H,
>> $$
>> donde $\chi|_H$ es la restricción de $\chi$ a $H$.
>
>>[!demostracion] Demostración
>> Por la segunda fórmula del carácter inducido,
>> $$
>> \langle \mathrm{Ind}\,\psi,\chi \rangle_G=\frac{1}{|G|}\sum_{g \in G}\frac{1}{|H|}\sum_{\substack{x \in G \\ x^{-1}gx \in H}}\psi(x^{-1}gx)\overline{\chi(g)}.
>> $$
>> Cambiamos el orden de la suma: para cada $x$ fijo, escribimos $h=x^{-1}gx$, que recorre $H$ cuando $g=xhx^{-1}$ recorre los elementos con $x^{-1}gx \in H$. Como $\chi$ es constante en las clases de conjugación de $G$, $\chi(g)=\chi(h)$. Luego
>> $$
>> \langle \mathrm{Ind}\,\psi,\chi \rangle_G=\frac{1}{|G||H|}\sum_{x \in G}\sum_{h \in H}\psi(h)\overline{\chi(h)}=\frac{1}{|H|}\sum_{h \in H}\psi(h)\overline{\chi(h)}=\langle \psi,\chi|_H \rangle_H.
>> $$

Con las **multiplicidades** de [[Relaciones de ortogonalidad]], esto dice: si $\chi$ es irreducible, la cantidad de veces que aparece en la inducida de $\psi$ es la misma que la cantidad de veces que $\psi$ aparece en la restricción de $\chi$.

## Un ejemplo: S_3 desde Z_3

Sea $G=S_3$ y $H=A_3=\{e,c,c^2\}$, con $c=(1\,2\,3)$, que es cíclico de orden $3$. Sea $\omega=e^{2\pi i/3}$ y $\psi$ el carácter de grado $1$ de $H$ con $\psi(c)=\omega$ y $\psi(c^2)=\omega^2$. El índice es $2$, con representantes $e$ y $(1\,2)$.

- En $e$, el carácter inducido vale $2·\psi(e)=2$.
- En una transposición $t$, ningún conjugado de $t$ está en $A_3$, así que vale $0$.
- En $c$, los dos conjugados son $c$ y $(1\,2)c(1\,2)=c^2$, así que vale $\omega+\omega^2=-1$.

Es el carácter $(2,0,-1)$ del triángulo, de la tabla de $S_3$ en [[Tablas de caracteres]].

También se pueden escribir las matrices. Sea $t=(1\,2)$, con $g_1=e$ y $g_2=t$, y sea $w=1 \in W=\mathbb{C}$, de modo que la base de $V$ está formada por $e\,w$ y $t\,w$, el vector $w$ en cada una de las dos copias. Como $tct=c^{-1}=c^2$, se tiene $ct=t(tct)=tc^2$. Con la regla de la definición:
- $c·(e\,w)$: $ce=e\,c$, así que $c$ manda la primera copia en sí misma, multiplicando por $\psi(c)=\omega$.
- $c·(t\,w)$: $ct=t\,c^2$, así que $c$ manda la segunda copia en sí misma, multiplicando por $\psi(c^2)=\omega^2$.
- $t·(e\,w)$: $te=t\,e$, así que $t$ manda la primera copia en la segunda, multiplicando por $\psi(e)=1$.
- $t·(t\,w)$: $tt=e\,e$, así que $t$ manda la segunda copia en la primera, multiplicando por $1$.

Así,
$$
c \mapsto \begin{pmatrix} \omega & 0 \\ 0 & \omega^2 \end{pmatrix}, \qquad t \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix},
$$
con trazas $\omega+\omega^2=-1$ y $0$, como dice la fórmula. Son las matrices de $\rho_1$ en [[Representaciones de los grupos diedrales]], con $n=3$: el triángulo escrito en una base en la que la rotación es diagonal. Así, la representación irreducible de grado $2$ de $S_3$ se obtiene induciendo un carácter de grado $1$ del subgrupo de rotaciones. Por la reciprocidad de Frobenius, esto también dice que la restricción del triángulo a $A_3$ contiene a $\psi$ una vez, y lo mismo para su conjugado $\overline{\psi}$.

![[representaciones-inducida-s3.svg|Dos cajas, e W sobre A sub 3 y t W sobre t A sub 3. Sobre cada caja hay un bucle azul: c por omega en la primera y c por omega al cuadrado en la segunda. Dos flechas naranjas, marcadas t por 1, van de una caja a la otra en ambos sentidos|520]]

*Una copia de $W$ por cada clase lateral, $A_3$ y $tA_3$, en gris. La rotación $c$, en azul, deja cada copia en su lugar y la multiplica por $\omega$ o por $\omega^2$; la transposición $t$, en naranjo, intercambia las copias sin multiplicar por nada. Son las dos matrices de arriba.*

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula el carácter inducido de la trivial de $A_3$ a $S_3$ y descompónlo.
>>[!demostracion]- Solución
>> Con la primera fórmula: en $e$ vale $2$, en las transposiciones $0$, y en los $3$-ciclos $1+1=2$. El carácter $(2,0,2)$ es la suma de la trivial $(1,1,1)$ y del signo $(1,-1,1)$. Es la representación de $S_3$ que permuta las dos clases laterales de $A_3$.

>[!ejercicio] Ejercicio
> Usa la reciprocidad de Frobenius para demostrar que toda representación irreducible de $G$ aparece en la inducida de alguna irreducible de $H$.
>>[!demostracion]- Solución
>> Sea $\chi$ irreducible de $G$. Su restricción a $H$ es una representación de $H$ distinta de $0$, así que por Maschke contiene alguna irreducible $\psi$ de $H$, con $\langle \psi,\chi|_H \rangle_H \geq 1$. Por la reciprocidad, $\langle \mathrm{Ind}\,\psi,\chi \rangle_G \geq 1$, así que $\chi$ aparece en $\mathrm{Ind}\,\psi$.

>[!ejercicio] Ejercicio
> Demuestra que el grado de una representación irreducible de $G$ es a lo más $[G:H]$ si $H$ es abeliano.
>>[!demostracion]- Solución
>> Las irreducibles de un grupo abeliano tienen grado $1$, por el [[Lema de Schur]]. Por el ejercicio anterior, toda irreducible $\chi$ de $G$ aparece en $\mathrm{Ind}\,\psi$ para un $\psi$ de grado $1$, cuyo grado es $[G:H]·1$. Luego $\chi(e) \leq [G:H]$.
