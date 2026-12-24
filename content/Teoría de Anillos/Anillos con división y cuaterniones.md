---
description: "Los anillos con división, que son como los cuerpos pero sin pedir la conmutatividad, y su ejemplo principal, los cuaterniones de Hamilton, construidos con matrices complejas, con su norma, sus inversos y la ecuación x²=-1, que tiene infinitas soluciones."
---
Un cuerpo es un anillo conmutativo en el que se puede dividir por cualquier elemento distinto de $0$. Si quitamos la conmutatividad de esa definición obtenemos los anillos con división. Durante mucho tiempo no se conocía ninguno que no fuera un cuerpo, hasta que en 1843 Hamilton encontró los cuaterniones, buscando una forma de multiplicar los puntos del espacio como los números complejos multiplican los puntos del plano.

## Anillos con división

>[!definicion] Definición
> Un **anillo con división** es un anillo $D$ con $1 \neq 0$ en el que todo elemento $a \neq 0$ tiene un inverso $a^{-1}$, con $aa^{-1}=a^{-1}a=1$.

Un anillo con división conmutativo es exactamente un cuerpo, como en [[Dominios de integridad y cuerpos]]. Varias propiedades de los cuerpos siguen valiendo sin conmutatividad, con la misma demostración:
- **No hay divisores de cero.** Si $ab=0$ y $a \neq 0$, entonces $b=a^{-1}ab=a^{-1}·0=0$.
- **Los elementos distintos de $0$ forman un grupo** con la multiplicación, que escribimos $D^\times$. En general no es abeliano.

## Los cuaterniones

En [[Grupos de orden pequeño]] definimos el grupo de los cuaterniones $Q_8$ con las matrices complejas
$$
\mathbf{1}=\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix},\quad I=\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix},\quad J=\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix},\quad K=\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix},
$$
que cumplen $I^2=J^2=K^2=-\mathbf{1}$, $IJ=K$, $JK=I$, $KI=J$, y $JI=-K$, $KJ=-I$, $IK=-J$. Cada una de estas reglas es una multiplicación de matrices de $2 \times 2$; por ejemplo,
$$
IJ=\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}=\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}=K, \qquad JI=\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}=\begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix}=-K.
$$
Ahora tomamos todas sus combinaciones con coeficientes reales.

>[!definicion] Definición
> Los **cuaterniones** son el conjunto $\mathbb{H}=\{a\mathbf{1}+bI+cJ+dK \mid a,b,c,d \in \mathbb{R}\}$, con la suma y el producto de matrices.

Haciendo la cuenta, con $z=a+bi$ y $w=c+di$,
$$
a\mathbf{1}+bI+cJ+dK=\begin{pmatrix} a+bi & c+di \\ -c+di & a-bi \end{pmatrix}=\begin{pmatrix} z & w \\ -\overline{w} & \overline{z} \end{pmatrix}.
$$
Así, $\mathbb{H}$ es el conjunto de las matrices complejas de esa forma, una por cada par $z,w \in \mathbb{C}$. Lo usual es escribir los cuaterniones como $a+bi+cj+dk$, con $i$, $j$, $k$ en el papel de $I$, $J$, $K$, y multiplicarlos con las reglas de arriba.

![[no-conmutativos-ciclo-cuaterniones.svg|Tres círculos con las letras i, j y k en los vértices de un triángulo, unidos por flechas azules curvas que van de i a j, de j a k y de k a i|240]]

*El producto de dos de $i$, $j$, $k$ distintos es el tercero, con signo $+$ si se sigue el sentido de las flechas y $-$ si se va en contra.*

Por ejemplo, $(1+i)(1+j)=1+j+i+ij=1+i+j+k$, mientras que $(1+j)(1+i)=1+i+j+ji=1+i+j-k$.

>[!general] Los cuaterniones son un anillo con división
>>[!teorema] Teorema
>> $\mathbb{H}$ es un anillo con división que no es conmutativo.
>
>>[!demostracion] Demostración
>> **Es un subanillo de $M_2(\mathbb{C})$.** Contiene a $\mathbf{1}$, y la diferencia de dos matrices de la forma $\begin{pmatrix} z & w \\ -\overline{w} & \overline{z} \end{pmatrix}$ tiene la misma forma. Para el producto,
>> $$
>> \begin{pmatrix} z & w \\ -\overline{w} & \overline{z} \end{pmatrix}\begin{pmatrix} u & v \\ -\overline{v} & \overline{u} \end{pmatrix}=\begin{pmatrix} zu-w\overline{v} & zv+w\overline{u} \\ -\overline{w}u-\overline{z}\,\overline{v} & -\overline{w}v+\overline{z}\,\overline{u} \end{pmatrix},
>> $$
>> y la fila de abajo es $-\overline{zv+w\overline{u}}$ y $\overline{zu-w\overline{v}}$, así que el producto tiene la misma forma. Como un subanillo hereda la asociatividad y la distributividad, $\mathbb{H}$ es un anillo.
>>
>> **Inversos.** Sea $q=\begin{pmatrix} z & w \\ -\overline{w} & \overline{z} \end{pmatrix} \neq 0$ y sea $\overline{q}=\begin{pmatrix} \overline{z} & -w \\ \overline{w} & z \end{pmatrix}$, que también está en $\mathbb{H}$. Multiplicando,
>> $$
>> q\overline{q}=\begin{pmatrix} |z|^2+|w|^2 & 0 \\ 0 & |z|^2+|w|^2 \end{pmatrix}=(|z|^2+|w|^2)\mathbf{1},
>> $$
>> y lo mismo da $\overline{q}q$. Como $q \neq 0$, el número real $|z|^2+|w|^2$ es positivo, así que $q^{-1}=\dfrac{1}{|z|^2+|w|^2}\,\overline{q}$.
>>
>> **No es conmutativo**, porque $ij=k$ y $ji=-k$.

En la notación $q=a+bi+cj+dk$, el elemento $\overline{q}=a-bi-cj-dk$ es el **conjugado** de $q$, y el número
$$
N(q)=q\overline{q}=|z|^2+|w|^2=a^2+b^2+c^2+d^2
$$
es su **norma**. La norma es el determinante de la matriz $q$, así que, como el determinante es multiplicativo, $N(pq)=N(p)N(q)$. Escrito con coordenadas, esto dice que el producto de dos sumas de cuatro cuadrados es otra suma de cuatro cuadrados, como en los [[Enteros de Gauss]] el producto de dos sumas de dos cuadrados lo es. Con esta identidad se demuestra que todo entero positivo es suma de cuatro cuadrados, en [[Teorema de los cuatro cuadrados]].

## Un polinomio con infinitas raíces

En un cuerpo, un polinomio de grado $n$ tiene a lo más $n$ raíces, como vimos en [[Polinomios sobre un cuerpo]]. En $\mathbb{H}$ esto falla de manera espectacular.

>[!general] Las raíces cuadradas de -1
>>[!teorema] Teorema
>> Los cuaterniones $q$ con $q^2=-1$ son exactamente los $q=bi+cj+dk$ con $b^2+c^2+d^2=1$. En particular, hay infinitos.
>
>>[!demostracion] Demostración
>> Sea $q=bi+cj+dk$. Al desarrollar $q^2$, los productos cruzados se cancelan de a pares, porque $ij+ji=k-k=0$, y lo mismo con $jk+kj$ y $ki+ik$. Queda $q^2=b^2i^2+c^2j^2+d^2k^2=-(b^2+c^2+d^2)$, que es $-1$ si $b^2+c^2+d^2=1$.
>>
>> Al revés, sea $q=a+p$ con $a \in \mathbb{R}$ y $p=bi+cj+dk$. Por la cuenta anterior, $p^2=-m$ con $m=b^2+c^2+d^2$, y como $a$ es real conmuta con $p$, así que $q^2=a^2-m+2ap$. Si $q^2=-1$, comparando la parte en $i,j,k$, $2ap=0$. Si $a \neq 0$, entonces $p=0$ y $q^2=a^2 \geq 0$, que no es $-1$. Luego $a=0$ y $-m=-1$.

Las soluciones forman una esfera de radio $1$ en el espacio de coordenadas $(b,c,d)$. ¿Qué falla de la demostración para cuerpos? Allí se usa que si $p(a)=0$, entonces $p(x)=(x-a)g(x)$, y que evaluar en otro punto $c$ da $p(c)=(c-a)g(c)$. En un anillo no conmutativo, evaluar no respeta productos: $(x-a)(x-b)=x^2-(a+b)x+ab$, y en $x=c$ da $c^2-ac-bc+ab$, que no tiene por qué ser $(c-a)(c-b)=c^2-ac-cb+ab$. Por ejemplo, $x^2+1=(x-i)(x+i)$, pero en $x=j$ el lado izquierdo vale $0$ y $(j-i)(j+i)=j^2+ji-ij-i^2=-2k \neq 0$.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula el inverso de $q=1+i+j+k$ y comprueba el resultado.
>>[!demostracion]- Solución
>> $N(q)=1+1+1+1=4$ y $\overline{q}=1-i-j-k$, así que $q^{-1}=\frac{1}{4}(1-i-j-k)$. Comprobando, $q\overline{q}=N(q)=4$, porque los términos con $i$, $j$, $k$ se cancelan como en la demostración.

>[!ejercicio] Ejercicio
> Demuestra que el centro de $\mathbb{H}$ son los cuaterniones reales $a+0i+0j+0k$.
>>[!demostracion]- Solución
>> Los reales conmutan con todo. Sea $q=a+bi+cj+dk$ en el centro. Entonces $qi=iq$. Como $a$ e $i$ conmutan con $i$, esto dice que $(cj+dk)i=i(cj+dk)$, es decir, $-ck+dj=ck-dj$, así que $c=d=0$. Del mismo modo, $qj=jq$ da $b=0$.

>[!ejercicio] Ejercicio
> Demuestra que el grupo $Q_8$ está contenido en el grupo $\mathbb{H}^\times$ y que los elementos de norma $1$ forman un subgrupo de $\mathbb{H}^\times$.
>>[!demostracion]- Solución
>> Los ocho elementos $\pm1,\pm i,\pm j,\pm k$ tienen norma $1$, así que son distintos de $0$ y están en $\mathbb{H}^\times$, y el producto es el mismo. Si $N(p)=N(q)=1$, entonces $N(pq)=N(p)N(q)=1$, y $N(q^{-1})=1$ porque $N(q)N(q^{-1})=N(1)=1$. Además $N(1)=1$, así que es un subgrupo.
