---
description: "Los polinomios en varias variables y el teorema de la base de Hilbert: si R es noetheriano, R[x] también lo es, así que todo ideal de polinomios en n variables sobre un cuerpo está generado por una cantidad finita de polinomios."
---
En 1890, Hilbert demostró que todo sistema de ecuaciones polinomiales, aunque tenga infinitas ecuaciones, es equivalente a un sistema finito. En el lenguaje de los ideales, eso dice que todo ideal de $K[x_1,\dots,x_n]$ está generado por una cantidad finita de polinomios. Su demostración fue famosa porque no construye los generadores: solo demuestra que existen. En todo el artículo, los anillos son conmutativos con uno.

## Polinomios en varias variables

Para un anillo $R$, el anillo de polinomios $R[x]$ se define como en [[Anillos de polinomios]]: sus elementos son las expresiones $a_0+a_1x+\cdots+a_nx^n$ con $a_i \in R$, con la suma y el producto usuales. Si $a_n \neq 0$, el **grado** es $n$ y el **coeficiente principal** es $a_n$.

>[!definicion] Definición
> El anillo de polinomios en $n$ variables es $R[x_1,\dots,x_n]=R[x_1,\dots,x_{n-1}][x_n]$: los polinomios en $x_n$ cuyos coeficientes son polinomios en $x_1,\dots,x_{n-1}$.

Desarrollando los productos, cada elemento es una suma finita de **monomios** $c\,x_1^{e_1}\cdots x_n^{e_n}$ con $c \in R$. Por ejemplo, $x^2y+3xy^2-1 \in \mathbb{Z}[x,y]$ es el polinomio $(3x)y^2+(x^2)y-1$ en $y$ con coeficientes en $\mathbb{Z}[x]$. Para cada punto $(a_1,\dots,a_n) \in R^n$, **evaluar** en él, $f \mapsto f(a_1,\dots,a_n)$, es un homomorfismo de anillos $R[x_1,\dots,x_n] \to R$.

## El teorema

La idea de la demostración es mirar solo los coeficientes principales, que viven en $R$, donde ya sabemos que los ideales son finitamente generados. Por ejemplo, en $\mathbb{Z}[x]$ sea $I=\langle 2,x \rangle$, los polinomios con término constante par. Los coeficientes principales de los polinomios de grado $0$ de $I$ son los pares, así que forman el ideal $2\mathbb{Z}$. En grado $1$, como $x \in I$, aparecen todos los enteros: $\mathbb{Z}$. Y lo mismo en todo grado mayor. La sucesión $2\mathbb{Z} \subseteq \mathbb{Z} \subseteq \mathbb{Z} \subseteq \cdots$ se estabiliza, y los generadores de los primeros pasos, $2$ en grado $0$ y $x$ en grado $1$, generan todo $I$. La demostración hace esto para cualquier ideal.

>[!general] Teorema de la base de Hilbert
>>[!teorema] Teorema
>> Si $R$ es noetheriano, entonces $R[x]$ es noetheriano.
>
>>[!demostracion] Demostración
>> Sea $I$ un ideal de $R[x]$. Para cada $d \geq 0$, sea $L_d$ el conjunto formado por el $0$ y los coeficientes principales de los polinomios de grado $d$ que están en $I$.
>>
>> _Cada $L_d$ es un ideal de $R$._ Si $a,b \in L_d$ son distintos de $0$ y vienen de $f,g \in I$ de grado $d$, entonces $f-g \in I$ tiene coeficiente $a-b$ en $x^d$, así que $a-b \in L_d$ (si $a-b=0$, no hay nada que verificar). Y $rf \in I$ tiene coeficiente $ra$ en $x^d$, así que $ra \in L_d$.
>>
>> _Forman una cadena._ Si $f \in I$ tiene grado $d$ y coeficiente principal $a$, entonces $xf \in I$ tiene grado $d+1$ y el mismo coeficiente principal. Luego $L_0 \subseteq L_1 \subseteq L_2 \subseteq \cdots$. Por la **condición de cadena ascendente**, existe $N$ con $L_d=L_N$ para todo $d \geq N$.
>>
>> _Los generadores._ Cada $L_d$ con $d \leq N$ es finitamente generado; para cada uno de sus generadores elegimos un polinomio de $I$ de grado $d$ que lo tenga como coeficiente principal. Sea $F$ la lista finita de todos esos polinomios, para $d=0,1,\dots,N$, y sea $J=\langle F \rangle \subseteq I$.
>>
>> _$J=I$._ Supongamos que no, y sea $f \in I \setminus J$ de grado $d$ mínimo, con coeficiente principal $a$. Sea $e=\min(d,N)$, de modo que $a \in L_d=L_e$. Si $g_1,\dots,g_k \in F$ son los polinomios de grado $e$, con coeficientes principales $b_1,\dots,b_k$ que generan $L_e$, entonces $a=\sum r_ib_i$. El polinomio
>>
>> $$
>> h=f-x^{d-e}\sum_i r_ig_i
>> $$
>>
>> está en $I$, y el coeficiente de $x^d$ se cancela, así que $h=0$ o $h$ tiene grado menor que $d$. Como $f \notin J$ y $x^{d-e}\sum r_ig_i \in J$, se tiene $h \notin J$, y en particular $h \neq 0$. Eso contradice la minimalidad de $d$. Luego $I=J$ es finitamente generado.

El último paso es un algoritmo para bajar el grado, y se ve bien en el ejemplo de $I=\langle 2,x \rangle \subseteq \mathbb{Z}[x]$. Ahí $N=1$, con $L_0=\langle 2 \rangle$, generado por el coeficiente del polinomio $2$, y $L_1=\mathbb{Z}$, generado por el coeficiente principal del polinomio $x$, así que $F=\{2,x\}$. Tomemos $f=3x^2+4 \in I$. Tiene grado $d=2$, así que $e=\min(2,1)=1$, y su coeficiente principal es $3=3·1$. Restando $x^{d-e}·3·x=3x^2$ queda $4$, de grado $0$, cuyo coeficiente es $4=2·2$, y restando $2·2$ queda $0$. Así,
$$
f=3x·x+2·2,
$$
una combinación de los polinomios de $F$. En la demostración se supone que este proceso se traba en algún $f$ de grado mínimo, y se ve que eso es imposible.

>[!general] Los polinomios en varias variables
>>[!teorema] Teorema
>> Si $K$ es un cuerpo, $K[x_1,\dots,x_n]$ es noetheriano, y también lo es todo cociente $K[x_1,\dots,x_n]/I$.
>
>>[!demostracion] Demostración
>> Por inducción sobre $n$. $K$ es noetheriano, y si $K[x_1,\dots,x_{n-1}]$ lo es, por el **teorema de la base de Hilbert**, $K[x_1,\dots,x_{n-1}][x_n]$ también. Los cocientes son noetherianos por **los cocientes de un noetheriano son noetherianos**, de [[Anillos noetherianos]].

Así, todo sistema de ecuaciones $\{f=0 \mid f \in S\}$, con $S \subseteq K[x_1,\dots,x_n]$ cualquiera, tiene las mismas soluciones que un sistema finito: si $\langle S \rangle=\langle f_1,\dots,f_m \rangle$, un punto anula a todos los $f \in S$ si y solo si anula a $f_1,\dots,f_m$, porque los elementos de $\langle S \rangle$ son combinaciones de elementos de $S$, y al revés.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Z}[x]$ es noetheriano aunque no es un dominio de ideales principales.
>>[!demostracion]- Solución
>> $\mathbb{Z}$ es noetheriano, así que $\mathbb{Z}[x]$ lo es por el **teorema de la base de Hilbert**. Pero el ideal $\langle 2,x \rangle$ no es principal, como se ve en [[Dominios de ideales principales]]: está generado por dos elementos y no por uno.

>[!ejercicio] Ejercicio
> En $\mathbb{Q}[x,y]$, demuestra que $\langle x^2,xy,y^2,x^3+y^5 \rangle=\langle x^2,xy,y^2 \rangle$.
>>[!demostracion]- Solución
>> $x^3=x·x^2$ e $y^5=y^3·y^2$ están en $\langle x^2,xy,y^2 \rangle$, así que $x^3+y^5$ también, y el cuarto generador sobra. La otra inclusión es inmediata.

>[!ejercicio] Ejercicio
> Sea $I=\langle x^2y-1,\ xy^2-x \rangle \subseteq \mathbb{Q}[x,y]$. Encuentra un polinomio que dependa solo de $y$ y esté en $I$.
>>[!demostracion]- Solución
>> $y·(x^2y-1)-x·(xy^2-x)=x^2y^2-y-x^2y^2+x^2=x^2-y$. Así, $x^2-y \in I$, y multiplicando por $y$, $x^2y-y^2 \in I$. Restando $x^2y-1$, queda $1-y^2 \in I$. Este es un polinomio solo en $y$: en las soluciones comunes, $y=\pm 1$. (No se puede afirmar que $y-1 \in I$: el punto $(i,-1)$ con $i^2=-1$ anula a ambos generadores y no a $y-1$.)
