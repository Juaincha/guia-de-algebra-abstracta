---
description: Los enteros de Gauss, su norma y sus unidades, qué primos de Z siguen siendo primos en Z[i], el teorema de Fermat sobre los primos que son suma de dos cuadrados, y la lista completa de los primos de Gauss.
---
Los **enteros de Gauss** son los números complejos $a+bi$ con $a,b \in \mathbb{Z}$. En [[Dominios euclidianos]] vimos que $\mathbb{Z}[i]$ es euclidiano, así que, por [[Factorización única]], todo entero de Gauss se factoriza en irreducibles de manera única. En este artículo encontramos esos irreducibles. La respuesta resuelve una pregunta sobre los enteros: qué números primos se pueden escribir como suma de dos cuadrados.

## Norma y unidades

La **norma** de $z=a+bi$ es $N(z)=a^2+b^2=z·\overline{z}$, donde $\overline{z}=a-bi$ es el conjugado. Como $N(z)=|z|^2$, es multiplicativa: $N(z·w)=N(z)·N(w)$.

>[!general] Unidades de Z[i]
>>[!teorema] Teorema
>> Un entero de Gauss $u$ es una unidad si y solo si $N(u)=1$. Las unidades son $1,-1,i,-i$.
>
>>[!demostracion] Demostración
>> Si $u·v=1$, entonces $N(u)·N(v)=N(1)=1$, y como las normas son enteros no negativos, $N(u)=1$. Recíprocamente, si $N(u)=u·\overline{u}=1$, entonces $\overline{u}$ es el inverso de $u$, y está en $\mathbb{Z}[i]$. Por último, $a^2+b^2=1$ con $a,b$ enteros solo si uno de los dos es $\pm 1$ y el otro es $0$.

Así, cada entero de Gauss distinto de $0$ tiene exactamente cuatro asociados: $z$, $-z$, $iz$ y $-iz$, que en el plano son $z$ girado en $0°$, $180°$, $90°$ y $270°$.

>[!general] Norma prima
>>[!teorema] Teorema
>> Si $N(z)$ es un número primo, entonces $z$ es irreducible en $\mathbb{Z}[i]$.
>
>>[!demostracion] Demostración
>> Como $N(z) \neq 0,1$, $z$ no es $0$ ni unidad. Si $z=v·w$, entonces $N(z)=N(v)·N(w)$, y como $N(z)$ es primo, $N(v)=1$ o $N(w)=1$, es decir, $v$ o $w$ es una unidad.

Por ejemplo, $1+i$ tiene norma $2$, y $2+i$ y $2-i$ tienen norma $5$, así que son irreducibles. Como $\mathbb{Z}[i]$ es un DIP, por **en un DIP, irreducible y primo son lo mismo**, de [[Dominios de ideales principales]], los irreducibles de $\mathbb{Z}[i]$ son sus primos, y los llamamos **primos de Gauss**.

## Qué pasa con los primos de Z

Un primo de $\mathbb{Z}$ no tiene por qué seguir siendo primo en $\mathbb{Z}[i]$. Por ejemplo,

$$
2=(1+i)(1-i)=-i(1+i)^2, \qquad 5=(2+i)(2-i).
$$

En cambio, $3$ no se descompone. Todo depende del resto del primo al dividir por $4$.

>[!general] Primos congruentes con 3 módulo 4
>>[!teorema] Teorema
>> Sea $p$ un número primo con $p \equiv 3 \pmod 4$. Luego $p$ es un primo de Gauss.
>
>>[!demostracion] Demostración
>> Supongamos que $p=v·w$ con $v,w$ no unidades. Luego $N(v)·N(w)=N(p)=p^2$, con $N(v),N(w) \neq 1$, así que $N(v)=p$. Si $v=a+bi$, entonces $a^2+b^2=p$. Pero todo cuadrado deja resto $0$ o $1$ al dividir por $4$, porque $(2k)^2=4k^2$ y $(2k+1)^2=4(k^2+k)+1$. Luego $a^2+b^2$ deja resto $0$, $1$ o $2$, nunca $3$, lo cual contradice $p \equiv 3 \pmod 4$. Por lo tanto $p$ es irreducible, es decir, un primo de Gauss.

Para los primos $p \equiv 1 \pmod 4$ necesitamos un hecho sobre $\mathbb{Z}_p$.

>[!general] Una raíz de menos uno
>>[!teorema] Teorema
>> Sea $p$ un número primo con $p \equiv 1 \pmod 4$, y sea $n=\left(\frac{p-1}{2}\right)!$. Luego $n^2 \equiv -1 \pmod p$.
>
>>[!demostracion] Demostración
>> Primero veamos que $(p-1)! \equiv -1 \pmod p$, que se conoce como el **teorema de Wilson**. En el cuerpo $\mathbb{Z}_p$, cada $[a] \neq [0]$ tiene un inverso. Las únicas clases que son su propio inverso son las raíces de $x^2-[1]$, que por la **cantidad de raíces** de [[Anillos de polinomios]] son a lo más dos, y son $[1]$ y $[-1]=[p-1]$. Luego, en el producto $[1]·[2] \cdots [p-1]$, las demás clases se agrupan en pares de inversos que dan $[1]$, y queda $[1]·[p-1]=[-1]$.
>>
>> Ahora, emparejando $k$ con $p-k$ para $k=1,\dots,\frac{p-1}{2}$, y como $p-k \equiv -k$:
>>
>> $$
>> -1 \equiv (p-1)!=\prod_{k=1}^{(p-1)/2} k·(p-k) \equiv \prod_{k=1}^{(p-1)/2} (-k^2)=(-1)^{\frac{p-1}{2}}·n^2 \pmod p.
>> $$
>>
>> Como $p \equiv 1 \pmod 4$, $\frac{p-1}{2}$ es par, así que $(-1)^{\frac{p-1}{2}}=1$. Por lo tanto $n^2 \equiv -1 \pmod p$.

La idea del teorema de Wilson se ve bien con $p=7$. En $\mathbb{Z}_7$, los inversos van en pares: $2·4=8 \equiv 1$ y $3·5=15 \equiv 1$. Así, en $6!=1·2·3·4·5·6$, los pares $(2,4)$ y $(3,5)$ dan $1$ cada uno, y queda $1·6=6 \equiv -1 \pmod 7$. Efectivamente, $6!=720=103·7-1$. El segundo paso de la demostración divide los factores en dos mitades, $1,\dots,\frac{p-1}{2}$ y sus opuestos, para convertir el producto en un cuadrado.

Por ejemplo, con $p=13$, $n=6!=720=55·13+5$, y $5^2=25=2·13-1 \equiv -1 \pmod{13}$.

>[!general] Teorema de Fermat sobre sumas de dos cuadrados
>>[!teorema] Teorema
>> Sea $p$ un número primo con $p \equiv 1 \pmod 4$. Luego existen $a,b \in \mathbb{Z}$ con $p=a^2+b^2$, y $p=(a+bi)(a-bi)$ no es un primo de Gauss.
>
>>[!demostracion] Demostración
>> Por el teorema anterior, existe $n \in \mathbb{Z}$ con $p \mid n^2+1$. En $\mathbb{Z}[i]$, $n^2+1=(n+i)(n-i)$, así que $p \mid (n+i)(n-i)$. Pero $p$ no divide a $n+i$ ni a $n-i$, porque $\frac{n \pm i}{p}=\frac{n}{p} \pm \frac{1}{p}i$ no tiene parte imaginaria entera. Luego $p$ no es primo en $\mathbb{Z}[i]$, y como irreducible y primo son lo mismo, $p$ no es irreducible: $p=v·w$ con $v,w$ no unidades. Como en la demostración anterior, $N(v)·N(w)=p^2$ obliga a $N(v)=p$, y si $v=a+bi$, entonces $p=a^2+b^2=(a+bi)(a-bi)$.

Este teorema lo enunció Fermat en 1640, y la primera demostración publicada es de Euler, más de cien años después. Con los enteros de Gauss cabe en unas líneas. Por ejemplo, $13=9+4=(3+2i)(3-2i)$ y $29=25+4=(5+2i)(5-2i)$. En [[Sumas de dos cuadrados]] usamos la misma idea para ver qué enteros cualesquiera son suma de dos cuadrados, y de cuántas maneras.

## Cómo encontrar los dos cuadrados

La demostración del teorema de Fermat dice que $a+bi$ existe, pero no cómo encontrarlo. El algoritmo de Euclides de [[Dominios euclidianos]] lo calcula: $a+bi$ es un máximo común divisor de $p$ y $n+i$, donde $n$ es el número de **una raíz de menos uno**.

Veamos por qué. Sea $d$ un máximo común divisor de $p$ y $n+i$, que existe y es combinación de ambos por la **identidad de Bézout en un DIP** de [[Dominios de ideales principales]]. Como $d \mid p$, $N(d)$ divide a $N(p)=p^2$, así que $N(d)$ es $1$, $p$ o $p^2$. Si fuera $p^2$, $d$ sería asociado de $p$, y $p$ dividiría a $n+i$, lo que vimos que es falso. Si fuera $1$, $d$ sería una unidad, y existirían $r,s$ con $1=r·p+s·(n+i)$. Multiplicando por $n-i$, $n-i=r·p·(n-i)+s·(n^2+1)$, y como $p$ divide a $n^2+1$, $p$ dividiría a $n-i$, lo que también es falso. Luego $N(d)=p$, y si $d=a+bi$, entonces $p=a^2+b^2$.

**Ejemplo.** Con $p=13$ vimos que $n=5$ cumple $5^2 \equiv -1 \pmod{13}$. Dividimos $13$ por $5+i$: $\frac{13}{5+i}=\frac{13(5-i)}{26}=2{,}5-0{,}5i$, y redondeando, $q=2$, con resto $13-2(5+i)=3-2i$. Luego $\frac{5+i}{3-2i}=\frac{(5+i)(3+2i)}{13}=\frac{13+13i}{13}=1+i$, exacto. El último resto distinto de $0$ es $3-2i$, y efectivamente $13=3^2+2^2$.

## Todos los primos de Gauss

>[!general] Clasificación de los primos de Gauss
>>[!teorema] Teorema
>> Salvo asociados, los primos de Gauss son:
>> 1. $1+i$.
>> 2. $a+bi$ y $a-bi$, donde $a^2+b^2=p$ es un primo con $p \equiv 1 \pmod 4$.
>> 3. Los primos $p$ de $\mathbb{Z}$ con $p \equiv 3 \pmod 4$.
>
>>[!demostracion] Demostración
>> Los tres tipos son primos de Gauss: los dos primeros por **norma prima**, y el tercero por **primos congruentes con 3 módulo 4**. Recíprocamente, sea $\pi$ un primo de Gauss. Como $\pi \mid \pi·\overline{\pi}=N(\pi)$, y $N(\pi)>1$ es un producto de primos de $\mathbb{Z}$, por ser $\pi$ primo, $\pi$ divide a uno de ellos, digamos $p$. Luego $p=\pi·w$, y $N(\pi)·N(w)=p^2$, así que $N(\pi)=p$ o $N(\pi)=p^2$.
>> - Si $N(\pi)=p$, entonces $p=a^2+b^2$ con $\pi=a+bi$, así que $p \not\equiv 3 \pmod 4$. Si $p=2$, $\pi$ es asociado de $1+i$, porque $a^2+b^2=2$ obliga a $a,b=\pm 1$. Si $p \equiv 1 \pmod 4$, $\pi$ es del segundo tipo.
>> - Si $N(\pi)=p^2$, entonces $N(w)=1$, así que $\pi \approx p$, y $p$ es irreducible en $\mathbb{Z}[i]$. Como $2=(1+i)(1-i)$ y los $p \equiv 1 \pmod 4$ se descomponen por el **teorema de Fermat**, $p \equiv 3 \pmod 4$, y $\pi$ es del tercer tipo.

En el plano, los primos de Gauss forman un dibujo con la simetría de un cuadrado: como cada primo tiene sus cuatro asociados, girados en ángulos rectos, y también su conjugado, reflejado en el eje real.

![[anillos-primos-de-gauss.svg|Una cuadrícula de puntos entre menos 9 y 9 en cada eje, con los primos de Gauss marcados como cuadrados de colores: cuatro morados alrededor del origen, muchos azules formando un dibujo simétrico, y naranjos sobre los ejes en 3 y 7|560]]

*Los primos de Gauss $a+bi$ con $|a|,|b| \leq 9$. En morado, los cuatro asociados de $1+i$. En azul, los de norma $p \equiv 1 \pmod 4$. En naranjo, sobre los ejes, los asociados de $3$ y de $7$, los primos de $\mathbb{Z}$ que siguen siendo primos.*

## Ejercicios

>[!ejercicio] Ejercicio
> Factoriza $10$ en primos de Gauss.
>>[!demostracion]- Solución
>> En $\mathbb{Z}$, $10=2·5$. Como $2=-i(1+i)^2$ y $5=(2+i)(2-i)$, se tiene $10=-i(1+i)^2(2+i)(2-i)$. Los factores son primos de Gauss por **norma prima**, y $2+i$ y $2-i$ no son asociados, porque los asociados de $2+i$ son $2+i$, $-2-i$, $-1+2i$ y $1-2i$.

>[!ejercicio] Ejercicio
> Escribe $37$ y $41$ como sumas de dos cuadrados, y explica por qué $43$ no se puede escribir así.
>>[!demostracion]- Solución
>> $37=36+1=6^2+1^2$ y $41=25+16=5^2+4^2$, como dice el **teorema de Fermat**, porque $37 \equiv 41 \equiv 1 \pmod 4$. En cambio, $43=4·10+3 \equiv 3 \pmod 4$, y en la demostración de **primos congruentes con 3 módulo 4** vimos que una suma de dos cuadrados nunca deja resto $3$ al dividir por $4$.

>[!ejercicio] Ejercicio
> Usando la factorización única en $\mathbb{Z}[i]$, demuestra que $65$ se escribe como suma de dos cuadrados de dos maneras esencialmente distintas.
>>[!demostracion]- Solución
>> Como $65=5·13=(2+i)(2-i)(3+2i)(3-2i)$, agrupando un factor de cada par se obtienen $(2+i)(3+2i)=4+7i$ y $(2+i)(3-2i)=8-i$. Luego $65=N(4+7i)=4^2+7^2$ y $65=N(8-i)=8^2+1^2$. Son esencialmente distintas porque $4+7i$ y $8-i$ no son asociados ni conjugados de asociados.
