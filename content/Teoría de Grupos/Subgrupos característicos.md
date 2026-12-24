---
description: "Los subgrupos característicos, que ningún automorfismo mueve, por qué todo característico es normal pero no al revés, el ejemplo de D_4 donde un normal de un normal no es normal, y por qué un característico de un normal sí lo es."
---
Un subgrupo normal es uno que las conjugaciones no mueven. En [[Automorfismos internos]] vimos que las conjugaciones son solo algunos de los automorfismos de un grupo. Si se pide que **ningún** automorfismo mueva al subgrupo, se obtiene una condición más fuerte, la de ser característico. En este artículo vemos esa condición, sus ejemplos, y por qué arregla un problema de los subgrupos normales: que un normal dentro de un normal puede no ser normal.

En todo el artículo, $(G,·)$ es un grupo con neutro $e$.

## Repaso

- $N \leq G$ es **normal**, y se escribe $N \trianglelefteq G$, si $a·N·a^{-1}=N$ para todo $a \in G$. Por el **criterio de normalidad** de [[Subgrupos normales y grupos cociente]], basta con $a·N·a^{-1} \subseteq N$.
- La **conjugación** por $a$ es el automorfismo $c_a(x)=a·x·a^{-1}$. Así, $N$ es normal si y solo si $c_a(N)=N$ para todo $a$.
- $\mathrm{Aut}(G)$ es el grupo de todos los automorfismos de $G$.

## La definición

>[!definicion] Definición
> $H \leq G$ es **característico** en $G$ si $\varphi(H)=H$ para todo $\varphi \in \mathrm{Aut}(G)$.

Como en el caso normal, basta con $\varphi(H) \subseteq H$ para todo $\varphi$: aplicando eso a $\varphi^{-1}$, que también es un automorfismo, queda $\varphi^{-1}(H) \subseteq H$, es decir, $H \subseteq \varphi(H)$.

>[!general] Todo característico es normal
>>[!teorema] Teorema
>> Si $H$ es característico en $G$, entonces $H \trianglelefteq G$.
>
>>[!demostracion] Demostración
>> Cada conjugación $c_a$ es un automorfismo, así que $a·H·a^{-1}=c_a(H)=H$.

El recíproco es falso. En el grupo de Klein $V=\{e,a,b,c\}$, que es abeliano, todo subgrupo es normal, en particular $\{e,a\}$. Pero en [[Automorfismos internos]] vimos que toda permutación de $\{a,b,c\}$ es un automorfismo, y la que intercambia $a$ con $b$ lleva $\{e,a\}$ en $\{e,b\}$. Así, $\{e,a\}$ es normal y no es característico.

## Ejemplos de subgrupos característicos

>[!general] Ejemplos de característicos
>>[!teorema] Teorema
>> 1. $\{e\}$ y $G$ son característicos en $G$.
>> 2. El centro $Z(G)$ es característico en $G$.
>> 3. Si $H$ es el único subgrupo de $G$ de su orden, entonces $H$ es característico.
>
>>[!demostracion] Demostración
>> 1. Un automorfismo manda $e$ en $e$ y es sobreyectivo.
>> 2. Sea $z \in Z(G)$ y $\varphi \in \mathrm{Aut}(G)$. Para $y \in G$, escribamos $y=\varphi(x)$, que se puede porque $\varphi$ es sobreyectivo. Entonces $\varphi(z)·y=\varphi(z·x)=\varphi(x·z)=y·\varphi(z)$, así que $\varphi(z) \in Z(G)$.
>> 3. Un automorfismo $\varphi$ es biyectivo, así que $\varphi(H)$ es un subgrupo del mismo orden que $H$. Por la unicidad, $\varphi(H)=H$.

El tercer punto da muchos ejemplos:
- En un grupo cíclico, hay un único subgrupo de cada orden que divide al orden del grupo, por [[Grupos cíclicos]], así que **todos** los subgrupos de un grupo cíclico son característicos.
- Si un $p$-subgrupo de Sylow $P$ es normal, es el único, por **un subgrupo de Sylow es normal si y solo si es el único** de [[Teoremas de Sylow]], y entonces es característico.
- En $S_3$, el subgrupo $A_3=\{\mathrm{id},(123),(132)\}$ es el único de orden $3$, así que es característico.

## Normal de normal no es normal

Ser normal no es transitivo: puede pasar que $K \trianglelefteq H$ y $H \trianglelefteq G$, pero $K$ no sea normal en $G$. El ejemplo más pequeño está en $D_4$, el grupo de simetrías del cuadrado de [[Grupo diedral]], con la rotación $r$ y la reflexión $s$, que cumplen $s·r·s=r^{-1}$.

Sean $H=\{e,r^2,s,s·r^2\}$ y $K=\{e,s\}$.
- $H \trianglelefteq D_4$, porque tiene índice $2$, por **los subgrupos de índice 2 son normales**.
- $K \trianglelefteq H$, porque $H$ es abeliano, ya que $r^2$ conmuta con todo.
- $K$ no es normal en $D_4$: de $s·r·s=r^{-1}$ sale $r·s=s·r^{-1}$, y
$$
r·s·r^{-1}=s·r^{-1}·r^{-1}=s·r^{-2}=s·r^2 \notin K.
$$

![[grupos-normal-de-normal.svg|Un cuadrado con sus dos diagonales y sus dos ejes; el eje vertical, que es la reflexión s, está resaltado, y una flecha curva que representa la rotación r lo lleva al eje horizontal, que es la reflexión s por r al cuadrado|420]]

*Conjugar por la rotación de un cuarto de vuelta lleva el eje de la reflexión $s$ al eje de $s·r^2$. Dentro de $H$ no hay ningún elemento que haga ese giro, y por eso $K$ es normal en $H$ pero no en $D_4$.*

Lo que pasa es que conjugar por $r$ es un automorfismo de $H$, porque $H$ es normal, pero no es una conjugación **de** $H$: $r$ no está en $H$. Como $K$ no es característico en $H$, ese automorfismo lo puede mover.

## Característico de normal es normal

Eso sugiere el arreglo: pedir que $K$ sea característico en $H$.

>[!general] Característico de normal es normal
>>[!teorema] Teorema
>> Si $K$ es característico en $H$ y $H \trianglelefteq G$, entonces $K \trianglelefteq G$. Si además $H$ es característico en $G$, entonces $K$ es característico en $G$.
>
>>[!demostracion] Demostración
>> Sea $a \in G$. Como $H$ es normal, $c_a(H)=H$, así que $c_a$ restringida a $H$ es un isomorfismo $H \to H$, es decir, un automorfismo de $H$. Como $K$ es característico en $H$, $c_a(K)=K$. Luego $K \trianglelefteq G$.
>>
>> Si $H$ es característico, para todo $\varphi \in \mathrm{Aut}(G)$ se tiene $\varphi(H)=H$, y la restricción de $\varphi$ a $H$ es un automorfismo de $H$. Por el mismo argumento, $\varphi(K)=K$.

**Aplicación.** Si $N \trianglelefteq G$ es cíclico, todo subgrupo de $N$ es normal en $G$, porque es característico en $N$. Por ejemplo, en $D_n$, las rotaciones forman un subgrupo cíclico de índice $2$, que es normal, y por lo tanto **todo** subgrupo de rotaciones es normal en $D_n$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que en $\mathbb{Z}_2 \times \mathbb{Z}_4$, el subgrupo $\{0\} \times \{0,2\}$ es característico, y que $\{0\} \times \mathbb{Z}_4$ no lo es.
>>[!demostracion]- Solución
>> $\{0\} \times \{0,2\}=\{2x : x \in \mathbb{Z}_2 \times \mathbb{Z}_4\}$, los dobles. Un automorfismo cumple $\varphi(2x)=2\varphi(x)$, así que lleva dobles en dobles. Para el segundo, la función $\varphi(a,b)=(a+b \bmod 2,\ b)$ es un homomorfismo, biyectivo porque su inverso es $(a,b) \mapsto (a-b \bmod 2,\ b)$, y lleva $(0,1)$ en $(1,1) \notin \{0\}\times\mathbb{Z}_4$.

>[!ejercicio] Ejercicio
> Demuestra que $\{e,r^2\}$ es característico en $D_4$, y que todo subgrupo de $\langle r \rangle$ es normal en $D_4$.
>>[!demostracion]- Solución
>> $\{e,r^2\}=Z(D_4)$, que es característico por **ejemplos de característicos**. Para lo segundo, $\langle r \rangle$ es cíclico y normal, porque tiene índice $2$, y por la aplicación de **característico de normal es normal**, sus subgrupos son normales en $D_4$.

>[!ejercicio] Ejercicio
> Sea $G=\mathbb{Z}_p \times \mathbb{Z}_p$ con $p$ primo. Demuestra que ningún subgrupo de orden $p$ es característico.
>>[!demostracion]- Solución
>> Escribimos $G$ con suma. Un subgrupo $H$ de orden $p$ es cíclico, $H=\langle v \rangle$ con $v \neq 0$. Elegimos $w \notin H$, que existe porque $|G|=p^2>p$, y sea $K=\langle w \rangle$, también de orden $p$. Como $H \cap K$ es un subgrupo de $K$ que no contiene a $w$, no es todo $K$, y por el **teorema de Lagrange** es $\{0\}$.
>>
>> Veamos que todo elemento de $G$ se escribe de forma única como $iv+jw$ con $0 \leq i,j<p$. Si $iv+jw=i'v+j'w$, entonces $(i-i')v=(j'-j)w \in H \cap K=\{0\}$, así que $i=i'$ y $j=j'$, porque $v$ y $w$ tienen orden $p$. Luego hay $p^2$ elementos de esa forma, que son todos.
>>
>> Sea $\varphi(iv+jw)=jv+iw$, que intercambia los coeficientes. Como las sumas se hacen coeficiente a coeficiente, módulo $p$, $\varphi$ es un homomorfismo, y es biyectiva porque $\varphi \circ \varphi$ es la identidad. Pero $\varphi(v)=w \notin H$, así que $\varphi(H) \neq H$. En el lenguaje del álgebra lineal, $G$ es un plano sobre $\mathbb{Z}_p$, $H$ es una recta y $\varphi$ es una función lineal invertible que la mueve.
