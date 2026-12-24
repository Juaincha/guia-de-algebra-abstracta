---
description: "Las raíces primitivas módulo un primo p, los números cuyas potencias recorren todos los restos distintos de cero: cuántas hay, cómo reconocerlas sin calcular todas las potencias, y cómo los índices, o logaritmos discretos, convierten las ecuaciones x^k ≡ a en ecuaciones lineales."
---
En [[Cuerpos finitos]] vimos que el grupo multiplicativo de un cuerpo finito es cíclico. Para $\mathbb{Z}_p$, eso dice que hay un número cuyas potencias recorren todos los restos distintos de $0$ módulo $p$. Esos números se llaman raíces primitivas, y con ellas la multiplicación módulo $p$ se vuelve una suma de exponentes. En este artículo vemos cuántas hay, cómo reconocerlas, y para qué sirven.

En todo el artículo, $p$ es un número primo.

## Repaso

- $\mathbb{Z}_p^\times=\{1,2,\dots,p-1\}$, con la multiplicación módulo $p$, es un grupo de orden $p-1$.
- El **orden** de $a$ en un grupo es el menor $m \geq 1$ con $a^m=1$. Por el **teorema de Lagrange**, divide al orden del grupo, y $a^n=1$ si y solo si el orden divide a $n$.
- Por **el grupo multiplicativo de un cuerpo finito es cíclico**, de [[Cuerpos finitos]], $\mathbb{Z}_p^\times$ es cíclico.
- Un grupo cíclico de orden $n$ tiene exactamente $\varphi(n)$ generadores, donde $\varphi(n)$ es la cantidad de enteros entre $1$ y $n$ coprimos con $n$, por [[Grupos cíclicos]].

## La definición

>[!definicion] Definición
> Un entero $g$ es una **raíz primitiva** módulo $p$ si su clase genera $\mathbb{Z}_p^\times$, es decir, si su orden módulo $p$ es $p-1$.

Así, $g$ es una raíz primitiva si y solo si $g,g^2,\dots,g^{p-1}$ son, en algún orden, $1,2,\dots,p-1$ módulo $p$. Por ejemplo, módulo $7$, las potencias de $3$ son $3,2,6,4,5,1$, que son todos los restos distintos de $0$, así que $3$ es una raíz primitiva. En cambio, las potencias de $2$ son $2,4,1$, y se repiten, así que $2$ no lo es.

![[numeros-raiz-primitiva-7.svg|Seis nodos en un círculo con los restos 3, 2, 6, 4, 5 y 1, en ese orden, unidos por flechas que multiplican por 3 módulo 7; a la derecha, tres nodos 2, 4 y 1 en un ciclo más corto, con flechas que multiplican por 2|540]]

*Multiplicar por $3$ módulo $7$ recorre los seis restos distintos de $0$. Multiplicar por $2$ vuelve al $1$ después de tres pasos. Por eso $3$ es raíz primitiva módulo $7$ y $2$ no lo es.*

>[!general] Existencia de raíces primitivas
>>[!teorema] Teorema
>> Módulo $p$ hay exactamente $\varphi(p-1)$ raíces primitivas, contando restos distintos.
>
>>[!demostracion] Demostración
>> $\mathbb{Z}_p^\times$ es cíclico de orden $p-1$, y las raíces primitivas son sus generadores, que son $\varphi(p-1)$.

Por ejemplo, módulo $7$ hay $\varphi(6)=2$, que son $3$ y $5$, y módulo $13$ hay $\varphi(12)=4$. El teorema dice cuántas hay, pero no dice cuál es la más pequeña: no se conoce una fórmula, y en la práctica se prueba con $2,3,5,\dots$ hasta encontrar una.

## Reconocer una raíz primitiva

Para ver si $g$ es una raíz primitiva, no hace falta calcular las $p-1$ potencias.

>[!general] Criterio de las raíces primitivas
>>[!teorema] Teorema
>> Sea $g$ un entero no múltiplo de $p$. Entonces $g$ es una raíz primitiva módulo $p$ si y solo si
>> $$
>> g^{(p-1)/q} \not\equiv 1 \pmod p
>> $$
>> para todo primo $q$ que divide a $p-1$.
>
>>[!demostracion] Demostración
>> Sea $m$ el orden de $g$, que divide a $p-1$. Si $m=p-1$, ningún exponente menor que $p-1$ da $1$, en particular ninguno de los $\frac{p-1}{q}$. Si $m<p-1$, el cociente $\frac{p-1}{m}>1$ tiene algún factor primo $q$, y entonces $m$ divide a $\frac{p-1}{q}$, así que $g^{(p-1)/q} \equiv 1$.

**Ejemplo.** Para $p=23$, $p-1=22=2·11$. Basta revisar $g^{11}$ y $g^2$. Con $g=5$: $5^2=25 \equiv 2$, y para $5^{11}$ no hace falta calcular once productos. Elevando al cuadrado una y otra vez, $5^2 \equiv 2$, $5^4 \equiv 4$ y $5^8 \equiv 16$, y como $11=8+2+1$,

$$
5^{11}=5^8·5^2·5 \equiv 16·2·5=160=6·23+22 \equiv -1 \pmod{23}.
$$

Este método de los **cuadrados repetidos** calcula $g^k$ con unas $2\log_2 k$ multiplicaciones, en vez de $k$. Ninguno es $1$, así que $5$ es una raíz primitiva módulo $23$. Con $g=2$, en cambio, $2^{11}=2048=89·23+1 \equiv 1$, así que $2$ no lo es.

## Índices

Si $g$ es una raíz primitiva, todo $a$ no múltiplo de $p$ es $a \equiv g^k$ para un único $k$ entre $0$ y $p-2$.

>[!definicion] Definición
> Ese $k$ es el **índice** de $a$ en base $g$, y se escribe $\mathrm{ind}_g(a)$. También se llama el **logaritmo discreto** de $a$.

Como $g^{k+l}=g^k g^l$, el índice convierte productos en sumas, como un logaritmo:
$$
\mathrm{ind}_g(ab) \equiv \mathrm{ind}_g(a)+\mathrm{ind}_g(b) \pmod{p-1}, \qquad \mathrm{ind}_g(a^n) \equiv n\,\mathrm{ind}_g(a) \pmod{p-1}.
$$
En otras palabras, $a \mapsto \mathrm{ind}_g(a)$ es un isomorfismo de $\mathbb{Z}_p^\times$ en $\mathbb{Z}_{p-1}$, el que existe por **clasificación de los grupos cíclicos**.

**Ejemplo.** Módulo $7$, con $g=3$, las potencias $3^0,3^1,\dots,3^5$ son $1,3,2,6,4,5$, y eso da la tabla de índices:

| $a$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\mathrm{ind}_3(a)$ | $0$ | $2$ | $1$ | $4$ | $5$ | $3$ |

Por ejemplo, $\mathrm{ind}_3(2·5)=\mathrm{ind}_3(3)=1$, y $\mathrm{ind}_3(2)+\mathrm{ind}_3(5)=2+5=7 \equiv 1 \pmod 6$. Es como multiplicar con una tabla de logaritmos: se suman los índices y se lee el resultado en la tabla.

Con los índices, una ecuación de potencias se vuelve lineal. Por ejemplo, para resolver $x^3 \equiv 6 \pmod 7$, escribimos $x \equiv 3^y$. Como $\mathrm{ind}_3(6)=3$, la ecuación es $3y \equiv 3 \pmod 6$, es decir, $y$ impar: $y=1,3,5$, que dan $x=3$, $x=6$ y $x=5$. Comprobación: $3^3=27 \equiv 6$, $6^3=216 \equiv 6$ y $5^3=125 \equiv 6 \pmod 7$. El teorema siguiente hace esto en general.

>[!general] Ecuaciones de potencias módulo p
>>[!teorema] Teorema
>> Sea $a$ no múltiplo de $p$, $k \geq 1$ y $d=\mathrm{mcd}(k,p-1)$. La ecuación $x^k \equiv a \pmod p$ tiene solución si y solo si $a^{(p-1)/d} \equiv 1 \pmod p$, y en ese caso tiene exactamente $d$ soluciones módulo $p$.
>
>>[!demostracion] Demostración
>> Sea $g$ una raíz primitiva y $t=\mathrm{ind}_g(a)$. Escribiendo $x \equiv g^y$, la ecuación es $g^{ky} \equiv g^t$, es decir, $ky \equiv t \pmod{p-1}$. Si tiene solución, $d$ divide a $ky$ y a $p-1$, así que divide a $t$. Al revés, si $t=dt'$, escribamos $k=dk'$ y $p-1=dn'$. La congruencia equivale a $k'y \equiv t' \pmod{n'}$, y como $\mathrm{mcd}(k',n')=1$, $k'$ tiene inverso módulo $n'$, así que $y$ queda determinado módulo $n'$. Módulo $p-1=dn'$, eso son $d$ valores de $y$. Cada $y$ da un $x$ distinto.
>>
>> Falta ver que $d \mid t$ equivale a $a^{(p-1)/d} \equiv 1$. Como $a^{(p-1)/d}=g^{t(p-1)/d}$, eso vale $1$ si y solo si $p-1$ divide a $\frac{t(p-1)}{d}$, es decir, si y solo si $d$ divide a $t$.

Con $k=2$, $d=2$ y el teorema dice que $a$ es un cuadrado si y solo si $a^{(p-1)/2} \equiv 1$, que es el **criterio de Euler** de [[Residuos cuadráticos]].

**Ejemplos.**
- $x^3 \equiv 6 \pmod 7$: $d=\mathrm{mcd}(3,6)=3$ y $6^2=36 \equiv 1$, así que hay $3$ soluciones, que son $3$, $5$ y $6$.
- $x^3 \equiv 5 \pmod 7$: $5^2=25 \equiv 4 \neq 1$, así que no hay solución.
- $x^3 \equiv 5 \pmod{11}$: $d=\mathrm{mcd}(3,10)=1$, así que hay exactamente una solución. Cuando $k$ es coprimo con $p-1$, elevar a $k$ es una biyección de $\mathbb{Z}_p^\times$.

## Criptografía

Calcular $g^k$ módulo $p$ es rápido, elevando al cuadrado varias veces. El problema inverso, encontrar $k$ a partir de $g^k$, es el logaritmo discreto, y para primos de cientos de cifras no se conoce ningún método rápido. Esa diferencia es la base del intercambio de claves de Diffie y Hellman: dos personas eligen en secreto exponentes $x$ e $y$, se envían $g^x$ y $g^y$ por un canal público, y cada una calcula $g^{xy}$ con su exponente, sin que quien escucha pueda hacerlo.

Con números pequeños, para ver el mecanismo: sean $p=23$ y $g=5$, la raíz primitiva de antes. Una persona elige $x=6$ y envía $5^6 \equiv 8$; la otra elige $y=15$ y envía $5^{15} \equiv 19$. La primera calcula $19^6 \equiv 2$ y la segunda $8^{15} \equiv 2$: ambas obtienen $g^{xy}=5^{90} \equiv 2 \pmod{23}$, porque $(g^y)^x=(g^x)^y$. Quien escucha conoce $8$ y $19$, pero para obtener el $2$ necesita $x$ o $y$, es decir, un logaritmo discreto. Con $p=23$ eso se hace probando; con un primo de cientos de cifras, no.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra todas las raíces primitivas módulo $11$.
>>[!demostracion]- Solución
>> $10=2·5$, así que $g$ es raíz primitiva si $g^2 \not\equiv 1$ y $g^5 \not\equiv 1$. Con $g=2$: $2^2=4$ y $2^5=32 \equiv -1$, así que $2$ es raíz primitiva. Las demás son $2^k$ con $\mathrm{mcd}(k,10)=1$, es decir, $k=1,3,7,9$: $2$, $8$, $2^7=128 \equiv 7$ y $2^9=512 \equiv 6$. Son $\varphi(10)=4$: $2$, $6$, $7$ y $8$.

>[!ejercicio] Ejercicio
> Demuestra que si $g$ es raíz primitiva módulo un primo $p>2$, entonces $g^{(p-1)/2} \equiv -1 \pmod p$, y que $g$ no es un cuadrado módulo $p$.
>>[!demostracion]- Solución
>> $h=g^{(p-1)/2}$ cumple $h^2=g^{p-1} \equiv 1$ y $h \not\equiv 1$, porque el orden de $g$ es $p-1$. En $\mathbb{Z}_p$, que es un cuerpo, $h^2=1$ implica $h=\pm 1$, así que $h \equiv -1$. Por el **criterio de Euler**, $g$ no es un cuadrado.

>[!ejercicio] Ejercicio
> Demuestra que si $p=2^m+1$ es primo, con $m \geq 1$, entonces todo no residuo cuadrático es una raíz primitiva. Úsalo para ver que $3$ es raíz primitiva módulo $17$.
>>[!demostracion]- Solución
>> $p-1=2^m$ tiene un solo factor primo, $2$. Por el **criterio de las raíces primitivas**, $g$ es raíz primitiva si y solo si $g^{(p-1)/2} \not\equiv 1$, y por el **criterio de Euler**, eso pasa justo cuando $g$ no es un cuadrado. Módulo $17$: los cuadrados de $1,\dots,8$ son $1,4,9,16,8,2,15,13$, y $3$ no está, así que $3$ es raíz primitiva.
