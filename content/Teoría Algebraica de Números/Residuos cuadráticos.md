---
description: "Los residuos cuadráticos módulo un primo p, los números que son cuadrados módulo p: hay exactamente (p-1)/2, el símbolo de Legendre, el criterio de Euler, y la regla para saber cuándo -1 es un cuadrado módulo p."
---
¿Cuándo tiene solución la ecuación $x^2 \equiv a \pmod p$? Esta pregunta, que parece de aritmética elemental, está detrás de muchos resultados de la guía: el teorema de Fermat sobre las sumas de dos cuadrados de [[Enteros de Gauss]] depende de saber cuándo $-1$ es un cuadrado módulo $p$, y en [[Primos en anillos cuadráticos]] vemos que la forma en que un primo se factoriza en $\mathbb{Z}[\sqrt{d}]$ depende de si $d$ es un cuadrado módulo $p$.

En todo el artículo, $p$ es un primo impar.

## Residuos cuadráticos

>[!definicion] Definición
> Un entero $a$ no múltiplo de $p$ es un **residuo cuadrático** módulo $p$ si existe $x$ con $x^2 \equiv a \pmod p$, y un **no residuo** si no existe.

![[numeros-residuos-mod-11.svg|Los once elementos de Z11 en un círculo: el 0 en blanco, los residuos cuadráticos 1, 3, 4, 5 y 9 en turquesa, y los no residuos 2, 6, 7, 8 y 10 en naranja|340]]

*Módulo $11$, los cuadrados de $1,\dots,10$ son $1,4,9,5,3,3,5,9,4,1$. Los residuos, en turquesa, son exactamente la mitad de los elementos no nulos.*

>[!general] La mitad son residuos
>>[!teorema] Teorema
>> Hay exactamente $\frac{p-1}{2}$ residuos cuadráticos módulo $p$ entre $1,\dots,p-1$, y son los cuadrados de $1,2,\dots,\frac{p-1}{2}$.
>
>>[!demostracion] Demostración
>> Trabajamos en el cuerpo $\mathbb{Z}_p$. Si $x^2=y^2$, entonces $(x-y)(x+y)=0$, y como $\mathbb{Z}_p$ es un cuerpo, $y=x$ o $y=-x$. Como $p$ es impar, $x \neq -x$ para $x \neq 0$. Así, la función $x \mapsto x^2$ de $\mathbb{Z}_p \setminus \{0\}$ en sí mismo manda exactamente dos elementos, $x$ y $-x$, a cada cuadrado, y su imagen tiene $\frac{p-1}{2}$ elementos. Como $-x \equiv p-x$, cada par $\{x,-x\}$ tiene un elemento entre $1$ y $\frac{p-1}{2}$.

## El símbolo de Legendre

>[!definicion] Definición
> El **símbolo de Legendre** de $a$ módulo $p$ es
> $$
> \left(\frac{a}{p}\right)=\begin{cases} 1 & \text{si } a \text{ es residuo cuadrático,} \\ -1 & \text{si } a \text{ es no residuo,} \\ 0 & \text{si } p \mid a. \end{cases}
> $$

>[!general] Criterio de Euler
>>[!teorema] Teorema
>> Para todo entero $a$, $\left(\frac{a}{p}\right) \equiv a^{(p-1)/2} \pmod p$.
>
>>[!demostracion] Demostración
>> Si $p \mid a$, los dos lados son $0$. Si no, usamos que el grupo $\mathbb{Z}_p^\times$ es cíclico, de [[Cuerpos finitos]]: sea $g$ un generador, de orden $p-1$, y $a \equiv g^k$. Los cuadrados son las potencias pares de $g$, porque $(g^j)^2=g^{2j}$ y hay $\frac{p-1}{2}$ potencias pares distintas, que por el teorema anterior son todos los residuos. Si $k$ es par, $a^{(p-1)/2}=(g^{p-1})^{k/2}=1$. Si $k$ es impar, $a^{(p-1)/2}=g^{(p-1)/2}·(g^{p-1})^{(k-1)/2}=g^{(p-1)/2}$. Este elemento cumple $(g^{(p-1)/2})^2=1$, así que es $\pm 1$, y no es $1$ porque $g$ tiene orden $p-1$. Luego es $-1$.

Como consecuencia, el símbolo es multiplicativo: $\left(\frac{ab}{p}\right)=\left(\frac{a}{p}\right)\left(\frac{b}{p}\right)$, porque $(ab)^{(p-1)/2}=a^{(p-1)/2}b^{(p-1)/2}$ y dos números iguales a $\pm1$ que son congruentes módulo $p>2$ son iguales. En palabras: residuo por residuo es residuo, no residuo por no residuo es residuo, y residuo por no residuo es no residuo.

La regla del medio es la sorprendente, y se ve bien con un generador $g$: los no residuos son las potencias impares de $g$, y la suma de dos exponentes impares es par. Por ejemplo, ¿es $10$ un cuadrado módulo $13$? Por el criterio de Euler, $2^6=64 \equiv -1$ y $5^6=(5^2)^3 \equiv (-1)^3=-1$, porque $5^2=25 \equiv -1$. Así, $2$ y $5$ son no residuos, y su producto $10$ es residuo: en efecto, $6^2=36 \equiv 10 \pmod{13}$.

## Cuándo -1 es un cuadrado

>[!general] El símbolo de -1
>>[!teorema] Teorema
>> $\left(\frac{-1}{p}\right)=(-1)^{(p-1)/2}$. Es decir, $-1$ es residuo cuadrático módulo $p$ si y solo si $p \equiv 1 \pmod 4$.
>
>>[!demostracion] Demostración
>> Por el criterio de Euler, $\left(\frac{-1}{p}\right) \equiv (-1)^{(p-1)/2} \pmod p$, y como ambos lados son $\pm 1$ y $p>2$, son iguales. El exponente $\frac{p-1}{2}$ es par si y solo si $p \equiv 1 \pmod 4$.

Por ejemplo, módulo $13$, $5^2=25 \equiv -1$, y módulo $11$ el $-1 \equiv 10$ no está entre los residuos de la figura. Esta es la pieza aritmética del teorema de Fermat. Si $p \equiv 1 \pmod 4$, hay un $x$ con $x^2 \equiv -1$, es decir, $p$ divide a $x^2+1=(x+i)(x-i)$. Pero en $\mathbb{Z}[i]$, $p$ no divide a $x+i$: si $x+i=p(a+bi)$, comparando las partes imaginarias, $1=pb$, imposible. Del mismo modo no divide a $x-i$. Así, $p$ divide a un producto sin dividir a ninguno de los factores, y por eso no es primo en $\mathbb{Z}[i]$.

## Ejercicios

>[!ejercicio] Ejercicio
> Usa el criterio de Euler para decidir si $3$ es residuo cuadrático módulo $13$.
>>[!demostracion]- Solución
>> Hay que calcular $3^6 \bmod 13$. $3^3=27 \equiv 1$, así que $3^6 \equiv 1$, y $3$ es residuo. En efecto, $4^2=16 \equiv 3$.

>[!ejercicio] Ejercicio
> Demuestra que el producto de todos los residuos cuadráticos módulo $p$ es $\equiv (-1)^{(p+1)/2} \pmod p$.
>>[!demostracion]- Solución
>> Con un generador $g$, los residuos son $g^0,g^2,\dots,g^{p-3}$, y su producto es $g^{2(0+1+\cdots+\frac{p-3}{2})}=g^{\frac{p-1}{2}·\frac{p-3}{2}}$. Como $g^{(p-1)/2}=-1$, esto es $(-1)^{(p-3)/2}=(-1)^{(p+1)/2}$, porque $\frac{p-3}{2}$ y $\frac{p+1}{2}$ difieren en $2$.

>[!ejercicio] Ejercicio
> Demuestra que si $p \equiv 3 \pmod 4$ y $a$ es residuo, entonces $x=a^{(p+1)/4}$ cumple $x^2 \equiv a$.
>>[!demostracion]- Solución
>> $x^2=a^{(p+1)/2}=a·a^{(p-1)/2} \equiv a·1=a$, por el criterio de Euler. El exponente $\frac{p+1}{4}$ es entero porque $p \equiv 3 \pmod 4$. Es una fórmula explícita para la raíz cuadrada módulo $p$ en ese caso.
