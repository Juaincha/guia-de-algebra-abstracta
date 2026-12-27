---
description: "El teorema de los ceros de Hilbert, o Nullstellensatz: los ideales maximales de C[x_1, ..., x_n] son los de los puntos, todo sistema de ecuaciones sin solución tiene una prueba algebraica de ello, y el ideal de los polinomios que se anulan en V(J) es el radical de J."
---
Un sistema de ecuaciones polinomiales con coeficientes complejos o tiene una solución, o tiene una razón algebraica para no tenerla: se puede combinar sus ecuaciones para obtener $1=0$. Ese es el teorema de los ceros de Hilbert, en alemán _Nullstellensatz_, y es la base de la correspondencia entre el álgebra y la geometría. Es una generalización a varias variables del teorema fundamental del álgebra. En todo el artículo, $A=\mathbb{C}[x_1,\dots,x_n]$.

## Repaso

- Si $L$ es un cuerpo que contiene a $\mathbb{C}$, $L$ es un espacio vectorial sobre $\mathbb{C}$, como en [[Espacios vectoriales sobre un cuerpo]]. Un elemento $t \in L$ es **algebraico** sobre $\mathbb{C}$ si es raíz de un polinomio no nulo con coeficientes en $\mathbb{C}$, y **trascendente** si no.
- Por el **teorema fundamental del álgebra**, los polinomios irreducibles sobre $\mathbb{C}$ tienen grado $1$. Así, el polinomio mínimo de un algebraico sobre $\mathbb{C}$, de [[Elementos algebraicos y polinomio mínimo]], es $x-t$, y $t \in \mathbb{C}$.
- $\mathbb{C}$ no es numerable, como $\mathbb{R}$, por el argumento diagonal de Cantor.

## Los ideales maximales son puntos

El plan es el siguiente. Si $\mathfrak{m}$ es un ideal maximal, $A/\mathfrak{m}$ es un cuerpo que contiene a $\mathbb{C}$, y queremos ver que es $\mathbb{C}$ mismo: entonces cada $x_i$ es igual, módulo $\mathfrak{m}$, a un número $a_i$, y $\mathfrak{m}$ es el ideal del punto $(a_1,\dots,a_n)$. ¿Qué podría salir mal? Que $A/\mathfrak{m}$ fuera un cuerpo más grande, como el cuerpo de las fracciones $\frac{p(t)}{q(t)}$ en una variable $t$. Pero ese cuerpo es "demasiado grande": contiene a $\frac{1}{t-a}$ para cada uno de los infinitos no numerables $a \in \mathbb{C}$, y esas fracciones son independientes. En cambio, $A/\mathfrak{m}$ está generado por los monomios, que son numerables. El primer teorema hace exacta esta comparación de tamaños.

>[!general] Un cuerpo generado por una cantidad numerable de elementos
>>[!teorema] Teorema
>> Sea $L$ un cuerpo que contiene a $\mathbb{C}$ y que, como espacio vectorial sobre $\mathbb{C}$, está generado por una cantidad numerable de elementos. Luego $L=\mathbb{C}$.
>
>>[!demostracion] Demostración
>> _Pocos independientes._ Sean $s_1,s_2,\dots$ los generadores. Todo elemento de $L$ es combinación de una cantidad finita de ellos, así que está en algún $W_N=\langle s_1,\dots,s_N \rangle$. Por el **lema del intercambio**, de [[Espacios vectoriales sobre un cuerpo]], un conjunto linealmente independiente tiene a lo más $N$ elementos en $W_N$. Luego todo conjunto independiente de $L$ es una unión numerable de conjuntos finitos, y es numerable.
>>
>> _Ningún elemento es trascendente._ Sea $t \in L$ trascendente. Para cada $a \in \mathbb{C}$, $t-a \neq 0$, así que existe $\frac{1}{t-a} \in L$. Estos elementos son independientes: si $\sum_{i=1}^kc_i\frac{1}{t-a_i}=0$ con los $a_i$ distintos, multiplicando por $\prod_j(t-a_j)$ queda $p(t)=0$ con $p(x)=\sum_ic_i\prod_{j \neq i}(x-a_j)$. Como $t$ es trascendente, $p=0$, y evaluando en $a_i$, $c_i\prod_{j \neq i}(a_i-a_j)=0$, así que $c_i=0$. Esto da un conjunto independiente no numerable, contra la parte anterior.
>>
>> _Conclusión._ Todo $t \in L$ es algebraico sobre $\mathbb{C}$, y por lo tanto está en $\mathbb{C}$.

>[!general] Forma débil del teorema de los ceros
>>[!teorema] Teorema
>> 1. Los ideales maximales de $A$ son exactamente los $\mathfrak{m}_p=\langle x_1-a_1,\dots,x_n-a_n \rangle$, con $p=(a_1,\dots,a_n) \in \mathbb{C}^n$, y $\mathfrak{m}_p=I(\{p\})$.
>> 2. Si $J$ es un ideal propio de $A$, entonces $V(J) \neq \emptyset$.
>
>>[!demostracion] Demostración
>> _$\mathfrak{m}_p$ es maximal._ Evaluar en $p$ es un homomorfismo sobreyectivo $A \to \mathbb{C}$. Su núcleo $I(\{p\})$ contiene a $\mathfrak{m}_p$, y al revés, escribiendo cada $x_i$ como $(x_i-a_i)+a_i$ y desarrollando, todo $f$ es $f(p)$ más un elemento de $\mathfrak{m}_p$, así que si $f(p)=0$, entonces $f \in \mathfrak{m}_p$. Por el **primer teorema de isomorfía para anillos**, $A/\mathfrak{m}_p \cong \mathbb{C}$, un cuerpo, y por **ideales maximales y cuerpos**, de [[Ideales primos y maximales]], $\mathfrak{m}_p$ es maximal.
>>
>> _Todo maximal es un $\mathfrak{m}_p$._ Sea $\mathfrak{m}$ maximal y sea $L=A/\mathfrak{m}$, que es un cuerpo. La función $c \mapsto c+\mathfrak{m}$ es inyectiva en $\mathbb{C}$, porque si $c \in \mathfrak{m}$ con $c \neq 0$, $\mathfrak{m}$ contendría la unidad $c$ y sería todo $A$. Así, $L$ contiene una copia de $\mathbb{C}$, y está generado por las clases de los monomios, que son numerables. Por el teorema anterior, $L=\mathbb{C}$: cada $x_i+\mathfrak{m}$ es igual a algún $a_i+\mathfrak{m}$, es decir, $x_i-a_i \in \mathfrak{m}$. Luego $\mathfrak{m}_p \subseteq \mathfrak{m}$ con $p=(a_1,\dots,a_n)$, y como $\mathfrak{m}_p$ es maximal y $\mathfrak{m}$ es propio, $\mathfrak{m}=\mathfrak{m}_p$.
>>
>> _La parte 2._ Por **los polinomios en varias variables**, $A$ es noetheriano, y por la **existencia de ideales maximales**, de [[Anillos noetherianos]], $J \subseteq \mathfrak{m}_p$ para algún $p$. Luego todo $f \in J$ cumple $f(p)=0$, y $p \in V(J)$.

La parte 2 dice: si un sistema $f_1=\cdots=f_m=0$ no tiene soluciones en $\mathbb{C}^n$, entonces $\langle f_1,\dots,f_m \rangle=A$, es decir, existen polinomios $h_i$ con $h_1f_1+\cdots+h_mf_m=1$. Por ejemplo, $x=0$ y $x=1$ no tienen solución común, y $1·x+(-1)·(x-1)=1$. Sobre $\mathbb{R}$ esto falla: $x^2+1=0$ no tiene soluciones reales, pero $\langle x^2+1 \rangle$ no es todo $\mathbb{R}[x]$.

## La forma fuerte

La forma fuerte se deduce de la débil con un truco de una línea, debido a Rabinowitsch. Decir que $f$ se anula en todos los ceros de $J$ es decir que el sistema "$f_1=\cdots=f_m=0$ y $f \neq 0$" no tiene solución. La condición $f \neq 0$ no es una ecuación, pero se puede escribir como una: $f \neq 0$ si y solo si existe $y$ con $yf=1$. Así, el sistema $f_1=\cdots=f_m=0$, $1-yf=0$, en una variable más, no tiene solución, y la forma débil da una combinación igual a $1$. Lo que queda es quitar la $y$ de esa combinación.


>[!general] Teorema de los ceros de Hilbert
>>[!teorema] Teorema
>> Para todo ideal $J$ de $A$, $I(V(J))=\sqrt{J}$.
>
>>[!demostracion] Demostración
>> Por [[Conjuntos algebraicos]], $\sqrt{J} \subseteq I(V(J))$. Sea $f \in I(V(J))$; si $f=0$, está en $\sqrt{J}$. Si no, por la base de Hilbert, $J=\langle f_1,\dots,f_m \rangle$. Agregamos una variable $y$ y consideramos, en $\mathbb{C}[x_1,\dots,x_n,y]$, el ideal $J'=\langle f_1,\dots,f_m,\ 1-yf \rangle$.
>>
>> _$J'$ no tiene ceros._ Si $(p,b)$ anulara a todos los $f_i$, entonces $p \in V(J)$, así que $f(p)=0$, y $1-bf(p)=1 \neq 0$. Por la **forma débil del teorema de los ceros**, $J'$ es todo el anillo: $1=\sum_ig_if_i+h(1-yf)$ para algunos polinomios $g_i,h$ en $x_1,\dots,x_n,y$.
>>
>> _Quitar la $y$._ Sea $N$ el mayor grado en $y$ de los $g_i$, y escribamos $g_i=\sum_{k=0}^{N}g_{ik}y^k$ con $g_{ik} \in A$. Multiplicando por $f^N$,
>>
>> $$
>> f^N=\sum_i\Big(\sum_kg_{ik}f^{N-k}(yf)^k\Big)f_i+f^Nh(1-yf).
>> $$
>>
>> Como $(yf)^k-1$ es múltiplo de $yf-1$, cambiar cada $(yf)^k$ por $1$ cambia el lado derecho en un múltiplo de $1-yf$. Así, con $G_i=\sum_kg_{ik}f^{N-k} \in A$, el polinomio $f^N-\sum_iG_if_i$ está en $A$ y es múltiplo de $1-yf$. Pero un múltiplo $q·(1-yf)$ con $q \neq 0$ tiene grado al menos $1$ en $y$, porque el coeficiente de $y$ de mayor grado es el de $q$ por $-f$, que no es $0$. Luego $f^N-\sum_iG_if_i=0$, es decir, $f^N \in J$ y $f \in \sqrt{J}$.

Veamos el truco en el caso más pequeño. Sea $J=\langle x^2 \rangle \subseteq \mathbb{C}[x]$ y $f=x$, que se anula en $V(J)=\{0\}$. En $\mathbb{C}[x,y]$, el sistema $x^2=0$, $1-yx=0$ no tiene solución, y en efecto
$$
1=y^2·x^2+(1+yx)(1-yx),
$$
porque $(1+yx)(1-yx)=1-y^2x^2$. Aquí $g_1=y^2$, así que $N=2$. Multiplicando por $f^2=x^2$, el primer término queda $(yx)^2·x^2$, y cambiando $(yx)^2$ por $1$ queda $x^2=1·x^2$: la conclusión $f^2 \in J$, que en este caso ya se veía a simple vista. La $y$ solo sirvió para escribir "$f \neq 0$" como una ecuación, y al final se elimina.

## La correspondencia

>[!general] Ideales radicales y conjuntos algebraicos
>>[!teorema] Teorema
>> Las funciones $J \mapsto V(J)$ y $X \mapsto I(X)$ son biyecciones inversas entre los ideales radicales de $A$ y los conjuntos algebraicos de $\mathbb{C}^n$, que invierten las inclusiones. En esta correspondencia, los ideales maximales corresponden a los puntos.
>
>>[!demostracion] Demostración
>> Si $J$ es radical, por el **teorema de los ceros de Hilbert**, $I(V(J))=\sqrt{J}=J$. Si $X$ es algebraico, $V(I(X))=X$ por las **propiedades de V e I**, y $I(X)$ es radical por **el ideal de un conjunto es radical**. Las inclusiones se invierten por la parte 1 de las propiedades. Por la **forma débil del teorema de los ceros**, los maximales son los $\mathfrak{m}_p=I(\{p\})$, que corresponden a los puntos.

![[conmutativa-ideales-y-ceros.svg|Dos columnas unidas por pares de flechas, azules hacia la derecha rotuladas V y naranjas hacia la izquierda rotuladas I. A la izquierda, de arriba abajo, los ideales generados por 0, por xy, por x, por x e y, y por 1, con signos de inclusión entre ellos; a la derecha, sus conjuntos de ceros: un cuadrado relleno de turquesa, la cruz de los dos ejes, el eje vertical, el origen y el conjunto vacío, con signos de inclusión al revés|440]]

*A la izquierda, ideales radicales de $\mathbb{C}[x,y]$, cada uno contenido en el de abajo; a la derecha, sus conjuntos de ceros, dibujados solo en sus puntos reales: todo el plano, la cruz $xy=0$, la recta $x=0$, el origen y el vacío. Las flechas azules son $V$ y las naranjas son $I$: al bajar, los ideales crecen y los conjuntos se achican.*

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra polinomios $h_1,h_2$ con $h_1·(x^2+y^2-1)+h_2·(x^2+y^2-4)=1$, y explica qué dice esto de los dos círculos.
>>[!demostracion]- Solución
>> La diferencia es $(x^2+y^2-1)-(x^2+y^2-4)=3$, así que $h_1=\frac{1}{3}$ y $h_2=-\frac{1}{3}$ sirven. Esto demuestra que los círculos de radios $1$ y $2$ centrados en el origen no se cortan, ni siquiera en $\mathbb{C}^2$.

>[!ejercicio] Ejercicio
> Demuestra que $f \in \mathbb{C}[x]$ se anula en todas las raíces de $g \neq 0$ si y solo si $f^k$ es múltiplo de $g$ para algún $k$.
>>[!demostracion]- Solución
>> Es el **teorema de los ceros de Hilbert** con $n=1$ y $J=\langle g \rangle$, porque $V(g)$ son las raíces de $g$. Directamente: si $g=c\prod(x-a_i)^{e_i}$ y $f$ se anula en cada $a_i$, entonces $(x-a_i) \mid f$, y con $k$ el mayor $e_i$, $g \mid f^k$.

>[!ejercicio] Ejercicio
> Calcula $I(V(J))$ para $J=\langle x^2,\ y^3 \rangle \subseteq \mathbb{C}[x,y]$.
>>[!demostracion]- Solución
>> $V(J)=\{(0,0)\}$, así que $I(V(J))=\mathfrak{m}_{(0,0)}=\langle x,y \rangle$. Coincide con $\sqrt{J}$: $x$ e $y$ están en $\sqrt{J}$ porque $x^2,y^3 \in J$, y $\langle x,y \rangle$ es maximal, así que no puede haber un ideal propio más grande.
