---
description: "El cuerpo de fracciones de un dominio de integridad, construido como Q se construye a partir de Z: pares de elementos con la regla de las fracciones equivalentes, con su propiedad universal y los ejemplos Q, K(x) y Q(i)."
---
Los racionales se construyen a partir de los enteros agregando las divisiones: una fracción $\frac{a}{b}$ es un par de enteros, con $b \neq 0$, y dos fracciones son iguales cuando $ad=bc$. La misma construcción funciona en cualquier dominio de integridad, y da el cuerpo más pequeño que lo contiene. Es la herramienta que permite, por ejemplo, pasar de los polinomios con coeficientes enteros a los de coeficientes racionales en el lema de Gauss de [[Polinomios irreducibles]].

Sea $D$ un dominio de integridad, como en [[Dominios de integridad y cuerpos]].

## La construcción

Antes de la definición conviene entender de dónde sale la regla. Una fracción se escribe con dos enteros, pero muchas parejas distintas representan el mismo número: $\frac{1}{2}$, $\frac{2}{4}$ y $\frac{-3}{-6}$ son lo mismo. Si ya supiéramos dividir, diríamos que $\frac{a}{b}=\frac{c}{d}$ cuando $a·b^{-1}=c·d^{-1}$. Pero en $D$ no hay inversos, así que multiplicamos esa igualdad por $bd$ para quitarlos, y queda $ad=bc$, una condición que solo usa la multiplicación de $D$. La idea es entonces tomar todos los pares $(a,b)$ y declarar iguales a los que cumplen esa condición, es decir, formar las clases de una [[Relaciones de equivalencia|relación de equivalencia]].

La figura muestra el caso $D=\mathbb{Z}$, dibujando el par $(a,b)$ en el punto de coordenadas $(b,a)$. La condición $ad=bc$ dice que $(b,a)$ y $(d,c)$ están en una misma recta que pasa por el origen, así que cada fracción es una recta, y su pendiente $\frac{a}{b}$ es justamente el número racional que representa.

![[anillos-fracciones-como-rectas.svg|Una cuadrícula de puntos con coordenadas enteras b, horizontal, y a, vertical; el eje vertical está punteado porque ahí b es cero; varias rectas de colores pasan por el origen y por los puntos que representan la misma fracción, con las etiquetas un medio, uno, cero y menos dos|440]]

*Cada par $(a,b)$ con $b \neq 0$ es un punto. Los pares equivalentes caen en la misma recta por el origen: en azul los de $\frac{1}{2}$, como $(1,2)$, $(2,4)$ y $(-2,-4)$; en verde los de $1$; en morado los de $-2$; en naranjo, sobre el eje horizontal, los de $0$. El eje vertical, punteado, no tiene fracciones, porque ahí el denominador es $0$.*

>[!definicion] Definición
> En el conjunto de los pares $(a,b)$ con $a,b \in D$ y $b \neq 0$, definimos $(a,b) \sim (c,d)$ si $ad=bc$. La clase de $(a,b)$ se escribe $\frac{a}{b}$, y el conjunto de las clases es el **cuerpo de fracciones** $\mathrm{Frac}(D)$, con las operaciones
> $$
> \frac{a}{b}+\frac{c}{d}=\frac{ad+bc}{bd}, \qquad \frac{a}{b}·\frac{c}{d}=\frac{ac}{bd}.
> $$

Las fórmulas de las operaciones son las de la escuela: para sumar se pasa a un denominador común $bd$. En el enunciado aparece la palabra **homomorfismo**: una función $\varphi$ entre anillos que respeta la suma, el producto y el uno, es decir, $\varphi(a+b)=\varphi(a)+\varphi(b)$, $\varphi(ab)=\varphi(a)\varphi(b)$ y $\varphi(1)=1$. Se estudian con detalle en [[Homomorfismos de anillos]]; aquí basta esa definición. Hay varias cosas que comprobar, y en casi todas se usa que $D$ no tiene divisores de cero. Que las operaciones estén **bien definidas** quiere decir que el resultado no depende de qué par se elija para representar cada fracción: si en vez de $\frac{1}{2}$ escribimos $\frac{2}{4}$, la suma tiene que dar la misma fracción, aunque la escribamos con otro par.

>[!general] El cuerpo de fracciones
>>[!teorema] Teorema
>> La relación $\sim$ es de equivalencia, las operaciones están bien definidas, y con ellas $\mathrm{Frac}(D)$ es un cuerpo. La función $a \mapsto \frac{a}{1}$ es un homomorfismo inyectivo $D \to \mathrm{Frac}(D)$.
>
>>[!demostracion] Demostración
>> **Equivalencia.** Es reflexiva y simétrica porque $D$ es conmutativo. Para la transitividad, si $ad=bc$ y $cf=de$, multiplicando la primera por $f$ y usando la segunda, $adf=bcf=bde$. Luego $d(af-be)=0$, y como $d \neq 0$ y $D$ es un dominio, $af=be$, es decir, $(a,b) \sim (e,f)$.
>>
>> **Las operaciones.** Los denominadores $bd$ no son $0$, porque $D$ es un dominio. Si $\frac{a}{b}=\frac{a'}{b'}$, es decir, $ab'=a'b$, entonces $(ad+bc)b'd=(a'd+b'c)bd$, porque al desarrollar los dos lados dan $ab'd^2+bb'cd$ y $a'bd^2+bb'cd$, que son iguales. Así la suma no depende del representante de la primera fracción, y por simetría tampoco del de la segunda. Lo mismo pasa con el producto: $ac·b'd=a'c·bd$.
>>
>> **Es un cuerpo.** Una herramienta útil es que se puede **simplificar**: si $c \neq 0$, entonces $\frac{ac}{bc}=\frac{a}{b}$, porque $(ac)·b=(bc)·a$. Los axiomas de anillo conmutativo salen de los de $D$, con neutros $\frac{0}{1}$ y $\frac{1}{1}$. Por ejemplo, para la distributividad,
>> $$
>> \frac{a}{b}·\frac{c}{d}+\frac{a}{b}·\frac{e}{f}=\frac{ac}{bd}+\frac{ae}{bf}=\frac{acbf+bdae}{b^2df}=\frac{b·a(cf+de)}{b·bdf}=\frac{a(cf+de)}{bdf}=\frac{a}{b}·\left(\frac{c}{d}+\frac{e}{f}\right),
>> $$
>> donde en el penúltimo paso simplificamos por $b \neq 0$. La conmutatividad de las dos operaciones es inmediata de las fórmulas, porque $D$ es conmutativo, y la asociatividad sale igual, desarrollando los dos lados: por ejemplo, ambas formas de sumar tres fracciones dan $\frac{adf+bcf+bde}{bdf}$. El inverso aditivo de $\frac{a}{b}$ es $\frac{-a}{b}$, porque $\frac{a}{b}+\frac{-a}{b}=\frac{ab-ba}{b^2}=\frac{0}{b^2}$, y $\frac{0}{b^2}=\frac{0}{1}$ porque $0·1=b^2·0$. Además $\frac{1}{1} \neq \frac{0}{1}$, porque $1·1 \neq 1·0$. Por último, si $\frac{a}{b} \neq \frac{0}{1}$, entonces $a \neq 0$, y $\frac{b}{a}$ es su inverso, porque $\frac{a}{b}·\frac{b}{a}=\frac{ab}{ab}=\frac{1}{1}$, simplificando por $ab \neq 0$.
>>
>> **La inclusión.** $\frac{a}{1}+\frac{c}{1}=\frac{a+c}{1}$ y $\frac{a}{1}·\frac{c}{1}=\frac{ac}{1}$, y si $\frac{a}{1}=\frac{0}{1}$, entonces $a·1=0·1$, así que $a=0$.

Identificamos cada $a \in D$ con $\frac{a}{1}$, de modo que $D \subseteq \mathrm{Frac}(D)$, y todo elemento del cuerpo es $a·b^{-1}$, un cociente de dos elementos de $D$.

## La propiedad universal

>[!general] Propiedad universal del cuerpo de fracciones
>>[!teorema] Teorema
>> Sea $\iota: D \to K$ un homomorfismo inyectivo de $D$ en un cuerpo $K$. Entonces existe un único homomorfismo $\bar{\iota}: \mathrm{Frac}(D) \to K$ que extiende a $\iota$, dado por $\bar{\iota}\left(\frac{a}{b}\right)=\iota(a)\iota(b)^{-1}$.
>
>>[!demostracion] Demostración
>> Como $\iota$ es inyectivo, $\iota(b) \neq 0$ para $b \neq 0$, así que $\iota(b)^{-1}$ existe en $K$. La fórmula está bien definida: si $ad=bc$, entonces $\iota(a)\iota(d)=\iota(b)\iota(c)$, y dividiendo por $\iota(b)\iota(d)$, $\iota(a)\iota(b)^{-1}=\iota(c)\iota(d)^{-1}$. Respeta las operaciones porque en el cuerpo $K$ valen las reglas usuales de las fracciones. Por ejemplo, para la suma, escribiendo $x=\iota(a)$, $y=\iota(b)$, $z=\iota(c)$ y $w=\iota(d)$,
>> $$
>> \bar{\iota}\left(\frac{a}{b}+\frac{c}{d}\right)=\iota(ad+bc)\,\iota(bd)^{-1}=(xw+yz)(yw)^{-1}=xy^{-1}+zw^{-1}=\bar{\iota}\left(\frac{a}{b}\right)+\bar{\iota}\left(\frac{c}{d}\right),
>> $$
>> donde usamos que $(yw)^{-1}=y^{-1}w^{-1}$ en $K$. El producto es más directo: $\iota(ac)\iota(bd)^{-1}=xz·y^{-1}w^{-1}=(xy^{-1})(zw^{-1})$. Además, $\bar{\iota}\left(\frac{1}{1}\right)=1$. Es única porque un homomorfismo de cuerpos que extiende a $\iota$ tiene que mandar $\frac{a}{b}=a·b^{-1}$ en $\iota(a)\iota(b)^{-1}$.

En palabras: el cuerpo de fracciones es el cuerpo más pequeño que contiene a $D$. Todo cuerpo $K$ que contiene una copia de $D$ contiene una copia de $\mathrm{Frac}(D)$, formada por los cocientes de elementos de esa copia.

## Ejemplos

- **$\mathrm{Frac}(\mathbb{Z})=\mathbb{Q}$**, por construcción.
- **$\mathrm{Frac}(K[x])=K(x)$**, el cuerpo de las **funciones racionales** $\frac{f(x)}{g(x)}$ con $g \neq 0$. No hay que confundirlo con $K[x]$: en $K(x)$ se puede dividir por $x$.
- **$\mathrm{Frac}(\mathbb{Z}[i])=\mathbb{Q}(i)$.** Por la propiedad universal, la inclusión $\mathbb{Z}[i] \subseteq \mathbb{C}$ da un homomorfismo inyectivo $\mathrm{Frac}(\mathbb{Z}[i]) \to \mathbb{C}$, cuya imagen son los cocientes $\frac{a+bi}{c+di}$. Multiplicando arriba y abajo por $c-di$, todo cociente es de la forma $r+si$ con $r,s \in \mathbb{Q}$, así que la imagen es $\mathbb{Q}(i)$.
- **Un cuerpo es su propio cuerpo de fracciones**, porque ya se puede dividir.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que el cuerpo de fracciones de $\mathbb{Z}[\sqrt{2}]$ es $\mathbb{Q}(\sqrt{2})$.
>>[!demostracion]- Solución
>> Como en el ejemplo de $\mathbb{Z}[i]$, la inclusión en $\mathbb{R}$ identifica $\mathrm{Frac}(\mathbb{Z}[\sqrt{2}])$ con los cocientes $\frac{a+b\sqrt{2}}{c+d\sqrt{2}}$. Multiplicando arriba y abajo por $c-d\sqrt{2}$, que no es $0$ porque $\sqrt{2}$ es irracional, el denominador queda $c^2-2d^2 \in \mathbb{Z}$, distinto de $0$. Luego cada cociente es $r+s\sqrt{2}$ con $r,s \in \mathbb{Q}$. Al revés, $r+s\sqrt{2}$ con $r=\frac{m}{k}$ y $s=\frac{n}{k}$ es $\frac{m+n\sqrt{2}}{k}$.

>[!ejercicio] Ejercicio
> ¿Por qué la construcción no funciona para $\mathbb{Z}_6$?
>>[!demostracion]- Solución
>> Falla la transitividad. Con $a=2$, $b=1$, $c=0$, $d=3$, $e=0$, $f=1$: $(2,1) \sim (0,3)$ porque $2·3=0=1·0$, y $(0,3) \sim (0,1)$ porque $0·1=3·0$, pero $(2,1) \not\sim (0,1)$, porque $2·1 \neq 1·0$. Es decir, $2$ "sería igual a $0$" por pasar por $\frac{0}{3}$. El problema es el divisor de cero: $2·3=0$. De hecho, ningún anillo con divisores de cero está dentro de un cuerpo.

>[!ejercicio] Ejercicio
> Demuestra que todo cuerpo $K$ de característica $0$ contiene una copia de $\mathbb{Q}$.
>>[!demostracion]- Solución
>> Por [[Característica y cuerpo primo]], el homomorfismo $\mathbb{Z} \to K$, $n \mapsto n·1$, es inyectivo si la característica es $0$. Por la propiedad universal, se extiende a un homomorfismo $\mathbb{Q}=\mathrm{Frac}(\mathbb{Z}) \to K$, que es inyectivo porque todo homomorfismo que sale de un cuerpo hacia un anillo no nulo es inyectivo, como se ve en un ejercicio de [[Homomorfismos de anillos]].
