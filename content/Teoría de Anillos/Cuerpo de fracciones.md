---
description: "El cuerpo de fracciones de un dominio de integridad, construido como Q se construye a partir de Z: pares de elementos con la regla de las fracciones equivalentes, con su propiedad universal y los ejemplos Q, K(x) y Q(i)."
---
Los racionales se construyen a partir de los enteros agregando las divisiones: una fracción $\frac{a}{b}$ es un par de enteros, con $b \neq 0$, y dos fracciones son iguales cuando $ad=bc$. La misma construcción funciona en cualquier dominio de integridad, y da el cuerpo más pequeño que lo contiene. Es la herramienta que permite, por ejemplo, pasar de los polinomios con coeficientes enteros a los de coeficientes racionales en el lema de Gauss de [[Polinomios irreducibles]].

Sea $D$ un dominio de integridad, como en [[Dominios de integridad y cuerpos]].

## La construcción

>[!definicion] Definición
> En el conjunto de los pares $(a,b)$ con $a,b \in D$ y $b \neq 0$, definimos $(a,b) \sim (c,d)$ si $ad=bc$. La clase de $(a,b)$ se escribe $\frac{a}{b}$, y el conjunto de las clases es el **cuerpo de fracciones** $\mathrm{Frac}(D)$, con las operaciones
> $$
> \frac{a}{b}+\frac{c}{d}=\frac{ad+bc}{bd}, \qquad \frac{a}{b}·\frac{c}{d}=\frac{ac}{bd}.
> $$

Hay tres cosas que comprobar, y en todas se usa que $D$ no tiene divisores de cero.

>[!general] El cuerpo de fracciones
>>[!teorema] Teorema
>> La relación $\sim$ es de equivalencia, las operaciones están bien definidas, y con ellas $\mathrm{Frac}(D)$ es un cuerpo. La función $a \mapsto \frac{a}{1}$ es un homomorfismo inyectivo $D \to \mathrm{Frac}(D)$.
>
>>[!demostracion] Demostración
>> **Equivalencia.** Es reflexiva y simétrica porque $D$ es conmutativo. Para la transitividad, si $ad=bc$ y $cf=de$, multiplicando la primera por $f$ y usando la segunda, $adf=bcf=bde$. Luego $d(af-be)=0$, y como $d \neq 0$ y $D$ es un dominio, $af=be$, es decir, $(a,b) \sim (e,f)$.
>>
>> **Las operaciones.** Los denominadores $bd$ no son $0$, porque $D$ es un dominio. Si $\frac{a}{b}=\frac{a'}{b'}$, es decir, $ab'=a'b$, entonces $(ad+bc)b'd=(a'd+b'c)bd$, porque al desarrollar los dos lados dan $ab'd^2+bb'cd$ y $a'bd^2+bb'cd$, que son iguales. Así la suma no depende del representante de la primera fracción, y por simetría tampoco del de la segunda. Lo mismo pasa con el producto: $ac·b'd=a'c·bd$.
>>
>> **Es un cuerpo.** Los axiomas de anillo conmutativo salen de los de $D$ con las mismas cuentas que para $\mathbb{Q}$, con neutros $\frac{0}{1}$ y $\frac{1}{1}$. Si $\frac{a}{b} \neq 0$, entonces $a \neq 0$, y $\frac{b}{a}$ es su inverso, porque $\frac{a}{b}·\frac{b}{a}=\frac{ab}{ab}=\frac{1}{1}$.
>>
>> **La inclusión.** $\frac{a}{1}+\frac{c}{1}=\frac{a+c}{1}$ y $\frac{a}{1}·\frac{c}{1}=\frac{ac}{1}$, y si $\frac{a}{1}=\frac{0}{1}$, entonces $a·1=0·1$, así que $a=0$.

Identificamos cada $a \in D$ con $\frac{a}{1}$, de modo que $D \subseteq \mathrm{Frac}(D)$, y todo elemento del cuerpo es $a·b^{-1}$, un cociente de dos elementos de $D$.

## La propiedad universal

>[!general] Propiedad universal del cuerpo de fracciones
>>[!teorema] Teorema
>> Sea $\iota: D \to K$ un homomorfismo inyectivo de $D$ en un cuerpo $K$. Entonces existe un único homomorfismo $\bar{\iota}: \mathrm{Frac}(D) \to K$ que extiende a $\iota$, dado por $\bar{\iota}\left(\frac{a}{b}\right)=\iota(a)\iota(b)^{-1}$.
>
>>[!demostracion] Demostración
>> Como $\iota$ es inyectivo, $\iota(b) \neq 0$ para $b \neq 0$, así que $\iota(b)^{-1}$ existe en $K$. La fórmula está bien definida: si $ad=bc$, entonces $\iota(a)\iota(d)=\iota(b)\iota(c)$, y dividiendo por $\iota(b)\iota(d)$, $\iota(a)\iota(b)^{-1}=\iota(c)\iota(d)^{-1}$. Respeta las operaciones por las mismas cuentas con fracciones en $K$. Es única porque un homomorfismo de cuerpos que extiende a $\iota$ tiene que mandar $\frac{a}{b}=a·b^{-1}$ en $\iota(a)\iota(b)^{-1}$.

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
>> Por [[Característica y cuerpo primo]], el homomorfismo $\mathbb{Z} \to K$, $n \mapsto n·1$, es inyectivo si la característica es $0$. Por la propiedad universal, se extiende a un homomorfismo inyectivo $\mathbb{Q}=\mathrm{Frac}(\mathbb{Z}) \to K$, porque todo homomorfismo de cuerpos es inyectivo.
