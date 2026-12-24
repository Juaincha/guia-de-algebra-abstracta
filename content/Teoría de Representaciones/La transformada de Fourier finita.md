---
description: "La transformada de Fourier de una función en Z_n, que escribe cualquier función como combinación de los caracteres del grupo: la fórmula de inversión, la convolución que se vuelve producto, y su uso para multiplicar polinomios y encontrar los valores propios de las matrices circulantes, como la del ciclo de n vértices."
---
En [[El grupo dual]] vimos que los caracteres de $\mathbb{Z}_n$ son las funciones $\chi_j(k)=\omega^{jk}$, con $\omega=e^{2\pi i/n}$, y que son ortogonales entre sí. Como hay $n$ de ellos y el espacio de funciones $f: \mathbb{Z}_n \to \mathbb{C}$ tiene dimensión $n$, forman una base. Escribir una función en esa base es la **transformada de Fourier finita**, la versión discreta de la idea de descomponer una señal en frecuencias. En este artículo vemos la fórmula, por qué se invierte, y dos usos: multiplicar polinomios y calcular valores propios.

En todo el artículo, una **función** es una función $f: \mathbb{Z}_n \to \mathbb{C}$, que se puede pensar como un vector $(f(0),\dots,f(n-1))$ de $\mathbb{C}^n$, y $\omega=e^{2\pi i/n}$.

## La transformada

>[!definicion] Definición
> La **transformada de Fourier** de $f$ es la función $\hat{f}: \mathbb{Z}_n \to \mathbb{C}$ dada por
>
> $$
> \hat{f}(j)=\sum_{k=0}^{n-1}f(k)\,\omega^{-jk}.
> $$

Con el producto interno de [[Relaciones de ortogonalidad]], $\hat{f}(j)=n\,\langle f,\chi_j \rangle$: mide cuánto se parece $f$ al carácter $\chi_j$, que es una onda que da $j$ vueltas al círculo unitario mientras $k$ recorre $\mathbb{Z}_n$.

**Ejemplo.** En $\mathbb{Z}_4$, con $\omega=i$, sea $f=(1,1,0,0)$. Entonces $\hat{f}(j)=1+i^{-j}$:

$$
\hat{f}(0)=2, \qquad \hat{f}(1)=1-i, \qquad \hat{f}(2)=0, \qquad \hat{f}(3)=1+i.
$$

## La inversión

La transformada no pierde información: de $\hat{f}$ se recupera $f$.

>[!general] Fórmula de inversión
>>[!teorema] Teorema
>> Para toda función $f$ y todo $k$,
>>
>> $$
>> f(k)=\frac{1}{n}\sum_{j=0}^{n-1}\hat{f}(j)\,\omega^{jk}.
>> $$
>
>>[!demostracion] Demostración
>> Reemplazando $\hat{f}$ y cambiando el orden de las sumas,
>>
>> $$
>> \frac{1}{n}\sum_j\sum_m f(m)\,\omega^{-jm}\omega^{jk}=\frac{1}{n}\sum_m f(m)\sum_j\omega^{j(k-m)}.
>> $$
>>
>> La suma interior es la suma de los valores del carácter $\chi_{k-m}$, que por la **ortogonalidad en un grupo abeliano** de [[El grupo dual]] es $n$ si $k-m=0$ y $0$ si no. Solo queda el término $m=k$, que da $\frac{1}{n}f(k)·n=f(k)$.

En el ejemplo, $f(0)=\frac{1}{4}\big(2+(1-i)+0+(1+i)\big)=1$, como debía ser.

La fórmula dice que toda función es una combinación de los caracteres, $f=\frac{1}{n}\sum_j\hat{f}(j)\chi_j$, y que los coeficientes son los valores de la transformada.

## La convolución

>[!definicion] Definición
> La **convolución** de $f$ y $g$ es la función $(f*g)(k)=\sum_{m \in \mathbb{Z}_n}f(m)\,g(k-m)$.

La convolución aparece al multiplicar polinomios "dando la vuelta". Si $p(x)=\sum f(k)x^k$ y $q(x)=\sum g(k)x^k$, y reducimos $p·q$ usando $x^n=1$, el coeficiente de $x^k$ es la suma de los $f(m)g(l)$ con $m+l \equiv k$ módulo $n$, que es $(f*g)(k)$. La transformada convierte esta operación complicada en una multiplicación punto a punto.

>[!general] Teorema de la convolución
>>[!teorema] Teorema
>> $\widehat{f*g}(j)=\hat{f}(j)\,\hat{g}(j)$ para todo $j$.
>
>>[!demostracion] Demostración
>> $\widehat{f*g}(j)=\sum_k\sum_m f(m)\,g(k-m)\,\omega^{-jk}$. Escribiendo $\omega^{-jk}=\omega^{-jm}\omega^{-j(k-m)}$ y cambiando la variable $k$ por $l=k-m$, que recorre $\mathbb{Z}_n$ cuando $k$ lo hace,
>>
>> $$
>> \widehat{f*g}(j)=\sum_m f(m)\,\omega^{-jm}\sum_l g(l)\,\omega^{-jl}=\hat{f}(j)\,\hat{g}(j).
>> $$

**Ejemplo.** En $\mathbb{Z}_4$, la función $f=(1,1,0,0)$ del ejemplo anterior corresponde al polinomio $1+x$. Su cuadrado es $(1+x)^2=1+2x+x^2$, así que $f*f=(1,2,1,0)$. Por el teorema, $\widehat{f*f}=\hat{f}^2$, que vale
$$
2^2=4, \qquad (1-i)^2=-2i, \qquad 0^2=0, \qquad (1+i)^2=2i,
$$
y la inversión, con $\omega=i$, devuelve los coeficientes:
$$
\tfrac{1}{4}\big(4-2i+0+2i\big)=1, \qquad \tfrac{1}{4}\big(4+(-2i)i+0+(2i)(-i)\big)=\tfrac{1}{4}(4+2+2)=2,
$$
y del mismo modo salen $1$ y $0$ para $x^2$ y $x^3$.

Como $1+2x+x^2$ tiene grado $2<4$, al reducir con $x^4=1$ no hubo nada que "dar vuelta", y la convolución dio el producto verdadero. Si el grado llega a $n$ o más, los coeficientes se mezclan: en $\mathbb{Z}_4$, $(1+x)^4=1+4x+6x^2+4x^3+x^4$ se reduce a $2+4x+6x^2+4x^3$. Por eso, para multiplicar de verdad dos polinomios de grados $a$ y $b$, se elige $n>a+b$ y se completan sus coeficientes con ceros.

Así, para multiplicar dos polinomios se pueden transformar sus coeficientes, multiplicar punto a punto y volver con la inversión. Calculada directamente, una transformada cuesta unas $n^2$ multiplicaciones, como la convolución. Pero hay un algoritmo, la **transformada rápida de Fourier**, que la calcula con unas $n\log n$, partiendo $\mathbb{Z}_n$ en mitades cuando $n$ es una potencia de $2$. Por eso los computadores multiplican números enormes con este método.

## Matrices circulantes

Una matriz de $n \times n$ es **circulante** si cada fila es la anterior desplazada un lugar a la derecha:

$$
C=\begin{pmatrix} c_0 & c_{n-1} & \cdots & c_1 \\ c_1 & c_0 & \cdots & c_2 \\ \vdots & & \ddots & \vdots \\ c_{n-1} & c_{n-2} & \cdots & c_0 \end{pmatrix},
$$

es decir, la entrada $(k,m)$ es $c_{k-m}$, con índices en $\mathbb{Z}_n$. Entonces $(Cv)(k)=\sum_m c_{k-m}v(m)=(c*v)(k)$: multiplicar por $C$ es hacer convolución con $c$.

>[!general] Valores propios de una circulante
>>[!teorema] Teorema
>> Cada carácter $\chi_j$, visto como vector, es un vector propio de $C$ con valor propio $\hat{c}(j)$. En particular, los valores propios de $C$ son $\hat{c}(0),\dots,\hat{c}(n-1)$.
>
>>[!demostracion] Demostración
>> $(C\chi_j)(k)=\sum_m c_{k-m}\,\omega^{jm}$. Con $t=k-m$, esto es $\sum_t c_t\,\omega^{j(k-t)}=\omega^{jk}\sum_t c_t\,\omega^{-jt}=\hat{c}(j)\,\chi_j(k)$. Los $n$ caracteres son linealmente independientes, porque son ortogonales, así que estos son todos los valores propios.

**El ciclo de $n$ vértices.** La matriz de adyacencia del ciclo, con un $1$ en la posición $(k,m)$ si los vértices $k$ y $m$ son vecinos, es circulante con $c_1=c_{n-1}=1$ y los demás $0$. Sus valores propios son

$$
\hat{c}(j)=\omega^{-j}+\omega^{j}=2\cos\frac{2\pi j}{n}, \qquad j=0,1,\dots,n-1.
$$

![[representaciones-ciclo-6.svg|A la izquierda, un hexágono con seis vértices numerados de 0 a 5, unidos por aristas en ciclo. A la derecha, una recta numérica de menos 2 a 2 con los seis valores propios marcados: 2 una vez, 1 dos veces, menos 1 dos veces y menos 2 una vez, cada uno como el doble del coseno de un ángulo del círculo|560]]

*El ciclo de $6$ vértices y los valores propios de su matriz de adyacencia, $2\cos\frac{2\pi j}{6}$ para $j=0,\dots,5$: $2$, $1$, $-1$, $-2$, $-1$ y $1$.*

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula la transformada de la función $\delta$, que vale $1$ en $0$ y $0$ en el resto, y la de la función constante $1$.
>>[!demostracion]- Solución
>> $\hat{\delta}(j)=\delta(0)\,\omega^0=1$ para todo $j$. Para la constante, $\hat{1}(j)=\sum_k\omega^{-jk}$, que por la ortogonalidad es $n$ si $j=0$ y $0$ si no. Es decir, $\hat{1}=n\,\delta$: una función concentrada en un punto tiene todas las frecuencias por igual, y una constante tiene una sola frecuencia.

>[!ejercicio] Ejercicio
> Encuentra los valores propios de $\begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$.
>>[!demostracion]- Solución
>> Es circulante con $c=(2,1,1)$. Con $\omega=e^{2\pi i/3}$, $\hat{c}(0)=4$ y $\hat{c}(j)=2+\omega^{-j}+\omega^{-2j}=2-1=1$ para $j=1,2$, porque $1+\omega+\omega^2=0$. Los valores propios son $4$, $1$ y $1$.

>[!ejercicio] Ejercicio
> Demuestra la **identidad de Parseval**: $\sum_k|f(k)|^2=\frac{1}{n}\sum_j|\hat{f}(j)|^2$.
>>[!demostracion]- Solución
>> $\sum_j|\hat{f}(j)|^2=\sum_j\sum_k\sum_m f(k)\overline{f(m)}\,\omega^{-jk}\omega^{jm}=\sum_{k,m}f(k)\overline{f(m)}\sum_j\omega^{j(m-k)}$. La suma interior es $n$ si $k=m$ y $0$ si no, así que queda $n\sum_k|f(k)|^2$.
