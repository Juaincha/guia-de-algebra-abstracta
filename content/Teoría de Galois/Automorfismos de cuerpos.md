---
description: "Los automorfismos de un cuerpo que dejan fijo a un subcuerpo, por qué forman un grupo, por qué mandan raíces de un polinomio en raíces del mismo polinomio, y los ejemplos de Q(√2), C y Q(∛2)."
---
La teoría de Galois estudia las simetrías de las raíces de un polinomio. Por ejemplo, $\sqrt{2}$ y $-\sqrt{2}$ son las dos raíces de $x^2-2$, y desde $\mathbb{Q}$ son indistinguibles: cualquier igualdad con coeficientes racionales que cumpla una la cumple la otra. Esas simetrías forman un grupo, y la idea de Galois fue que la estructura de ese grupo dice cómo se pueden resolver las ecuaciones.

## La convención de esta sección

Para evitar complicaciones técnicas, en toda la sección **los cuerpos son subcuerpos de $\mathbb{C}$**. Todos contienen a $\mathbb{Q}$, por [[Característica y cuerpo primo]], y todo polinomio se puede factorizar en $\mathbb{C}$, por un resultado que se demuestra en [[Teorema fundamental del álgebra]]:

>[!general] Teorema fundamental del álgebra
>>[!teorema] Teorema
>> Todo polinomio con coeficientes complejos y grado $n \geq 1$ tiene una raíz en $\mathbb{C}$. En consecuencia, se escribe como $c(x-\alpha_1)\cdots(x-\alpha_n)$ con $c,\alpha_i \in \mathbb{C}$.

La segunda parte sale de la primera y del **teorema del factor** de [[Polinomios sobre un cuerpo]], sacando una raíz a la vez.

Recordemos también, de [[Extensiones y grado]] y [[Elementos algebraicos y polinomio mínimo]]: si $K \subseteq L$ son cuerpos, $L/K$ es una **extensión**, su **grado** $[L:K]$ es la dimensión de $L$ como espacio vectorial sobre $K$, y $K(\alpha)$ es el subcuerpo más pequeño que contiene a $K$ y a $\alpha$. Si $\alpha$ es algebraico sobre $K$, su **polinomio mínimo** $m$ es el polinomio mónico de menor grado en $K[x]$ con raíz $\alpha$; es irreducible, divide a todo polinomio de $K[x]$ con raíz $\alpha$, y $[K(\alpha):K]=\deg m$.

## Automorfismos

>[!definicion] Definición
> Un **automorfismo** de un cuerpo $L$ es una función biyectiva $\sigma: L \to L$ tal que $\sigma(a+b)=\sigma(a)+\sigma(b)$, $\sigma(ab)=\sigma(a)\sigma(b)$ y $\sigma(1)=1$. Si $K \subseteq L$ es un subcuerpo, $\mathrm{Aut}(L/K)$ es el conjunto de los automorfismos $\sigma$ de $L$ que dejan fijo a cada elemento de $K$, es decir, con $\sigma(a)=a$ para todo $a \in K$.

>[!general] Los automorfismos forman un grupo
>>[!teorema] Teorema
>> $\mathrm{Aut}(L/K)$ es un grupo con la composición.
>
>>[!demostracion] Demostración
>> La identidad está en $\mathrm{Aut}(L/K)$. Si $\sigma,\tau \in \mathrm{Aut}(L/K)$, la composición $\sigma \circ \tau$ es biyectiva, respeta las operaciones y deja fijo a $K$, porque $\sigma(\tau(a))=\sigma(a)=a$. La inversa $\sigma^{-1}$ también respeta las operaciones: si $x=\sigma(a)$ e $y=\sigma(b)$, entonces $\sigma^{-1}(x+y)=\sigma^{-1}(\sigma(a+b))=a+b=\sigma^{-1}(x)+\sigma^{-1}(y)$, y lo mismo con el producto; y deja fijo a $K$, porque $\sigma(a)=a$ da $a=\sigma^{-1}(a)$. La composición es asociativa. Por lo tanto es un grupo, que es un subgrupo del grupo de las biyecciones de $L$, como en [[Teorema de Cayley]].

Todo automorfismo deja fijo a $\mathbb{Q}$: deja fijo a $1$, y por lo tanto a los enteros, que son sumas de unos y sus opuestos, y a sus cocientes. Por eso $\mathrm{Aut}(L)=\mathrm{Aut}(L/\mathbb{Q})$.

## Los automorfismos permutan raíces

La propiedad que hace funcionar toda la teoría es esta.

>[!general] Un automorfismo manda raíces en raíces
>>[!teorema] Teorema
>> Sean $\sigma \in \mathrm{Aut}(L/K)$, $f \in K[x]$ y $\alpha \in L$ una raíz de $f$. Luego $\sigma(\alpha)$ también es raíz de $f$.
>
>>[!demostracion] Demostración
>> Sea $f=c_0+c_1x+\cdots+c_nx^n$ con $c_i \in K$. Como $\sigma$ respeta sumas y productos y deja fijos a los $c_i$:
>>
>> $$
>> f(\sigma(\alpha))=\sum_i c_i\,\sigma(\alpha)^i=\sum_i \sigma(c_i)\,\sigma(\alpha^i)=\sigma\left(\sum_i c_i\alpha^i\right)=\sigma(f(\alpha))=\sigma(0)=0.
>> $$

El teorema sirve sobre todo para descartar candidatos. Por ejemplo, no hay ningún automorfismo de $\mathbb{Q}(\sqrt{2},\sqrt{3})$ con $\sigma(\sqrt{2})=\sqrt{3}$, aunque los dos números "se parecen": como $\sqrt{2}$ es raíz de $x^2-2$, su imagen también tiene que serlo, y $\sqrt{3}$ no lo es. Directamente, $\sigma(\sqrt{2})^2=\sigma(\sqrt{2}^2)=\sigma(2)=2$, mientras que $\sqrt{3}^2=3$. Un automorfismo puede mover un número, pero solo a otro que cumpla exactamente las mismas ecuaciones con coeficientes en $K$.

>[!general] Automorfismos de K(α)
>>[!teorema] Teorema
>> Sea $\alpha$ algebraico sobre $K$ con polinomio mínimo $m$. Todo $\sigma \in \mathrm{Aut}(K(\alpha)/K)$ queda determinado por $\sigma(\alpha)$, que es una raíz de $m$ en $K(\alpha)$. En particular, $|\mathrm{Aut}(K(\alpha)/K)| \leq \deg m=[K(\alpha):K]$.
>
>>[!demostracion] Demostración
>> Por la **base de $K(\alpha)$**, de [[Elementos algebraicos y polinomio mínimo]], todo elemento de $K(\alpha)$ es $c_0+c_1\alpha+\cdots+c_{n-1}\alpha^{n-1}$ con $c_i \in K$, y $\sigma$ lo manda en $c_0+c_1\sigma(\alpha)+\cdots+c_{n-1}\sigma(\alpha)^{n-1}$. Así, $\sigma$ queda determinado por $\sigma(\alpha)$, que por el teorema anterior es raíz de $m$. Como $m$ tiene a lo más $n=\deg m$ raíces, por la **cantidad de raíces** de [[Polinomios sobre un cuerpo]], hay a lo más $n$ automorfismos.

El teorema da una lista de candidatos, uno por cada raíz de $m$, pero la desigualdad puede ser estricta por una razón concreta: $\sigma(\alpha)$ tiene que ser una raíz de $m$ que **esté en $K(\alpha)$**, porque $\sigma$ va de $K(\alpha)$ en sí mismo. Si algunas raíces de $m$ quedan fuera de $K(\alpha)$, esos candidatos se pierden. Los ejemplos que siguen muestran los dos casos: en el primero todas las raíces están en el cuerpo, y en el último faltan dos de las tres.

![[galois-automorfismos-candidatos.svg|Dos planos complejos con el eje real resaltado en azul; en el primero, las raíces raíz de 2 y menos raíz de 2 están sobre el eje real, en verde, y dos flechas naranjas marcadas sigma las intercambian; en el segundo, la raíz cúbica de 2 está sobre el eje real, en verde, y las otras dos raíces, raíz cúbica de 2 por omega y por omega cuadrado, están fuera del eje, como círculos grises vacíos|640]]

*Los candidatos para $\sigma(\alpha)$. El eje real, en azul, contiene a $\mathbb{Q}(\sqrt{2})$ y a $\mathbb{Q}(\sqrt[3]{2})$. A la izquierda, las dos raíces de $x^2-2$ están en el cuerpo, en verde, y la conjugación $\sigma$, en naranjo, las intercambia. A la derecha, de las tres raíces de $x^3-2$ solo la verde está en el cuerpo; las otras dos, en gris, están fuera, y esos candidatos se pierden.*

## Ejemplos

**$\mathbb{Q}(\sqrt{2})$.** El polinomio mínimo de $\sqrt{2}$ es $x^2-2$, con raíces $\pm\sqrt{2}$, ambas en $\mathbb{Q}(\sqrt{2})$. Además de la identidad está la conjugación $\sigma(a+b\sqrt{2})=a-b\sqrt{2}$, que en [[Subcuerpos y homomorfismos de cuerpos]] vimos que es un automorfismo. Por ejemplo, $(1+\sqrt{2})(3+\sqrt{2})=5+4\sqrt{2}$, y al cambiar el signo de $\sqrt{2}$ en todas partes la igualdad sigue siendo cierta: $(1-\sqrt{2})(3-\sqrt{2})=5-4\sqrt{2}$. Eso es lo que significa que $\sqrt{2}$ y $-\sqrt{2}$ sean indistinguibles desde $\mathbb{Q}$. Luego $\mathrm{Aut}(\mathbb{Q}(\sqrt{2})/\mathbb{Q})=\{\mathrm{id},\sigma\} \cong \mathbb{Z}_2$, y tiene tantos elementos como el grado.

**$\mathbb{C}$ sobre $\mathbb{R}$.** Como $\mathbb{C}=\mathbb{R}(i)$, y el polinomio mínimo de $i$ es $x^2+1$, un automorfismo manda $i$ en $i$ o en $-i$. Los dos casos son la identidad y la conjugación compleja, así que $\mathrm{Aut}(\mathbb{C}/\mathbb{R}) \cong \mathbb{Z}_2$.

**$\mathbb{Q}(\sqrt[3]{2})$.** El polinomio mínimo de $\sqrt[3]{2}$ es $x^3-2$, de grado $3$. Sus raíces son $\sqrt[3]{2}$, $\sqrt[3]{2}\,\omega$ y $\sqrt[3]{2}\,\omega^2$, donde $\omega=\frac{-1+i\sqrt{3}}{2}$ cumple $\omega^3=1$. Solo la primera es real, y $\mathbb{Q}(\sqrt[3]{2}) \subseteq \mathbb{R}$, así que todo automorfismo manda $\sqrt[3]{2}$ en sí mismo: $\mathrm{Aut}(\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q})=\{\mathrm{id}\}$, con un solo elemento aunque el grado es $3$. Al cuerpo le faltan raíces para tener simetrías. En [[Cuerpo de descomposición]] arreglamos esto agregando todas las raíces.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\mathrm{Aut}(\mathbb{Q}(\sqrt{2},\sqrt{3})/\mathbb{Q})$ tiene a lo más $4$ elementos.
>>[!demostracion]- Solución
>> Un automorfismo $\sigma$ manda $\sqrt{2}$ en una raíz de $x^2-2$, es decir, en $\pm\sqrt{2}$, y $\sqrt{3}$ en $\pm\sqrt{3}$. Como todo elemento de $\mathbb{Q}(\sqrt{2},\sqrt{3})$ es de la forma $a+b\sqrt{2}+c\sqrt{3}+d\sqrt{2}\sqrt{3}$, por la [[Ley de la torre]], $\sigma$ queda determinado por $\sigma(\sqrt{2})$ y $\sigma(\sqrt{3})$, y hay a lo más $2·2=4$ posibilidades. En [[Teorema fundamental de Galois]] veremos que las cuatro son automorfismos.

>[!ejercicio] Ejercicio
> Sea $\sigma$ un automorfismo de $\mathbb{R}$. Demuestra que si $a \geq 0$, entonces $\sigma(a) \geq 0$.
>>[!demostracion]- Solución
>> Si $a \geq 0$, entonces $a=b^2$ con $b=\sqrt{a} \in \mathbb{R}$, y $\sigma(a)=\sigma(b)^2 \geq 0$. (Con un poco más de trabajo, esto muestra que $\sigma$ respeta el orden y que el único automorfismo de $\mathbb{R}$ es la identidad.)

>[!ejercicio] Ejercicio
> Demuestra que $\mathrm{Aut}(\mathbb{Q}(i)/\mathbb{Q})$ tiene exactamente $2$ elementos.
>>[!demostracion]- Solución
>> Por **automorfismos de $K(\alpha)$**, hay a lo más $2$, porque el polinomio mínimo de $i$ es $x^2+1$. La conjugación compleja restringida a $\mathbb{Q}(i)$, $a+bi \mapsto a-bi$, es un automorfismo distinto de la identidad, porque respeta sumas y productos y es su propia inversa. Luego son exactamente $2$.
