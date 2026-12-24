---
description: "El módulo Hom(M,N) de los homomorfismos entre dos módulos, los funtores Hom(M,-) y Hom(-,N), y la demostración de que conservan la exactitud a la izquierda pero no a la derecha, con el ejemplo de Z_2 y la sucesión de los números pares."
---
Una forma de estudiar un módulo $N$ es mirar todos los homomorfismos que llegan a él desde un módulo fijo $M$. Esos homomorfismos forman a su vez un módulo, $\mathrm{Hom}_R(M,N)$. La pregunta de este artículo es qué pasa con una sucesión exacta cuando se reemplaza cada módulo por sus homomorfismos: la respuesta es que la exactitud se conserva solo en parte, y esa falla es el punto de partida de toda el álgebra homológica.

## El módulo de homomorfismos

>[!definicion] Definición
> Sean $M$ y $N$ dos $R$-módulos. $\mathrm{Hom}_R(M,N)$ es el conjunto de los homomorfismos $M \to N$, con la suma $(\varphi+\psi)(m)=\varphi(m)+\psi(m)$ y los escalares $(r\varphi)(m)=r\varphi(m)$.

La suma de dos homomorfismos es un homomorfismo, y $r\varphi$ también, porque $(r\varphi)(sm)=r\varphi(sm)=rs\varphi(m)=s(r\varphi(m))$. En esta cuenta se usa que $R$ es conmutativo, $rs=sr$. Los axiomas de módulo se cumplen punto a punto, porque se cumplen en $N$.

Algunos ejemplos con $R=\mathbb{Z}$, donde los módulos son los grupos abelianos:
- **$\mathrm{Hom}(\mathbb{Z},N) \cong N$.** Un homomorfismo $\varphi: \mathbb{Z} \to N$ queda determinado por $\varphi(1)$, porque $\varphi(k)=k\varphi(1)$, y cualquier valor de $\varphi(1)$ sirve. La función $\varphi \mapsto \varphi(1)$ es un isomorfismo.
- **$\mathrm{Hom}(\mathbb{Z}_n,N) \cong \{x \in N \mid nx=0\}$.** Un homomorfismo $\varphi: \mathbb{Z}_n \to N$ también queda determinado por $x=\varphi(1)$, pero ahora $nx=\varphi(n·1)=\varphi(0)=0$. Al revés, si $nx=0$, la función $k \mapsto kx$ está bien definida en $\mathbb{Z}_n$, porque si $k \equiv k' \pmod n$, $kx-k'x$ es un múltiplo de $nx=0$.
- **$\mathrm{Hom}(\mathbb{Z}_2,\mathbb{Z})=0$.** Por el ejemplo anterior, corresponde a los enteros $x$ con $2x=0$, y el único es $0$.

## Dos funtores

Fijemos un módulo $M$. Un homomorfismo $h: N \to N'$ produce una función
$$
h_*: \mathrm{Hom}(M,N) \to \mathrm{Hom}(M,N'), \qquad h_*(\varphi)=h \circ \varphi,
$$
que compone con $h$ por la izquierda. Es un homomorfismo de módulos, porque $h \circ (\varphi+\psi)=h \circ \varphi+h \circ \psi$, ya que $h$ respeta la suma, y lo mismo con los escalares. Además cumple $(h \circ k)_*=h_* \circ k_*$, porque las dos mandan $\varphi$ en $h \circ k \circ \varphi$, y $(\mathrm{id})_*=\mathrm{id}$. En el lenguaje de [[Funtores]], $\mathrm{Hom}(M,-)$ es un funtor de los $R$-módulos en los $R$-módulos.

Del mismo modo, fijando el segundo módulo $N$, un homomorfismo $h: M' \to M$ produce $h^*: \mathrm{Hom}(M,N) \to \mathrm{Hom}(M',N)$, $h^*(\varphi)=\varphi \circ h$, que compone por la derecha. Ahora la flecha se da vuelta: $h$ va de $M'$ a $M$, y $h^*$ va del Hom de $M$ al Hom de $M'$. Se dice que $\mathrm{Hom}(-,N)$ es un funtor **contravariante**.

## Exactitud a la izquierda

Lo ideal sería que $\mathrm{Hom}(M,-)$ llevara sucesiones exactas en sucesiones exactas. Un funtor que lleva toda sucesión exacta corta $0 \to A \to B \to C \to 0$ en una sucesión exacta corta se llama **exacto**. Veremos que $\mathrm{Hom}(M,-)$ cumple solo una parte: la sucesión que produce es exacta en los tres primeros lugares, pero la última flecha puede no ser sobreyectiva. Un funtor así se llama **exacto a la izquierda**, porque se conserva el lado izquierdo de la sucesión, el $0 \to$. Cuando se conserva el lado derecho, el $\to 0$, se dice **exacto a la derecha**.

>[!general] Hom(M,-) es exacto a la izquierda
>>[!teorema] Teorema
>> Si $0 \to A \xrightarrow{f} B \xrightarrow{g} C$ es exacta, entonces
>> $$
>> 0 \to \mathrm{Hom}(M,A) \xrightarrow{f_*} \mathrm{Hom}(M,B) \xrightarrow{g_*} \mathrm{Hom}(M,C)
>> $$
>> es exacta.
>
>>[!demostracion] Demostración
>> **$f_*$ es inyectivo.** Si $f \circ \varphi=0$, entonces $f(\varphi(m))=0$ para todo $m$, y como $f$ es inyectivo, $\varphi(m)=0$. Luego $\varphi=0$.
>>
>> **$\mathrm{Im}\,f_* \subseteq \ker g_*$.** $g_*(f_*(\varphi))=g \circ f \circ \varphi=0$, porque $g \circ f=0$.
>>
>> **$\ker g_* \subseteq \mathrm{Im}\,f_*$.** Sea $\psi: M \to B$ con $g \circ \psi=0$. Para cada $m$, $\psi(m) \in \ker g=\mathrm{Im}\,f$, así que existe un único $a \in A$ con $f(a)=\psi(m)$, único porque $f$ es inyectivo. Sea $\varphi(m)$ ese $a$. Es un homomorfismo: $f(\varphi(m)+\varphi(m'))=\psi(m)+\psi(m')=\psi(m+m')$, así que $\varphi(m+m')=\varphi(m)+\varphi(m')$ por la unicidad, y lo mismo con los escalares. Y $f \circ \varphi=\psi$, es decir, $\psi=f_*(\varphi)$.

## No es exacto a la derecha

Aunque la sucesión original termine en $\to 0$, es decir, aunque $g$ sea sobreyectivo, $g_*$ no tiene por qué serlo. Tomemos $M=\mathbb{Z}_2$ y la sucesión exacta corta $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \xrightarrow{g} \mathbb{Z}_2 \to 0$. Aplicando $\mathrm{Hom}(\mathbb{Z}_2,-)$ y usando los ejemplos de arriba, queda
$$
0 \to 0 \to 0 \xrightarrow{\ g_*\ } \mathrm{Hom}(\mathbb{Z}_2,\mathbb{Z}_2) \cong \mathbb{Z}_2.
$$
La última flecha no es sobreyectiva: la identidad $\mathbb{Z}_2 \to \mathbb{Z}_2$ no es $g \circ \psi$ para ningún $\psi: \mathbb{Z}_2 \to \mathbb{Z}$, porque el único $\psi$ es $0$. Dicho con palabras: la identidad de $\mathbb{Z}_2$ no se puede **levantar** a $\mathbb{Z}$ a través de la reducción módulo $2$.

Lo que falla es lo mismo que en [[Sucesiones exactas que se parten]]. Si la sucesión se parte, con una sección $s$, entonces todo $\varphi: M \to C$ se levanta como $s \circ \varphi$, y $g_*$ es sobreyectivo. El ejemplo muestra que sin sección puede no haber levantamiento. Los módulos $M$ para los que siempre se puede levantar son los [[Módulos proyectivos]].

## El funtor contravariante

>[!general] Hom(-,N) es exacto a la izquierda
>>[!teorema] Teorema
>> Si $A \xrightarrow{f} B \xrightarrow{g} C \to 0$ es exacta, entonces
>> $$
>> 0 \to \mathrm{Hom}(C,N) \xrightarrow{g^*} \mathrm{Hom}(B,N) \xrightarrow{f^*} \mathrm{Hom}(A,N)
>> $$
>> es exacta.
>
>>[!demostracion] Demostración
>> **$g^*$ es inyectivo.** Si $\varphi \circ g=0$, como $g$ es sobreyectivo, todo $c \in C$ es $g(b)$ y $\varphi(c)=\varphi(g(b))=0$.
>>
>> **$\mathrm{Im}\,g^* \subseteq \ker f^*$.** $f^*(g^*(\varphi))=\varphi \circ g \circ f=0$.
>>
>> **$\ker f^* \subseteq \mathrm{Im}\,g^*$.** Sea $\psi: B \to N$ con $\psi \circ f=0$. Entonces $\psi$ se anula en $\mathrm{Im}\,f=\ker g$. Definimos $\varphi(g(b))=\psi(b)$: está bien definido, porque si $g(b)=g(b')$, entonces $b-b' \in \ker g$ y $\psi(b)=\psi(b')$, y está definido en todo $C$ porque $g$ es sobreyectivo. Es un homomorfismo porque $\psi$ y $g$ lo son, y $\varphi \circ g=\psi$.

Tampoco es exacto a la derecha. Aplicando $\mathrm{Hom}(-,\mathbb{Z})$ a $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \to \mathbb{Z}_2 \to 0$, y usando $\mathrm{Hom}(\mathbb{Z},\mathbb{Z}) \cong \mathbb{Z}$, queda
$$
0 \to 0 \to \mathbb{Z} \xrightarrow{\ \cdot 2\ } \mathbb{Z},
$$
porque componer con la multiplicación por $2$ multiplica $\varphi(1)$ por $2$. La última flecha no es sobreyectiva: el homomorfismo identidad $\mathbb{Z} \to \mathbb{Z}$ no es $\psi \circ (\cdot 2)$ para ningún $\psi$, porque $\psi(2)=2\psi(1)$ es par y no puede valer $1$.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $\mathrm{Hom}(\mathbb{Z}_4,\mathbb{Z}_6)$.
>>[!demostracion]- Solución
>> Corresponde a los $x \in \mathbb{Z}_6$ con $4x=0$. Probando, $4·0=0$, $4·3=12=0$, y para los demás $4x \in \{4,2,4,2\}$, que no es $0$. Luego $\mathrm{Hom}(\mathbb{Z}_4,\mathbb{Z}_6) \cong \{0,3\} \cong \mathbb{Z}_2$.
>>
>> En general, $\mathrm{Hom}(\mathbb{Z}_m,\mathbb{Z}_n) \cong \mathbb{Z}_{d}$ con $d=\mathrm{mcd}(m,n)$. En efecto, $mx \equiv 0 \pmod n$ significa que $n$ divide a $mx$, y dividiendo por $d$, que $\frac{n}{d}$ divide a $\frac{m}{d}x$. Como $\frac{n}{d}$ y $\frac{m}{d}$ son coprimos, eso pasa si y solo si $\frac{n}{d}$ divide a $x$. Los múltiplos de $\frac{n}{d}$ en $\mathbb{Z}_n$ son $0,\frac{n}{d},2\frac{n}{d},\dots,(d-1)\frac{n}{d}$, que forman un grupo cíclico de orden $d$. Con $m=4$ y $n=6$ queda $d=2$ y los múltiplos de $3$, como arriba.

>[!ejercicio] Ejercicio
> Demuestra que si $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ se parte, entonces $0 \to \mathrm{Hom}(M,A) \to \mathrm{Hom}(M,B) \to \mathrm{Hom}(M,C) \to 0$ es exacta corta.
>>[!demostracion]- Solución
>> Por el teorema de exactitud a la izquierda, solo falta que $g_*$ sea sobreyectivo. Sea $s$ una sección y sea $\varphi: M \to C$. Entonces $s \circ \varphi: M \to B$ cumple $g_*(s \circ \varphi)=g \circ s \circ \varphi=\varphi$.

>[!ejercicio] Ejercicio
> Aplica $\mathrm{Hom}(\mathbb{Z}_2,-)$ a la sucesión $0 \to \mathbb{Z}_2 \to \mathbb{Z}_4 \to \mathbb{Z}_2 \to 0$ de [[Sucesiones exactas]] y comprueba que la última flecha no es sobreyectiva.
>>[!demostracion]- Solución
>> $\mathrm{Hom}(\mathbb{Z}_2,\mathbb{Z}_2) \cong \mathbb{Z}_2$ y $\mathrm{Hom}(\mathbb{Z}_2,\mathbb{Z}_4) \cong \{0,2\}$. Un homomorfismo $\mathbb{Z}_2 \to \mathbb{Z}_4$ manda $1$ en $0$ o en $2$, que al reducir módulo $2$ dan $0$. Luego $g_*$ manda todo en $0$ y no es sobreyectiva: es otra forma de ver que la sucesión no se parte.
