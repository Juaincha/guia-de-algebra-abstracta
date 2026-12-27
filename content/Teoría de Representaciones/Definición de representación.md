---
description: "Qué es una representación de un grupo finito: un homomorfismo del grupo en las matrices invertibles, con los ejemplos trivial, del signo, de permutación, regular y del triángulo, y cuándo dos representaciones son equivalentes."
---
Un grupo abstracto se entiende mejor cuando se lo ve actuar. En [[Acciones de grupo y teorema órbita-estabilizador]] el grupo actúa sobre un conjunto; en una representación actúa sobre un espacio vectorial, mediante transformaciones lineales. Eso permite usar todo el álgebra lineal, empezando por las trazas, para estudiar el grupo. En toda la sección, $G$ es un grupo finito y los espacios vectoriales son de dimensión finita sobre $\mathbb{C}$.

## Repaso

Recordemos de [[Homomorfismos e isomorfismos]] que un **homomorfismo** de grupos es una función $\varphi: G \to H$ con $\varphi(ab)=\varphi(a)\varphi(b)$; manda el neutro en el neutro y los inversos en los inversos. Para un espacio vectorial $V$, el **grupo lineal** $GL(V)$ es el conjunto de las funciones lineales biyectivas $V \to V$ con la composición. Si $V=\mathbb{C}^n$, $GL(V)$ es el grupo $GL_n(\mathbb{C})$ de las matrices invertibles de $n \times n$ (ver [[Matrices]]).

## La definición

>[!definicion] Definición
> Una **representación** de $G$ es un homomorfismo $\rho: G \to GL(V)$. El espacio $V$ es el **espacio** de la representación, y su dimensión es el **grado** de la representación.

Es decir, a cada $g \in G$ le corresponde una función lineal invertible $\rho(g)$, de modo que $\rho(gh)=\rho(g)\rho(h)$ y $\rho(e)=I$. Escribiremos $g·v$ en vez de $\rho(g)(v)$ cuando no haya confusión. Eligiendo una base de $V$, cada $\rho(g)$ es una matriz, así que una representación de grado $n$ es lo mismo que un homomorfismo $G \to GL_n(\mathbb{C})$.

## Ejemplos

1. **La representación trivial.** $\rho(g)=1$ para todo $g$, en $V=\mathbb{C}$.
2. **El signo.** Por [[Signo de una permutación y grupo alternante]], $\mathrm{sgn}: S_n \to \{\pm 1\}$ es un homomorfismo, y $\{\pm 1\} \subseteq GL_1(\mathbb{C})$. Es una representación de grado $1$.
3. **Los grupos cíclicos.** Sea $\mathbb{Z}_n$ y sea $\omega$ una raíz $n$-ésima de la unidad. La función $\rho(k)=\omega^k$ está bien definida porque $\omega^n=1$, y es un homomorfismo porque $\omega^{k+l}=\omega^k\omega^l$. Hay una para cada una de las $n$ raíces $n$-ésimas de la unidad.
4. **Representaciones de permutación.** Si $G$ actúa sobre un conjunto finito $X$, sea $V$ el espacio con base $\{e_x \mid x \in X\}$ y sea $\rho(g)(e_x)=e_{g·x}$. Cada $\rho(g)$ permuta la base, así que es invertible, y $\rho(gh)(e_x)=e_{gh·x}=\rho(g)\rho(h)(e_x)$. Por ejemplo, $S_3$ actúa sobre $\{1,2,3\}$, lo que da una representación de grado $3$ por matrices de permutación. Por ejemplo, la transposición $(1\,2)$ intercambia $e_1$ con $e_2$ y deja fijo $e_3$, y el ciclo $(1\,2\,3)$ manda $e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$; sus matrices tienen esas imágenes como columnas:
$$
\rho\big((1\,2)\big)=\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad \rho\big((1\,2\,3)\big)=\begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}.
$$
5. **La representación regular.** Es la representación de permutación de $G$ actuando sobre sí mismo por la izquierda, $g·x=gx$. Su espacio tiene una base $\{e_x \mid x \in G\}$, así que su grado es $|G|$.
6. **Las simetrías del triángulo.** El grupo diedral $D_3$, de [[Grupo diedral]], está formado por las simetrías de un triángulo equilátero centrado en el origen de $\mathbb{R}^2$. Cada simetría es una función lineal del plano, y extendiéndola a $\mathbb{C}^2$ con las mismas matrices se obtiene una representación de grado $2$:
$$
\rho(r)=\begin{pmatrix} -\tfrac{1}{2} & -\tfrac{\sqrt{3}}{2} \\ \tfrac{\sqrt{3}}{2} & -\tfrac{1}{2} \end{pmatrix}, \qquad \rho(s)=\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}.
$$

![[representaciones-triangulo.svg|Un triángulo equilátero centrado en el origen con un vértice sobre el eje horizontal; una flecha curva indica la rotación r de 120 grados y una línea punteada el eje horizontal de la reflexión s|380]]

*La rotación $r$ en $120^\circ$ y la reflexión $s$ en el eje horizontal generan $D_3$, y sus matrices definen la representación de grado $2$.*

## Representaciones equivalentes

Dos representaciones pueden ser la misma escrita en bases distintas.

>[!definicion] Definición
> Dos representaciones $\rho: G \to GL(V)$ y $\sigma: G \to GL(W)$ son **equivalentes** si existe una función lineal biyectiva $T: V \to W$ con $T\rho(g)=\sigma(g)T$ para todo $g \in G$. En matrices, $\sigma(g)=P\rho(g)P^{-1}$ con la misma $P$ invertible para todos los $g$.

La condición $T\rho(g)=\sigma(g)T$ dice que da lo mismo actuar con $g$ y después traducir con $T$, o traducir primero y actuar después. Si $T$ es biyectiva, $T$ es un "diccionario" entre $V$ y $W$ que respeta la acción, y las dos representaciones son la misma salvo el nombre de los vectores.

**Ejemplo.** Sea $\mathbb{Z}_2=\{0,1\}$. La representación $\rho$ en $\mathbb{C}^2$ que intercambia las coordenadas, $\rho(1)(x,y)=(y,x)$, y la representación $\sigma$ con $\sigma(1)(x,y)=(x,-y)$ se ven distintas, pero son equivalentes. Sea $T(x,y)=(x+y,\,x-y)$, que es biyectiva. Entonces
$$
T\rho(1)(x,y)=T(y,x)=(x+y,\,y-x), \qquad \sigma(1)T(x,y)=\sigma(1)(x+y,\,x-y)=(x+y,\,y-x),
$$
y para $0$ ambas funciones son la identidad. Lo que hace $T$ es escribir los vectores en la base $(1,1)$, $(1,-1)$, en la que el intercambio fija al primero y le cambia el signo al segundo. En cambio, la representación trivial y la de $\rho(1)=-1$, ambas de grado $1$, no son equivalentes: en grado $1$, $T$ es un número distinto de $0$ y $T\rho(g)T^{-1}=\rho(g)$, así que dos representaciones de grado $1$ son equivalentes solo si son iguales.

Una función lineal $T$ con $T\rho(g)=\sigma(g)T$ para todo $g$, biyectiva o no, se llama un **homomorfismo de representaciones**: conmuta con la acción del grupo.

**Representaciones y módulos.** Una representación es lo mismo que un módulo sobre el anillo del grupo. El **álgebra del grupo** $\mathbb{C}[G]$ es el espacio con base $\{g \mid g \in G\}$, con el producto que extiende al de $G$ usando la distributividad. Por ejemplo, en $\mathbb{C}[\mathbb{Z}_2]$, con $\mathbb{Z}_2=\{e,g\}$ y $g^2=e$, se tiene $(e+g)(e-g)=e-g+g-g^2=0$: este anillo tiene divisores de cero, aunque $\mathbb{C}$ no los tiene. Si $V$ es una representación, $V$ es un $\mathbb{C}[G]$-módulo con $\left(\sum a_gg\right)·v=\sum a_g\,\rho(g)(v)$, y al revés. Así, las representaciones son un caso de [[Definición de módulo]], aunque $\mathbb{C}[G]$ no es conmutativo si $G$ no es abeliano.

## Ejercicios

>[!ejercicio] Ejercicio
> Verifica que las matrices de $\rho(r)$ y $\rho(s)$ del triángulo cumplen $\rho(r)^3=I$, $\rho(s)^2=I$ y $\rho(s)\rho(r)\rho(s)=\rho(r)^{-1}$.
>>[!demostracion]- Solución
>> $\rho(r)$ es la rotación en $120^\circ$, y tres rotaciones en $120^\circ$ son una vuelta completa, así que $\rho(r)^3=I$. $\rho(s)$ cambia el signo de la segunda coordenada, y hacerlo dos veces es la identidad. Por último, $\rho(s)\rho(r)\rho(s)$ es la matriz de $\rho(r)$ con los signos de las entradas fuera de la diagonal cambiados, que es la rotación en $-120^\circ$, es decir, $\rho(r)^{-1}$. Estas son las relaciones de $D_3$, y por eso $\rho$ es un homomorfismo.

>[!ejercicio] Ejercicio
> Demuestra que si $\rho$ es una representación de grado $1$ de $G$, entonces $\rho(g)$ es una raíz $|G|$-ésima de la unidad para todo $g$.
>>[!demostracion]- Solución
>> Una representación de grado $1$ es un homomorfismo $G \to \mathbb{C}^{\times}$. Por **el orden de un elemento divide al orden del grupo**, de [[Clases laterales y teorema de Lagrange]], $g^{|G|}=e$, así que $\rho(g)^{|G|}=\rho(g^{|G|})=\rho(e)=1$.

>[!ejercicio] Ejercicio
> Demuestra que la representación regular de $G$ es **fiel**: si $\rho(g)=I$, entonces $g=e$.
>>[!demostracion]- Solución
>> Sea $g$ con $\rho(g)=I$. Luego $e_g=\rho(g)(e_e)=e_e$, porque $\rho(g)$ manda $e_e$ en $e_{g·e}=e_g$. Como los $e_x$ son una base, $e_g=e_e$ obliga a $g=e$. Así, todo grupo finito es isomorfo a un grupo de matrices, de la misma manera que el teorema de Cayley lo hace isomorfo a un grupo de permutaciones.
