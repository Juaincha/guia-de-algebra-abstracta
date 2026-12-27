---
description: "La factorización de 6 en Z[√-5] como producto de ideales primos, que recupera la unicidad perdida con los elementos, el teorema de Dedekind, y el grupo de clases, que mide cuánto se aleja un anillo de enteros de la factorización única."
---
En [[Unidades y factorización]] vimos que $6=2·3=(1+\sqrt{-5})(1-\sqrt{-5})$ son dos factorizaciones distintas en irreducibles de $\mathbb{Z}[\sqrt{-5}]$. En este artículo partimos los ideales $\langle 2 \rangle$, $\langle 3 \rangle$ y $\langle 1 \pm \sqrt{-5} \rangle$ en ideales primos, y vemos que las dos factorizaciones son la misma, agrupada de dos maneras. En todo el artículo, $\mathcal{O}=\mathbb{Z}[\sqrt{-5}]$, y usamos [[Ideales y norma]].

## Producto de ideales

>[!definicion] Definición
> El **producto** de dos ideales $I$ y $J$ de un anillo conmutativo es el ideal $IJ$ generado por los productos $ab$ con $a \in I$ y $b \in J$. Si $I=\langle a_1,\dots,a_k \rangle$ y $J=\langle b_1,\dots,b_l \rangle$, entonces $IJ=\langle a_ib_j \rangle$.

La segunda afirmación vale porque todo producto $ab$ es una combinación de los $a_ib_j$, y estos están en $IJ$. El producto es conmutativo y asociativo, y para ideales principales, $\langle a \rangle\langle b \rangle=\langle ab \rangle$: así, multiplicar ideales generaliza multiplicar elementos.

## Los ideales como divisores que faltan

¿Por qué factorizar ideales y no elementos? La idea se ve mirando el máximo común divisor. En $\mathbb{Z}$, por la identidad de Bézout, el ideal generado por dos números es el generado por su máximo común divisor: $\langle 4,6 \rangle=\langle 2 \rangle$. Y "estar contenido" es "ser múltiplo": $\langle 2 \rangle \supseteq \langle 6 \rangle$ porque $2 \mid 6$. Así, en $\mathbb{Z}$, el ideal $\langle a,b \rangle$ es una forma de hablar del máximo común divisor de $a$ y $b$ sin calcularlo.

En $\mathbb{Z}[\sqrt{-5}]$ pasa algo nuevo. Un divisor común de $2$ y de $1+\sqrt{-5}$ tiene una norma que divide a $N(2)=4$ y a $N(1+\sqrt{-5})=6$, así que su norma es $1$ o $2$. Como no hay elementos de norma $2$, los únicos divisores comunes son las unidades $\pm 1$: como elementos, $2$ y $1+\sqrt{-5}$ no tienen nada en común. Pero el ideal $\langle 2,1+\sqrt{-5} \rangle$ no es todo el anillo, porque tiene norma $2$, por un ejercicio de [[Ideales y norma]]. Ese ideal se comporta como un máximo común divisor que **no existe como elemento**: contiene a $\langle 2 \rangle$ y a $\langle 1+\sqrt{-5} \rangle$, así que, en el sentido de "contener es dividir", divide a ambos. Kummer llamó a estos objetos **números ideales**, y de ahí viene el nombre de ideal. Las piezas que le faltaban a la factorización de $6$ son ideales de este tipo.

## La factorización de 6

Sean

$$
P=\langle 2,\ 1+\sqrt{-5} \rangle, \qquad Q=\langle 3,\ 1+\sqrt{-5} \rangle, \qquad Q'=\langle 3,\ 1-\sqrt{-5} \rangle.
$$

>[!general] Los productos de P, Q y Q'
>>[!teorema] Teorema
>> En $\mathbb{Z}[\sqrt{-5}]$:
>> 1. $P^2=\langle 2 \rangle$.
>> 2. $QQ'=\langle 3 \rangle$.
>> 3. $PQ=\langle 1+\sqrt{-5} \rangle$ y $PQ'=\langle 1-\sqrt{-5} \rangle$.
>
>>[!demostracion] Demostración
>> Escribamos $s=\sqrt{-5}$, con $s^2=-5$.
>> 1. $P^2$ está generado por $4$, $2(1+s)$ y $(1+s)^2=-4+2s$. Todos son múltiplos de $2$, así que $P^2 \subseteq \langle 2 \rangle$. Y $2(1+s)-(-4+2s)-4=2$ está en $P^2$, así que $\langle 2 \rangle \subseteq P^2$.
>> 2. $QQ'$ está generado por $9$, $3(1-s)$, $3(1+s)$ y $(1+s)(1-s)=6$. Todos son múltiplos de $3$, y $9-6=3$ está en $QQ'$.
>> 3. $PQ$ está generado por $6$, $2(1+s)$, $3(1+s)$ y $(1+s)^2=-4+2s$. Cada uno es múltiplo de $1+s$: $6=(1+s)(1-s)$ y $-4+2s=(1+s)(1+s)$. Y $3(1+s)-2(1+s)=1+s$ está en $PQ$. El caso de $PQ'$ es igual, cambiando $s$ por $-s$, porque $P=\langle 2,1-s \rangle$: $1-s=2-(1+s)$.

Además, $P$, $Q$ y $Q'$ son primos: por un ejercicio de [[Ideales y norma]], $N(P)=2$, y del mismo modo $N(Q)=N(Q')=3$, porque $Q=\{a+bs \mid a \equiv b \pmod 3\}$ y $Q'=\{a+bs \mid a \equiv -b \pmod 3\}$. Un cociente con una cantidad prima de elementos es $\mathbb{Z}_2$ o $\mathbb{Z}_3$, que son cuerpos, así que los tres ideales son maximales, y por **todo ideal maximal es primo**, son primos. Ninguno es principal, porque no hay elementos de norma $2$ ni $3$.

Juntando todo,

$$
\langle 6 \rangle=\langle 2 \rangle\langle 3 \rangle=P^2·QQ', \qquad \langle 6 \rangle=\langle 1+\sqrt{-5} \rangle\langle 1-\sqrt{-5} \rangle=PQ·PQ'.
$$

Las dos factorizaciones de $6$ en irreducibles son dos maneras de agrupar la misma factorización en ideales primos, $\langle 6 \rangle=P^2QQ'$. Es como en los enteros, donde $60=6·10=4·15$ parecen dos factorizaciones distintas, pero ambas agrupan los mismos primos $2·2·3·5$. La diferencia es que en $\mathbb{Z}[\sqrt{-5}]$ las piezas de abajo, $P$, $Q$ y $Q'$, no son elementos del anillo sino ideales, así que no se ven si uno mira solo los elementos. Los irreducibles $2$, $3$ y $1 \pm \sqrt{-5}$ no son primos porque sus ideales no son primos: cada uno es un producto de dos ideales primos que no son principales.

![[numeros-factorizacion-de-6.svg|Un diagrama con el ideal generado por 6 arriba y abajo, y los cuatro ideales primos P, P, Q y Q prima en verde en la fila del medio; desde arriba, líneas azules pasan por los ideales de 2 y de 3, que juntan P con P y Q con Q prima; desde abajo, líneas naranjas pasan por los ideales de 1 más raíz de menos 5 y de 1 menos raíz de menos 5, que juntan P con Q y P con Q prima|460]]

*La misma factorización $\langle 6 \rangle=P^2QQ'$, en verde, agrupada de dos maneras. Por arriba, en azul, $P·P=\langle 2 \rangle$ y $Q·Q'=\langle 3 \rangle$; por abajo, en naranjo, $P·Q=\langle 1+\sqrt{-5} \rangle$ y $P·Q'=\langle 1-\sqrt{-5} \rangle$.*

## El teorema de Dedekind

Esto no es una coincidencia. Se puede demostrar que en el anillo de enteros $\mathcal{O}_K$ de **cualquier** extensión finita $K$ de $\mathbb{Q}$, todo ideal distinto de $\{0\}$ y de $\mathcal{O}_K$ se escribe como producto de ideales primos, de una única manera salvo el orden. Los anillos con esta propiedad se llaman **dominios de Dedekind**. En un dominio de Dedekind también vale lo que vimos en $\mathbb{Z}$: para ideales $I$ y $J$, se tiene $I \supseteq J$ si y solo si $J=IL$ para algún ideal $L$. Es decir, contener es dividir, y por eso los ideales primos que contienen a $\langle 6 \rangle$ son exactamente los que aparecen en su factorización: $P$, $Q$ y $Q'$. La demostración usa tres hechos, que ya vimos para los cuerpos cuadráticos en [[Ideales y norma]]: $\mathcal{O}_K$ es noetheriano, sus ideales primos distintos de cero son maximales, y es **íntegramente cerrado**, es decir, todo elemento de $K$ que es entero algebraico ya está en $\mathcal{O}_K$, que es cierto por la definición de $\mathcal{O}_K$.

## El grupo de clases

>[!definicion] Definición
> Dos ideales $I,J \neq \{0\}$ de $\mathcal{O}_K$ son **equivalentes** si existen $\alpha,\beta \in \mathcal{O}_K$ distintos de $0$ con $\alpha I=\beta J$. Las clases de equivalencia se llaman **clases de ideales**.

Todos los ideales principales están en una misma clase, porque $\beta\langle \alpha \rangle=\alpha\langle \beta \rangle$. El producto de ideales induce una operación en las clases que las convierte en un grupo abeliano finito, como vemos para los cuerpos cuadráticos en [[El número de clases es finito]], el **grupo de clases**, cuyo neutro es la clase de los ideales principales. Su orden es el **número de clases** $h_K$, y $h_K=1$ si y solo si todos los ideales son principales, lo que en un dominio de Dedekind equivale a que haya factorización única de elementos.

Para $\mathbb{Q}(\sqrt{-5})$, el número de clases es $2$: hay una clase de ideales principales y otra de ideales no principales, como $P$. El cálculo $P^2=\langle 2 \rangle$ muestra que la clase de $P$ tiene orden $2$ en el grupo. Para $\mathbb{Q}(i)$ y $\mathbb{Q}(\sqrt{-3})$, el número de clases es $1$, porque sus anillos de enteros son euclidianos, como se ve para $\mathbb{Z}[i]$ en [[Dominios euclidianos]]. Gauss conjeturó, y en el siglo XX se demostró, que los únicos $d<0$ con $h=1$ son $d=-1,-2,-3,-7,-11,-19,-43,-67,-163$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $Q=\{a+b\sqrt{-5} \mid a \equiv b \pmod 3\}$.
>>[!demostracion]- Solución
>> El conjunto de la derecha contiene a $3$ y a $1+\sqrt{-5}$, y es un ideal: es un subgrupo, y multiplicar $a+b\sqrt{-5}$ por $\sqrt{-5}$ da $-5b+a\sqrt{-5}$, con $-5b \equiv b \equiv a \pmod 3$. Luego contiene a $Q$. Al revés, si $a \equiv b \pmod 3$, entonces $a+b\sqrt{-5}=b(1+\sqrt{-5})+(a-b)$ con $3 \mid a-b$, así que está en $Q$.

>[!ejercicio] Ejercicio
> Factoriza el ideal $\langle 3 \rangle$ en $\mathbb{Z}[i]$ y el ideal $\langle 5 \rangle$ en $\mathbb{Z}[i]$.
>>[!demostracion]- Solución
>> $3$ es primo en $\mathbb{Z}[i]$, así que $\langle 3 \rangle$ ya es un ideal primo. En cambio, $5=(2+i)(2-i)$ con $2 \pm i$ primos de norma $5$, así que $\langle 5 \rangle=\langle 2+i \rangle\langle 2-i \rangle$. Como $\mathbb{Z}[i]$ es un DIP, todos los ideales son principales y la factorización de ideales es la factorización de elementos.

>[!ejercicio] Ejercicio
> Usa $N(IJ)=N(I)N(J)$, que se puede demostrar en todo anillo de enteros, para verificar las normas de la factorización $\langle 6 \rangle=P^2QQ'$.
>>[!demostracion]- Solución
>> $N(\langle 6 \rangle)=|N(6)|=36$, y $N(P)^2N(Q)N(Q')=2^2·3·3=36$.
