---
description: "La primera relación de ortogonalidad de los caracteres irreducibles, demostrada con el lema de Schur, y sus consecuencias: las multiplicidades de una descomposición se calculan con un producto interno, el carácter determina la representación, y hay un criterio de irreducibilidad."
---
Este es el teorema que hace útiles a los caracteres. Dice que los caracteres de las representaciones irreducibles se comportan como vectores ortonormales, y de ahí sale una forma de calcular, sin elegir bases ni buscar subespacios, cómo se descompone cualquier representación. En todo el artículo, $G$ es un grupo finito y las representaciones son sobre $\mathbb{C}$.

## El producto interno de funciones

>[!definicion] Definición
> Para funciones $\varphi,\psi: G \to \mathbb{C}$, sea
>
> $$
> \langle \varphi,\psi \rangle=\frac{1}{|G|}\sum_{g \in G}\varphi(g)\,\overline{\psi(g)}.
> $$

Cumple $\langle \varphi,\varphi \rangle=\frac{1}{|G|}\sum|\varphi(g)|^2 \geq 0$, con igualdad solo si $\varphi=0$; es lineal en la primera función, y $\langle \psi,\varphi \rangle=\overline{\langle \varphi,\psi \rangle}$. Para caracteres, como $\overline{\chi'(g)}=\chi'(g^{-1})$, se tiene $\langle \chi,\chi' \rangle=\frac{1}{|G|}\sum_g\chi(g)\chi'(g^{-1})$. Si $\varphi$ y $\psi$ son funciones de clase, la suma se puede agrupar por clases de conjugación: $\langle \varphi,\psi \rangle=\frac{1}{|G|}\sum_{C}|C|\,\varphi(C)\overline{\psi(C)}$.

Antes del teorema, mirémoslo en la tabla de $S_3$ de [[Caracteres]]. Los caracteres trivial y signo valen $1,1,1$ y $1,-1,1$ en clases de tamaños $1,3,2$, así que

$$
\langle \chi_{\mathrm{triv}},\chi_{\mathrm{sgn}} \rangle=\frac{1}{6}\big(1·1·1+3·1·(-1)+2·1·1\big)=0, \qquad \langle \chi_{\mathrm{sgn}},\chi_{\mathrm{sgn}} \rangle=\frac{1}{6}(1+3+2)=1.
$$

En $\mathbb{Z}_3$, con $\omega=e^{2\pi i/3}$, el carácter trivial $(1,1,1)$ y el carácter $(1,\omega,\omega^2)$ dan $\frac{1}{3}(1+\overline{\omega}+\overline{\omega^2})=0$, porque las tres raíces cúbicas de la unidad suman $0$. El teorema dice que esto no es casualidad: los caracteres irreducibles distintos siempre son perpendiculares.

La idea de la demostración es el promedio de [[Subrepresentaciones y teorema de Maschke]]. Si se toma cualquier función lineal $A$ entre los espacios de dos representaciones y se la promedia sobre el grupo, se obtiene un homomorfismo de representaciones. Por el [[Lema de Schur]], entre irreducibles no equivalentes el único homomorfismo es $0$, y de una irreducible en sí misma solo hay múltiplos de la identidad. Al escribir esas dos frases entrada por entrada, aparecen sumas sobre $G$ de productos de entradas de las matrices, y sumando las de la diagonal aparecen las trazas, es decir, los caracteres.

## El teorema

>[!general] Ortogonalidad de los caracteres
>>[!teorema] Teorema
>> Sean $\chi$ y $\chi'$ los caracteres de dos representaciones irreducibles $\rho$ y $\sigma$. Luego $\langle \chi,\chi' \rangle=1$ si $\rho$ y $\sigma$ son equivalentes, y $\langle \chi,\chi' \rangle=0$ si no lo son.
>
>>[!demostracion] Demostración
>> Sean $V$ y $W$ los espacios de $\rho$ y $\sigma$, de grados $n$ y $m$, con bases fijas, de modo que cada $\rho(g)$ y $\sigma(g)$ es una matriz. Para cualquier matriz $A$ de $n \times m$, sea
>>
>> $$
>> \tilde{A}=\frac{1}{|G|}\sum_{g \in G}\rho(g)\,A\,\sigma(g)^{-1}.
>> $$
>>
>> _$\tilde{A}$ es un homomorfismo de representaciones de $W$ en $V$._ Para $h \in G$, $\rho(h)\tilde{A}\sigma(h)^{-1}=\frac{1}{|G|}\sum_g\rho(hg)A\sigma(hg)^{-1}=\tilde{A}$, porque $g \mapsto hg$ recorre $G$. Es decir, $\rho(h)\tilde{A}=\tilde{A}\sigma(h)$.
>>
>> _Las entradas de $\tilde{A}$._ Tomemos $A=E_{jk}$, la matriz con un $1$ en la posición $(j,k)$ y ceros en el resto. Entonces la entrada $(i,l)$ de $\tilde{A}$ es
>>
>> $$
>> \tilde{A}_{il}=\frac{1}{|G|}\sum_{g \in G}\rho(g)_{ij}\,\sigma(g^{-1})_{kl}.
>> $$
>>
>> Tomando $j=i$ y $l=k$ y sumando sobre todos los $i$ y $k$, el lado derecho es $\frac{1}{|G|}\sum_g\chi(g)\chi'(g^{-1})=\langle \chi,\chi' \rangle$. Es decir,
>>
>> $$
>> \langle \chi,\chi' \rangle=\sum_{i,k}\left(\widetilde{E_{ik}}\right)_{ik}.
>> $$
>>
>> _Si no son equivalentes._ Por el **lema de Schur**, cada $\widetilde{E_{ik}}$ es $0$, y $\langle \chi,\chi' \rangle=0$.
>>
>> _Si son equivalentes._ Tienen el mismo carácter, así que podemos suponer $\sigma=\rho$ y $m=n$. Por el **lema de Schur**, $\widetilde{E_{ik}}=\lambda I$, y tomando trazas, $n\lambda=\mathrm{tr}\,\widetilde{E_{ik}}=\frac{1}{|G|}\sum_g\mathrm{tr}(\rho(g)E_{ik}\rho(g)^{-1})=\mathrm{tr}\,E_{ik}$, que es $1$ si $i=k$ y $0$ si no. Luego la entrada $(i,k)$ de $\widetilde{E_{ik}}$ es $\frac{1}{n}$ si $i=k$, y $0$ si $i \neq k$, porque $\lambda=0$ en ese caso. Sumando, $\langle \chi,\chi \rangle=n·\frac{1}{n}=1$.

## Consecuencias

Por el **teorema de Maschke** de [[Subrepresentaciones y teorema de Maschke]], toda representación $V$ es suma directa de irreducibles. Agrupando las que son equivalentes, $V$ es equivalente a $m_1V_1 \oplus \cdots \oplus m_kV_k$, donde $V_1,\dots,V_k$ son irreducibles no equivalentes entre sí y $m_iV_i$ significa $V_i$ repetida $m_i$ veces. Si $\chi_i$ es el carácter de $V_i$, el de $V$ es $\chi=m_1\chi_1+\cdots+m_k\chi_k$.

>[!general] Multiplicidades
>>[!teorema] Teorema
>> Sea $V$ una representación con carácter $\chi$, y sea $U$ irreducible con carácter $\psi$. Luego, en cualquier descomposición de $V$ en irreducibles, la cantidad de sumandos equivalentes a $U$ es $\langle \chi,\psi \rangle$. En particular:
>> 1. Dos representaciones con el mismo carácter son equivalentes.
>> 2. $\langle \chi,\chi \rangle=m_1^2+\cdots+m_k^2$, así que $V$ es irreducible si y solo si $\langle \chi,\chi \rangle=1$.
>
>>[!demostracion] Demostración
>> Si $\chi=\sum m_i\chi_i$, por la **ortogonalidad de los caracteres**, $\langle \chi,\psi \rangle=\sum m_i\langle \chi_i,\psi \rangle$, y el único término que no es $0$ es el del $V_i$ equivalente a $U$, si lo hay, que vale $m_i$. Este número depende solo de $\chi$, no de la descomposición.
>> 1. Si $V$ y $V'$ tienen el mismo carácter, cada irreducible aparece la misma cantidad de veces en ambas, así que son equivalentes a la misma suma directa.
>> 2. $\langle \chi,\chi \rangle=\sum_{i,j}m_im_j\langle \chi_i,\chi_j \rangle=\sum m_i^2$. Esa suma es $1$ si y solo si hay un solo sumando, es decir, si $V$ es irreducible.

**Ejemplo.** El carácter del triángulo de $S_3$ vale $2$, $0$ y $-1$ en las clases de tamaños $1$, $3$ y $2$. Luego

$$
\langle \chi_3,\chi_3 \rangle=\frac{1}{6}\left(1·4+3·0+2·1\right)=1,
$$

y la representación del triángulo es irreducible. El carácter de permutación vale $3,1,0$, así que su producto con el trivial es $\frac{1}{6}(3+3+0)=1$ y con el del triángulo es $\frac{1}{6}(6+0+0)=1$: contiene una vez a cada uno, como ya sabíamos.

**Un ejemplo sin saber la respuesta.** $S_3$ permuta las variables de los polinomios en $x_1,x_2,x_3$, y en particular actúa en el espacio de dimensión $6$ con base $x_1^2,x_2^2,x_3^2,x_1x_2,x_1x_3,x_2x_3$, mandando cada monomio en otro monomio. Es una representación de permutación, así que su carácter cuenta los monomios fijos:
- La identidad fija los $6$.
- $(1\,2)$ fija $x_3^2$ y $x_1x_2$, e intercambia $x_1^2$ con $x_2^2$ y $x_1x_3$ con $x_2x_3$: vale $2$.
- $(1\,2\,3)$ no fija ningún monomio: vale $0$.

Con el carácter $(6,2,0)$, en clases de tamaños $1,3,2$,
$$
\langle \chi,\chi_{\mathrm{triv}} \rangle=\tfrac{1}{6}(6+6+0)=2, \qquad \langle \chi,\chi_{\mathrm{sgn}} \rangle=\tfrac{1}{6}(6-6+0)=0, \qquad \langle \chi,\chi_3 \rangle=\tfrac{1}{6}(12+0+0)=2.
$$
Así, el espacio es dos copias de la trivial más dos copias del triángulo, y los grados calzan: $2·1+2·2=6$. Las dos copias de la trivial se pueden tomar como las rectas generadas por $x_1^2+x_2^2+x_3^2$ y por $x_1x_2+x_1x_3+x_2x_3$, que no cambian al permutar las variables, pero el cálculo dio la cantidad de copias sin tener que encontrarlas.

## Ejercicios

>[!ejercicio] Ejercicio
> Usa el criterio de irreducibilidad para demostrar que la representación de permutación de $S_3$ no es irreducible.
>>[!demostracion]- Solución
>> Su carácter vale $3,1,0$ en las clases de tamaños $1,3,2$, así que $\langle \chi,\chi \rangle=\frac{1}{6}(9+3+0)=2 \neq 1$. Es la suma de dos irreducibles distintas, $1^2+1^2=2$.

>[!ejercicio] Ejercicio
> Sea $V$ la representación de $\mathbb{Z}_4$ en $\mathbb{C}^2$ por rotaciones, con carácter $(2,0,-2,0)$. Calcula su descomposición con productos internos.
>>[!demostracion]- Solución
>> Los caracteres irreducibles son $\psi_j(k)=i^{jk}$. Con $\chi=(2,0,-2,0)$: $\langle \chi,\psi_0 \rangle=\frac{1}{4}(2-2)=0$, $\langle \chi,\psi_1 \rangle=\frac{1}{4}(2+(-2)\overline{(-1)})=\frac{1}{4}(2+2)=1$, $\langle \chi,\psi_2 \rangle=\frac{1}{4}(2-2)=0$ y $\langle \chi,\psi_3 \rangle=1$. Luego $V \cong \psi_1 \oplus \psi_3$.

>[!ejercicio] Ejercicio
> Demuestra que si $\chi$ es un carácter irreducible y $\lambda$ es un carácter de grado $1$, entonces $\chi\lambda$ es un carácter irreducible.
>>[!demostracion]- Solución
>> Si $\rho$ tiene carácter $\chi$, la función $g \mapsto \lambda(g)\rho(g)$ es una representación, porque $\lambda$ es un homomorfismo a $\mathbb{C}^{\times}$ que conmuta con todo, y su carácter es $\chi\lambda$. Como $|\lambda(g)|=1$, $\langle \chi\lambda,\chi\lambda \rangle=\frac{1}{|G|}\sum|\chi(g)|^2|\lambda(g)|^2=\langle \chi,\chi \rangle=1$.
