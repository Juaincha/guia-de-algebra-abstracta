---
description: El anillo cociente de un anillo por un ideal, construido igual que el grupo cociente, la demostración de que la multiplicación está bien definida justo porque el ideal absorbe, y Z/nZ como el ejemplo central.
---
En [[Subgrupos normales y grupos cociente]] construimos el grupo $G/N$ operando clases laterales, y vimos que la operación está bien definida justo cuando $N$ es normal. Para un anillo $R$ y un ideal $I$ hacemos lo mismo, pero ahora hay que verificar dos operaciones: la suma y la multiplicación. La suma no presenta problema, y la multiplicación funciona justo porque un ideal absorbe. En todo el artículo, $R$ es un anillo conmutativo e $I \trianglelefteq R$.

## Las clases

Como $(R,+)$ es abeliano, todo subgrupo aditivo es normal, así que el grupo cociente $(R/I,+)$ ya existe. En notación aditiva, sus elementos son las clases laterales

$$
a+I=\{a+i \mid i \in I\},
$$

con la suma $(a+I)+(b+I)=(a+b)+I$, el neutro $0+I=I$ y los inversos $-(a+I)=(-a)+I$. Por el teorema de que **las clases laterales son clases de equivalencia** de [[Clases laterales y teorema de Lagrange]], escrito en notación aditiva, $a+I=b+I$ si y solo si $a-b \in I$.

## La multiplicación

>[!definicion] Definición
> El **anillo cociente** $R/I$ es el conjunto $\{a+I \mid a \in R\}$ con la suma anterior y la multiplicación $(a+I)·(b+I) \coloneqq (a·b)+I$.

>[!general] La multiplicación del cociente está bien definida
>>[!teorema] Teorema
>> Sean $a,a',b,b' \in R$ con $a+I=a'+I$ y $b+I=b'+I$. Luego $a·b+I=a'·b'+I$.
>
>>[!demostracion] Demostración
>> Como $a+I=a'+I$ y $b+I=b'+I$, existen $i,j \in I$ con $a'=a+i$ y $b'=b+j$. Luego, por la distributividad:
>>
>> $$
>> a'·b'=(a+i)·(b+j)=a·b+a·j+i·b+i·j.
>> $$
>>
>> Por la absorción, $a·j$, $i·b$ e $i·j$ están en $I$, y como $I$ es un subgrupo aditivo, su suma también. Luego $a'·b'-a·b \in I$, así que $a'·b'+I=a·b+I$.

En la demostración, la absorción se usó para tres productos de un elemento cualquiera por uno de $I$. Si $I$ fuera solo un subgrupo aditivo, sin absorber, la multiplicación no estaría bien definida. Por ejemplo, $\mathbb{Z}$ es un subgrupo aditivo de $\mathbb{Q}$ que no absorbe. Las clases $\frac{1}{2}+\mathbb{Z}$ y $\frac{3}{2}+\mathbb{Z}$ son iguales, porque $\frac{3}{2}-\frac{1}{2}=1 \in \mathbb{Z}$, pero al multiplicarlas por $\frac{1}{2}+\mathbb{Z}$ se obtendría $\frac{1}{4}+\mathbb{Z}$ con un representante y $\frac{3}{4}+\mathbb{Z}$ con el otro, que son clases distintas, porque $\frac{3}{4}-\frac{1}{4}=\frac{1}{2} \notin \mathbb{Z}$. El resultado dependería de cómo se escribe la clase, y eso no es una operación.

>[!general] El cociente es un anillo
>>[!teorema] Teorema
>> $R/I$ es un anillo conmutativo, con cero $0+I=I$ y neutro multiplicativo $1+I$.
>
>>[!demostracion] Demostración
>> Por **el cociente es un grupo** de [[Subgrupos normales y grupos cociente]], $(R/I,+)$ es un grupo, abeliano porque $(a+I)+(b+I)=(a+b)+I=(b+a)+I=(b+I)+(a+I)$. Por el teorema anterior, la multiplicación está bien definida. Cada axioma restante se obtiene del axioma correspondiente en $R$, operando representantes. Por ejemplo, la distributividad:
>>
>> $$
>> (a+I)·((b+I)+(c+I))=(a·(b+c))+I=(a·b+a·c)+I=(a+I)·(b+I)+(a+I)·(c+I).
>> $$
>>
>> Del mismo modo, $((a+I)(b+I))(c+I)=(abc)+I=(a+I)((b+I)(c+I))$, $(1+I)(a+I)=a+I$ y $(a+I)(b+I)=ab+I=ba+I=(b+I)(a+I)$. Por lo tanto $R/I$ es un anillo conmutativo.

## El ejemplo central: Z/nZ

Sea $n \geq 1$. Por lo visto en [[Subanillos e ideales]], $n\mathbb{Z}$ es un ideal de $\mathbb{Z}$, y el cociente $\mathbb{Z}/n\mathbb{Z}$ tiene como elementos las clases $a+n\mathbb{Z}$, que son exactamente las clases $[a]$ de [[Grupo aditivo de enteros mod n]]: los enteros que dejan el mismo resto que $a$ al dividir por $n$. Las operaciones del cociente son $[a]+[b]=[a+b]$ y $[a]·[b]=[a·b]$, que son las de $\mathbb{Z}_n$. Así, el anillo $\mathbb{Z}_n$ es el anillo cociente $\mathbb{Z}/n\mathbb{Z}$, igual que el grupo $\mathbb{Z}_n$ era el grupo cociente.

Esto explica, por ejemplo, la regla de los nueves: como $10-1=9 \in 9\mathbb{Z}$, en $\mathbb{Z}/9\mathbb{Z}$ se tiene $10+9\mathbb{Z}=1+9\mathbb{Z}$, y como la multiplicación está bien definida, $10^k+9\mathbb{Z}=1+9\mathbb{Z}$ para todo $k$. Luego un número $\overline{d_k \cdots d_1 d_0}=d_k·10^k+\cdots+d_0$ deja el mismo resto al dividir por $9$ que la suma de sus cifras $d_k+\cdots+d_0$.

## Más ejemplos

- **Cocientes de $\mathbb{Z}_n$.** En $\mathbb{Z}_{12}$, el ideal $I=\langle [4] \rangle=\{[0],[4],[8]\}$ tiene cociente $\mathbb{Z}_{12}/I$ con $4$ elementos. Por el **tercer teorema de isomorfía** de [[Segundo y tercer teoremas de isomorfía]], como grupo es $\mathbb{Z}_4$, y en [[Homomorfismos de anillos]] veremos que también lo es como anillo.
- **Los cocientes triviales.** $R/R$ tiene un solo elemento, así que es el anillo cero, y $R/\{0\}$ tiene una clase por cada elemento, así que es una copia de $R$.
- **Polinomios.** En $\mathbb{R}[x]$, el ideal $\langle x^2+1 \rangle$ da un cociente en el que $x^2+1$ es cero, es decir, en el que la clase de $x$ cumple $x^2=-1$. Este cociente es una copia de $\mathbb{C}$, como veremos en [[Anillos de polinomios]].

![[anillos-cociente-z12-por-4.svg|A la izquierda los doce elementos de Z12 en un círculo, coloreados en cuatro colores que se repiten cada cuatro, y a la derecha cuatro círculos con las clases 0, 1, 2 y 3 barra en esos mismos colores, con una flecha pi entre ambos|600]]

*El cociente $\mathbb{Z}_{12}/\langle [4] \rangle$. Cada color es una clase: turquesa para $\{0,4,8\}$, azul para $\{1,5,9\}$, verde para $\{2,6,10\}$ y naranja para $\{3,7,11\}$. La proyección $\pi$ manda cada elemento a su clase, y en el cociente quedan los cuatro elementos de la derecha.*

## Cómo se calcula en un cociente

En la práctica, para operar en $R/I$ se eligen representantes, se opera con ellos en $R$, y al final se cambia el resultado por un representante más simple de la misma clase, sumándole o restándole elementos de $I$. El teorema de que **la multiplicación del cociente está bien definida** garantiza que el resultado no depende de los representantes elegidos.

Veámoslo en $\mathbb{R}[x]/\langle x^2+1 \rangle$, escribiendo $\overline{f}$ para la clase de $f$. Como $x^2+1$ está en el ideal, $\overline{x^2}=\overline{x^2-(x^2+1)}=\overline{-1}$: en el cociente, $x^2$ se puede reemplazar por $-1$. Por ejemplo,
$$
\overline{2+3x}·\overline{1-x}=\overline{2+x-3x^2}=\overline{2+x-3x^2+3(x^2+1)}=\overline{5+x}.
$$
Si en vez de $2+3x$ usamos otro representante de la misma clase, como $2+3x+x(x^2+1)=x^3+4x+2$, el producto en $\mathbb{R}[x]$ es otro polinomio, $(x^3+4x+2)(1-x)=-x^4+x^3-4x^2+2x+2$. Pero al reemplazar $x^2$ por $-1$, y por lo tanto $x^3=x·x^2$ por $-x$ y $x^4=(x^2)^2$ por $1$, queda $-1-x+4+2x+2=5+x$, la misma clase. Notemos además que la cuenta es la de los números complejos: $(2+3i)(1-i)=2+i-3i^2=5+i$.

## Ejercicios

>[!ejercicio] Ejercicio
> Escribe la tabla de multiplicación de $\mathbb{Z}_{12}/\langle [4] \rangle$, usando como representantes $[0],[1],[2],[3]$.
>>[!demostracion]- Solución
>> Sea $I=\langle [4] \rangle$ y escribamos $\overline{a}$ para $[a]+I$. Como $[4] \in I$, $\overline{4}=\overline{0}$, así que los productos se reducen módulo $4$: $\overline{2}·\overline{2}=\overline{4}=\overline{0}$, $\overline{2}·\overline{3}=\overline{6}=\overline{2}$, $\overline{3}·\overline{3}=\overline{9}=\overline{1}$, y los productos con $\overline{0}$ y $\overline{1}$ son los obvios. La tabla es la de $\mathbb{Z}_4$: $\overline{a}·\overline{b}=\overline{ab \bmod 4}$.

>[!ejercicio] Ejercicio
> Demuestra que un número es divisible por $3$ si y solo si la suma de sus cifras lo es.
>>[!demostracion]- Solución
>> Como $10-1=9 \in 3\mathbb{Z}$, en $\mathbb{Z}/3\mathbb{Z}$ se tiene $10+3\mathbb{Z}=1+3\mathbb{Z}$, y por lo tanto $10^k+3\mathbb{Z}=1+3\mathbb{Z}$ para todo $k$. Luego $d_k·10^k+\cdots+d_0+3\mathbb{Z}=d_k+\cdots+d_0+3\mathbb{Z}$, es decir, el número y la suma de sus cifras dejan el mismo resto al dividir por $3$. En particular, uno es divisible por $3$ si y solo si el otro lo es.

>[!ejercicio] Ejercicio
> Sea $R=\mathbb{Z}$ e $I=2\mathbb{Z}$. Demuestra que $\mathbb{Z}/2\mathbb{Z}$ es un cuerpo con dos elementos y escribe sus tablas.
>>[!demostracion]- Solución
>> Las clases son $\overline{0}$, los pares, y $\overline{1}$, los impares. La suma dice par más par es par, par más impar es impar, e impar más impar es par: $\overline{0}+\overline{0}=\overline{0}$, $\overline{0}+\overline{1}=\overline{1}$ y $\overline{1}+\overline{1}=\overline{0}$. La multiplicación dice que solo impar por impar es impar: $\overline{1}·\overline{1}=\overline{1}$ y los demás productos son $\overline{0}$. El único elemento distinto de cero es $\overline{1}$, que es su propio inverso, así que es un cuerpo. Coincide con $\mathbb{Z}_2$, que por [[Dominios de integridad y cuerpos]] es un cuerpo porque $2$ es primo.
