---
description: "Las transformaciones naturales, que son las flechas entre funtores, con los ejemplos del determinante, de la inclusión de un espacio en su doble dual y del paso de un grupo a su abelianizado, y la diferencia entre un isomorfismo cualquiera y uno natural."
---
En álgebra lineal se dice que un espacio de dimensión finita $V$ es isomorfo a su dual $V^{\ast}$ y también a su doble dual $V^{\ast\ast}$, pero que el segundo isomorfismo es "canónico" y el primero no. Las transformaciones naturales son la definición precisa de esa diferencia: un isomorfismo natural es uno que se define igual para todos los objetos y que es compatible con todas las flechas.

## La definición

>[!definicion] Definición
> Sean $F,G: \mathcal{C} \to \mathcal{D}$ dos funtores. Una **transformación natural** $\eta: F \Rightarrow G$ asigna a cada objeto $A$ de $\mathcal{C}$ una flecha $\eta_A: F(A) \to G(A)$ de $\mathcal{D}$, de modo que, para toda flecha $f: A \to B$ de $\mathcal{C}$,
>
> $$
> G(f) \circ \eta_A=\eta_B \circ F(f).
> $$
>
> Si además cada $\eta_A$ es un isomorfismo, $\eta$ es un **isomorfismo natural**.

La condición dice que el cuadrado

![[categorias-cuadrado-natural.svg|Un cuadrado con F de A arriba a la izquierda, F de B arriba a la derecha, G de A abajo a la izquierda y G de B abajo a la derecha; las flechas horizontales son F de f y G de f, y las verticales son eta sub A y eta sub B|360]]

*El cuadrado de naturalidad: los dos caminos de $F(A)$ a $G(B)$ dan la misma flecha.*

**conmuta**: da lo mismo aplicar primero $F(f)$ y después $\eta_B$, que primero $\eta_A$ y después $G(f)$.

## Ejemplos

**El determinante.** Para cada anillo conmutativo $R$, el determinante es un homomorfismo de grupos $\det_R: GL_n(R) \to R^{\times}$, por la multiplicatividad del determinante; su imagen está en las unidades porque $\det(P)\det(P^{-1})=1$. Si $\varphi: R \to S$ es un homomorfismo de anillos, aplicar $\varphi$ a las entradas y después tomar determinante da lo mismo que tomar determinante y después aplicar $\varphi$, porque el determinante es una suma de productos de entradas y $\varphi$ respeta sumas y productos. Es decir, $\det$ es una transformación natural $GL_n \Rightarrow (\,)^{\times}$ entre funtores $\mathbf{Ring} \to \mathbf{Grp}$.

**El paso al abelianizado.** Para cada grupo $G$, la proyección $\pi_G: G \to G^{\mathrm{ab}}$, $a \mapsto a[G,G]$, es un homomorfismo. Si $f: G \to H$, ambos caminos mandan $a$ en $f(a)[H,H]$, así que $\pi$ es natural.

**El doble dual.** Para un espacio $V$ sobre $K$, sea $\eta_V: V \to V^{\ast\ast}$ la función $\eta_V(v)(\lambda)=\lambda(v)$: "evaluar en $v$".

>[!general] El doble dual es natural
>>[!teorema] Teorema
>> $\eta$ es una transformación natural del funtor identidad de $\mathbf{Vect}_K$ al funtor doble dual, y en los espacios de dimensión finita es un isomorfismo natural.
>
>>[!demostracion] Demostración
>> _Naturalidad._ Sea $T: V \to W$ lineal. El doble dual manda $T$ a $T^{\ast\ast}$, con $T^{\ast\ast}(\xi)=\xi \circ T^{\ast}$. Para $v \in V$ y $\mu \in W^{\ast}$,
>>
>> $$
>> T^{\ast\ast}(\eta_V(v))(\mu)=\eta_V(v)(T^{\ast}\mu)=\eta_V(v)(\mu \circ T)=\mu(T(v))=\eta_W(T(v))(\mu).
>> $$
>>
>> Luego $T^{\ast\ast} \circ \eta_V=\eta_W \circ T$.
>>
>> _Isomorfismo._ Sea $v_1,\dots,v_n$ una base de $V$ y sea $\lambda_i \in V^{\ast}$ la función que vale $1$ en $v_i$ y $0$ en los demás $v_j$. Si $\eta_V(v)=0$, entonces $\lambda_i(v)=0$ para todo $i$, y como $\lambda_i(v)$ es la coordenada $i$ de $v$, $v=0$. Así, $\eta_V$ es inyectiva. Los $\lambda_i$ son una base de $V^{\ast}$, porque toda $\lambda$ es $\sum\lambda(v_i)\lambda_i$, de una única manera, así que $\dim V^{\ast}=n$ y, del mismo modo, $\dim V^{\ast\ast}=n$. Una función lineal inyectiva entre espacios de la misma dimensión finita es biyectiva.

En cambio, para construir un isomorfismo $V \to V^{\ast}$ hay que elegir una base, como la $\lambda_i$ de la demostración, y se puede demostrar que no hay ninguna manera de elegirlo que sea compatible con todas las funciones lineales. Ni siquiera se puede plantear como una transformación natural, porque el dual invierte el sentido de las flechas y el funtor identidad no.

Lo que sí se puede plantear, y falla, es una versión más débil. Si $T: V \to W$ es un isomorfismo, $W$ es una copia de $V$ con otros nombres, y una regla que no depende de elecciones debería dar en $W$ lo mismo que en $V$, traducido por $T$. Para una regla que asigna a cada espacio $V$ un isomorfismo $\varphi_V: V \to V^{\ast}$, eso significa
$$
\varphi_W(T(v))\big(T(w)\big)=\varphi_V(v)(w) \qquad \text{para todos } v,w \in V,
$$
es decir, $T^{\ast} \circ \varphi_W \circ T=\varphi_V$. Veamos que ninguna regla cumple esto, ya con $K=\mathbb{R}$ y $V=W=\mathbb{R}$. Una función lineal $\varphi_{\mathbb{R}}: \mathbb{R} \to \mathbb{R}^{\ast}$ es de la forma $\varphi_{\mathbb{R}}(v)(w)=c\,vw$ para algún $c \in \mathbb{R}$, con $c \neq 0$ para que sea un isomorfismo. Con el isomorfismo $T(v)=2v$, la condición dice $c\,(2v)(2w)=c\,vw$, es decir, $4c=c$, y entonces $c=0$, una contradicción. En cambio, para el doble dual la condición correspondiente se cumple con todas las funciones lineales, y eso es lo que dice el teorema.

## Ejercicios

>[!ejercicio] Ejercicio
> Escribe el cuadrado de naturalidad del determinante para el homomorfismo $\varphi: \mathbb{Z} \to \mathbb{Z}_2$, $\varphi(a)=[a]$, aplicado a $P=\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$.
>>[!demostracion]- Solución
>> $\det P=2-1=1$, y $\varphi(1)=[1]$. Por el otro camino, $\varphi(P)=\begin{pmatrix} [0] & [1] \\ [1] & [1] \end{pmatrix}$, cuyo determinante es $[0]-[1]=[1]$. Ambos caminos dan $[1]$.

>[!ejercicio] Ejercicio
> Sean $\eta: F \Rightarrow G$ y $\theta: G \Rightarrow H$ transformaciones naturales. Demuestra que $(\theta \circ \eta)_A=\theta_A \circ \eta_A$ define una transformación natural $F \Rightarrow H$.
>>[!demostracion]- Solución
>> Para $f: A \to B$, $H(f) \circ \theta_A \circ \eta_A=\theta_B \circ G(f) \circ \eta_A=\theta_B \circ \eta_B \circ F(f)$, usando primero la naturalidad de $\theta$ y después la de $\eta$.

>[!ejercicio] Ejercicio
> Demuestra que el centro no es un funtor $\mathbf{Grp} \to \mathbf{Grp}$ con la restricción de los homomorfismos: da un homomorfismo $f: G \to H$ que no mande $Z(G)$ dentro de $Z(H)$.
>>[!demostracion]- Solución
>> Sea $f: \mathbb{Z}_2 \to S_3$ el homomorfismo que manda $1$ a la transposición $(1\,2)$. El centro de $\mathbb{Z}_2$ es todo $\mathbb{Z}_2$, porque es abeliano, pero $(1\,2)$ no está en $Z(S_3)=\{e\}$. Así, la restricción de $f$ no es una flecha $Z(\mathbb{Z}_2) \to Z(S_3)$, y el centro no define un funtor de esta manera.
