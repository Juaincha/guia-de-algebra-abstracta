---
description: Los cuerpos finitos, por qué todo cuerpo finito tiene p^n elementos, cómo se construyen con un polinomio irreducible, los ejemplos de 4, 8 y 9 elementos, y por qué sus elementos distintos de cero forman un grupo cíclico.
---
Los cuerpos $\mathbb{Z}_p$ de [[Definición de cuerpo]] son finitos, pero no son los únicos: en [[Polinomios irreducibles]], de la sección de anillos, construimos un cuerpo con $4$ elementos, que no es $\mathbb{Z}_4$. En este artículo vemos qué tamaños puede tener un cuerpo finito, cómo se construyen, y que su grupo multiplicativo siempre es cíclico. Los cuerpos finitos se usan en criptografía y en los códigos que corrigen errores, como los de los códigos QR.

## El tamaño

>[!general] Todo cuerpo finito tiene p^n elementos
>>[!teorema] Teorema
>> Si $K$ es un cuerpo finito, entonces $|K|=p^n$, donde $p=\mathrm{car}(K)$ es primo y $n=[K:\mathbb{Z}_p] \geq 1$.
>
>>[!demostracion] Demostración
>> Por **los cuerpos finitos tienen característica prima**, de [[Característica y cuerpo primo]], $\mathrm{car}(K)=p$ es primo, y $K$ contiene una copia de $\mathbb{Z}_p$, su cuerpo primo. Así, $K$ es una extensión de $\mathbb{Z}_p$, y por lo tanto un espacio vectorial sobre $\mathbb{Z}_p$. Como $K$ es finito, sus elementos lo generan, y por **de un generador se obtiene una base**, de [[Espacios vectoriales sobre un cuerpo]], tiene una base finita con $n$ elementos. Por el **tamaño de una extensión finita**, de [[Extensiones y grado]], $|K|=p^n$.

Así, no existen cuerpos con $6$, $10$ o $12$ elementos. Los tamaños posibles son $2,3,4,5,7,8,9,11,13,16,\dots$

## Cómo se construyen

En [[Elementos algebraicos y polinomio mínimo]] calculamos dentro de un cuerpo $K(\alpha)$ usando la regla $m(\alpha)=0$. Para construir un cuerpo finito no tenemos un cuerpo grande donde vivir, pero se puede usar esa misma regla como definición.

>[!general] Cuerpo de un polinomio irreducible
>>[!teorema] Teorema
>> Sea $m \in K[x]$ irreducible de grado $n$. Sea $L$ el conjunto de los polinomios de $K[x]$ de grado menor que $n$, junto con el $0$, con la suma usual y con el producto definido como el resto de dividir el producto usual por $m$. Luego $L$ es un cuerpo, la clase $\alpha$ del polinomio $x$ cumple $m(\alpha)=0$, y $[L:K]=n$, con base $1,\alpha,\dots,\alpha^{n-1}$.
>
>>[!demostracion] Demostración
>> La suma y el producto son cerrados en $L$ por la **división con resto** de [[Polinomios sobre un cuerpo]], y el producto está bien definido porque el resto es único, por la **unicidad del cociente y el resto**. Los axiomas de grupo de la suma y la distributividad valen porque valen para los polinomios y tomar el resto respeta sumas y productos: el resto de $f+g$ es la suma de los restos, y el resto de $f·g$ es el resto del producto de los restos, porque $f=q·m+r$ y $g=q'·m+r'$ dan $f·g=(\dots)·m+r·r'$. Por lo mismo, el producto de $L$ es asociativo y conmutativo, con neutro $1$. Falta el inverso: si $g \in L$ no es $0$, como $\deg g<n$, $m$ no divide a $g$, y por **la combinación que da uno**, $u·g+v·m=1$. Tomando restos, el resto de $u$ es un inverso de $g$ en $L$. Por último, $\alpha^n$ es el resto de $x^n$, y $m(\alpha)$ es el resto de dividir $m$ por $m$, que es $0$. Los polinomios de grado menor que $n$ son las combinaciones de $1,x,\dots,x^{n-1}$, de una única manera, así que $1,\alpha,\dots,\alpha^{n-1}$ es una base.

En el lenguaje de la sección de anillos, $L$ es el cociente $K[x]/\langle m \rangle$, que es un cuerpo porque $\langle m \rangle$ es un ideal maximal, como se ve en [[Dominios de ideales principales]]. Con $K=\mathbb{R}$ y $m=x^2+1$, la construcción da $\mathbb{C}$. Con $K=\mathbb{Z}_p$ y $m$ de grado $n$, da un cuerpo con $p^n$ elementos.

## Ejemplos

**El cuerpo de 4 elementos.** $x^2+x+1$ no tiene raíces en $\mathbb{Z}_2$, así que, por el **criterio de las raíces**, es irreducible. El cuerpo $\mathbb{F}_4=\{0,1,\alpha,\alpha+1\}$ se calcula con $\alpha^2=\alpha+1$, como en [[Polinomios irreducibles]].

Veamos cómo se calcula en $\mathbb{F}_4$ siguiendo la definición del teorema: para multiplicar $\alpha·(\alpha+1)$, se multiplican los polinomios, $x·(x+1)=x^2+x$, y se toma el resto de dividir por $m=x^2+x+1$, que es $x^2+x-(x^2+x+1)=-1=1$. Así, $\alpha(\alpha+1)=1$. La regla $\alpha^2=\alpha+1$ es un atajo para lo mismo: reemplazar $\alpha^2$ por $\alpha+1$ cada vez que aparece es restar múltiplos de $m(\alpha)=0$. La tabla de multiplicar completa de los elementos distintos de $0$ es

| $·$ | $1$ | $\alpha$ | $\alpha+1$ |
| --- | --- | --- | --- |
| $1$ | $1$ | $\alpha$ | $\alpha+1$ |
| $\alpha$ | $\alpha$ | $\alpha+1$ | $1$ |
| $\alpha+1$ | $\alpha+1$ | $1$ | $\alpha$ |

y en cada fila aparece el $1$, así que todo elemento distinto de $0$ tiene inverso, como dice el teorema.

**El cuerpo de 8 elementos.** $x^3+x+1$ es irreducible en $\mathbb{Z}_2[x]$, como vimos en un ejercicio de [[Polinomios sobre un cuerpo]]. El cuerpo $\mathbb{F}_8$ tiene los elementos $c_0+c_1\alpha+c_2\alpha^2$ con $c_i \in \mathbb{Z}_2$, y se calcula con $\alpha^3=\alpha+1$. Por ejemplo, $\alpha·(\alpha^2+1)=\alpha^3+\alpha=2\alpha+1=1$, así que $\alpha^{-1}=\alpha^2+1$.

**El cuerpo de 9 elementos.** $x^2+1$ no tiene raíces en $\mathbb{Z}_3$, porque $0+1=1$, $1+1=2$ y $4+1=5 \equiv 2$, así que es irreducible. El cuerpo $\mathbb{F}_9$ tiene los elementos $a+bi$ con $a,b \in \mathbb{Z}_3$ y la regla $i^2=-1$: son "los complejos módulo $3$".

## El grupo multiplicativo es cíclico

En $\mathbb{F}_9$, calculemos las potencias de $g=1+i$, recordando que $-1=2$ en $\mathbb{Z}_3$:

$$
g^2=1+2i+i^2=2i, \quad g^3=2i+2i^2=1+2i, \quad g^4=(2i)^2=-4=2,
$$

y entonces $g^5=2g=2+2i$, $g^6=2g^2=i$, $g^7=2g^3=2+i$ y $g^8=2·2=1$. Las ocho potencias recorren todos los elementos distintos de $0$, así que $\mathbb{F}_9 \setminus \{0\}$ es un grupo cíclico generado por $1+i$. Esto no es casualidad.

![[cuerpos-f9-ciclico.svg|Ocho nodos en un círculo con los elementos no nulos del cuerpo de nueve elementos, en el orden 1, 1 más i, 2i, 1 más 2i, 2, 2 más 2i, i, 2 más i, unidos por flechas que multiplican por 1 más i|440]]

*Multiplicar por $1+i$ recorre los ocho elementos distintos de $0$ de $\mathbb{F}_9$ antes de volver al $1$.*

La idea de la demostración se ve en un caso pequeño. Un grupo abeliano de orden $4$ es $\mathbb{Z}_4$ o $\mathbb{Z}_2 \times \mathbb{Z}_2$. En $\mathbb{Z}_2 \times \mathbb{Z}_2$ los cuatro elementos cumplen $2a=0$; escrito con producto, serían cuatro elementos con $a^2=1$. Pero en un cuerpo, $a^2=1$ significa que $a$ es raíz de $x^2-1$, que tiene a lo más dos raíces, $1$ y $-1$. Así que el grupo multiplicativo de $\mathbb{F}_5$ no puede ser $\mathbb{Z}_2 \times \mathbb{Z}_2$, y tiene que ser cíclico. La demostración general hace lo mismo con cada primo: un polinomio no tiene más raíces que su grado, y eso impide que el grupo se parta en dos copias del mismo primo.

>[!general] El grupo multiplicativo de un cuerpo finito es cíclico
>>[!teorema] Teorema
>> Si $K$ es un cuerpo finito, el grupo $(K \setminus \{0\},·)$ es cíclico.
>
>>[!demostracion] Demostración
>> Sea $G=K \setminus \{0\}$, que es un grupo abeliano finito. Por el **teorema fundamental de los grupos abelianos finitos**, de [[Grupos abelianos finitos]], $G \cong \mathbb{Z}_{p_1^{n_1}} \times \cdots \times \mathbb{Z}_{p_s^{n_s}}$ con los $p_i$ primos. Supongamos que dos de esos primos fueran iguales, digamos $p_1=p_2=r$. Cada uno de esos dos factores tiene un subgrupo cíclico de orden $r$, porque en $\mathbb{Z}_{r^k}$ el elemento $r^{k-1}$ tiene orden $r$, y el producto de esos dos subgrupos da $r^2$ elementos de $G$ cuyo orden divide a $r$, es decir, $r^2$ elementos $a \in K$ con $a^r=1$. Pero esos elementos son raíces del polinomio $x^r-1$, que por la **cantidad de raíces** de [[Polinomios sobre un cuerpo]] tiene a lo más $r$ raíces, y $r^2>r$. Luego los primos $p_i$ son distintos, y aplicando varias veces **producto de grupos cíclicos**, de [[Producto directo de grupos]], el producto es cíclico. Por lo tanto $G$ es cíclico.

Un generador de $K \setminus \{0\}$ se llama **elemento primitivo**. En $\mathbb{F}_9$, $1+i$ es primitivo, pero $i$ no lo es, porque $i^4=1$. En $\mathbb{F}_8$, como el grupo tiene orden $7$, que es primo, todo elemento distinto de $0$ y de $1$ es primitivo, por **grupos de orden primo** de [[Clases laterales y teorema de Lagrange]].

Para cada primo $p$ y cada $n \geq 1$ existe un cuerpo con $p^n$ elementos, y dos cuerpos con la misma cantidad de elementos son isomorfos. Lo demostramos en [[Existencia y unicidad de los cuerpos finitos]]. Por eso se habla de *el* cuerpo $\mathbb{F}_{p^n}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que en un cuerpo con $q$ elementos, todo $a$ cumple $a^q=a$.
>>[!demostracion]- Solución
>> Si $a=0$, es claro. Si $a \neq 0$, por el tercer ejercicio de [[Definición de cuerpo]], $a^{q-1}=1$, y multiplicando por $a$, $a^q=a$. Así, los $q$ elementos de $K$ son raíces del polinomio $x^q-x$.

>[!ejercicio] Ejercicio
> En $\mathbb{F}_8$, con $\alpha^3=\alpha+1$, calcula las potencias $\alpha^1,\dots,\alpha^7$ y comprueba que recorren los siete elementos distintos de $0$.
>>[!demostracion]- Solución
>> $\alpha^3=\alpha+1$, $\alpha^4=\alpha^2+\alpha$, $\alpha^5=\alpha^3+\alpha^2=\alpha^2+\alpha+1$, $\alpha^6=\alpha^3+\alpha^2+\alpha=\alpha^2+2\alpha+1=\alpha^2+1$, y $\alpha^7=\alpha^3+\alpha=2\alpha+1=1$. Las potencias $1,\alpha,\alpha^2,\alpha+1,\alpha^2+\alpha,\alpha^2+\alpha+1,\alpha^2+1$ son los siete elementos distintos de $0$.

>[!ejercicio] Ejercicio
> Demuestra que si $K$ es un cuerpo con $p^n$ elementos y $F$ es un subcuerpo de $K$, entonces $|F|=p^d$ con $d \mid n$.
>>[!demostracion]- Solución
>> $F$ es finito y tiene la misma característica que $K$, por un ejercicio de [[Característica y cuerpo primo]], así que contiene al mismo $\mathbb{Z}_p$, y por **todo cuerpo finito tiene p^n elementos**, $|F|=p^d$ con $d=[F:\mathbb{Z}_p]$. Por la **ley de la torre**, $n=[K:\mathbb{Z}_p]=[K:F]·d$, así que $d \mid n$. Por ejemplo, $\mathbb{F}_8$ no contiene a $\mathbb{F}_4$, porque $2 \nmid 3$.
