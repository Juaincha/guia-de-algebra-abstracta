---
description: Qué es un anillo, un conjunto con una suma y una multiplicación que se comportan como las de los enteros, con sus ejemplos principales y sus primeras propiedades, como que 0·a=0.
---
Un grupo tiene una sola operación. Pero los objetos más familiares de las matemáticas, como los enteros, los reales o los polinomios, tienen dos: se pueden sumar y multiplicar, y las dos operaciones se relacionan por la distributividad. Un anillo es la estructura que captura esa situación. Con la suma, un anillo es un grupo abeliano, así que todo lo de [[Teoría de Grupos/index|Teoría de Grupos]] se aplica.

## Definición

>[!definicion] Definición
> Un **anillo** es un conjunto $R$ con dos operaciones binarias, una suma $+$ y una multiplicación $·$, tales que:
> 1. $(R,+)$ es un grupo abeliano. Su neutro se denota $0$ y el inverso de $a$ se denota $-a$.
> 2. La multiplicación es **asociativa**: para todo $a,b,c \in R$, $(a·b)·c=a·(b·c)$.
> 3. Hay un **neutro multiplicativo** $1 \in R$: para todo $a \in R$, $1·a=a·1=a$.
> 4. La multiplicación es **distributiva** respecto a la suma: para todo $a,b,c \in R$, $a·(b+c)=a·b+a·c$ y $(a+b)·c=a·c+b·c$.
>
> Si además $a·b=b·a$ para todo $a,b \in R$, decimos que $R$ es un **anillo conmutativo**.

Como en los grupos, muchas veces escribimos $ab$ en vez de $a·b$, y $a-b$ en vez de $a+(-b)$. Algunos libros no piden el neutro multiplicativo y llaman a lo que definimos aquí "anillo con unidad". En esta guía todos los anillos tienen $1$.

La idea detrás de la lista de axiomas es que son exactamente las reglas que usamos, casi sin darnos cuenta, al hacer cuentas con enteros. Por ejemplo, para desarrollar $(a+b)(c+d)$ aplicamos la distributividad dos veces y obtenemos $ac+ad+bc+bd$. Si un conjunto cumple los axiomas, todas las cuentas que solo usan esas reglas valen en él, sin importar qué sean sus elementos: números, clases de restos, matrices o polinomios. Notemos que la conmutatividad de la multiplicación no está en la lista. La razón es que hay ejemplos muy importantes donde falla, como las matrices, y queremos que la teoría los incluya.

## Ejemplos

- **Los enteros.** $(\mathbb{Z},+,·)$ es un anillo conmutativo. Es el ejemplo modelo: casi todo lo que se estudia de anillos generaliza alguna propiedad de $\mathbb{Z}$.
- **Los números.** $\mathbb{Q}$, $\mathbb{R}$ y $\mathbb{C}$ son anillos conmutativos con la suma y la multiplicación usuales.
- **Los enteros módulo $n$.** En [[Grupo aditivo de enteros mod n]] vimos que $(\mathbb{Z}_n,+)$ es un grupo abeliano. Ahora también multiplicamos: $[a]·[b] \coloneqq [a·b]$. Hay que verificar que el resultado no depende de los representantes elegidos. Si $[a]=[a']$ y $[b]=[b']$, entonces $a'=a+kn$ y $b'=b+ln$, y $a'b'=ab+(al+kb+kln)n$, que es $ab$ más un múltiplo de $n$, así que $[a'b']=[ab]$. Las propiedades de la multiplicación se heredan de las de $\mathbb{Z}$, y $\mathbb{Z}_n$ es un anillo conmutativo, con neutro multiplicativo $[1]$.
- **Las matrices.** El conjunto $M_2(\mathbb{R})$ de las matrices de $2 \times 2$ con entradas reales, con la suma entrada por entrada y el producto de matrices, es un anillo con neutro la matriz identidad $I=\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$. Recordemos que el producto se calcula fila por columna: $\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} e & f \\ g & h \end{pmatrix}=\begin{pmatrix} ae+bg & af+bh \\ ce+dg & cf+dh \end{pmatrix}$. Este anillo no es conmutativo: por ejemplo, $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}=\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$, mientras que en el otro orden se obtiene $\begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$.
- **Los polinomios.** El conjunto $\mathbb{R}[x]$ de los polinomios con coeficientes reales, con la suma y el producto usuales, es un anillo conmutativo. Lo estudiamos en [[Anillos de polinomios]].
- **Las funciones.** El conjunto $\mathcal{F}(\mathbb{R},\mathbb{R})$ de todas las funciones $f: \mathbb{R} \to \mathbb{R}$, con la suma y el producto punto a punto, $(f+g)(x)=f(x)+g(x)$ y $(f·g)(x)=f(x)·g(x)$, es un anillo conmutativo. Cada axioma se verifica punto a punto, porque vale en $\mathbb{R}$. El cero es la función constante $0$ y el uno es la función constante $1$, no la identidad $x \mapsto x$. En este anillo pasa algo que no pasa en $\mathbb{R}$: si $f(x)=0$ para $x \leq 0$ y $f(x)=x$ para $x>0$, y $g(x)=x$ para $x \leq 0$ y $g(x)=0$ para $x>0$, entonces ninguna de las dos es la función $0$, pero $f·g=0$, porque en cada punto alguno de los dos factores vale $0$.
- **El anillo cero.** El conjunto $\{0\}$, con $0+0=0$ y $0·0=0$, es un anillo en el que $1=0$. Es el único anillo con esa propiedad, como veremos enseguida.
- **Producto de anillos.** Si $R$ y $S$ son anillos, $R \times S$ con las operaciones componente a componente, $(r,s)+(r',s')=(r+r',s+s')$ y $(r,s)·(r',s')=(rr',ss')$, es un anillo con neutro $(1,1)$. Es la versión para anillos del [[Producto directo de grupos]].

Las tablas de $\mathbb{Z}_4$ muestran las dos operaciones a la vez. En la suma, cada fila es una permutación de $0,1,2,3$, como en todo grupo. En el producto no pasa lo mismo: la fila del $0$ es toda de ceros, y la del $2$ solo toma los valores $0$ y $2$.

![[anillos-suma-y-producto-z4.svg|Dos tablas de cuatro por cuatro: a la izquierda la suma de Z4, donde cada fila contiene 0, 1, 2 y 3 en colores distintos; a la derecha el producto de Z4, con los unos marcados en azul y el producto 2 por 2 igual a 0 marcado en rojo|520]]

*La suma y el producto de $\mathbb{Z}_4$. En azul, los productos que dan $1$; en rojo, $2·2=0$, un producto de dos elementos distintos de $0$ que da $0$.*

En cambio, $(\mathbb{N}_0,+,·)$ no es un anillo, porque no tiene inversos aditivos, y $2\mathbb{Z}$, los enteros pares, cumple todo salvo que no tiene neutro multiplicativo.

## Primeras propiedades

Como $(R,+)$ es un grupo, en un anillo valen todas las [[Propiedades básicas]] de los grupos para la suma: el $0$ y los inversos $-a$ son únicos, $-(-a)=a$, y se puede cancelar en sumas. Las propiedades nuevas son las que relacionan la suma con la multiplicación. En todo lo que sigue, $R$ es un anillo y $a,b \in R$.

>[!general] Multiplicar por cero
>>[!teorema] Teorema
>> $0·a=a·0=0$.
>
>>[!demostracion] Demostración
>> Como $0$ es el neutro de la suma, $0+0=0$. Luego, por la distributividad, $0·a=(0+0)·a=0·a+0·a$. Sumando $-(0·a)$ a ambos lados, $0=0·a$. Del mismo modo, $a·0=a·(0+0)=a·0+a·0$, y por lo tanto $a·0=0$.

Notemos que la demostración usa la distributividad. Es ella la que obliga a que multiplicar por cero dé cero, no una regla aparte.

>[!general] Reglas de los signos
>>[!teorema] Teorema
>> $(-a)·b=a·(-b)=-(a·b)$ y $(-a)·(-b)=a·b$.
>
>>[!demostracion] Demostración
>> Por la distributividad y **multiplicar por cero**, $a·b+(-a)·b=(a+(-a))·b=0·b=0$. Luego $(-a)·b$ es el inverso aditivo de $a·b$, y por la **unicidad del inverso** de [[Propiedades básicas]], que dice que un elemento de un grupo tiene un solo inverso, $(-a)·b=-(a·b)$. Del mismo modo, $a·b+a·(-b)=a·(b+(-b))=a·0=0$, así que $a·(-b)=-(a·b)$. Por último, aplicando lo anterior dos veces, $(-a)·(-b)=-(a·(-b))=-(-(a·b))=a·b$.

En particular, $(-1)·a=-a$. Así, "menos por menos es más" no es una convención, sino una consecuencia de los axiomas.

>[!general] El anillo cero
>>[!teorema] Teorema
>> Si $1=0$ en $R$, entonces $R=\{0\}$.
>
>>[!demostracion] Demostración
>> Sea $a \in R$. Por el neutro multiplicativo y **multiplicar por cero**, $a=1·a=0·a=0$. Por lo tanto todo elemento de $R$ es $0$.

Por eso, salvo en el anillo cero, $1 \neq 0$.

## Unidades

En un anillo no todo elemento tiene inverso multiplicativo: en $\mathbb{Z}$, el $2$ no tiene, porque no hay ningún entero $b$ con $2b=1$.

>[!definicion] Definición
> Un elemento $u \in R$ es una **unidad** si existe $v \in R$ con $u·v=v·u=1$. El conjunto de las unidades de $R$ se denota $R^{\times}$.

>[!general] Las unidades forman un grupo
>>[!teorema] Teorema
>> $(R^{\times},·)$ es un grupo.
>
>>[!demostracion] Demostración
>> Sean $u,u' \in R^{\times}$, con inversos $v$ y $v'$. Luego $(u·u')·(v'·v)=u·(u'·v')·v=u·1·v=u·v=1$, y del mismo modo $(v'·v)·(u·u')=1$, así que $u·u' \in R^{\times}$ y hay **clausura**. La multiplicación es **asociativa** por ser un anillo. Como $1·1=1$, $1 \in R^{\times}$ es el **neutro**. Por último, si $u \in R^{\times}$ con inverso $v$, la misma igualdad $u·v=v·u=1$ dice que $v \in R^{\times}$ con inverso $u$, así que hay **inverso**. Por lo tanto $R^{\times}$ es un grupo.

Hay que tener cuidado con el nombre: una **unidad** es cualquier elemento con inverso multiplicativo, no solo el $1$. El $1$ es una unidad, pero en general hay muchas más. Algunos libros llaman "unidad" al $1$; en esta guía lo llamamos siempre neutro multiplicativo, o simplemente uno.

Por ejemplo, $\mathbb{Z}^{\times}=\{1,-1\}$, que es isomorfo a $\mathbb{Z}_2$, y $\mathbb{R}^{\times}=\mathbb{R} \setminus \{0\}$. En $\mathbb{Z}_4$, la tabla de la figura muestra que $[1]·[1]=[1]$ y $[3]·[3]=[9]=[1]$, mientras que en las filas del $[0]$ y del $[2]$ no aparece el $[1]$, así que $\mathbb{Z}_4^{\times}=\{[1],[3]\}$. En general, en $\mathbb{Z}_n$ las unidades son las clases $[a]$ con $\mathrm{mcd}(a,n)=1$, como se ve en un ejercicio de [[Dominios de integridad y cuerpos]]. En $M_2(\mathbb{R})$, una matriz $A=\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ con $ad-bc \neq 0$ es una unidad, porque
$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}=\begin{pmatrix} ad-bc & 0 \\ 0 & ad-bc \end{pmatrix},
$$
y lo mismo en el otro orden, así que basta dividir la segunda matriz por $ad-bc$ para obtener el inverso. En cambio, $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ no es una unidad: al multiplicarla por cualquier matriz a la derecha, la segunda fila del resultado es $0$, así que nunca se obtiene $I$.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $R$ un anillo. Demuestra que $(a+b)^2=a^2+ab+ba+b^2$, donde $x^2=x·x$, y que si $R$ es conmutativo esto es $a^2+2ab+b^2$, con $2ab=ab+ab$.
>>[!demostracion]- Solución
>> Por la distributividad por la izquierda y luego por la derecha, $(a+b)·(a+b)=(a+b)·a+(a+b)·b=a·a+b·a+a·b+b·b$. Reordenando la suma, que es conmutativa, $(a+b)^2=a^2+ab+ba+b^2$. Si $R$ es conmutativo, $ba=ab$, así que $(a+b)^2=a^2+ab+ab+b^2=a^2+2ab+b^2$.

>[!ejercicio] Ejercicio
> En $M_2(\mathbb{R})$, encuentra dos matrices $A,B$ con $(A+B)^2 \neq A^2+2AB+B^2$.
>>[!demostracion]- Solución
>> Por el ejercicio anterior, $(A+B)^2=A^2+AB+BA+B^2$, así que basta que $AB \neq BA$. Con $A=\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ y $B=\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$, vimos que $AB=\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ y $BA=\begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$. Luego $(A+B)^2=A^2+AB+BA+B^2$ y $A^2+2AB+B^2$ difieren en $BA-AB=\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix} \neq 0$.

>[!ejercicio] Ejercicio
> Sea $R$ un anillo en el que $a^2=a$ para todo $a$. Demuestra que $a+a=0$ para todo $a$, y que $R$ es conmutativo.
>>[!demostracion]- Solución
>> Por la hipótesis aplicada a $a+a$ y el primer ejercicio, $a+a=(a+a)^2=a^2+a^2+a^2+a^2=a+a+a+a$. Restando $a+a$, $0=a+a$. Luego $-a=a$ para todo $a$. Ahora sean $a,b \in R$. Por la hipótesis aplicada a $a+b$, $a+b=(a+b)^2=a^2+ab+ba+b^2=a+ab+ba+b$. Restando $a+b$, $ab+ba=0$, así que $ab=-(ba)=ba$, usando que todo elemento es su propio inverso aditivo. Por lo tanto $R$ es conmutativo. Un ejemplo de estos anillos es $\mathcal{P}(X)$ con la diferencia simétrica como suma y la intersección como producto, que es otra forma de ver el [[Álgebra de Boole|álgebra de Boole]] de los subconjuntos.
