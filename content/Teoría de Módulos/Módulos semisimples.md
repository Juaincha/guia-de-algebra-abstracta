---
description: "Los módulos simples, que no tienen submódulos propios, y los semisimples, que son sumas directas de simples: su caracterización porque todo submódulo tiene un complemento, los ejemplos de los espacios vectoriales y de Z_n con n libre de cuadrados, y la relación con el teorema de Maschke."
---
En un espacio vectorial, todo subespacio tiene un complemento: si $W \subseteq V$, existe $W'$ con $V=W \oplus W'$, extendiendo una base de $W$ a una de $V$. En los módulos esto falla: en el $\mathbb{Z}$-módulo $\mathbb{Z}_4$, el submódulo $\{0,2\}$ no tiene complemento. Los submódulos de $\mathbb{Z}_4$ son solo $\{0\}$, $\{0,2\}$ y $\mathbb{Z}_4$, y ninguno sirve: $\{0\}$ sumado con $\{0,2\}$ no da todo $\mathbb{Z}_4$, y $\mathbb{Z}_4$ se interseca con $\{0,2\}$ en algo distinto de $0$. En $\mathbb{Z}_2 \oplus \mathbb{Z}_2$, que es un espacio vectorial sobre $\mathbb{Z}_2$, en cambio, la recta $\{(0,0),(1,0)\}$ tiene dos complementos, $\{(0,0),(0,1)\}$ y $\{(0,0),(1,1)\}$. Los módulos en los que sí funciona se llaman semisimples, y son exactamente los que se arman pegando módulos simples, los que no se pueden partir. En este artículo vemos esa equivalencia, para módulos noetherianos. En todo el artículo, $R$ es un anillo conmutativo con uno.

## Repaso

Por [[Sumas directas y módulos libres]], si $N_1,\dots,N_k$ son submódulos de $M$ y todo $m \in M$ se escribe de una única manera como $n_1+\cdots+n_k$ con $n_i \in N_i$, escribimos $M=N_1 \oplus \cdots \oplus N_k$, la **suma directa interna**. Con dos submódulos, $M=N \oplus N'$ si y solo si $N+N'=M$ y $N \cap N'=0$: si $n+n'=m+m'$, entonces $n-m=m'-n'$ está en $N \cap N'$. En ese caso decimos que $N'$ es un **complemento** de $N$.

Por [[Módulos noetherianos]], $M$ es **noetheriano** si todos sus submódulos son finitamente generados, y entonces toda familia no vacía de submódulos tiene un elemento maximal. Usaremos también el **teorema de correspondencia** de ese artículo: los submódulos de $M/N$ son los $L/N$ con $N \subseteq L \subseteq M$.

## Módulos simples

>[!definicion] Definición
> Un $R$-módulo $S$ es **simple** si $S \neq 0$ y sus únicos submódulos son $0$ y $S$.

>[!general] Los módulos simples
>>[!teorema] Teorema
>> Un $R$-módulo es simple si y solo si es isomorfo a $R/\mathfrak{m}$ para algún ideal maximal $\mathfrak{m}$.
>
>>[!demostracion] Demostración
>> Sea $S$ simple y sea $s \in S$ distinto de $0$. Como $\langle s \rangle$ es un submódulo distinto de $0$, es todo $S$. Por **los módulos cíclicos son cocientes de $R$**, de [[Homomorfismos de módulos]], $S \cong R/I$, con $I$ el anulador de $s$. Por el **teorema de correspondencia**, los submódulos de $R/I$ son los $J/I$ con $J$ un ideal entre $I$ y $R$. Así, $R/I$ es simple si y solo si $I \neq R$ y no hay ideales estrictamente entre $I$ y $R$, es decir, si $I$ es maximal.

**Ejemplos.**
- Los $\mathbb{Z}$-módulos simples son los $\mathbb{Z}_p$ con $p$ primo, porque los ideales maximales de $\mathbb{Z}$ son los $p\mathbb{Z}$. Es lo mismo que decir que un grupo abeliano sin subgrupos propios tiene orden primo.
- Sobre un cuerpo $K$, el único ideal maximal es $0$, así que los $K$-módulos simples son los espacios de dimensión $1$.
- El $\mathbb{R}[x]$-módulo de la rotación $T(a,b)=(-b,a)$ de [[Definición de módulo]] es simple, porque una rotación de un cuarto de vuelta no deja fija ninguna recta. Por el teorema es $\mathbb{R}[x]/\langle x^2+1 \rangle$, como vimos en [[Homomorfismos de módulos]].

Entre módulos simples, los homomorfismos son muy pocos, como en el [[Lema de Schur]] para representaciones.

>[!general] Homomorfismos entre simples
>>[!teorema] Teorema
>> Si $S$ y $T$ son simples, todo homomorfismo $\varphi: S \to T$ es $0$ o un isomorfismo.
>
>>[!demostracion] Demostración
>> $\ker\varphi$ es un submódulo de $S$, así que es $0$ o $S$. Si es $S$, $\varphi=0$. Si es $0$, $\varphi$ es inyectivo, y su imagen es un submódulo de $T$ distinto de $0$, así que es $T$. Luego $\varphi$ es biyectivo.

## Módulos semisimples

>[!definicion] Definición
> Un $R$-módulo $M$ es **semisimple** si es suma directa de una cantidad finita de submódulos simples: $M=S_1 \oplus \cdots \oplus S_k$. El módulo $0$ es semisimple, con $k=0$.

**Ejemplos.**
- Un espacio vectorial de dimensión $n$ es semisimple: si $v_1,\dots,v_n$ es una base, es la suma directa de las rectas $\langle v_i \rangle$.
- $\mathbb{Z}_6=\{0,3\} \oplus \{0,2,4\}$, con sumandos de órdenes $2$ y $3$, que son simples. Más en general, $\mathbb{Z}_{30} \cong \mathbb{Z}_2 \oplus \mathbb{Z}_3 \oplus \mathbb{Z}_5$, por el [[Teorema chino del resto]].
- $\mathbb{Z}_4$ no es semisimple: su único submódulo simple es $\{0,2\}$, que no es todo $\mathbb{Z}_4$.
- $\mathbb{Z}$ no es semisimple: no tiene submódulos simples, porque si $n \neq 0$, el submódulo $n\mathbb{Z}$ contiene a $2n\mathbb{Z}$, que es distinto de $0$ y de $n\mathbb{Z}$.

Para demostrar la caracterización necesitamos una regla para intersecar con una suma directa.

>[!general] Ley modular
>>[!teorema] Teorema
>> Sean $N$, $N'$ y $L$ submódulos de $M$ con $M=N \oplus N'$ y $N \subseteq L$. Luego $L=N \oplus (L \cap N')$. En particular, si todo submódulo de $M$ tiene complemento, lo mismo pasa con todo submódulo de $L$.
>
>>[!demostracion] Demostración
>> Si $l \in L$, se escribe $l=n+n'$ con $n \in N$ y $n' \in N'$. Como $N \subseteq L$, $n'=l-n \in L$, así que $n' \in L \cap N'$. Luego $L=N+(L \cap N')$, y la intersección $N \cap (L \cap N')$ está en $N \cap N'=0$.
>>
>> Para la segunda parte, sea $P$ un submódulo de $L$. Tiene un complemento $P'$ en $M$, y como $P \subseteq L$, la primera parte da $L=P \oplus (L \cap P')$.

>[!general] Caracterización de los módulos semisimples
>>[!teorema] Teorema
>> Sea $M$ un $R$-módulo noetheriano. Son equivalentes:
>> 1. $M$ es la suma de sus submódulos simples.
>> 2. $M$ es semisimple.
>> 3. Todo submódulo de $M$ tiene un complemento.
>
>>[!demostracion] Demostración
>> _De 1 a 2._ Entre los submódulos de la forma $S_1+\cdots+S_k$, con los $S_i$ simples, hay uno maximal, porque $M$ es noetheriano. Si no fuera todo $M$, como $M$ es la suma de sus simples, habría un simple $S$ fuera de él, y agregándolo se obtendría uno mayor. Luego $M=S_1+\cdots+S_k$. Ahora recorremos los $S_i$ en orden, quedándonos con los que se intersecan con la suma de los anteriores elegidos solo en $0$. Si $S_i$ no se elige, su intersección con esa suma es un submódulo de $S_i$ distinto de $0$, así que es todo $S_i$, y $S_i$ ya está dentro de la suma. Al final, la suma de los elegidos contiene a todos los $S_i$, así que es $M$, y es directa, porque cada elegido se interseca con la suma de los anteriores solo en $0$.
>>
>> _De 2 a 3._ Sea $M=S_1 \oplus \cdots \oplus S_k$ y sea $N$ un submódulo. Entre los conjuntos $J \subseteq \{1,\dots,k\}$ tales que $N \cap \bigoplus_{j \in J} S_j=0$, que incluyen al vacío, elijamos uno con la mayor cantidad de elementos, y sea $P=N+\bigoplus_{j \in J} S_j$. Veamos que cada $S_i$ está en $P$. Para $i \in J$ es claro. Si $i \notin J$ y $S_i \cap P=0$, entonces $J \cup \{i\}$ también cumple la condición: si $n=d+s$ con $n \in N$, $d \in \bigoplus_J S_j$ y $s \in S_i$, entonces $s=n-d \in S_i \cap P=0$, y $n=d \in N \cap \bigoplus_J S_j=0$. Eso contradice que $J$ sea el mayor. Luego $S_i \cap P \neq 0$, y como $S_i$ es simple, $S_i \subseteq P$. Así, $P=M$, y $\bigoplus_{j \in J} S_j$ es un complemento de $N$.
>>
>> _De 3 a 1._ Sea $N$ la suma de todos los submódulos simples de $M$, y sea $N'$ un complemento. Supongamos que $N' \neq 0$, y sea $t \in N'$ distinto de $0$. El submódulo $\langle t \rangle$ es noetheriano y distinto de $0$, así que entre sus submódulos distintos de $\langle t \rangle$, que incluyen al $0$, hay uno maximal, $L$. Por la **ley modular**, $L$ tiene un complemento dentro de $\langle t \rangle$: $\langle t \rangle=L \oplus L'$. Ese $L'$ es simple: es isomorfo a $\langle t \rangle/L$, por el **primer teorema de isomorfía para módulos** aplicado a la proyección $L \oplus L' \to L'$, y por el **teorema de correspondencia** los submódulos de $\langle t \rangle/L$ vienen de los submódulos entre $L$ y $\langle t \rangle$, que son solo esos dos. Pero entonces $L' \subseteq N$, por ser simple, y $L' \subseteq N'$, así que $L' \subseteq N \cap N'=0$, una contradicción. Luego $N'=0$ y $M=N$.

Sin la hipótesis noetheriana el teorema sigue siendo cierto, con sumas directas de infinitos simples, pero la demostración usa el [[Lema de Zorn]] en vez de la condición de cadena.

>[!general] Submódulos y cocientes de un semisimple
>>[!teorema] Teorema
>> Si $M$ es noetheriano y semisimple, todo submódulo y todo cociente de $M$ son semisimples.
>
>>[!demostracion] Demostración
>> Sea $N$ un submódulo. Es noetheriano, por **noetheriano por partes** de [[Módulos noetherianos]], y por la **ley modular** todos sus submódulos tienen complemento, así que es semisimple por la **caracterización**. Si $N'$ es un complemento de $N$, la proyección $N \oplus N' \to N'$ tiene núcleo $N$, así que $M/N \cong N'$, que es semisimple por lo anterior.

## Los grupos cíclicos semisimples

![[modulos-reticulos-z30-z12.svg|Dos diagramas de submódulos unidos por líneas según la inclusión. A la izquierda, los de Z30 forman un cubo, con el cero abajo, los generados por 15, 10 y 6 en azul, luego los generados por 5, 3 y 2, y Z30 arriba. A la derecha, los de Z12: el cero abajo, el generado por 6 en naranjo y el generado por 4 en azul, luego los generados por 3 y 2, y Z12 arriba|560]]

*Los submódulos de $\mathbb{Z}_{30}$ y de $\mathbb{Z}_{12}$, de abajo hacia arriba según la inclusión. Los simples están en color. En $\mathbb{Z}_{30}$, todo submódulo tiene complemento. En $\mathbb{Z}_{12}$, el submódulo simple $\langle 6 \rangle=\{0,6\}$, en naranjo, no lo tiene: todo submódulo distinto de $0$ que no lo contiene es $\langle 4 \rangle$, y $\langle 6 \rangle+\langle 4 \rangle=\langle 2 \rangle$ no es todo $\mathbb{Z}_{12}$.*

>[!general] Cuándo Z_n es semisimple
>>[!teorema] Teorema
>> El $\mathbb{Z}$-módulo $\mathbb{Z}_n$, con $n \geq 2$, es semisimple si y solo si $n$ es **libre de cuadrados**, es decir, ningún $p^2$ con $p$ primo divide a $n$.
>
>>[!demostracion] Demostración
>> Si $n=p_1\cdots p_k$ con primos distintos, por el [[Teorema chino del resto]], $\mathbb{Z}_n \cong \mathbb{Z}_{p_1} \oplus \cdots \oplus \mathbb{Z}_{p_k}$, una suma de simples.
>>
>> Si $p^2 \mid n$, sea $N=\langle n/p \rangle$, el submódulo de orden $p$. Por [[Grupos cíclicos]], es el único subgrupo de orden $p$ de $\mathbb{Z}_n$. Si tuviera un complemento $N'$, entonces $|N'|=n/p$, que es múltiplo de $p$. Por el [[Teorema de Cauchy]], $N'$ tendría un elemento de orden $p$, y el subgrupo que genera, de orden $p$, sería $N$. Entonces $N \subseteq N'$, y $N \cap N'=N \neq 0$, una contradicción. Por la **caracterización**, $\mathbb{Z}_n$ no es semisimple.

## La relación con el teorema de Maschke

En [[Subrepresentaciones y teorema de Maschke]] vimos que, para un grupo finito $G$, toda subrepresentación de una representación compleja de $G$ tiene un complemento invariante, y que, por lo tanto, toda representación es suma directa de irreducibles. Esa es la misma idea de este artículo. Una representación de $G$ es un módulo sobre el **álgebra de grupo** $\mathbb{C}[G]$, el anillo de las combinaciones $\sum_g a_g\,g$, y las subrepresentaciones y las irreducibles son sus submódulos y sus módulos simples. El teorema de Maschke dice que todos los $\mathbb{C}[G]$-módulos de dimensión finita son semisimples. La única diferencia es que $\mathbb{C}[G]$ no es conmutativo si $G$ no es abeliano, pero las demostraciones de este artículo no usan la conmutatividad, salvo la descripción de los simples como $R/\mathfrak{m}$.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Cuáles de los $\mathbb{Z}$-módulos $\mathbb{Z}_8$, $\mathbb{Z}_{10}$, $\mathbb{Z}_{36}$ y $\mathbb{Z}_2 \oplus \mathbb{Z}_2$ son semisimples?
>>[!demostracion]- Solución
>> $\mathbb{Z}_{10}$ es semisimple, porque $10=2·5$ es libre de cuadrados. $\mathbb{Z}_8$ y $\mathbb{Z}_{36}$ no lo son, por **cuándo $\mathbb{Z}_n$ es semisimple**. $\mathbb{Z}_2 \oplus \mathbb{Z}_2$ es semisimple, porque es suma directa de dos simples, aunque no es cíclico.

>[!ejercicio] Ejercicio
> Considera el operador $T(a,b)=(a+b,b)$ en $\mathbb{R}^2$ y el $\mathbb{R}[x]$-módulo que define. Demuestra que la recta $\langle (1,0) \rangle$ es un submódulo sin complemento, así que el módulo no es semisimple.
>>[!demostracion]- Solución
>> Los submódulos son los subespacios invariantes por $T$. Como $T(1,0)=(1,0)$, la recta $\langle (1,0) \rangle$ lo es. Un complemento sería otra recta invariante, generada por un $(a,b)$ con $b \neq 0$, y $T(a,b)=(a+b,b)$ tendría que ser múltiplo de $(a,b)$. Comparando la segunda coordenada, el múltiplo es $1$, y entonces $a+b=a$, es decir, $b=0$, una contradicción. Es la matriz $J_2(1)$ de [[Matrices y formas canónicas]], y en general, sobre $\mathbb{C}$, un operador da un módulo semisimple cuando su forma de Jordan no tiene bloques de tamaño mayor que $1$, es decir, cuando es diagonalizable.

>[!ejercicio] Ejercicio
> Demuestra que si $S$ es simple, el anillo de los homomorfismos $S \to S$, con la suma y la composición, es un anillo con división.
>>[!demostracion]- Solución
>> Por **homomorfismos entre simples**, todo homomorfismo $S \to S$ distinto de $0$ es un isomorfismo, y su inversa es otro homomorfismo $S \to S$. Así, todo elemento distinto de $0$ tiene inverso para la composición, que es la definición de anillo con división de [[Anillos con división y cuaterniones]].
