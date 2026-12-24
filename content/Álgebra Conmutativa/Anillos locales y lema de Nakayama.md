---
description: "Los anillos locales, que tienen un único ideal maximal, como las localizaciones en un primo, y el lema de Nakayama, que dice que un módulo finitamente generado M con mM=M es cero, con su consecuencia sobre los generadores mínimos."
---
En [[Localización]] vimos que $\mathbb{Z}_{(p)}$ tiene un único ideal maximal, $\langle p \rangle$. Los anillos con esa propiedad se llaman locales, y en ellos hay una herramienta muy útil, el lema de Nakayama, que permite trabajar con los módulos casi como con espacios vectoriales.

Todos los anillos son conmutativos.

## Anillos locales

>[!definicion] Definición
> Un anillo $R$ es **local** si tiene un único ideal maximal $\mathfrak{m}$. El cuerpo $R/\mathfrak{m}$ se llama su **cuerpo residual**.

>[!general] Caracterización de los anillos locales
>>[!teorema] Teorema
>> Un anillo $R$ con $1 \neq 0$ es local si y solo si los elementos que no son unidades forman un ideal. En ese caso, ese ideal es el ideal maximal.
>
>>[!demostracion] Demostración
>> Un elemento $a$ no es unidad si y solo si $\langle a \rangle$ es propio, y todo ideal propio está contenido en un ideal maximal. Esto último es fácil en los anillos noetherianos, por [[Anillos noetherianos]], y vale en general por **existencia de ideales maximales**, de [[Lema de Zorn]].
>>
>> Si $R$ es local con ideal maximal $\mathfrak{m}$, todo elemento que no es unidad está en algún maximal, que tiene que ser $\mathfrak{m}$. Y ningún elemento de $\mathfrak{m}$ es unidad, porque $\mathfrak{m}$ es propio. Luego los no unidades son exactamente $\mathfrak{m}$. Al revés, si los no unidades forman un ideal $I$, todo ideal propio está formado por no unidades, así que está contenido en $I$. Luego $I$ es el único ideal maximal.

>[!general] Las localizaciones en un primo son locales
>>[!teorema] Teorema
>> Sea $D$ un dominio y $P$ un ideal primo. Entonces $D_P$ es local, con ideal maximal $PD_P=\left\{\frac{a}{s} \,\middle|\, a \in P,\ s \notin P\right\}$.
>
>>[!demostracion] Demostración
>> Si $a \notin P$, entonces $\frac{a}{s}$ es una unidad de $D_P$, con inverso $\frac{s}{a}$, porque $a \notin P$. Si $a \in P$, entonces $\frac{a}{s}$ no es unidad: si $\frac{a}{s}·\frac{b}{t}=1$, entonces $ab=st$, que no está en $P$ porque $s,t \notin P$ y $P$ es primo, pero $ab \in P$. Luego los no unidades son exactamente $PD_P$. Es un ideal, porque $\frac{a}{s}-\frac{a'}{s'}=\frac{as'-a's}{ss'}$ con $as'-a's \in P$, y $\frac{b}{t}·\frac{a}{s}=\frac{ba}{ts}$ con $ba \in P$. Por la caracterización, $D_P$ es local.

Por ejemplo, el cuerpo residual de $\mathbb{Z}_{(p)}$ es $\mathbb{Z}_{(p)}/\langle p \rangle \cong \mathbb{Z}_p$, los enteros módulo $p$: cada fracción $\frac{a}{s}$ se reduce a $a·s^{-1} \bmod p$.

## El lema de Nakayama

En un espacio vectorial no pasa nada raro al multiplicar por escalares: si $V \neq 0$, nunca es cierto que todo vector sea una combinación de vectores "pequeños". En un anillo local, los elementos de $\mathfrak{m}$ hacen el papel de los escalares pequeños, y el lema de Nakayama dice que con ellos no se puede generar un módulo finitamente generado distinto de $0$.

Para un ideal $I$ y un módulo $M$, sea $IM$ el submódulo formado por las sumas finitas $\sum a_im_i$ con $a_i \in I$ y $m_i \in M$.

>[!general] Lema de Nakayama
>>[!teorema] Teorema
>> Sea $R$ un anillo local con ideal maximal $\mathfrak{m}$, y sea $M$ un $R$-módulo finitamente generado. Si $\mathfrak{m}M=M$, entonces $M=0$.
>
>>[!demostracion] Demostración
>> Por inducción sobre la cantidad $n$ de generadores. Si $n=0$, $M=0$. Sea $M=\langle m_1,\dots,m_n \rangle$ con $n \geq 1$. Como $m_n \in M=\mathfrak{m}M$, se escribe como $m_n=\sum_{i=1}^n a_im_i$ con todos los $a_i \in \mathfrak{m}$, porque los elementos de $\mathfrak{m}M$ son combinaciones de los generadores con coeficientes en $\mathfrak{m}$. Despejando,
>> $$
>> (1-a_n)m_n=a_1m_1+\cdots+a_{n-1}m_{n-1}.
>> $$
>> Como $a_n \in \mathfrak{m}$, el elemento $1-a_n$ no está en $\mathfrak{m}$, porque si no, $1=(1-a_n)+a_n \in \mathfrak{m}$. Por la caracterización de los anillos locales, $1-a_n$ es una unidad. Luego $m_n \in \langle m_1,\dots,m_{n-1} \rangle$, y $M$ está generado por $n-1$ elementos. Como $\mathfrak{m}M=M$ sigue valiendo, por inducción $M=0$.

La hipótesis de finitud es necesaria: $\mathbb{Q}$ es un $\mathbb{Z}_{(p)}$-módulo con $p\mathbb{Q}=\mathbb{Q}$, porque todo racional es $p$ por otro racional, y sin embargo $\mathbb{Q} \neq 0$.

También importa que el anillo sea local. En $\mathbb{Z}$, que no lo es, sea $M=\mathbb{Z}_3$ y sea $I=\langle 2 \rangle$, un ideal maximal. Entonces $IM=M$, porque $2·2=4 \equiv 1$ en $\mathbb{Z}_3$, así que todo elemento $m$ es $2·(2m)$, y sin embargo $M \neq 0$. La demostración falla porque $1-a_n$ no tiene por qué ser una unidad: aquí $m=1$ cumple $1=2·2·1$, y despejar daría $(1-4)·1=0$, pero $1-4=-3$ no es invertible en $\mathbb{Z}$. En un anillo local, todo lo que no está en $\mathfrak{m}$ es invertible, y ese despeje siempre se puede hacer.

## Generadores mínimos

La consecuencia más usada del lema compara un módulo con un espacio vectorial. Como $\mathfrak{m}$ anula a $M/\mathfrak{m}M$, este cociente es un espacio vectorial sobre el cuerpo residual $k=R/\mathfrak{m}$.

>[!general] Generadores y el cuerpo residual
>>[!teorema] Teorema
>> Sea $R$ local y $M$ finitamente generado. Si las clases de $x_1,\dots,x_k \in M$ generan el espacio vectorial $M/\mathfrak{m}M$ sobre $k$, entonces $x_1,\dots,x_k$ generan $M$. En particular, la cantidad mínima de generadores de $M$ es $\dim_k M/\mathfrak{m}M$.
>
>>[!demostracion] Demostración
>> Sea $N=\langle x_1,\dots,x_k \rangle$. La hipótesis dice que $M=N+\mathfrak{m}M$. Entonces el cociente $M/N$, que es finitamente generado, cumple $\mathfrak{m}(M/N)=M/N$: todo $m+N$ es $\sum a_iy_i+N$ con $a_i \in \mathfrak{m}$. Por el lema de Nakayama, $M/N=0$, es decir, $M=N$. Para la última frase: un conjunto de generadores de $M$ da uno de $M/\mathfrak{m}M$, así que tiene al menos $\dim_k$ elementos; y una base de $M/\mathfrak{m}M$ levantada a $M$ da, por lo anterior, un conjunto de generadores con exactamente $\dim_k$ elementos.

Por ejemplo, sea $M$ el ideal $\langle 6,10 \rangle$ de $\mathbb{Z}_{(2)}$, visto como módulo, con $\mathfrak{m}=\langle 2 \rangle$ y $k=\mathbb{Z}_{(2)}/\langle 2 \rangle \cong \mathbb{Z}_2$. Entonces $\mathfrak{m}M=\langle 12,20 \rangle$. En $M/\mathfrak{m}M$, la clase de $10$ es un múltiplo de la de $6$: como $\frac{5}{3} \in \mathbb{Z}_{(2)}$, se tiene $10=\frac{5}{3}·6$. Así, $M/\mathfrak{m}M$ está generado por la clase de $6$, que no es $0$, porque $6 \notin \langle 12,20 \rangle=\langle 4 \rangle$: $\frac{6}{4}=\frac{3}{2}$ no está en $\mathbb{Z}_{(2)}$. Luego $\dim_k M/\mathfrak{m}M=1$, y el teorema dice que $M$ está generado por un solo elemento, el $6$, aunque se haya dado con dos. En efecto, $10=\frac{5}{3}·6$ ya está en $\langle 6 \rangle$, y como $3$ es unidad, $M=\langle 6 \rangle=\langle 2 \rangle$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que un cuerpo es un anillo local, y que $\mathbb{Z}$ no lo es.
>>[!demostracion]- Solución
>> En un cuerpo, el único ideal maximal es $\{0\}$, porque los únicos ideales son $\{0\}$ y el cuerpo. En $\mathbb{Z}$, los ideales $\langle 2 \rangle$ y $\langle 3 \rangle$ son maximales y distintos.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Z}_{p^k}$, los enteros módulo $p^k$, es un anillo local.
>>[!demostracion]- Solución
>> Un elemento $a$ de $\mathbb{Z}_{p^k}$ es unidad si y solo si $\mathrm{mcd}(a,p^k)=1$, es decir, si $p \nmid a$. Luego los no unidades son los múltiplos de $p$, que forman el ideal $\langle p \rangle$. Por la caracterización, el anillo es local con ideal maximal $\langle p \rangle$.

>[!ejercicio] Ejercicio
> Sea $R$ local y $M$ finitamente generado. Demuestra que si $x \in M$ y $x \notin \mathfrak{m}M$, entonces $x$ forma parte de un conjunto mínimo de generadores de $M$.
>>[!demostracion]- Solución
>> La clase de $x$ en $M/\mathfrak{m}M$ no es $0$, así que se puede completar a una base $\bar{x},\bar{x}_2,\dots,\bar{x}_d$ del espacio vectorial $M/\mathfrak{m}M$. Levantando, por el teorema de los generadores mínimos, $x,x_2,\dots,x_d$ generan $M$, y son $d$, que es la cantidad mínima.
