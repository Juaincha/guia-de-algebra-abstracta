---
description: "La estructura del grupo de unidades módulo n: por el teorema chino del resto basta con las potencias de primos, para un primo impar el grupo es cíclico, para las potencias de 2 desde 8 no lo es, y por eso hay raíces primitivas módulo n justo cuando n es 1, 2, 4, p^k o 2p^k."
---
En [[Raíces primitivas]] vimos que $\mathbb{Z}_p^\times$ es cíclico cuando $p$ es primo. Para un $n$ cualquiera, el grupo $\mathbb{Z}_n^\times$ de las unidades módulo $n$ a veces es cíclico y a veces no: $\mathbb{Z}_9^\times$ lo es, pero en $\mathbb{Z}_8^\times=\{1,3,5,7\}$ todos los elementos al cuadrado dan $1$. En este artículo vemos exactamente cómo es $\mathbb{Z}_n^\times$, y para qué $n$ hay raíces primitivas.

## Repaso

- $\mathbb{Z}_n^\times$ es el grupo de los restos módulo $n$ coprimos con $n$, con la multiplicación. Su orden es $\varphi(n)$, la cantidad de enteros entre $1$ y $n$ coprimos con $n$.
- Por el [[Teorema chino del resto]], si $\mathrm{mcd}(m,n)=1$, hay un isomorfismo de anillos $\mathbb{Z}_{mn} \cong \mathbb{Z}_m \times \mathbb{Z}_n$.
- Por [[Raíces primitivas]], $\mathbb{Z}_p^\times$ es cíclico de orden $p-1$ para $p$ primo.

## Basta con las potencias de primos

>[!general] Unidades y teorema chino del resto
>>[!teorema] Teorema
>> Si $\mathrm{mcd}(m,n)=1$, entonces $\mathbb{Z}_{mn}^\times \cong \mathbb{Z}_m^\times \times \mathbb{Z}_n^\times$, y $\varphi(mn)=\varphi(m)\varphi(n)$. En consecuencia, si $n=p_1^{k_1}\cdots p_r^{k_r}$ con primos distintos,
>> $$
>> \mathbb{Z}_n^\times \cong \mathbb{Z}_{p_1^{k_1}}^\times \times \cdots \times \mathbb{Z}_{p_r^{k_r}}^\times.
>> $$
>
>>[!demostracion] Demostración
>> Un isomorfismo de anillos lleva unidades en unidades, y las unidades de un producto $\mathbb{Z}_m \times \mathbb{Z}_n$ son los pares $(a,b)$ con $a$ y $b$ unidades, porque $(a,b)(c,d)=(1,1)$ si y solo si $ac=1$ y $bd=1$. Así, el isomorfismo del teorema chino del resto se restringe a un isomorfismo de grupos $\mathbb{Z}_{mn}^\times \cong \mathbb{Z}_m^\times \times \mathbb{Z}_n^\times$, y contando elementos, $\varphi(mn)=\varphi(m)\varphi(n)$. La última frase sale aplicando esto varias veces.

Con $\varphi(p^k)=p^k-p^{k-1}$, porque los múltiplos de $p$ entre $1$ y $p^k$ son $p^{k-1}$, se obtiene la fórmula de $\varphi$ para cualquier $n$. Por ejemplo, $\varphi(360)=\varphi(8)\varphi(9)\varphi(5)=4·6·4=96$.

## Potencias de un primo impar

La herramienta es un lema que dice cómo se comportan los números cercanos a $1$ al elevarlos a $p$.

>[!general] Subir un exponente
>>[!teorema] Teorema
>> Sea $p$ un primo impar, $j \geq 1$, y $x \equiv 1+a\,p^j \pmod{p^{j+1}}$ con $p \nmid a$. Entonces
>> $$
>> x^p \equiv 1+a\,p^{j+1} \pmod{p^{j+2}}.
>> $$
>
>>[!demostracion] Demostración
>> Escribamos $x=1+c\,p^j$ con $c \equiv a \pmod p$. Por el binomio,
>> $$
>> x^p=1+p·c\,p^j+\binom{p}{2}c^2p^{2j}+\sum_{i=3}^{p}\binom{p}{i}c^ip^{ij}.
>> $$
>> Como $p$ es impar, $p$ divide a $\binom{p}{2}=\frac{p(p-1)}{2}$, así que el tercer término es múltiplo de $p^{2j+1}$, y $2j+1 \geq j+2$. En los demás, $ij \geq 3j \geq j+2$. Luego $x^p \equiv 1+c\,p^{j+1} \pmod{p^{j+2}}$, y como $c \equiv a \pmod p$, $c\,p^{j+1} \equiv a\,p^{j+1} \pmod{p^{j+2}}$.

Aplicando el lema varias veces a $x=1+p$, con $a=1$ y $j=1$, queda $(1+p)^{p^i} \equiv 1+p^{i+1} \pmod{p^{i+2}}$. En particular, módulo $p^k$ con $k \geq 2$, $(1+p)^{p^{k-2}} \not\equiv 1$ y $(1+p)^{p^{k-1}} \equiv 1$. Como el orden de $1+p$ divide a $p^{k-1}$ y no a $p^{k-2}$, es exactamente $p^{k-1}$.

>[!general] Raíces primitivas módulo una potencia de primo impar
>>[!teorema] Teorema
>> Si $p$ es un primo impar y $k \geq 1$, el grupo $\mathbb{Z}_{p^k}^\times$ es cíclico.
>
>>[!demostracion] Demostración
>> Para $k=1$ es **existencia de raíces primitivas**. Sea $k \geq 2$, y sea $g$ una raíz primitiva módulo $p$. Si $g^m \equiv 1 \pmod{p^k}$, también $g^m \equiv 1 \pmod p$, así que $p-1$ divide a $m$. Luego el orden $m$ de $g$ módulo $p^k$ es múltiplo de $p-1$, y $h=g^{m/(p-1)}$ tiene orden $p-1$ módulo $p^k$: en general, si $g$ tiene orden $m$ y $e$ divide a $m$, entonces $g^{m/e}$ tiene orden $e$, porque $(g^{m/e})^j=1$ si y solo si $m$ divide a $\frac{mj}{e}$, es decir, si y solo si $e$ divide a $j$.
>>
>> Así, en $\mathbb{Z}_{p^k}^\times$, $h$ tiene orden $p-1$ y $u=1+p$ tiene orden $p^{k-1}$, que son coprimos. Veamos que $hu$ tiene orden $(p-1)p^{k-1}$. Si $(hu)^n=1$, entonces $h^n=u^{-n}$ está en $\langle h \rangle \cap \langle u \rangle$, que es trivial, porque por el teorema de Lagrange su orden divide a $p-1$ y a $p^{k-1}$. Luego $h^n=1$ y $u^n=1$, así que $p-1$ y $p^{k-1}$ dividen a $n$, y su producto también. Como $(p-1)p^{k-1}=\varphi(p^k)$ es el orden del grupo, $hu$ lo genera.

Por ejemplo, módulo $9$, las potencias de $2$ son $2,4,8,7,5,1$, que son los $\varphi(9)=6$ restos coprimos con $9$.

## Potencias de 2

Para $p=2$ el lema falla, porque $2$ no divide a $\binom{2}{2}=1$, y el resultado cambia.

>[!general] Las unidades módulo una potencia de 2
>>[!teorema] Teorema
>> $\mathbb{Z}_2^\times$ es trivial y $\mathbb{Z}_4^\times=\{1,3\}$ es cíclico. Para $k \geq 3$,
>> $$
>> \mathbb{Z}_{2^k}^\times=\{\pm 5^i : 0 \leq i<2^{k-2}\} \cong \mathbb{Z}_2 \times \mathbb{Z}_{2^{k-2}},
>> $$
>> que no es cíclico.
>
>>[!demostracion] Demostración
>> El caso de $2$ y $4$ es directo. Sea $k \geq 3$. Si $x=1+c\,2^j$ con $c$ impar y $j \geq 2$, entonces $x^2=1+c\,2^{j+1}+c^2\,2^{2j}$, y como $2j \geq j+2$, $x^2 \equiv 1+2^{j+1} \pmod{2^{j+2}}$. Aplicándolo a $5=1+4$, queda $5^{2^i} \equiv 1+2^{i+2} \pmod{2^{i+3}}$, y como en el caso impar, $5$ tiene orden $2^{k-2}$ módulo $2^k$.
>>
>> Las potencias de $5$ son todas $\equiv 1 \pmod 4$, así que $-1$, que es $\equiv 3 \pmod 4$, no es una de ellas. Luego $\langle -1 \rangle \cap \langle 5 \rangle$ es trivial, y los $2·2^{k-2}=2^{k-1}=\varphi(2^k)$ productos $\pm 5^i$ son distintos y forman todo el grupo, que es isomorfo a $\langle -1 \rangle \times \langle 5 \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_{2^{k-2}}$.
>>
>> No es cíclico, porque tiene tres elementos de orden $2$, que son $-1$, $5^{2^{k-3}}$ y $-5^{2^{k-3}}$, y un grupo cíclico tiene a lo más uno.

![[numeros-unidades-9-y-8.svg|A la izquierda, seis nodos en un círculo con los restos 2, 4, 8, 7, 5 y 1, unidos por flechas que multiplican por 2 módulo 9. A la derecha, los cuatro restos 1, 3, 5 y 7 módulo 8, donde de 3, 5 y 7 sale una flecha que vuelve al 1 al elevar al cuadrado|560]]

*Módulo $9$, multiplicar por $2$ recorre todas las unidades. Módulo $8$, toda unidad al cuadrado da $1$, así que ninguna genera el grupo.*

## Cuándo hay raíces primitivas

>[!general] Existencia de raíces primitivas módulo n
>>[!teorema] Teorema
>> El grupo $\mathbb{Z}_n^\times$ es cíclico, es decir, hay raíces primitivas módulo $n$, si y solo si $n$ es $1$, $2$, $4$, $p^k$ o $2p^k$, con $p$ primo impar y $k \geq 1$.
>
>>[!demostracion] Demostración
>> Para esos $n$ es cíclico: $1$, $2$ y $4$ se ven directo, $p^k$ es el teorema anterior, y $\mathbb{Z}_{2p^k}^\times \cong \mathbb{Z}_2^\times \times \mathbb{Z}_{p^k}^\times \cong \mathbb{Z}_{p^k}^\times$, porque $\mathbb{Z}_2^\times$ es trivial.
>>
>> Para los demás, por **unidades y teorema chino del resto**, $\mathbb{Z}_n^\times$ es un producto con dos factores de orden par, o contiene $\mathbb{Z}_{2^k}^\times$ con $k \geq 3$. En el primer caso, que pasa si $n$ tiene dos primos impares distintos, o si $4 \mid n$ y $n$ tiene un primo impar, cada factor tiene un elemento de orden $2$, por el teorema de Cauchy. Si $a$ y $b$ son esos elementos, $(a,1)$, $(1,b)$ y $(a,b)$ son tres elementos distintos de orden $2$ en el producto, y un grupo cíclico tiene a lo más uno, porque en $\mathbb{Z}_m$ los elementos con $2x=0$ son solo $0$ y, si $m$ es par, $\frac{m}{2}$. En el segundo caso, $\mathbb{Z}_{2^k}^\times$ ya tiene tres elementos de orden $2$.

Por ejemplo, módulo $15$ no hay raíces primitivas: $\mathbb{Z}_{15}^\times \cong \mathbb{Z}_3^\times \times \mathbb{Z}_5^\times \cong \mathbb{Z}_2 \times \mathbb{Z}_4$, y todo elemento cumple $a^4 \equiv 1$, aunque el grupo tiene $8$ elementos. Se puede ver a mano: los elementos de $\mathbb{Z}_{15}^\times$ son $1,2,4,7,8,11,13,14$, y los de orden $2$ son $4$, $11$ y $14$, porque $16$, $121$ y $196$ son $\equiv 1 \pmod{15}$. Son tres, así que el grupo no es cíclico.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $\varphi(100)$ y escribe $\mathbb{Z}_{100}^\times$ como producto de grupos cíclicos. ¿Cuál es el mayor orden posible de un elemento?
>>[!demostracion]- Solución
>> $100=4·25$, así que $\mathbb{Z}_{100}^\times \cong \mathbb{Z}_4^\times \times \mathbb{Z}_{25}^\times \cong \mathbb{Z}_2 \times \mathbb{Z}_{20}$, y $\varphi(100)=2·20=40$. El mayor orden es $\mathrm{mcm}(2,20)=20$, así que $a^{20} \equiv 1 \pmod{100}$ para todo $a$ coprimo con $10$.

>[!ejercicio] Ejercicio
> Comprueba que $2$ es raíz primitiva módulo $25$ y módulo $27$.
>>[!demostracion]- Solución
>> Módulo $25$, el orden debe dividir a $\varphi(25)=20=2^2·5$, y basta ver que $2^{10} \not\equiv 1$ y $2^4 \not\equiv 1$: $2^4=16$ y $2^{10}=1024 \equiv 24 \equiv -1$. Módulo $27$, $\varphi(27)=18=2·3^2$, y basta ver $2^9 \not\equiv 1$ y $2^6 \not\equiv 1$: $2^6=64 \equiv 10$ y $2^9=512 \equiv 26 \equiv -1$.

>[!ejercicio] Ejercicio
> Demuestra que si $k \geq 3$, la ecuación $x^2 \equiv 1 \pmod{2^k}$ tiene exactamente cuatro soluciones, y encuéntralas.
>>[!demostracion]- Solución
>> Por **las unidades módulo una potencia de 2**, las soluciones son los elementos de orden $1$ o $2$ de $\mathbb{Z}_2 \times \mathbb{Z}_{2^{k-2}}$, que son cuatro. Son $\pm 1$ y $\pm(1+2^{k-1})$: en efecto, $(1+2^{k-1})^2=1+2^k+2^{2k-2} \equiv 1$, porque $2k-2 \geq k$. Coincide con $\pm 5^{2^{k-3}}$, porque $5^{2^{k-3}} \equiv 1+2^{k-1} \pmod{2^k}$.
