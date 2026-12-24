---
description: "Todas las representaciones irreducibles de los grupos diedrales D_n: las de grado 1, que son dos o cuatro según la paridad de n, y las de grado 2, que vienen de girar en múltiplos del ángulo del polígono, con la tabla de caracteres de D_5 y la razón áurea."
---
En [[Tablas de caracteres]] calculamos la tabla de $D_4$, el grupo de simetrías del cuadrado. Ahí la representación de grado $2$ salió de la representación regular, casi por descarte. En este artículo vemos que para cualquier polígono hay una forma directa de escribir todas las representaciones irreducibles de su grupo de simetrías: las de grado $2$ son el mismo polígono girado de otra forma. Al final, armamos la tabla del pentágono, donde aparece la razón áurea.

En todo el artículo, $n \geq 3$, $D_n$ es el grupo de simetrías del $n$-ágono regular de [[Grupo diedral]], con la rotación $r$ y la reflexión $s$, que cumplen $r^n=s^2=e$ y $s·r·s=r^{-1}$. Sus elementos son $r^j$ y $s·r^j$ para $0 \leq j<n$, así que $|D_n|=2n$. Además, $\omega=e^{2\pi i/n}$.

## Repaso

- Una **representación** de grado $d$ es un homomorfismo $\rho:G \to GL_d(\mathbb{C})$. Su **carácter** es $\chi(g)=\mathrm{tr}\,\rho(g)$.
- Con $\langle \varphi,\psi \rangle=\frac{1}{|G|}\sum_g \varphi(g)\overline{\psi(g)}$, una representación es irreducible si y solo si $\langle \chi,\chi \rangle=1$, y dos son equivalentes si y solo si tienen el mismo carácter, por **multiplicidades** de [[Relaciones de ortogonalidad]].
- Si $d_1,\dots,d_k$ son los grados de las irreducibles distintas, $d_1^2+\cdots+d_k^2=|G|$, por [[La representación regular]].

## Las de grado 1

Una representación de grado $1$ es un homomorfismo $\lambda:D_n \to \mathbb{C}^\times$. Como en $D_4$, de $s^2=e$ sale $\lambda(s)=\pm 1$, y de $s·r·s=r^{-1}$ sale $\lambda(r)=\lambda(r)^{-1}$, así que $\lambda(r)=\pm 1$. Además $\lambda(r)^n=1$.
- Si $n$ es **impar**, $(-1)^n=-1$, así que $\lambda(r)=1$, y hay dos: la trivial y la que vale $-1$ en las reflexiones.
- Si $n$ es **par**, los dos signos son posibles, y hay cuatro, como en $D_4$.

Cada elección de signos que respeta $\lambda(r)^n=1$ da un homomorfismo, porque cumple las tres relaciones de $D_n$, como en [[Generadores y relaciones]].

## Las de grado 2

La simetría del polígono ya es una representación de grado $2$: $r$ gira en $\frac{2\pi}{n}$ y $s$ refleja. Si en vez de girar en $\frac{2\pi}{n}$ se gira en $k$ veces ese ángulo, la reflexión sigue cumpliendo la misma relación, y se obtiene otra representación. En coordenadas complejas, girar es multiplicar por $\omega^k$, y conviene escribirlo con matrices diagonales.

>[!definicion] Definición
> Para $k \in \mathbb{Z}$, sea $\rho_k:D_n \to GL_2(\mathbb{C})$ dada por
> $$
> \rho_k(r)=\begin{pmatrix}\omega^k & 0 \\ 0 & \omega^{-k}\end{pmatrix}, \qquad \rho_k(s)=\begin{pmatrix}0 & 1 \\ 1 & 0\end{pmatrix}.
> $$

>[!general] Las representaciones de grado 2
>>[!teorema] Teorema
>> Cada $\rho_k$ es una representación de $D_n$, con carácter
>> $$
>> \chi_k(r^j)=\omega^{jk}+\omega^{-jk}=2\cos\frac{2\pi jk}{n}, \qquad \chi_k(s·r^j)=0.
>> $$
>> Es irreducible si y solo si $n$ no divide a $2k$. Además, $\rho_k$ y $\rho_{n-k}$ son equivalentes.
>
>>[!demostracion] Demostración
>> Las matrices cumplen las relaciones: $\rho_k(r)^n=I$ porque $\omega^n=1$, $\rho_k(s)^2=I$, y
>> $$
>> \rho_k(s)\,\rho_k(r)\,\rho_k(s)=\begin{pmatrix}\omega^{-k} & 0 \\ 0 & \omega^{k}\end{pmatrix}=\rho_k(r)^{-1},
>> $$
>> porque conjugar por $\rho_k(s)$ intercambia las dos entradas de la diagonal. Así, $\rho_k$ es un homomorfismo.
>>
>> Para el carácter: $\rho_k(r^j)$ es diagonal con $\omega^{jk}$ y $\omega^{-jk}$, y como $\omega^{jk}=\cos\frac{2\pi jk}{n}+i\sin\frac{2\pi jk}{n}$, la suma es $2\cos\frac{2\pi jk}{n}$. La matriz $\rho_k(s·r^j)=\rho_k(s)\rho_k(r)^j$ tiene ceros en la diagonal, así que su traza es $0$.
>>
>> Para la irreducibilidad, como $\chi_k$ es real,
>> $$
>> \langle \chi_k,\chi_k \rangle=\frac{1}{2n}\sum_{j=0}^{n-1}\big(\omega^{jk}+\omega^{-jk}\big)^2=\frac{1}{2n}\sum_{j=0}^{n-1}\big(2+\omega^{2jk}+\omega^{-2jk}\big).
>> $$
>> Si $\omega^{2k} \neq 1$, la suma de la progresión geométrica $\sum_j \omega^{2jk}$ es $\frac{\omega^{2kn}-1}{\omega^{2k}-1}=0$, y lo mismo con $-2k$, así que $\langle \chi_k,\chi_k \rangle=\frac{2n}{2n}=1$. Si $\omega^{2k}=1$, cada término vale $4$ y $\langle \chi_k,\chi_k \rangle=\frac{4n}{2n}=2$. Y $\omega^{2k}=1$ si y solo si $n$ divide a $2k$.
>>
>> Por último, $\chi_{n-k}=\chi_k$, porque $\cos$ es par y $\cos\frac{2\pi j(n-k)}{n}=\cos\big(2\pi j-\frac{2\pi jk}{n}\big)$. Por **multiplicidades**, son equivalentes.

![[representaciones-diedral-pentagono.svg|Dos pentágonos regulares con sus vértices numerados de 0 a 4. En el de la izquierda, una flecha naranja une cada vértice con el siguiente, girando un quinto de vuelta, y forma el contorno del pentágono. En el de la derecha, la flecha une cada vértice con el que está dos lugares más allá, girando dos quintos de vuelta, y forma una estrella de cinco puntas|560]]

*En $D_5$, la representación $\rho_1$ gira el pentágono un quinto de vuelta, $72^\circ$, y $\rho_2$ lo gira dos quintos, $144^\circ$. Siguiendo dónde va el vértice $0$, la primera recorre el contorno y la segunda dibuja la estrella.*

## Todas las irreducibles

>[!general] Irreducibles de D_n
>>[!teorema] Teorema
>> Las representaciones irreducibles de $D_n$, sin repetir equivalentes, son:
>> - Si $n$ es impar: las $2$ de grado $1$ y $\rho_k$ para $1 \leq k \leq \frac{n-1}{2}$.
>> - Si $n$ es par: las $4$ de grado $1$ y $\rho_k$ para $1 \leq k \leq \frac{n}{2}-1$.
>
>>[!demostracion] Demostración
>> Para esos $k$, $0<2k<n$, así que $n$ no divide a $2k$ y $\rho_k$ es irreducible. Son distintas entre sí, porque $\chi_k(r)=2\cos\frac{2\pi k}{n}$ toma valores distintos para $0<k<\frac{n}{2}$: el coseno es estrictamente decreciente entre $0$ y $\pi$. No son equivalentes a las de grado $1$, porque tienen otro grado. Falta ver que no hay más, y para eso basta sumar los cuadrados de los grados:
>> - $n$ impar: $2·1^2+\frac{n-1}{2}·2^2=2+2(n-1)=2n$.
>> - $n$ par: $4·1^2+\big(\frac{n}{2}-1\big)·2^2=4+2n-4=2n$.
>>
>> En los dos casos da $|D_n|$, así que no queda espacio para otra irreducible.

Con $n=4$ queda una sola de grado $2$, $\rho_1$, con carácter $2$, $-2$, $0$, $0$, $0$ en las clases de $e$, $r^2$, $r$, $s$ y $s·r$, que es el $\chi_5$ que en [[Tablas de caracteres]] sacamos de la representación regular.

## La tabla de D_5

$D_5$ tiene cuatro clases de conjugación: $\{e\}$, $\{r,r^4\}$, $\{r^2,r^3\}$ y las cinco reflexiones. Para verlo, basta conjugar por los generadores. Conjugar por $s$ manda $r^j$ en $s·r^j·s=r^{-j}$, así que $r^j$ y $r^{-j}$ son conjugados, y conjugar por $r$ los deja fijos, porque las rotaciones conmutan entre sí. Para las reflexiones, $r·(s·r^j)·r^{-1}=s·r^{-1}·r^j·r^{-1}=s·r^{j-2}$, usando $r·s=s·r^{-1}$. Como $5$ es impar, restando $2$ repetidas veces se pasa por todos los restos módulo $5$, así que las cinco reflexiones son conjugadas. Por el teorema, sus irreducibles son las dos de grado $1$ y $\rho_1$ y $\rho_2$. Los valores del coseno son
$$
2\cos\frac{2\pi}{5}=\frac{\sqrt{5}-1}{2}=\varphi-1, \qquad 2\cos\frac{4\pi}{5}=-\frac{\sqrt{5}+1}{2}=-\varphi,
$$
donde $\varphi=\frac{1+\sqrt{5}}{2}$ es la razón áurea. Se obtienen sin trigonometría, como en [[La tabla de caracteres de A5]]: con $\zeta=e^{2\pi i/5}$, los números $\zeta+\zeta^4$ y $\zeta^2+\zeta^3$ suman $-1$ y su producto es $-1$, así que son las raíces de $x^2+x-1$. Como $\chi_2(r)=2\cos\frac{4\pi}{5}$ y $\chi_2(r^2)=2\cos\frac{8\pi}{5}=2\cos\frac{2\pi}{5}$, la tabla es:

| tamaño | $1$ | $2$ | $2$ | $5$ |
|---|---|---|---|---|
| | $e$ | $r$ | $r^2$ | $s$ |
| $\chi_{\mathrm{triv}}$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_{\mathrm{sgn}}$ | $1$ | $1$ | $1$ | $-1$ |
| $\chi_1$ | $2$ | $\varphi-1$ | $-\varphi$ | $0$ |
| $\chi_2$ | $2$ | $-\varphi$ | $\varphi-1$ | $0$ |

Aquí $\chi_{\mathrm{sgn}}$ es la de grado $1$ que vale $-1$ en las reflexiones. La razón áurea aparece porque la diagonal del pentágono mide $\varphi$ veces su lado, y la estrella de la figura está hecha de diagonales.

## Ejercicios

>[!ejercicio] Ejercicio
> Comprueba que las filas $\chi_1$ y $\chi_2$ de la tabla de $D_5$ son ortogonales, usando que $\varphi^2=\varphi+1$.
>>[!demostracion]- Solución
>> $\langle \chi_1,\chi_2 \rangle=\frac{1}{10}\big(4+2(\varphi-1)(-\varphi)+2(-\varphi)(\varphi-1)+0\big)=\frac{1}{10}\big(4-4\varphi^2+4\varphi\big)$. Como $\varphi^2=\varphi+1$, queda $\frac{1}{10}(4-4\varphi-4+4\varphi)=0$.

>[!ejercicio] Ejercicio
> Escribe la tabla de caracteres de $D_3$ con este artículo y compárala con la de $S_3$ de [[Tablas de caracteres]].
>>[!demostracion]- Solución
>> $D_3$ tiene las clases $\{e\}$, $\{r,r^2\}$ y las tres reflexiones. Hay dos de grado $1$ y $\rho_1$, con $\chi_1(r)=2\cos\frac{2\pi}{3}=-1$:
>>
>> | | $e$ | $r$ | $s$ |
>> |---|---|---|---|
>> | $\chi_{\mathrm{triv}}$ | $1$ | $1$ | $1$ |
>> | $\chi_{\mathrm{sgn}}$ | $1$ | $1$ | $-1$ |
>> | $\chi_1$ | $2$ | $-1$ | $0$ |
>>
>> Es la tabla de $S_3$, como debe ser, porque $D_3 \cong S_3$: las simetrías del triángulo son las permutaciones de sus vértices.

>[!ejercicio] Ejercicio
> En $D_6$, ¿qué pasa con $\rho_3$? Descomponla en representaciones de grado $1$.
>>[!demostracion]- Solución
>> Con $n=6$ y $k=3$, $\omega^3=-1$, así que $\rho_3(r)=-I$ y $\rho_3(s)=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Como $n=6$ divide a $2k=6$, no es irreducible. Los vectores $(1,1)$ y $(1,-1)$ son vectores propios de las dos matrices: $r$ actúa en ambos por $-1$, y $s$ por $1$ y por $-1$. Así, $\rho_3$ es la suma de las dos representaciones de grado $1$ con $\lambda(r)=-1$, una con $\lambda(s)=1$ y otra con $\lambda(s)=-1$.
