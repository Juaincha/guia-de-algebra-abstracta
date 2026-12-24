---
description: "Las congruencias módulo n, por qué se pueden sumar y multiplicar como igualdades, cuándo un número tiene inverso módulo n, cómo resolver una congruencia lineal ax ≡ b, y el teorema chino del resto para dos módulos."
---
Para saber en qué día de la semana cae una fecha, o cuál es la última cifra de $7^{100}$, no hace falta conocer los números completos: basta conocer sus restos. Las congruencias son la manera de trabajar solo con los restos, y funcionan casi igual que las igualdades: se pueden sumar y multiplicar. En este artículo vemos las reglas de ese cálculo, que es la base de los grupos $\mathbb{Z}_n$ de [[Grupo aditivo de enteros mod n]]. Usamos la [[Divisibilidad y división con resto]] y el [[Máximo común divisor]].

## La definición

>[!definicion] Definición
> Sea $n \in \mathbb{N}$. Dos enteros $a$ y $b$ son **congruentes módulo $n$**, y escribimos $a \equiv b \pmod n$, si $n \mid a-b$.

Por ejemplo, $17 \equiv 2 \pmod 5$, porque $17-2=15$, y $-3 \equiv 4 \pmod 7$, porque $-3-4=-7$. La congruencia es una relación de equivalencia, como vimos en [[Relaciones de equivalencia]], y se lee mejor con los restos:

>[!general] Congruencia y resto
>>[!teorema] Teorema
>> $a \equiv b \pmod n$ si y solo si $a$ y $b$ tienen el mismo resto al dividirlos por $n$. En particular, todo entero es congruente con exactamente uno de $0,1,\dots,n-1$.
>
>>[!demostracion] Demostración
>> Sean $a=nq+r$ y $b=nq'+r'$ con $0 \leq r,r'<n$. Entonces $a-b=n(q-q')+(r-r')$, así que $n \mid a-b$ si y solo si $n \mid r-r'$. Como $-n<r-r'<n$, eso pasa si y solo si $r=r'$.

## Las reglas del cálculo

>[!general] Las congruencias se suman y se multiplican
>>[!teorema] Teorema
>> Si $a \equiv a' \pmod n$ y $b \equiv b' \pmod n$, entonces
>> $$
>> a+b \equiv a'+b' \pmod n \quad\text{y}\quad ab \equiv a'b' \pmod n.
>> $$
>> En particular, $a^k \equiv a'^k \pmod n$ para todo $k \in \mathbb{N}$.
>
>>[!demostracion] Demostración
>> $(a+b)-(a'+b')=(a-a')+(b-b')$ es suma de dos múltiplos de $n$. Para el producto, $ab-a'b'=a(b-b')+b'(a-a')$, que también lo es. La parte de las potencias sale multiplicando $k$ veces.

Esto permite reemplazar un número por cualquier otro congruente, en cualquier momento de una cuenta. Así se hacen cálculos que serían imposibles con los números completos.

**Ejemplos.**
- **El resto de $3^{100}$ módulo $7$.** Como $3^3=27 \equiv -1 \pmod 7$, se tiene $3^6 \equiv 1$. Luego $3^{100}=(3^6)^{16}·3^4 \equiv 1·81 \equiv 4 \pmod 7$.
- **La última cifra de $7^{100}$.** La última cifra es el resto módulo $10$. Como $7^2=49 \equiv -1 \pmod{10}$, $7^4 \equiv 1$, y $7^{100}=(7^4)^{25} \equiv 1$. La última cifra es $1$.
- **La regla del $9$.** Como $10 \equiv 1 \pmod 9$, también $10^k \equiv 1$, así que un número $a_k10^k+\cdots+a_110+a_0$ es congruente módulo $9$ con la suma de sus cifras $a_k+\cdots+a_1+a_0$. Por eso un número es múltiplo de $9$ si y solo si la suma de sus cifras lo es.

Lo que no se puede hacer siempre es **cancelar**. $2·3 \equiv 2·0 \pmod 6$, pero $3 \not\equiv 0 \pmod 6$. El problema es que $2$ y $6$ no son coprimos, como vemos ahora.

## Inversos módulo n

>[!general] Inversos módulo n
>>[!teorema] Teorema
>> Existe $x$ con $ax \equiv 1 \pmod n$ si y solo si $\mathrm{mcd}(a,n)=1$. En ese caso, se puede cancelar $a$: si $ab \equiv ac \pmod n$, entonces $b \equiv c \pmod n$.
>
>>[!demostracion] Demostración
>> Si $\mathrm{mcd}(a,n)=1$, por la **identidad de Bézout** hay $x,y$ con $ax+ny=1$, y entonces $ax \equiv 1 \pmod n$. Al revés, si $ax=1+nk$, todo divisor común de $a$ y $n$ divide a $ax-nk=1$, así que $\mathrm{mcd}(a,n)=1$. Para cancelar, se multiplican los dos lados de $ab \equiv ac$ por $x$: $b \equiv xab \equiv xac \equiv c$.

El inverso se calcula con el algoritmo de Euclides hacia atrás. Por ejemplo, para invertir $7$ módulo $26$: $26=3·7+5$, $7=1·5+2$, $5=2·2+1$, y hacia atrás $1=5-2·2=5-2(7-5)=3·5-2·7=3(26-3·7)-2·7=3·26-11·7$. Así, $7·(-11) \equiv 1$, y como $-11 \equiv 15 \pmod{26}$, el inverso es $15$: efectivamente, $7·15=105=4·26+1$.

En particular, si $p$ es primo, todo $a \not\equiv 0 \pmod p$ tiene inverso módulo $p$. Eso es lo que hace de $\mathbb{Z}_p$ un cuerpo, en [[Definición de cuerpo]].

## Congruencias lineales

>[!general] Soluciones de ax ≡ b
>>[!teorema] Teorema
>> Sea $d=\mathrm{mcd}(a,n)$. La congruencia $ax \equiv b \pmod n$ tiene solución si y solo si $d \mid b$. En ese caso tiene exactamente $d$ soluciones entre $0,1,\dots,n-1$.
>
>>[!demostracion] Demostración
>> Si $ax=b+nk$, entonces $b=ax-nk$ es múltiplo de $d$. Al revés, si $d \mid b$, la congruencia equivale a $\frac{a}{d}x \equiv \frac{b}{d} \pmod{\frac{n}{d}}$, porque $n \mid ax-b$ si y solo si $\frac{n}{d} \mid \frac{a}{d}x-\frac{b}{d}$. Como $\frac{a}{d}$ y $\frac{n}{d}$ son coprimos, por **inversos módulo $n$** la nueva congruencia tiene una única solución $x_0$ entre $0$ y $\frac{n}{d}-1$, y sus soluciones son los $x_0+t\frac{n}{d}$. Entre $0$ y $n-1$ están los de $t=0,1,\dots,d-1$.

**Ejemplo.** $6x \equiv 4 \pmod{10}$. Como $\mathrm{mcd}(6,10)=2$ divide a $4$, hay dos soluciones. Dividiendo por $2$, $3x \equiv 2 \pmod 5$, y como el inverso de $3$ módulo $5$ es $2$, $x \equiv 4 \pmod 5$. Las soluciones módulo $10$ son $4$ y $9$: $6·4=24 \equiv 4$ y $6·9=54 \equiv 4$. En cambio, $6x \equiv 3 \pmod{10}$ no tiene solución, porque $2 \nmid 3$.

## Dos congruencias a la vez

>[!general] Teorema chino del resto para dos módulos
>>[!teorema] Teorema
>> Si $m$ y $n$ son coprimos, el sistema $x \equiv a \pmod m$, $x \equiv b \pmod n$ tiene solución, y dos soluciones son congruentes módulo $mn$.
>
>>[!demostracion] Demostración
>> Por la **identidad de Bézout**, $mu+nv=1$. Sea $x=a\,nv+b\,mu$. Módulo $m$, $nv=1-mu \equiv 1$, así que $x \equiv a$. Módulo $n$, $mu \equiv 1$, así que $x \equiv b$. Si $x$ y $x'$ son soluciones, $m$ y $n$ dividen a $x-x'$, y como son coprimos, por el **lema de Euclides** $mn \mid x-x'$.

Por ejemplo, para $x \equiv 2 \pmod 3$ y $x \equiv 3 \pmod 5$: de $3·2+5·(-1)=1$, $x=2·5·(-1)+3·3·2=8$, y efectivamente $8$ deja resto $2$ al dividirlo por $3$ y resto $3$ al dividirlo por $5$. Todas las soluciones son los $8+15t$. La versión general, con cualquier cantidad de módulos y en cualquier anillo, está en [[Teorema chino del resto]].

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula el resto de $2^{50}$ al dividirlo por $11$.
>>[!demostracion]- Solución
>> $2^5=32 \equiv -1 \pmod{11}$, así que $2^{10} \equiv 1$ y $2^{50}=(2^{10})^5 \equiv 1$. El resto es $1$.

>[!ejercicio] Ejercicio
> Encuentra el inverso de $5$ módulo $17$, y resuelve $5x \equiv 3 \pmod{17}$.
>>[!demostracion]- Solución
>> $5·7=35=2·17+1$, así que el inverso es $7$. Multiplicando por $7$, $x \equiv 21 \equiv 4 \pmod{17}$. Efectivamente, $5·4=20 \equiv 3$.

>[!ejercicio] Ejercicio
> Demuestra que un número es múltiplo de $11$ si y solo si la suma alternada de sus cifras, $a_0-a_1+a_2-\cdots$, lo es.
>>[!demostracion]- Solución
>> Como $10 \equiv -1 \pmod{11}$, $10^k \equiv (-1)^k$, así que $a_k10^k+\cdots+a_110+a_0 \equiv a_0-a_1+a_2-\cdots \pmod{11}$.

>[!ejercicio] Ejercicio
> Encuentra todos los $x$ con $x \equiv 1 \pmod 4$ y $x \equiv 2 \pmod 9$.
>>[!demostracion]- Solución
>> Los números $\equiv 2 \pmod 9$ son $2,11,20,29,\dots$, y el primero que es $\equiv 1 \pmod 4$ es $29$. Por el **teorema chino del resto para dos módulos**, las soluciones son los $29+36t$.
