---
description: "Los caracteres de un grupo abeliano finito: son homomorfismos a los complejos de módulo 1, forman a su vez un grupo, el grupo dual, que es isomorfo al grupo original, y cumplen dos relaciones de ortogonalidad. Ejemplos con Z_4, Z_2 × Z_2 y los caracteres módulo 5."
---
En [[Lema de Schur]] vimos que las representaciones irreducibles de un grupo abeliano tienen grado $1$, y encontramos las de un grupo cíclico: $\rho_j(k)=\omega^{jk}$. Una representación de grado $1$ es una matriz de $1 \times 1$, es decir, un número, así que es lo mismo que su carácter. En este artículo estudiamos todos los caracteres irreducibles de un grupo abeliano finito a la vez, y vemos que tienen una estructura propia: se pueden multiplicar entre sí, y forman un grupo que es una copia del grupo original.

En todo el artículo, $G$ es un grupo abeliano finito, escrito con producto, y $\mathbb{C}^\times$ es el grupo multiplicativo de los complejos distintos de $0$.

## Caracteres de grado 1

>[!definicion] Definición
> Un **carácter** de $G$ es un homomorfismo $\chi: G \to \mathbb{C}^\times$. El conjunto de los caracteres de $G$ se escribe $\widehat{G}$.

Por el **lema de Schur** de grupos abelianos, los caracteres de $G$ son exactamente los caracteres irreducibles de [[Caracteres]], y por [[La representación regular]] hay exactamente $|G|$ de ellos. Sus valores son raíces de la unidad: si $g^m=e$, entonces $\chi(g)^m=\chi(g^m)=1$. En particular, $|\chi(g)|=1$ y $\overline{\chi(g)}=\chi(g)^{-1}=\chi(g^{-1})$.

**Los caracteres de $\mathbb{Z}_4$.** Como $e^{2\pi i/4}=i$, el carácter $\chi_j$ manda $k$ en $i^{jk}$:

| | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- |
| $\chi_0$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_1$ | $1$ | $i$ | $-1$ | $-i$ |
| $\chi_2$ | $1$ | $-1$ | $1$ | $-1$ |
| $\chi_3$ | $1$ | $-i$ | $-1$ | $i$ |

![[representaciones-caracteres-z4.svg|Una cuadrícula de cuatro filas y cuatro columnas de pequeños círculos unitarios; en cada uno, una flecha desde el centro apunta al valor del carácter en ese elemento: en la primera fila todas apuntan a la derecha, en la segunda giran un cuarto de vuelta en cada paso, en la tercera alternan derecha e izquierda, y en la cuarta giran un cuarto de vuelta en el otro sentido|480]]

*Los cuatro caracteres de $\mathbb{Z}_4$, con cada valor dibujado como una flecha en el círculo unitario. Al avanzar por una fila, la flecha gira siempre el mismo ángulo.*

**Los caracteres de $\mathbb{Z}_2 \times \mathbb{Z}_2$.** Un carácter manda cada generador en $\pm 1$, porque los generadores tienen orden $2$, y queda determinado por esos dos signos:

| | $(0,0)$ | $(1,0)$ | $(0,1)$ | $(1,1)$ |
| --- | --- | --- | --- | --- |
| $\chi_{00}$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_{10}$ | $1$ | $-1$ | $1$ | $-1$ |
| $\chi_{01}$ | $1$ | $1$ | $-1$ | $-1$ |
| $\chi_{11}$ | $1$ | $-1$ | $-1$ | $1$ |

Los dos grupos tienen $4$ elementos, pero las tablas los distinguen: en $\mathbb{Z}_4$ aparecen $\pm i$, que son de orden $4$, y en $\mathbb{Z}_2 \times \mathbb{Z}_2$ todos los valores son $\pm 1$.

## El grupo dual

Dos caracteres se pueden multiplicar punto a punto: $(\chi\psi)(g)=\chi(g)\psi(g)$. Es otro homomorfismo, porque $\mathbb{C}^\times$ es abeliano: $\chi(gh)\psi(gh)=\chi(g)\psi(g)·\chi(h)\psi(h)$.

>[!general] Los caracteres forman un grupo
>>[!teorema] Teorema
>> $\widehat{G}$, con el producto punto a punto, es un grupo abeliano con $|G|$ elementos. Su neutro es el carácter trivial, $\chi_0(g)=1$, y el inverso de $\chi$ es $\bar{\chi}$, con $\bar{\chi}(g)=\overline{\chi(g)}$.
>
>>[!demostracion] Demostración
>> El producto es asociativo y conmutativo porque lo es en $\mathbb{C}^\times$, punto a punto. $\chi_0\chi=\chi$, y $\chi\bar{\chi}=\chi_0$ porque $\chi(g)\overline{\chi(g)}=|\chi(g)|^2=1$. Que $\bar{\chi}$ sea un carácter sale de que la conjugación respeta productos. Ya sabemos que hay $|G|$ caracteres.

El grupo $\widehat{G}$ se llama **grupo dual** de $G$. En el ejemplo de $\mathbb{Z}_4$, $\chi_j\chi_l=\chi_{j+l}$, con $j+l$ módulo $4$, así que $\widehat{\mathbb{Z}_4} \cong \mathbb{Z}_4$, con $\chi_1$ como generador. Esto es general.

>[!general] El dual es isomorfo al grupo
>>[!teorema] Teorema
>> $\widehat{G} \cong G$.
>
>>[!demostracion] Demostración
>> _El caso cíclico._ Si $G=\mathbb{Z}_n$, los caracteres son los $\chi_j(k)=\omega^{jk}$, con $\omega=e^{2\pi i/n}$, y $\chi_j\chi_l=\chi_{j+l}$. Así, $j \mapsto \chi_j$ es un isomorfismo $\mathbb{Z}_n \to \widehat{\mathbb{Z}_n}$.
>>
>> _Un producto._ Si $G=A \times B$, cada par de caracteres $\alpha \in \widehat{A}$ y $\beta \in \widehat{B}$ da un carácter $(\alpha,\beta)(a,b)=\alpha(a)\beta(b)$ de $G$. Pares distintos dan caracteres distintos, porque se recuperan con $\alpha(a)=(\alpha,\beta)(a,e)$ y $\beta(b)=(\alpha,\beta)(e,b)$. Así se obtienen $|A|·|B|=|G|$ caracteres, que son todos, y $\widehat{A \times B} \cong \widehat{A} \times \widehat{B}$.
>>
>> _En general._ Por el **teorema fundamental de los grupos abelianos finitos**, de [[Grupos abelianos finitos]], $G$ es un producto de grupos cíclicos. Aplicando los dos casos anteriores, $\widehat{G}$ es el producto de los mismos grupos cíclicos.

El isomorfismo de la demostración depende de elegir generadores, así que no hay una manera "natural" de emparejar cada elemento con un carácter. Lo que sí es natural es el camino de vuelta: cada $g \in G$ da una función $\chi \mapsto \chi(g)$ en $\widehat{G}$, y eso identifica a $G$ con el dual de su dual.

## Las dos relaciones de ortogonalidad

Para grupos abelianos, la ortogonalidad de [[Relaciones de ortogonalidad]] se puede demostrar en una línea, y viene acompañada de otra para las columnas de la tabla.

>[!general] Ortogonalidad en un grupo abeliano
>>[!teorema] Teorema
>> 1. **Filas.** Para $\chi \in \widehat{G}$, $\sum_{g \in G}\chi(g)$ es $|G|$ si $\chi=\chi_0$ y $0$ si no.
>> 2. **Columnas.** Para $g \in G$, $\sum_{\chi \in \widehat{G}}\chi(g)$ es $|G|$ si $g=e$ y $0$ si no.
>
>>[!demostracion] Demostración
>> 1. Si $\chi \neq \chi_0$, hay un $h$ con $\chi(h) \neq 1$. Como $g \mapsto hg$ recorre $G$, $\sum_g\chi(g)=\sum_g\chi(hg)=\chi(h)\sum_g\chi(g)$, y como $\chi(h) \neq 1$, la suma es $0$.
>> 2. Si $g \neq e$, por el teorema anterior $G$ es un producto de cíclicos, y alguna coordenada de $g$ no es $0$; el carácter que es $\omega$ en el generador de esa coordenada y $1$ en las demás cumple $\psi(g) \neq 1$. Como $\chi \mapsto \psi\chi$ recorre $\widehat{G}$, la suma se multiplica por $\psi(g) \neq 1$ y es $0$, igual que antes.

Como $\chi\bar{\psi}$ es otro carácter, la primera relación aplicada a él da $\langle \chi,\psi \rangle=0$ si $\chi \neq \psi$, que es la ortogonalidad de las filas de la tabla. Se puede comprobar en las tablas de $\mathbb{Z}_4$ y $\mathbb{Z}_2 \times \mathbb{Z}_2$: cada fila que no es la primera suma $0$, y lo mismo cada columna que no es la primera.

## Los caracteres módulo 5

Una aplicación clásica son los caracteres del grupo $\mathbb{Z}_5^\times=\{1,2,3,4\}$ de las clases invertibles módulo $5$, con la multiplicación. Es cíclico de orden $4$, generado por $2$, porque $2^1=2$, $2^2=4$, $2^3=3$ y $2^4=1$. Un carácter queda determinado por $\chi(2)$, que es una raíz cuarta de la unidad:

| | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- |
| $\chi_0$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_1$ | $1$ | $i$ | $-i$ | $-1$ |
| $\chi_2$ | $1$ | $-1$ | $-1$ | $1$ |
| $\chi_3$ | $1$ | $-i$ | $i$ | $-1$ |

El carácter $\chi_2$ es el símbolo de Legendre $\left(\frac{a}{5}\right)$ de [[Residuos cuadráticos]]: vale $1$ en los cuadrados módulo $5$, que son $1$ y $4$, y $-1$ en el resto. Los caracteres de $\mathbb{Z}_n^\times$ se llaman **caracteres de Dirichlet**, y Dirichlet los usó para demostrar que hay infinitos primos en cada progresión $a,\ a+n,\ a+2n,\dots$ con $\mathrm{mcd}(a,n)=1$. La segunda relación de ortogonalidad es la que permite quedarse con los primos de una sola progresión.

## Ejercicios

>[!ejercicio] Ejercicio
> Escribe la tabla de caracteres de $\mathbb{Z}_3$ y comprueba las dos relaciones de ortogonalidad.
>>[!demostracion]- Solución
>> Con $\omega=e^{2\pi i/3}$, las filas son $(1,1,1)$, $(1,\omega,\omega^2)$ y $(1,\omega^2,\omega)$. Cada fila y cada columna distinta de la primera suma $1+\omega+\omega^2=0$, porque $\omega$ es raíz de $x^3-1=(x-1)(x^2+x+1)$ y no es $1$.

>[!ejercicio] Ejercicio
> Demuestra que si $g \neq e$, hay un carácter $\chi$ con $\chi(g) \neq 1$. Es decir, los caracteres **separan** los elementos de $G$.
>>[!demostracion]- Solución
>> Si todo $\chi$ cumpliera $\chi(g)=1$, la suma de la segunda relación de ortogonalidad sería $|\widehat{G}|=|G| \neq 0$, pero como $g \neq e$, la suma es $0$.

>[!ejercicio] Ejercicio
> Encuentra los caracteres de $\mathbb{Z}_8^\times=\{1,3,5,7\}$ y explica por qué su tabla se parece a la de $\mathbb{Z}_2 \times \mathbb{Z}_2$.
>>[!demostracion]- Solución
>> Todos los elementos cumplen $a^2 \equiv 1 \pmod 8$: $9$, $25$ y $49$ dejan resto $1$. Así, $\mathbb{Z}_8^\times$ no es cíclico, y como tiene orden $4$, es isomorfo a $\mathbb{Z}_2 \times \mathbb{Z}_2$, con generadores $3$ y $5$ y $7=3·5$. Los caracteres mandan $3$ y $5$ en $\pm 1$, y la tabla es la de $\mathbb{Z}_2 \times \mathbb{Z}_2$ con las columnas $1,3,5,7$ en el lugar de $(0,0),(1,0),(0,1),(1,1)$.
