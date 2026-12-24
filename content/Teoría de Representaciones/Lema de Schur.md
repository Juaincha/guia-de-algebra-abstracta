---
description: "El lema de Schur, que dice que los homomorfismos entre representaciones irreducibles son cero o isomorfismos y que los que conmutan con una irreducible son escalares, y su consecuencia: las irreducibles de un grupo abeliano tienen grado 1."
---
El lema de Schur es una observación corta con consecuencias largas: casi todo lo que sigue en la sección, incluidas las relaciones de ortogonalidad de los caracteres, se apoya en él. En todo el artículo, $G$ es un grupo finito y las representaciones son sobre $\mathbb{C}$, como en [[Definición de representación]].

## Repaso

Un **homomorfismo de representaciones** de $\rho: G \to GL(V)$ en $\sigma: G \to GL(W)$ es una función lineal $T: V \to W$ con $T\rho(g)=\sigma(g)T$ para todo $g$. Una representación es **irreducible** si no es $\{0\}$ y sus únicos subespacios invariantes son $\{0\}$ y ella misma, como en [[Subrepresentaciones y teorema de Maschke]]. También usamos que toda matriz cuadrada compleja tiene un valor propio: su polinomio característico $\det(xI-A)$ tiene grado $n \geq 1$, y por el **teorema fundamental del álgebra**, que se demuestra en [[Teorema fundamental del álgebra]], tiene una raíz $\lambda$, para la cual $A-\lambda I$ no es invertible.

## El lema

>[!general] Lema de Schur
>>[!teorema] Teorema
>> Sean $V$ y $W$ representaciones irreducibles y sea $T: V \to W$ un homomorfismo de representaciones.
>> 1. $T=0$ o $T$ es biyectiva. En particular, si $V$ y $W$ no son equivalentes, $T=0$.
>> 2. Si $V=W$, entonces $T=\lambda I$ para algún $\lambda \in \mathbb{C}$.
>
>>[!demostracion] Demostración
>> 1. El núcleo de $T$ es invariante: si $T(v)=0$, entonces $T(\rho(g)v)=\sigma(g)T(v)=0$. Como $V$ es irreducible, $\ker T=\{0\}$ o $\ker T=V$. Del mismo modo, la imagen de $T$ es invariante, porque $\sigma(g)T(v)=T(\rho(g)v)$, así que es $\{0\}$ o $W$. Si $T \neq 0$, entonces $\ker T \neq V$ y la imagen no es $\{0\}$; luego $\ker T=\{0\}$ y la imagen es $W$, es decir, $T$ es biyectiva.
>> 2. Sea $\lambda$ un valor propio de $T$. La función $T-\lambda I$ también es un homomorfismo de representaciones, porque $I$ conmuta con todo, y no es biyectiva. Por la parte 1, $T-\lambda I=0$.

La parte 2 dice algo concreto sobre matrices. En la representación del triángulo, una matriz que conmuta con $\rho(s)=\mathrm{diag}(1,-1)$ tiene que ser diagonal, $\mathrm{diag}(a,b)$, y si además conmuta con $\rho(r)$, comparando las entradas fuera de la diagonal de $\mathrm{diag}(a,b)\rho(r)$ y $\rho(r)\mathrm{diag}(a,b)$ se obtiene $a=b$. El lema predice esto sin hacer la cuenta: una irreducible es tan "rígida" que lo único que conmuta con todas sus matrices son los múltiplos de la identidad.

La parte 2 es la que usa que el cuerpo es $\mathbb{C}$: sobre $\mathbb{R}$, la rotación en $90^\circ$ conmuta con la representación de $\mathbb{Z}_4$ por rotaciones del plano, que es irreducible sobre $\mathbb{R}$, y no es un múltiplo de la identidad. En detalle, sea $R=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ y $\rho(k)=R^k$ en $\mathbb{R}^2$. Una recta invariante estaría generada por un vector propio real de $R$, pero $R$ gira todo vector en $90^\circ$, así que no tiene ninguno: la representación es irreducible sobre $\mathbb{R}$. La matriz $T=R$ conmuta con todas las $R^k$ y no es $\lambda I$. La demostración falla justo en su primer paso, porque el polinomio característico de $R$ es $x^2+1$, que no tiene raíces reales. Sobre $\mathbb{C}$, $R$ tiene los vectores propios $(1,-i)$ y $(1,i)$, que generan dos rectas invariantes, y la representación se parte en dos de grado $1$.

## Grupos abelianos

>[!general] Las irreducibles de un grupo abeliano tienen grado 1
>>[!teorema] Teorema
>> Si $G$ es abeliano, toda representación irreducible de $G$ tiene grado $1$.
>
>>[!demostracion] Demostración
>> Sea $V$ irreducible y sea $h \in G$. Como $G$ es abeliano, $\rho(h)\rho(g)=\rho(hg)=\rho(gh)=\rho(g)\rho(h)$ para todo $g$, así que $\rho(h)$ es un homomorfismo de representaciones de $V$ en sí misma. Por el **lema de Schur**, $\rho(h)=\lambda_hI$. Luego todo subespacio de $V$ es invariante, y como $V$ es irreducible, no tiene más subespacios que $\{0\}$ y $V$, así que $\dim V=1$.

Con esto se conocen todas las irreducibles de un grupo cíclico.

>[!general] Irreducibles de un grupo cíclico
>>[!teorema] Teorema
>> Sea $\omega=e^{2\pi i/n}$. Las representaciones irreducibles de $\mathbb{Z}_n$ son exactamente las $n$ representaciones $\rho_j(k)=\omega^{jk}$, con $j=0,1,\dots,n-1$, y no hay dos equivalentes.
>
>>[!demostracion] Demostración
>> Cada $\rho_j$ es un homomorfismo, porque $(\omega^j)^n=1$, y tiene grado $1$, así que es irreducible. Sea $\rho$ irreducible. Por el teorema anterior, tiene grado $1$, y está determinada por $\rho(1)$, porque $\rho(k)=\rho(1)^k$. Como $\rho(1)^n=\rho(n·1)=\rho(0)=1$, $\rho(1)$ es una raíz $n$-ésima de la unidad, es decir, $\rho(1)=\omega^j$ para algún $j$, y $\rho=\rho_j$. Dos representaciones de grado $1$ son equivalentes solo si son iguales, porque $T\rho(g)T^{-1}=\rho(g)$ cuando todo es un número, y las $\rho_j$ son distintas porque $\rho_j(1)=\omega^j$ son distintos.

En [[El grupo dual]] vemos los caracteres de cualquier grupo abeliano finito, y en [[La transformada de Fourier finita]] los usamos para descomponer funciones en $\mathbb{Z}_n$.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra las cuatro representaciones irreducibles del grupo de Klein $V_4=\mathbb{Z}_2 \times \mathbb{Z}_2$.
>>[!demostracion]- Solución
>> Tienen grado $1$, y una representación de grado $1$ queda determinada por las imágenes de $(1,0)$ y $(0,1)$, que deben ser $\pm 1$ porque esos elementos tienen orden $2$. Las cuatro elecciones de signos dan homomorfismos, porque $\rho(a,b)=\varepsilon_1^a\varepsilon_2^b$ respeta sumas. Son distintas, así que no son equivalentes.

>[!ejercicio] Ejercicio
> Demuestra que si $V$ es irreducible, todo elemento $z$ del centro $Z(G)$ actúa como un escalar en $V$.
>>[!demostracion]- Solución
>> Como $z$ conmuta con todo $g$, $\rho(z)\rho(g)=\rho(g)\rho(z)$, así que $\rho(z)$ es un homomorfismo de representaciones de $V$ en sí misma, y por el **lema de Schur**, es un escalar.

>[!ejercicio] Ejercicio
> Demuestra que la representación de grado $2$ de $D_3$ del triángulo no tiene ningún vector propio común a todas las matrices $\rho(g)$, y deduce que es irreducible.
>>[!demostracion]- Solución
>> La matriz $\rho(s)=\mathrm{diag}(1,-1)$ tiene como vectores propios solo los múltiplos de $e_1$ y de $e_2$. Ni $e_1$ ni $e_2$ es vector propio de $\rho(r)$, porque $\rho(r)e_1=(-\frac{1}{2},\frac{\sqrt{3}}{2})$ y $\rho(r)e_2=(-\frac{\sqrt{3}}{2},-\frac{1}{2})$ no son múltiplos de ellos. Una recta invariante estaría generada por un vector propio común, así que no hay ninguna, y como el espacio tiene dimensión $2$, sus únicos subespacios invariantes son $\{0\}$ y él mismo.
