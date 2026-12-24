---
description: "Los monomorfismos y epimorfismos, que traducen inyectiva y sobreyectiva al lenguaje de las flechas, cuándo coinciden con esas ideas, por qué la inclusión de Z en Q es un epimorfismo de anillos sin ser sobreyectiva, y por qué ser mono y epi no basta para ser isomorfismo."
---
En una categoría no hay elementos, solo objetos y flechas. Pero ideas como "inyectiva" y "sobreyectiva" son tan útiles que conviene tener una versión que solo hable de flechas. En este artículo vemos esa versión, los monomorfismos y epimorfismos, cuándo coinciden con las ideas de siempre y cuándo no.

## Repaso

- Una **categoría** tiene objetos, flechas entre ellos, una composición asociativa e identidades, como en [[Definición de categoría]].
- Una función $f$ es **inyectiva** si $f(a_1)=f(a_2)$ implica $a_1=a_2$, y **sobreyectiva** si toma todos los valores, como en [[Funciones]].

## Cancelar por la izquierda y por la derecha

Una función inyectiva se puede cancelar por la izquierda: si $f \circ g_1=f \circ g_2$, entonces $f(g_1(x))=f(g_2(x))$ para todo $x$, y por la inyectividad $g_1(x)=g_2(x)$, así que $g_1=g_2$. Esa propiedad solo habla de flechas, y es la que se toma como definición.

>[!definicion] Definición
> Sea $f:A \to B$ una flecha de una categoría.
> 1. $f$ es un **monomorfismo** si para todo par $g_1,g_2:X \to A$, $f \circ g_1=f \circ g_2$ implica $g_1=g_2$.
> 2. $f$ es un **epimorfismo** si para todo par $h_1,h_2:B \to Y$, $h_1 \circ f=h_2 \circ f$ implica $h_1=h_2$.

![[categorias-mono-epi.svg|Dos diagramas. Arriba, dos flechas paralelas g1 y g2 de X a A, seguidas de f de A a B. Abajo, f de A a B seguida de dos flechas paralelas h1 y h2 de B a Y. A la derecha de cada fila, el símbolo de flecha con cola de un monomorfismo y el de flecha con doble punta de un epimorfismo|520]]

*Arriba, $f$ es un monomorfismo, que se marca con $\hookrightarrow$ y se cancela cuando va al final. Abajo, $f$ es un epimorfismo, que se marca con $\twoheadrightarrow$ y se cancela cuando va al principio.*

Un epimorfismo dice que $f$ "cubre" lo suficiente de $B$ como para que dos flechas que salen de $B$ queden determinadas por lo que hacen en la imagen de $f$.

## En conjuntos

>[!general] Monos y epis en conjuntos
>>[!teorema] Teorema
>> En $\mathbf{Set}$, una función es un monomorfismo si y solo si es inyectiva, y un epimorfismo si y solo si es sobreyectiva.
>
>>[!demostracion] Demostración
>> Ya vimos que inyectiva implica mono. Al revés, si $f$ es mono y $f(a_1)=f(a_2)$, sean $g_1,g_2:\{\ast\} \to A$ con $g_1(\ast)=a_1$ y $g_2(\ast)=a_2$. Entonces $f \circ g_1=f \circ g_2$, así que $g_1=g_2$ y $a_1=a_2$.
>>
>> Si $f$ es sobreyectiva y $h_1 \circ f=h_2 \circ f$, todo $b \in B$ es $f(a)$, y $h_1(b)=h_1(f(a))=h_2(f(a))=h_2(b)$. Al revés, si $f$ no es sobreyectiva, hay un $b_0 \notin \mathrm{Im}\,f$. Sean $h_1,h_2:B \to \{0,1\}$, con $h_1$ constante igual a $0$ y $h_2$ igual a $0$ salvo $h_2(b_0)=1$. Entonces $h_1 \circ f=h_2 \circ f$, porque las dos valen $0$ en la imagen de $f$, pero $h_1 \neq h_2$. Luego $f$ no es epi.

## En grupos abelianos y módulos

>[!general] Monos y epis en módulos
>>[!teorema] Teorema
>> En la categoría de los módulos sobre un anillo $R$, y en particular en la de los grupos abelianos, un homomorfismo es un monomorfismo si y solo si es inyectivo, y un epimorfismo si y solo si es sobreyectivo.
>
>>[!demostracion] Demostración
>> Si $f:A \to B$ es mono, sean $g_1$ la inclusión $\ker f \to A$ y $g_2$ el homomorfismo cero $\ker f \to A$. Entonces $f \circ g_1=0=f \circ g_2$, así que $g_1=g_2$, y la inclusión es cero: $\ker f=\{0\}$. Luego $f$ es inyectivo.
>>
>> Si $f$ es epi, sean $h_1$ la proyección $B \to B/\mathrm{Im}\,f$ y $h_2$ el homomorfismo cero $B \to B/\mathrm{Im}\,f$. Entonces $h_1 \circ f=0=h_2 \circ f$, porque la proyección manda la imagen de $f$ en $0$. Así $h_1=h_2=0$, lo que dice que $B/\mathrm{Im}\,f=0$, es decir, $\mathrm{Im}\,f=B$.
>>
>> Las implicaciones contrarias son como en conjuntos.

En $\mathbf{Grp}$ también vale que los monos son los inyectivos, con el mismo argumento que en $\mathbf{Set}$, cambiando el conjunto $\{\ast\}$ por $\mathbb{Z}$: si $f(a_1)=f(a_2)$, los homomorfismos $g_1,g_2: \mathbb{Z} \to A$ con $g_i(n)=a_i^n$ cumplen $f \circ g_1=f \circ g_2$, porque $f(a_1^n)=f(a_1)^n=f(a_2)^n=f(a_2^n)$, así que $g_1=g_2$, y evaluando en $1$, $a_1=a_2$. También vale que los epis son los sobreyectivos, aunque esto último es más difícil, porque la imagen de $f$ puede no ser normal y no se puede tomar el cociente. Esa demostración no la incluimos.

## En anillos, un epi que no es sobreyectivo

>[!general] La inclusión de Z en Q es un epimorfismo
>>[!teorema] Teorema
>> En $\mathbf{Ring}$, la inclusión $\iota:\mathbb{Z} \to \mathbb{Q}$ es un monomorfismo y un epimorfismo, pero no es un isomorfismo.
>
>>[!demostracion] Demostración
>> Es mono porque es inyectiva: si $\iota \circ g_1=\iota \circ g_2$, las dos $g_i$ toman los mismos valores. No es isomorfismo porque no es sobreyectiva.
>>
>> Para ver que es epi, sean $h_1,h_2:\mathbb{Q} \to R$ homomorfismos de anillos que coinciden en $\mathbb{Z}$. Para $n \neq 0$, como $h_i(n)\,h_i\big(\tfrac{1}{n}\big)=h_i(1)=1$, el elemento $h_i(n)$ es una unidad de $R$ y $h_i\big(\tfrac{1}{n}\big)=h_i(n)^{-1}$. Como $h_1(n)=h_2(n)$ y el inverso es único, $h_1\big(\tfrac{1}{n}\big)=h_2\big(\tfrac{1}{n}\big)$, y entonces $h_1\big(\tfrac{m}{n}\big)=h_1(m)h_1\big(\tfrac{1}{n}\big)=h_2\big(\tfrac{m}{n}\big)$. Luego $h_1=h_2$.

La idea es que un homomorfismo de anillos que sale de $\mathbb{Q}$ queda determinado por lo que hace en $\mathbb{Z}$, porque los inversos están obligados. En la categoría, $\mathbb{Z}$ "cubre" a $\mathbb{Q}$, aunque como conjunto no lo cubra. Lo mismo pasa con la inclusión de un dominio en su [[Cuerpo de fracciones]].

## Monos y epis que se parten

Hay versiones más fuertes, que en todas las categorías implican las anteriores.

>[!definicion] Definición
> Una flecha $f:A \to B$ es un **monomorfismo que se parte** si tiene una inversa por la izquierda, $r:B \to A$ con $r \circ f=\mathrm{id}_A$, y un **epimorfismo que se parte** si tiene una inversa por la derecha, $s:B \to A$ con $f \circ s=\mathrm{id}_B$.

Si $r \circ f=\mathrm{id}_A$ y $f \circ g_1=f \circ g_2$, aplicando $r$ queda $g_1=g_2$, así que un mono que se parte es mono, y lo mismo para los epis. Son los nombres de la retracción y la sección de [[Sucesiones exactas que se parten]]: en una sucesión exacta corta $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ que se parte, $f$ es un mono que se parte y $g$ un epi que se parte. En $\mathbf{Ab}$, la multiplicación por $2$ de $\mathbb{Z}$ en $\mathbb{Z}$ es mono, porque es inyectiva, pero no se parte: una inversa por la izquierda $r: \mathbb{Z} \to \mathbb{Z}$ cumpliría $r(2)=1$, pero $r(2)=r(1)+r(1)=2r(1)$ es par. Es la misma razón por la que la sucesión $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \to \mathbb{Z}_2 \to 0$ no se parte.

>[!general] Mono y epi que se parte es isomorfismo
>>[!teorema] Teorema
>> Si $f$ es un monomorfismo y un epimorfismo que se parte, entonces es un isomorfismo.
>
>>[!demostracion] Demostración
>> Sea $s$ con $f \circ s=\mathrm{id}_B$. Entonces $f \circ (s \circ f)=(f \circ s) \circ f=f=f \circ \mathrm{id}_A$, y como $f$ es mono, $s \circ f=\mathrm{id}_A$. Así, $s$ es una inversa de $f$.

En $\mathbb{Z} \to \mathbb{Q}$ falta justo eso: no hay ningún homomorfismo de anillos $s:\mathbb{Q} \to \mathbb{Z}$, porque $s\big(\tfrac{1}{2}\big)$ tendría que ser un inverso de $2$ en $\mathbb{Z}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que la composición de dos monomorfismos es un monomorfismo.
>>[!demostracion]- Solución
>> Sean $f:A \to B$ y $f':B \to C$ monos. Si $(f' \circ f) \circ g_1=(f' \circ f) \circ g_2$, por la asociatividad $f' \circ (f \circ g_1)=f' \circ (f \circ g_2)$, y como $f'$ es mono, $f \circ g_1=f \circ g_2$. Como $f$ es mono, $g_1=g_2$.

>[!ejercicio] Ejercicio
> En la categoría de un conjunto ordenado, donde hay a lo más una flecha entre dos objetos, demuestra que toda flecha es mono y epi. ¿Cuáles son isomorfismos?
>>[!demostracion]- Solución
>> Dos flechas $g_1,g_2:X \to A$ con el mismo origen y destino son iguales, porque hay a lo más una, así que la condición de mono se cumple siempre, y lo mismo la de epi. Una flecha $a \to b$ es isomorfismo si también hay una flecha $b \to a$, es decir, si $a \leq b$ y $b \leq a$, lo que por la antisimetría da $a=b$. Así, los únicos isomorfismos son las identidades, aunque todas las flechas son mono y epi.

>[!ejercicio] Ejercicio
> Demuestra que si $g \circ f$ es un monomorfismo, entonces $f$ es un monomorfismo.
>>[!demostracion]- Solución
>> Si $f \circ x_1=f \circ x_2$, aplicando $g$ queda $(g \circ f) \circ x_1=(g \circ f) \circ x_2$, y como $g \circ f$ es mono, $x_1=x_2$.
