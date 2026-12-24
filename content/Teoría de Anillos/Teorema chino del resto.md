---
description: El teorema chino del resto como isomorfismo de anillos entre Z_mn y Z_m × Z_n cuando m y n son coprimos, cómo resolver sistemas de congruencias con él, y su consecuencia para las unidades de Z_n.
---
En [[Producto directo de grupos]] vimos que $\mathbb{Z}_m \times \mathbb{Z}_n \cong \mathbb{Z}_{mn}$ como grupos si y solo si $\mathrm{mcd}(m,n)=1$. Ahora que tenemos la multiplicación, podemos decir más: el isomorfismo respeta también el producto, así que los dos anillos son el mismo. Este resultado, que en su forma original es un método para resolver sistemas de congruencias, se conoce como el teorema chino del resto, porque aparece en un texto chino del siglo III o IV, el *Sunzi Suanjing*.

## El enunciado

Recordemos de [[Definición de anillo]] que en el producto $R \times S$ de dos anillos las operaciones se hacen componente a componente, con uno $(1,1)$.

>[!general] Teorema chino del resto
>>[!teorema] Teorema
>> Sean $m,n \in \mathbb{N}$ con $\mathrm{mcd}(m,n)=1$. Luego la función
>>
>> $$
>> \varphi: \mathbb{Z}_{mn} \to \mathbb{Z}_m \times \mathbb{Z}_n, \qquad \varphi([a]_{mn})=([a]_m,[a]_n)
>> $$
>>
>> es un isomorfismo de anillos. En particular, $\mathbb{Z}_{mn} \cong \mathbb{Z}_m \times \mathbb{Z}_n$ como anillos.
>
>>[!demostracion] Demostración
>> Sea $\psi: \mathbb{Z} \to \mathbb{Z}_m \times \mathbb{Z}_n$, $\psi(a)=([a]_m,[a]_n)$. Cada componente es una reducción módulo un entero, que por [[Homomorfismos de anillos]] respeta la suma, la multiplicación y el uno, así que $\psi$ es un homomorfismo de anillos. Su núcleo son los $a$ con $m \mid a$ y $n \mid a$, es decir, los múltiplos de $\mathrm{mcm}(m,n)=\frac{mn}{\mathrm{mcd}(m,n)}=mn$. Luego $\ker \psi=mn\mathbb{Z}$.
>>
>> Por el **primer teorema de isomorfía para anillos**, $\mathbb{Z}/mn\mathbb{Z} \cong \mathrm{Im}\,\psi$, mediante $[a]_{mn} \mapsto \psi(a)=\varphi([a]_{mn})$. En particular, $\varphi$ está bien definida, es un homomorfismo de anillos inyectivo y su imagen tiene $mn$ elementos. Como $\mathbb{Z}_m \times \mathbb{Z}_n$ también tiene $mn$ elementos, $\varphi$ es sobreyectiva. Por lo tanto $\varphi$ es un isomorfismo de anillos.

La demostración es más corta que la de **producto de grupos cíclicos**, porque el primer teorema de isomorfía hace el trabajo: basta calcular el núcleo y contar.

Si $\mathrm{mcd}(m,n)>1$, los dos anillos ni siquiera son isomorfos como grupos, por **producto de grupos cíclicos**. Por ejemplo, $\mathbb{Z}_4 \not\cong \mathbb{Z}_2 \times \mathbb{Z}_2$.

## La figura

![[anillos-teorema-chino-15.svg|Cuadrícula de 3 filas y 5 columnas con los números del 0 al 14, cada uno en la fila de su resto al dividir por 3 y en la columna de su resto al dividir por 5; cada casilla tiene exactamente un número|520]]

*Cada $k$ entre $0$ y $14$ se ubica en la fila $k \bmod 3$ y en la columna $k \bmod 5$. Como $\mathrm{mcd}(3,5)=1$, cada una de las $15$ casillas recibe exactamente un número: esa es la biyección $\mathbb{Z}_{15} \to \mathbb{Z}_3 \times \mathbb{Z}_5$.*

## Resolver sistemas de congruencias

La sobreyectividad de $\varphi$ dice que, dados $b$ y $c$, existe un $x$ con $[x]_m=[b]_m$ y $[x]_n=[c]_n$, y la inyectividad dice que ese $x$ es único módulo $mn$. Para encontrarlo, basta encontrar los elementos que corresponden a $(1,0)$ y a $(0,1)$.

>[!general] Solución explícita
>>[!teorema] Teorema
>> Sean $m,n$ con $\mathrm{mcd}(m,n)=1$, y sean $u,v \in \mathbb{Z}$ con $u·m+v·n=1$. Luego, para todo $b,c \in \mathbb{Z}$, el entero $x=c·u·m+b·v·n$ cumple $x \equiv b \pmod m$ y $x \equiv c \pmod n$, y toda otra solución es congruente con $x$ módulo $mn$.
>
>>[!demostracion] Demostración
>> Los enteros $u$ y $v$ existen por la **identidad de Bézout** de [[Máximo común divisor]]. Módulo $m$, el término $c·u·m$ es $0$ y $v·n=1-u·m \equiv 1$, así que $x \equiv b$. Módulo $n$, el término $b·v·n$ es $0$ y $u·m=1-v·n \equiv 1$, así que $x \equiv c$. Si $y$ es otra solución, entonces $\varphi([x]_{mn})=\varphi([y]_{mn})$, y como $\varphi$ es inyectiva, $[x]_{mn}=[y]_{mn}$.

En el lenguaje de anillos, $e_1=[v·n]_{mn}$ y $e_2=[u·m]_{mn}$ son los elementos de $\mathbb{Z}_{mn}$ que corresponden a $(1,0)$ y $(0,1)$, y la solución es $x=b·e_1+c·e_2$.

**Ejemplo.** Busquemos $x$ con $x \equiv 2 \pmod 3$ y $x \equiv 3 \pmod 5$. Primero hay que encontrar $u$ y $v$ con $3u+5v=1$. Con números chicos basta probar: los múltiplos de $3$ son $3,6,9,\dots$, y $6$ es uno más que $5$, así que $2·3+(-1)·5=1$, con $u=2$ y $v=-1$. Con números grandes se usa el algoritmo de Euclides, que se explica en [[Dominios euclidianos]]. Luego $x=3·2·3+2·(-1)·5=18-10=8$. Efectivamente, $8=2·3+2$ y $8=1·5+3$, y en la figura, $8$ está en la fila $2$ y la columna $3$. Las demás soluciones son $8+15k$.

## Más de dos congruencias

El problema original del *Sunzi Suanjing* pide un número que deja resto $2$ al dividir por $3$, resto $3$ al dividir por $5$ y resto $2$ al dividir por $7$. Son tres congruencias, y se resuelven de a dos. Por el ejemplo anterior, las dos primeras equivalen a $x \equiv 8 \pmod{15}$, es decir, $x=8+15k$. Como $\mathrm{mcd}(15,7)=1$, podemos aplicar el teorema otra vez, ahora con $15$ y $7$: buscamos $k$ con $8+15k \equiv 2 \pmod 7$. Como $15=2·7+1 \equiv 1$ y $8 \equiv 1$, esto es $1+k \equiv 2$, así que $k \equiv 1 \pmod 7$. Luego $x=8+15=23$, y las soluciones son $23+105k$. Efectivamente, $23=7·3+2=4·5+3=3·7+2$.

En general, el mismo argumento da el teorema para varios módulos.

>[!general] Teorema chino del resto para varios módulos
>>[!teorema] Teorema
>> Sean $n_1,\dots,n_r \in \mathbb{N}$ con $\mathrm{mcd}(n_i,n_j)=1$ para todo $i \neq j$, y sea $n=n_1 \cdots n_r$. Luego $\mathbb{Z}_n \cong \mathbb{Z}_{n_1} \times \cdots \times \mathbb{Z}_{n_r}$ como anillos, mediante $[a]_n \mapsto ([a]_{n_1},\dots,[a]_{n_r})$.
>
>>[!demostracion] Demostración
>> Por inducción sobre $r$. Para $r=1$ no hay nada que demostrar. Sea $r \geq 2$ y sea $m=n_1 \cdots n_{r-1}$. Primero, $\mathrm{mcd}(m,n_r)=1$: si un primo $p$ dividiera a $m$ y a $n_r$, por el **lema de Euclides** de [[Grupos cíclicos]] dividiría a algún $n_i$ con $i<r$, y entonces $p$ dividiría a $n_i$ y a $n_r$, que son coprimos. Por el **teorema chino del resto**, $\mathbb{Z}_n \cong \mathbb{Z}_m \times \mathbb{Z}_{n_r}$, mediante $[a]_n \mapsto ([a]_m,[a]_{n_r})$. Por la hipótesis de inducción, $\mathbb{Z}_m \cong \mathbb{Z}_{n_1} \times \cdots \times \mathbb{Z}_{n_{r-1}}$, mediante $[a]_m \mapsto ([a]_{n_1},\dots,[a]_{n_{r-1}})$. Combinando los dos isomorfismos, que actúan componente a componente, se obtiene el isomorfismo del enunciado.

## Las unidades

Un isomorfismo de anillos manda unidades en unidades, y en un producto, $(a,b)$ es una unidad si y solo si $a$ y $b$ lo son, porque $(a,b)·(c,d)=(1,1)$ significa $a·c=1$ y $b·d=1$. Por lo tanto:

>[!general] Unidades de Z_mn
>>[!teorema] Teorema
>> Si $\mathrm{mcd}(m,n)=1$, entonces $\mathbb{Z}_{mn}^\times \cong \mathbb{Z}_m^\times \times \mathbb{Z}_n^\times$ como grupos. En particular, la cantidad de unidades de $\mathbb{Z}_{mn}$ es el producto de las cantidades de unidades de $\mathbb{Z}_m$ y de $\mathbb{Z}_n$.
>
>>[!demostracion] Demostración
>> Sea $\varphi$ el isomorfismo del **teorema chino del resto**. Si $u$ es una unidad con inverso $v$, entonces $\varphi(u)·\varphi(v)=\varphi(1)=(1,1)$, así que $\varphi(u)$ es una unidad, y lo mismo para $\varphi^{-1}$. Luego $\varphi$ se restringe a una biyección entre $\mathbb{Z}_{mn}^\times$ y las unidades de $\mathbb{Z}_m \times \mathbb{Z}_n$, que respeta la multiplicación. Por lo anterior, las unidades del producto son $\mathbb{Z}_m^\times \times \mathbb{Z}_n^\times$.

Por ejemplo, $\mathbb{Z}_3$ tiene $2$ unidades y $\mathbb{Z}_5$ tiene $4$, así que $\mathbb{Z}_{15}$ tiene $8$: son $1,2,4,7,8,11,13,14$, los números entre $1$ y $14$ coprimos con $15$. Con la **función $\varphi$ de Euler** de [[Teoremas de Fermat y Euler]], que cuenta las unidades de $\mathbb{Z}_n$, el teorema dice que $\varphi(mn)=\varphi(m)\varphi(n)$ cuando $\mathrm{mcd}(m,n)=1$. Por ejemplo, $\varphi(15)=\varphi(3)\varphi(5)=2·4=8$.

## Ejercicios

>[!ejercicio] Ejercicio
> En [[Máximo común divisor]] demostramos la identidad de Bézout con el algoritmo de Euclides. Demuéstrala de otra manera para $\mathrm{mcd}(m,n)=1$ usando ideales: prueba que $m\mathbb{Z}+n\mathbb{Z}=\mathbb{Z}$.
>>[!demostracion]- Solución
>> Por el ejercicio de [[Subanillos e ideales]], $m\mathbb{Z}+n\mathbb{Z}$ es un ideal de $\mathbb{Z}$, y por **los ideales de Z**, es $k\mathbb{Z}$ para algún $k \in \mathbb{N}_0$. Como $m=m·1+n·0$ y $n=m·0+n·1$ están en $k\mathbb{Z}$, $k$ divide a $m$ y a $n$, así que divide a $\mathrm{mcd}(m,n)=1$, y $k=1$. Luego $1 \in m\mathbb{Z}+n\mathbb{Z}$, es decir, $1=u·m+v·n$ para algunos $u,v \in \mathbb{Z}$. En general, el mismo argumento muestra que $k$ divide a $\mathrm{mcd}(m,n)$, y como $\mathrm{mcd}(m,n)$ divide a todo elemento de $m\mathbb{Z}+n\mathbb{Z}$, en particular a $k$, se tiene $k=\mathrm{mcd}(m,n)$, que es la identidad de Bézout.

>[!ejercicio] Ejercicio
> Encuentra el menor $x \geq 0$ con $x \equiv 1 \pmod 4$ y $x \equiv 4 \pmod 9$.
>>[!demostracion]- Solución
>> Como $(-2)·4+1·9=1$, tomamos $u=-2$ y $v=1$. Luego $x=4·(-2)·4+1·1·9=-32+9=-23$. Módulo $36$, $-23 \equiv 13$. Efectivamente, $13=3·4+1$ y $13=9+4$. El menor es $x=13$.

>[!ejercicio] Ejercicio
> Usa el teorema chino del resto para encontrar todas las soluciones de $x^2=[1]$ en $\mathbb{Z}_{15}$.
>>[!demostracion]- Solución
>> Por el isomorfismo, $x^2=1$ en $\mathbb{Z}_{15}$ si y solo si su imagen $(a,b)$ cumple $a^2=1$ en $\mathbb{Z}_3$ y $b^2=1$ en $\mathbb{Z}_5$. Como $\mathbb{Z}_3$ y $\mathbb{Z}_5$ son cuerpos, por la **cantidad de raíces** de [[Anillos de polinomios]], cada ecuación tiene a lo más dos soluciones, que son $\pm 1$: $a \in \{1,2\}$ y $b \in \{1,4\}$. Hay entonces $4$ soluciones, que en la figura son las casillas de las filas $1,2$ y columnas $1,4$: $x \in \{[1],[4],[11],[14]\}$. Así, en $\mathbb{Z}_{15}$, un polinomio de grado $2$ tiene $4$ raíces, lo que es posible porque $\mathbb{Z}_{15}$ no es un dominio.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Z}_6$ tiene exactamente cuatro elementos idempotentes, es decir, con $e^2=e$, y encuéntralos.
>>[!demostracion]- Solución
>> Por el teorema, $\mathbb{Z}_6 \cong \mathbb{Z}_2 \times \mathbb{Z}_3$. En un dominio, $e^2=e$ implica $e·(e-1)=0$, así que $e=0$ o $e=1$. Como $\mathbb{Z}_2$ y $\mathbb{Z}_3$ son cuerpos, los idempotentes del producto son los pares $(a,b)$ con $a,b \in \{0,1\}$, que son cuatro. Les corresponden $[0]$, $[1]$, $[3]$, que va a $(1,0)$, y $[4]$, que va a $(0,1)$. Efectivamente, $3^2=9 \equiv 3$ y $4^2=16 \equiv 4$ módulo $6$.
