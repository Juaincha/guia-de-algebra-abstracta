---
description: "Los conjuntos algebraicos, que son los conjuntos de soluciones de sistemas de ecuaciones polinomiales, el ideal de un conjunto de puntos, y las reglas que relacionan ambos, con los ideales radicales."
---
El álgebra conmutativa nació para estudiar las soluciones de ecuaciones polinomiales: rectas, círculos, parábolas y sus versiones en más dimensiones. La idea es pasar de los conjuntos de puntos a los ideales de polinomios que se anulan en ellos, y usar el álgebra de los ideales para entender la geometría de los puntos. En todo el artículo, $A=\mathbb{C}[x_1,\dots,x_n]$, el anillo de polinomios de [[Teorema de la base de Hilbert]], y trabajamos con puntos de $\mathbb{C}^n$; las figuras muestran la parte real.

## Las dos operaciones

>[!definicion] Definición
> 1. Para un conjunto de polinomios $S \subseteq A$, el conjunto de sus **ceros** es $V(S)=\{p \in \mathbb{C}^n \mid f(p)=0 \text{ para todo } f \in S\}$.
> 2. Un subconjunto de $\mathbb{C}^n$ es **algebraico** si es de la forma $V(S)$.
> 3. Para un conjunto de puntos $X \subseteq \mathbb{C}^n$, su **ideal** es $I(X)=\{f \in A \mid f(p)=0 \text{ para todo } p \in X\}$.

$I(X)$ es un ideal: si $f$ y $g$ se anulan en $X$, también $f-g$ y $hf$ para cualquier $h$.

**Ejemplos en el plano**, con variables $x,y$:
- $V(y-x^2)$ es una parábola, y $V(x^2+y^2-1)$ es un círculo.
- $V(xy)$ es la unión de los dos ejes, porque $xy=0$ si y solo si $x=0$ o $y=0$.
- $V(x-a,\,y-b)=\{(a,b)\}$ es un punto, $V(1)=\emptyset$ y $V(0)=\mathbb{C}^2$.

![[conmutativa-conjuntos-algebraicos.svg|Tres dibujos en el plano real: una parábola, un círculo de radio uno y la cruz formada por los dos ejes, rotulados con sus ecuaciones|560]]

*La parte real de tres conjuntos algebraicos del plano.*

## Reglas básicas

>[!general] Propiedades de V e I
>>[!teorema] Teorema
>> Sean $S,T \subseteq A$ y $X,Y \subseteq \mathbb{C}^n$.
>> 1. Si $S \subseteq T$, entonces $V(T) \subseteq V(S)$; si $X \subseteq Y$, entonces $I(Y) \subseteq I(X)$.
>> 2. $V(S)=V(\langle S \rangle)$, y existen $f_1,\dots,f_m$ con $V(S)=V(f_1,\dots,f_m)$.
>> 3. $X \subseteq V(I(X))$, con igualdad si $X$ es algebraico.
>> 4. Si $J$ y $J'$ son ideales, $V(J) \cup V(J')=V(JJ')$, donde $JJ'$ es el ideal generado por los productos $fg$ con $f \in J$ y $g \in J'$. La intersección de cualquier familia de conjuntos algebraicos es algebraica.
>
>>[!demostracion] Demostración
>> 1. Un punto que anula todo $T$ anula todo $S$; un polinomio que se anula en todo $Y$ se anula en todo $X$.
>> 2. Si $p$ anula a todos los $f \in S$, anula a sus combinaciones $\sum h_if_i$, así que $V(S) \subseteq V(\langle S \rangle)$, y la otra inclusión es la parte 1. Por **los polinomios en varias variables**, de [[Teorema de la base de Hilbert]], $\langle S \rangle=\langle f_1,\dots,f_m \rangle$.
>> 3. Todo $p \in X$ anula a todos los polinomios de $I(X)$. Si $X=V(S)$, entonces $S \subseteq I(X)$, y por la parte 1, $V(I(X)) \subseteq V(S)=X$.
>> 4. Si $p \in V(J)$, todo producto $fg$ con $f \in J$ se anula en $p$, así que $p \in V(JJ')$, y lo mismo si $p \in V(J')$. Si $p \notin V(J) \cup V(J')$, hay $f \in J$ y $g \in J'$ con $f(p) \neq 0$ y $g(p) \neq 0$, y entonces $(fg)(p) \neq 0$, así que $p \notin V(JJ')$. Por último, $\bigcap_\alpha V(S_\alpha)=V\left(\bigcup_\alpha S_\alpha\right)$, porque un punto anula a todos los polinomios de la unión si y solo si está en cada $V(S_\alpha)$.

La parte 2 es el **teorema de la base de Hilbert** en geometría: todo conjunto algebraico está definido por una cantidad finita de ecuaciones.

## El ideal de la parábola

Calcular $V(S)$ es resolver ecuaciones. Calcular $I(X)$ suele ser más difícil, porque hay que encontrar **todos** los polinomios que se anulan en $X$, no solo algunos. Veamos un caso en que se puede hacer a mano.

>[!general] El ideal de la parábola
>>[!teorema] Teorema
>> Sea $X=V(y-x^2) \subseteq \mathbb{C}^2$. Entonces $I(X)=\langle y-x^2 \rangle$.
>
>>[!demostracion] Demostración
>> Todo múltiplo de $y-x^2$ se anula en $X$, así que $\langle y-x^2 \rangle \subseteq I(X)$. Sea $f \in I(X)$. Escribiendo $y=x^2+(y-x^2)$ y desarrollando cada potencia $y^k=\big(x^2+(y-x^2)\big)^k$ por el binomio, todos los términos salvo $x^{2k}$ tienen un factor $y-x^2$. Así,
>> $$
>> f(x,y)=f(x,x^2)+(y-x^2)\,q(x,y)
>> $$
>> para algún polinomio $q$. El polinomio $r(x)=f(x,x^2)$ es de una variable, y para todo $t \in \mathbb{C}$, el punto $(t,t^2)$ está en $X$, así que $r(t)=f(t,t^2)=0$. Un polinomio no nulo de una variable tiene finitas raíces, por [[Anillos de polinomios]], así que $r=0$, y $f=(y-x^2)q \in \langle y-x^2 \rangle$.

En cambio, el ideal $J=\langle (y-x^2)^2 \rangle$ tiene los mismos ceros, $V(J)=X$, pero $I(V(J))=\langle y-x^2 \rangle$ es más grande que $J$: el polinomio $y-x^2$ se anula en $X$ y no es múltiplo de $(y-x^2)^2$, porque tiene grado $1$ en $y$. Los puntos no ven el cuadrado, y el radical es la manera algebraica de olvidarlo.

## Ideales radicales

$V$ no distingue entre un polinomio y sus potencias: $V(x^2)=V(x)$. El ideal de un conjunto refleja esto.

>[!definicion] Definición
> El **radical** de un ideal $J$ es $\sqrt{J}=\{f \in A \mid f^k \in J \text{ para algún } k \geq 1\}$. Un ideal es **radical** si $\sqrt{J}=J$.

>[!general] El radical es un ideal
>>[!teorema] Teorema
>> Para todo ideal $J$ de un anillo conmutativo, $\sqrt{J}$ es un ideal que contiene a $J$, y $V(\sqrt{J})=V(J)$.
>
>>[!demostracion] Demostración
>> Si $f \in J$, entonces $f^1 \in J$. Si $f^k \in J$, entonces $(hf)^k=h^kf^k \in J$. Si $f^k \in J$ y $g^l \in J$, en el desarrollo de $(f-g)^{k+l}$ por el binomio, cada término tiene la forma $c\,f^ig^j$ con $i+j=k+l$, así que $i \geq k$ o $j \geq l$, y cada término está en $J$. Luego $\sqrt{J}$ es un ideal. Como $J \subseteq \sqrt{J}$, se tiene $V(\sqrt{J}) \subseteq V(J)$. Y si $p \in V(J)$ y $f^k \in J$, entonces $f(p)^k=0$, así que $f(p)=0$.

>[!general] El ideal de un conjunto es radical
>>[!teorema] Teorema
>> Para todo $X \subseteq \mathbb{C}^n$, $I(X)$ es un ideal radical.
>
>>[!demostracion] Demostración
>> Si $f^k \in I(X)$, entonces $f(p)^k=0$ para todo $p \in X$, y como $\mathbb{C}$ es un cuerpo, $f(p)=0$. Luego $f \in I(X)$.

Así, $I(V(J))$ es un ideal radical que contiene a $\sqrt{J}$. El [[Teorema de los ceros de Hilbert]] dice que son iguales.

## Ejercicios

>[!ejercicio] Ejercicio
> Describe $V(x^2+y^2-1,\ x-y)$ en $\mathbb{C}^2$.
>>[!demostracion]- Solución
>> Con $y=x$, la primera ecuación da $2x^2=1$, así que $x=\pm\frac{1}{\sqrt{2}}$. Son los dos puntos $\left(\frac{1}{\sqrt{2}},\frac{1}{\sqrt{2}}\right)$ y $\left(-\frac{1}{\sqrt{2}},-\frac{1}{\sqrt{2}}\right)$, donde la recta corta al círculo.

>[!ejercicio] Ejercicio
> Demuestra que todo subconjunto finito de $\mathbb{C}^n$ es algebraico.
>>[!demostracion]- Solución
>> Un punto $(a_1,\dots,a_n)$ es $V(x_1-a_1,\dots,x_n-a_n)$, y una unión finita de conjuntos algebraicos es algebraica por la parte 4 de las **propiedades de V e I**, aplicada varias veces.

>[!ejercicio] Ejercicio
> Demuestra que en $\mathbb{C}$ los conjuntos algebraicos son $\mathbb{C}$ y los subconjuntos finitos. Deduce que $\mathbb{Z} \subseteq \mathbb{C}$ no es algebraico, y calcula $V(I(\mathbb{Z}))$.
>>[!demostracion]- Solución
>> Un conjunto algebraico de $\mathbb{C}$ es $V(f_1,\dots,f_m)$. Si todos los $f_i$ son $0$, es $\mathbb{C}$. Si no, está contenido en las raíces de un $f_i \neq 0$, que son finitas por la cantidad de raíces de [[Anillos de polinomios]]. Como $\mathbb{Z}$ es infinito y no es $\mathbb{C}$, no es algebraico. Un polinomio que se anula en todo $\mathbb{Z}$ tiene infinitas raíces, así que es $0$: $I(\mathbb{Z})=\{0\}$ y $V(I(\mathbb{Z}))=\mathbb{C}$.
