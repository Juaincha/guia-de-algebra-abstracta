---
description: Los homomorfismos de anillos, que respetan la suma, la multiplicación y el uno, su núcleo, que es un ideal, y el primer teorema de isomorfía para anillos, con la reducción módulo n y la evaluación de polinomios como ejemplos.
---
En [[Homomorfismos e isomorfismos]] vimos que un homomorfismo de grupos es una función que respeta la operación. Un homomorfismo de anillos respeta las dos operaciones y el uno. Como en particular es un homomorfismo de los grupos aditivos, todo lo que sabemos de homomorfismos de grupos se aplica, y solo hay que agregar lo que dice la multiplicación. En todo el artículo, $R$ y $S$ son anillos conmutativos.

## Definición

>[!definicion] Definición
> Un **homomorfismo de anillos** es una función $\varphi: R \to S$ tal que, para todo $a,b \in R$:
> 1. $\varphi(a+b)=\varphi(a)+\varphi(b)$.
> 2. $\varphi(a·b)=\varphi(a)·\varphi(b)$.
> 3. $\varphi(1)=1$.
>
> Si además es biyectivo, es un **isomorfismo de anillos**, y decimos que $R$ y $S$ son **isomorfos**, $R \cong S$.

Por la primera condición, $\varphi$ es un homomorfismo de $(R,+)$ en $(S,+)$, así que, por las **propiedades de los homomorfismos**, $\varphi(0)=0$ y $\varphi(-a)=-\varphi(a)$. La tercera condición no se deduce de las otras dos: la función $\varphi: \mathbb{Z} \to \mathbb{Z} \times \mathbb{Z}$ con $\varphi(n)=(n,0)$ respeta la suma y la multiplicación, pero $\varphi(1)=(1,0)$ no es el neutro $(1,1)$.

Tampoco basta respetar la suma. La función $f: \mathbb{Z} \to \mathbb{Z}$, $f(a)=2a$, es un homomorfismo de grupos aditivos, pero no de anillos: $f(2·3)=12$, mientras que $f(2)·f(3)=4·6=24$, y además $f(1)=2 \neq 1$. La multiplicación es una restricción fuerte, y por eso hay muchos menos homomorfismos de anillos que de grupos, como muestra el teorema de la sección siguiente.

Un isomorfismo de anillos es un renombramiento: si $\varphi: R \to S$ es un isomorfismo, las tablas de suma y de multiplicación de $S$ son las de $R$ con cada $a$ cambiado por $\varphi(a)$. Por eso dos anillos isomorfos tienen las mismas propiedades algebraicas: si uno es un dominio o un cuerpo, el otro también, y $\varphi$ manda unidades en unidades, porque $a·b=1$ implica $\varphi(a)·\varphi(b)=\varphi(1)=1$.

## Ejemplos

- **Reducción módulo $n$.** La función $\pi: \mathbb{Z} \to \mathbb{Z}_n$, $\pi(a)=[a]$, es un homomorfismo de anillos, porque $[a+b]=[a]+[b]$, $[a·b]=[a]·[b]$ y $\pi(1)=[1]$.
- **La proyección al cociente.** Más en general, si $I \trianglelefteq R$, la función $\pi: R \to R/I$, $\pi(a)=a+I$, es un homomorfismo de anillos, por la definición de las operaciones de [[Anillos cociente]].
- **Evaluar un polinomio.** Sea $c \in \mathbb{R}$. La función $\mathrm{ev}_c: \mathbb{R}[x] \to \mathbb{R}$ que manda cada polinomio $p$ a su valor $p(c)$ es un homomorfismo de anillos, porque el valor de una suma o de un producto de polinomios en $c$ es la suma o el producto de los valores, y el polinomio constante $1$ vale $1$. Por ejemplo, con $p=x+1$, $q=x-1$ y $c=2$: $pq=x^2-1$ vale $3$ en $2$, que es $p(2)·q(2)=3·1$.
- **Conjugación compleja.** La función $\mathbb{C} \to \mathbb{C}$, $z \mapsto \overline{z}$, es un isomorfismo de anillos, porque $\overline{z+w}=\overline{z}+\overline{w}$, $\overline{zw}=\overline{z}·\overline{w}$ y $\overline{1}=1$.

## El homomorfismo que sale de Z

Para $n \in \mathbb{N}$ y $a$ en un anillo $S$, escribimos $n·a=a+\cdots+a$, con $n$ sumandos, $0·a=0$ y $(-n)·a=-(n·a)$, como en la notación aditiva de [[Grupo aditivo de enteros mod n]]. Por ejemplo, en $\mathbb{Z}_6$, $4·[1]=[4]$, y en $M_2(\mathbb{R})$, $3·I=\begin{pmatrix} 3 & 0 \\ 0 & 3 \end{pmatrix}$.

>[!general] El único homomorfismo que sale de Z
>>[!teorema] Teorema
>> Sea $S$ un anillo. Existe un único homomorfismo de anillos $\mathbb{Z} \to S$, que es $n \mapsto n·1$.
>
>>[!demostracion] Demostración
>> _Unicidad._ Sea $\varphi: \mathbb{Z} \to S$ un homomorfismo. Como $\varphi(1)=1$ y $\varphi$ respeta la suma, para $n \in \mathbb{N}$, $\varphi(n)=\varphi(1+\cdots+1)=\varphi(1)+\cdots+\varphi(1)=n·1$. Además, $\varphi(0)=0$ y $\varphi(-n)=-\varphi(n)=(-n)·1$. Luego $\varphi$ está obligada a ser $n \mapsto n·1$.
>>
>> _Existencia._ La función $n \mapsto n·1$ respeta la suma, porque $(m+n)·1=m·1+n·1$, que es la **suma de exponentes enteros** de [[Propiedades básicas]] escrita en notación aditiva. Manda $1$ en $1$. Para el producto, si $m,n \geq 0$, por la distributividad,
>> $$
>> (m·1)·(n·1)=(1+\cdots+1)·(1+\cdots+1)=\underbrace{1·1+\cdots+1·1}_{mn \text{ sumandos}}=(mn)·1,
>> $$
>> y si alguno es negativo, se usan las **reglas de los signos** de [[Definición de anillo]]: por ejemplo, $((-m)·1)·(n·1)=-((m·1)·(n·1))=-((mn)·1)=(-mn)·1$.

Por ejemplo, el único homomorfismo $\mathbb{Z} \to \mathbb{Z}_n$ es la reducción módulo $n$, porque $a·[1]=[a]$. Este homomorfismo es el que define la característica de un cuerpo, en [[Característica y cuerpo primo]].

## El núcleo es un ideal

>[!definicion] Definición
> El **núcleo** de un homomorfismo de anillos $\varphi: R \to S$ es $\ker \varphi=\{a \in R \mid \varphi(a)=0\}$.

Es el núcleo de $\varphi$ como homomorfismo de los grupos aditivos, así que, por **el núcleo y la imagen son subgrupos**, es un subgrupo de $(R,+)$, y por **inyectividad y núcleo**, $\varphi$ es inyectivo si y solo si $\ker \varphi=\{0\}$. Lo nuevo es que absorbe la multiplicación.

>[!general] El núcleo es un ideal
>>[!teorema] Teorema
>> Sea $\varphi: R \to S$ un homomorfismo de anillos. Luego $\ker \varphi \trianglelefteq R$.
>
>>[!demostracion] Demostración
>> Ya sabemos que $\ker \varphi$ es un subgrupo aditivo. Sean $r \in R$ y $a \in \ker \varphi$. Luego, por **multiplicar por cero**, $\varphi(r·a)=\varphi(r)·\varphi(a)=\varphi(r)·0=0$, así que $r·a \in \ker \varphi$. Por lo tanto $\ker \varphi$ es un ideal.

Así como en los grupos los núcleos son subgrupos normales, en los anillos los núcleos son ideales. Y al revés, todo ideal $I$ es un núcleo: el de la proyección $\pi: R \to R/I$, porque $\pi(a)=I$ si y solo si $a \in I$.

## El primer teorema de isomorfía

>[!general] Primer teorema de isomorfía para anillos
>>[!teorema] Teorema
>> Sea $\varphi: R \to S$ un homomorfismo de anillos y sea $K=\ker \varphi$. Luego la función $\overline{\varphi}: R/K \to \mathrm{Im}\,\varphi$, definida por $\overline{\varphi}(a+K)=\varphi(a)$, es un isomorfismo de anillos. En particular, $R/\ker \varphi \cong \mathrm{Im}\,\varphi$.
>
>>[!demostracion] Demostración
>> Por el [[Primer teorema de isomorfía]] para grupos, aplicado a los grupos aditivos, $\overline{\varphi}$ está bien definida, es biyectiva y respeta la suma. Respeta la multiplicación, porque $\overline{\varphi}((a+K)·(b+K))=\overline{\varphi}(ab+K)=\varphi(ab)=\varphi(a)·\varphi(b)=\overline{\varphi}(a+K)·\overline{\varphi}(b+K)$, y manda el uno al uno, porque $\overline{\varphi}(1+K)=\varphi(1)=1$. Por lo tanto $\overline{\varphi}$ es un isomorfismo de anillos.

Notemos que la imagen $\mathrm{Im}\,\varphi$ es un subanillo de $S$: contiene a $\varphi(1)=1$, y por las dos primeras condiciones es cerrada bajo la resta y la multiplicación.

## Ejemplos del teorema

**$\mathbb{Z}/n\mathbb{Z} \cong \mathbb{Z}_n$.** La reducción módulo $n$ es sobreyectiva y su núcleo son los $a$ con $[a]=[0]$, es decir, $n\mathbb{Z}$. El teorema dice que $\mathbb{Z}/n\mathbb{Z} \cong \mathbb{Z}_n$ como anillos, lo que ya habíamos visto en [[Anillos cociente]].

**Un cociente de $\mathbb{Z}_{12}$.** Sea $\psi: \mathbb{Z}_{12} \to \mathbb{Z}_4$, $\psi([k]_{12})=[k]_4$, que en el ejercicio de [[Primer teorema de isomorfía]] vimos que está bien definida y es un homomorfismo de grupos sobreyectivo con núcleo $\langle [4]_{12} \rangle$. Además, $\psi([a]_{12}·[b]_{12})=[ab]_4=[a]_4·[b]_4$ y $\psi([1]_{12})=[1]_4$, así que es un homomorfismo de anillos. El teorema dice que $\mathbb{Z}_{12}/\langle [4] \rangle \cong \mathbb{Z}_4$ como anillos.

**Evaluar en un punto.** El homomorfismo $\mathrm{ev}_0: \mathbb{R}[x] \to \mathbb{R}$, que manda $p$ a $p(0)$, es sobreyectivo, porque el polinomio constante $c$ vale $c$. Su núcleo son los polinomios con término constante $0$, que son los múltiplos de $x$, es decir, $\langle x \rangle$. El teorema dice que $\mathbb{R}[x]/\langle x \rangle \cong \mathbb{R}$: al declarar $x=0$, de un polinomio solo queda su término constante.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que no existe un homomorfismo de anillos de $\mathbb{Z}_5$ en $\mathbb{Z}$.
>>[!demostracion]- Solución
>> Supongamos que $\varphi: \mathbb{Z}_5 \to \mathbb{Z}$ es un homomorfismo de anillos. Como $[5]=[0]$ en $\mathbb{Z}_5$ y $\varphi$ respeta la suma, $0=\varphi([0])=\varphi([1]+[1]+[1]+[1]+[1])=5·\varphi([1])=5·1=5$, lo cual es falso. Por lo tanto no existe tal homomorfismo.

>[!ejercicio] Ejercicio
> Sea $\varphi: K \to S$ un homomorfismo de anillos, donde $K$ es un cuerpo y $S$ no es el anillo cero. Demuestra que $\varphi$ es inyectivo.
>>[!demostracion]- Solución
>> Por **el núcleo es un ideal**, $\ker \varphi \trianglelefteq K$, y por **los ideales de un cuerpo** de [[Subanillos e ideales]], $\ker \varphi=\{0\}$ o $\ker \varphi=K$. Si fuera $K$, tendríamos $1=\varphi(1)=0$ en $S$, y por **el anillo cero**, $S=\{0\}$, lo cual contradice la hipótesis. Luego $\ker \varphi=\{0\}$, y $\varphi$ es inyectivo.

>[!ejercicio] Ejercicio
> Demuestra que la función $\mathbb{Z} \to \mathbb{Z}_2 \times \mathbb{Z}_3$, $a \mapsto ([a]_2,[a]_3)$, es un homomorfismo de anillos sobreyectivo con núcleo $6\mathbb{Z}$, y concluye que $\mathbb{Z}_6 \cong \mathbb{Z}_2 \times \mathbb{Z}_3$ como anillos.
>>[!demostracion]- Solución
>> Cada componente es una reducción módulo $n$, que respeta la suma, la multiplicación y el uno, así que el par también. Su núcleo son los $a$ con $[a]_2=[0]_2$ y $[a]_3=[0]_3$, es decir, los múltiplos de $2$ y de $3$ a la vez, que son los múltiplos de $6$. Para la sobreyectividad, las imágenes de $0,1,2,3,4,5$ son $(0,0)$, $(1,1)$, $(0,2)$, $(1,0)$, $(0,1)$ y $(1,2)$, escribiendo solo los representantes, que son los seis elementos de $\mathbb{Z}_2 \times \mathbb{Z}_3$. Por el **primer teorema de isomorfía para anillos**, $\mathbb{Z}/6\mathbb{Z} \cong \mathbb{Z}_2 \times \mathbb{Z}_3$, es decir, $\mathbb{Z}_6 \cong \mathbb{Z}_2 \times \mathbb{Z}_3$. Esto se generaliza en el [[Teorema chino del resto]].
