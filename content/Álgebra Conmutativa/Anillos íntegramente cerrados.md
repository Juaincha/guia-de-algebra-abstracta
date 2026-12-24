---
description: "Los dominios íntegramente cerrados, que ya contienen todos los elementos enteros de su cuerpo de fracciones: todo dominio de factorización única lo es, Z[√-3] no lo es, y la clausura entera de un dominio, como Z[ω] para Z[√-3] o K[t] para la cúspide, es el arreglo natural."
---
En [[Enteros algebraicos]] vimos que los únicos racionales que son enteros algebraicos son los enteros: $\mathbb{Z}$ no tiene "huecos" dentro de $\mathbb{Q}$. En cambio, en [[Elementos enteros]] vimos que el anillo $K[t^2,t^3]$ sí tiene un hueco: el elemento $t$, que está en su cuerpo de fracciones y es entero, pero no está en el anillo. En este artículo vemos qué anillos no tienen huecos, por qué la factorización única los evita, y cómo taparlos.

En todo el artículo, $D$ es un dominio de integridad y $K$ es su cuerpo de fracciones, como en [[Cuerpo de fracciones]]. Entero significa entero sobre $D$.

## La definición

>[!definicion] Definición
> $D$ es **íntegramente cerrado** si todo elemento de $K$ que es entero sobre $D$ ya está en $D$.

Así, $\mathbb{Z}$ es íntegramente cerrado, por **los enteros algebraicos racionales son enteros** de [[Enteros algebraicos]], y $K[t^2,t^3]$ no lo es.

## La factorización única tapa los huecos

La demostración de que $\mathbb{Z}$ es íntegramente cerrado usó el **criterio de las raíces**: si $\frac{p}{q}$ en forma reducida es raíz de un polinomio mónico, $q$ divide a $1$. La misma idea funciona en cualquier dominio donde las fracciones se puedan reducir.

>[!general] Los DFU son íntegramente cerrados
>>[!teorema] Teorema
>> Todo dominio de factorización única, como en [[Factorización única]], es íntegramente cerrado.
>
>>[!demostracion] Demostración
>> Sea $\alpha \in K$ entero sobre $D$. Escribamos $\alpha=\frac{a}{b}$ con $a,b \in D$, $b \neq 0$, y simplifiquemos: mientras un irreducible divida a $a$ y a $b$, lo cancelamos. Como $b$ tiene una cantidad finita de factores irreducibles, el proceso termina, y $a$ y $b$ no tienen factores irreducibles comunes.
>>
>> Sea $\alpha^n+c_{n-1}\alpha^{n-1}+\cdots+c_0=0$ con $c_i \in D$. Multiplicando por $b^n$,
>>
>> $$
>> a^n=-b\,\big(c_{n-1}a^{n-1}+c_{n-2}a^{n-2}b+\cdots+c_0b^{n-1}\big).
>> $$
>>
>> Si $b$ no fuera una unidad, tendría un factor irreducible $p$. En un DFU, todo irreducible es primo, por un ejercicio de [[Factorización única]], así que $p \mid a^n$ implica $p \mid a$. Eso contradice que $a$ y $b$ no tengan factores comunes. Luego $b$ es una unidad, y $\alpha=a\,b^{-1} \in D$.

Por el teorema, $\mathbb{Z}$, $K[x]$, $\mathbb{Z}[i]$ y $\mathbb{Z}[\sqrt{-2}]$ son íntegramente cerrados, porque son DFU.

## Un anillo con un hueco

En $\mathbb{Z}[\sqrt{-3}]$ falta un entero: la raíz cúbica de la unidad $\omega=\frac{-1+\sqrt{-3}}{2}$ es raíz de $x^2+x+1$, que es mónico con coeficientes enteros, y está en el cuerpo de fracciones $\mathbb{Q}(\sqrt{-3})$, pero no en $\mathbb{Z}[\sqrt{-3}]$, por el $2$ del denominador. Así, $\mathbb{Z}[\sqrt{-3}]$ no es íntegramente cerrado, y por el teorema, **no es un DFU**. En efecto, $4$ tiene dos factorizaciones en irreducibles:

$$
4=2·2=(1+\sqrt{-3})(1-\sqrt{-3}).
$$

Todos estos factores tienen norma $4$, y en $\mathbb{Z}[\sqrt{-3}]$ no hay elementos de norma $2$, porque $a^2+3b^2=2$ no tiene soluciones, así que son irreducibles. Y $2$ no es asociado de $1 \pm \sqrt{-3}$, porque las únicas unidades son $\pm 1$.

Agregando el elemento que falta, el anillo $\mathbb{Z}[\omega]$ sí es un DFU, porque es euclidiano, como $\mathbb{Z}[i]$. Ahí, $2$ es primo, y $1+\sqrt{-3}=2(1+\omega)=-2\omega^2$ es $2$ por una unidad, así que las dos factorizaciones de $4$ son la misma.

![[conmutativa-z-raiz-menos-3.svg|Una red de puntos del plano complejo con forma de triángulos equiláteros, los elementos de Z de omega; algunos puntos, los de Z de raíz de menos 3, están rellenos, y otros, como omega y omega más 1, están vacíos; los rellenos forman una red rectangular que deja huecos en el centro de algunos rectángulos|440]]

*Los puntos de $\mathbb{Z}[\omega]$. Los rellenos forman $\mathbb{Z}[\sqrt{-3}]$, y los vacíos, como $\omega$, son los enteros que le faltan.*

## Tapar los huecos

Hay una forma natural de arreglar un anillo con huecos: agregarle todos los elementos enteros de su cuerpo de fracciones. Para que eso funcione, hace falta que el resultado ya no tenga huecos, y eso sale de un teorema sobre enteros de enteros.

>[!general] Entero sobre enteros es entero
>>[!teorema] Teorema
>> Sean $A \subseteq B$ dominios. Si $c \in B$ es raíz de un polinomio mónico cuyos coeficientes son enteros sobre $A$, entonces $c$ es entero sobre $A$.
>
>>[!demostracion] Demostración
>> Sea $c^n+b_{n-1}c^{n-1}+\cdots+b_0=0$ con los $b_i$ enteros sobre $A$, de grados $d_i$. Sea $M$ el $A$-submódulo generado por los productos $b_0^{e_0}\cdots b_{n-1}^{e_{n-1}}c^{f}$ con $0 \leq e_i<d_i$ y $0 \leq f<n$, que son finitos y contienen a $1$. Multiplicar por $b_i$ no se sale de $M$: si el exponente $e_i$ sube a $d_i$, la ecuación mónica de $b_i$ escribe $b_i^{d_i}$ como combinación, con coeficientes en $A$, de $1,b_i,\dots,b_i^{d_i-1}$, y cada término vuelve a ser un generador de $M$ por un elemento de $A$. Multiplicar por $c$ tampoco se sale: si el exponente de $c$ sube a $n$, en un generador $\beta c^{n-1}$, con $\beta$ el producto de potencias de los $b_i$, la ecuación de $c$ da
>> $$
>> \beta c^n=-\sum_{i=0}^{n-1}b_i\,\beta c^i,
>> $$
>> y cada $\beta c^i$ está en $M$, así que $b_i\,\beta c^i$ también, por lo anterior. Por el **criterio de los módulos** de [[Elementos enteros]], $c$ es entero sobre $A$.

>[!general] La clausura entera es íntegramente cerrada
>>[!teorema] Teorema
>> Sea $\bar{D}$ el conjunto de los elementos de $K$ enteros sobre $D$. Entonces $\bar{D}$ es un anillo que contiene a $D$, tiene el mismo cuerpo de fracciones $K$, y es íntegramente cerrado.
>
>>[!demostracion] Demostración
>> Es un anillo por **la clausura entera es un anillo**, de [[Elementos enteros]], y $D \subseteq \bar{D} \subseteq K$, así que su cuerpo de fracciones es $K$. Si $c \in K$ es entero sobre $\bar{D}$, por el teorema anterior es entero sobre $D$, así que $c \in \bar{D}$.

**Ejemplos.**
- La clausura entera de $\mathbb{Z}[\sqrt{-3}]$ es $\mathbb{Z}[\omega]$, que es el anillo de enteros de $\mathbb{Q}(\sqrt{-3})$, por **anillo de enteros de un cuerpo cuadrático** de [[Cuerpos cuadráticos]].
- La clausura entera de $K[t^2,t^3]$ es $K[t]$: contiene a $t$, y $K[t]$ es un DFU con el mismo cuerpo de fracciones $K(t)$, así que no se puede agrandar más. Geométricamente, es pasar de la curva con cúspide a la recta.
- En general, el anillo de enteros $\mathcal{O}_K$ de un cuerpo de números $K$ es la clausura entera de $\mathbb{Z}$ en $K$, y por el teorema es íntegramente cerrado. Esa es una de las tres propiedades que hacen de $\mathcal{O}_K$ un dominio de Dedekind, como se cuenta en [[Factorización de ideales]].

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Z}[\sqrt{5}]$ no es íntegramente cerrado y encuentra su clausura entera.
>>[!demostracion]- Solución
>> La razón áurea $\varphi=\frac{1+\sqrt{5}}{2}$ es raíz de $x^2-x-1$ y está en $\mathbb{Q}(\sqrt{5})$, pero no en $\mathbb{Z}[\sqrt{5}]$. Como $5 \equiv 1 \pmod 4$, por **anillo de enteros de un cuerpo cuadrático**, los enteros de $\mathbb{Q}(\sqrt{5})$ son $\mathbb{Z}[\varphi]$, y esa es la clausura entera.

>[!ejercicio] Ejercicio
> Encuentra la clausura entera de $\mathbb{Z}[2i]$.
>>[!demostracion]- Solución
>> Su cuerpo de fracciones es $\mathbb{Q}(i)$, porque $i=\frac{2i}{2}$. Los enteros de $\mathbb{Q}(i)$ son $\mathbb{Z}[i]$, por **anillo de enteros de un cuerpo cuadrático** con $d=-1$. Así, la clausura entera es $\mathbb{Z}[i]$: le faltaban, por ejemplo, $i$ y $1+i$.

>[!ejercicio] Ejercicio
> Demuestra que si $D$ es íntegramente cerrado y $\alpha \in K$ cumple $\alpha^n \in D$ para algún $n \geq 1$, entonces $\alpha \in D$.
>>[!demostracion]- Solución
>> $\alpha$ es raíz de $x^n-\alpha^n$, que es mónico con coeficientes en $D$, así que es entero, y como $D$ es íntegramente cerrado, $\alpha \in D$. En $K[t^2,t^3]$, que no es íntegramente cerrado, esto falla: $t^2$ está en el anillo y $t$ no.
