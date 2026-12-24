---
description: "El lema de la serpiente, que une los núcleos y los conúcleos de tres homomorfismos entre dos sucesiones exactas en una sola sucesión exacta, con la construcción del homomorfismo de conexión, el lema de los cinco corto, y la sucesión de la multiplicación por n en grupos abelianos."
---
En [[Sucesiones exactas]] vimos que una sucesión exacta corta describe un módulo armado con un submódulo y un cociente. Muchas veces se tienen dos sucesiones así y homomorfismos entre sus piezas, y uno quiere saber qué pasa con los núcleos y los cocientes de esos homomorfismos. El lema de la serpiente responde: forman una sola sucesión exacta, que se dibuja como una serpiente que cruza el diagrama. En este artículo vemos el enunciado, la construcción del homomorfismo que cruza, y dos consecuencias.

En todo el artículo, los módulos son módulos sobre un anillo $R$, como en [[Definición de módulo]]. Quien solo conozca grupos abelianos puede leer todo con $R=\mathbb{Z}$.

## Repaso

- Una sucesión $A \xrightarrow{f} B \xrightarrow{g} C$ es **exacta en $B$** si $\mathrm{Im}\,f=\ker g$. En particular, $g \circ f=0$.
- $0 \to A \xrightarrow{f} B$ es exacta justo cuando $f$ es inyectivo, y $B \xrightarrow{g} C \to 0$ es exacta justo cuando $g$ es sobreyectivo.

## Conúcleos y diagramas conmutativos

>[!definicion] Definición
> El **conúcleo** de un homomorfismo $\alpha:A \to A'$ es el cociente
> $$
> \mathrm{coker}\,\alpha=A'/\mathrm{Im}\,\alpha.
> $$

El núcleo mide cuánto le falta a $\alpha$ para ser inyectivo, y el conúcleo, cuánto le falta para ser sobreyectivo: $\alpha$ es sobreyectivo si y solo si $\mathrm{coker}\,\alpha=0$. Por ejemplo, la multiplicación por $2$ en $\mathbb{Z}$ tiene núcleo $0$ y conúcleo $\mathbb{Z}/2\mathbb{Z} \cong \mathbb{Z}_2$.

Un **diagrama conmutativo** es un dibujo de módulos y flechas en que todos los caminos entre dos módulos dan el mismo homomorfismo. En un cuadrado
$$
\begin{array}{ccc}
A & \xrightarrow{\ f\ } & B \\
{\scriptstyle \alpha}\big\downarrow & & \big\downarrow{\scriptstyle \beta} \\
A' & \xrightarrow{\ f'\ } & B'
\end{array}
$$
eso significa $\beta \circ f=f' \circ \alpha$: da lo mismo ir a la derecha y después bajar, que bajar y después ir a la derecha.

## El enunciado

>[!general] Lema de la serpiente
>>[!teorema] Teorema
>> Sea un diagrama conmutativo con filas exactas
>> $$
>> \begin{array}{ccccccc}
>> & A & \xrightarrow{\ f\ } & B & \xrightarrow{\ g\ } & C & \to 0 \\
>> & {\scriptstyle \alpha}\big\downarrow & & \big\downarrow{\scriptstyle \beta} & & \big\downarrow{\scriptstyle \gamma} & \\
>> 0 \to & A' & \xrightarrow{\ f'\ } & B' & \xrightarrow{\ g'\ } & C' &
>> \end{array}
>> $$
>> Entonces hay un homomorfismo $\delta:\ker \gamma \to \mathrm{coker}\,\alpha$, llamado **homomorfismo de conexión**, tal que la sucesión
>> $$
>> \ker \alpha \xrightarrow{\ f\ } \ker \beta \xrightarrow{\ g\ } \ker \gamma \xrightarrow{\ \delta\ } \mathrm{coker}\,\alpha \xrightarrow{\ \bar{f}'\ } \mathrm{coker}\,\beta \xrightarrow{\ \bar{g}'\ } \mathrm{coker}\,\gamma
>> $$
>> es exacta. Aquí $f$ y $g$ son las restricciones a los núcleos, y $\bar{f}'(a'+\mathrm{Im}\,\alpha)=f'(a')+\mathrm{Im}\,\beta$, y lo mismo $\bar{g}'$. Además, si $f$ es inyectivo, también lo es $\ker \alpha \to \ker \beta$, y si $g'$ es sobreyectivo, también lo es $\mathrm{coker}\,\beta \to \mathrm{coker}\,\gamma$.

![[homologica-serpiente.svg|Un diagrama de tres filas de módulos: arriba los núcleos de alfa, beta y gama, al medio las dos filas exactas A, B, C y A prima, B prima, C prima unidas por flechas verticales, y abajo los conúcleos; una flecha naranja en forma de S baja desde el núcleo de gama, a la derecha arriba, cruza el diagrama y llega al conúcleo de alfa, a la izquierda abajo|560]]

*La sucesión del lema recorre los núcleos de izquierda a derecha, baja por la flecha $\delta$, en naranja, y recorre los conúcleos. El dibujo de esa flecha es el que le da su nombre.*

Antes de la demostración, hay que ver que las flechas entre núcleos y entre conúcleos tienen sentido. Si $a \in \ker \alpha$, entonces $\beta(f(a))=f'(\alpha(a))=0$, así que $f(a) \in \ker \beta$, y lo mismo para $g$. Y $\bar{f}'$ está bien definido porque $f'$ lleva $\mathrm{Im}\,\alpha$ dentro de $\mathrm{Im}\,\beta$: $f'(\alpha(a))=\beta(f(a))$.

## La construcción de la conexión

La flecha $\delta$ es el centro del lema. Para un $c \in \ker \gamma$, se construye en tres pasos, que se pueden seguir en el diagrama con el dedo:
1. **Subir y retroceder.** Como $g$ es sobreyectivo, hay un $b \in B$ con $g(b)=c$.
2. **Bajar.** Se mira $\beta(b) \in B'$. Por la conmutatividad, $g'(\beta(b))=\gamma(g(b))=\gamma(c)=0$, así que $\beta(b) \in \ker g'=\mathrm{Im}\,f'$.
3. **Retroceder.** Hay un $a' \in A'$ con $f'(a')=\beta(b)$, y es único, porque $f'$ es inyectivo.

Se define $\delta(c)=a'+\mathrm{Im}\,\alpha \in \mathrm{coker}\,\alpha$.

>[!general] La conexión está bien definida
>>[!teorema] Teorema
>> El elemento $\delta(c)$ no depende del $b$ elegido en el paso 1, y $\delta$ es un homomorfismo.
>
>>[!demostracion] Demostración
>> Sean $b_1,b_2$ con $g(b_1)=g(b_2)=c$, que dan $a_1',a_2'$. Como $g(b_1-b_2)=0$, por la exactitud de la fila de arriba, $b_1-b_2=f(a)$ para algún $a \in A$. Entonces
>> $$
>> f'(a_1'-a_2')=\beta(b_1-b_2)=\beta(f(a))=f'(\alpha(a)),
>> $$
>> y como $f'$ es inyectivo, $a_1'-a_2'=\alpha(a) \in \mathrm{Im}\,\alpha$. Así, $a_1'$ y $a_2'$ dan la misma clase en $\mathrm{coker}\,\alpha$.
>>
>> Para ver que es un homomorfismo: si $b_1$ sirve para $c_1$ y $b_2$ para $c_2$, entonces $b_1+b_2$ sirve para $c_1+c_2$, y como $\beta$ y $f'$ son homomorfismos, el $a'$ que resulta es $a_1'+a_2'$. Lo mismo con $r\,c$ y $r\,b$ para $r \in R$.

## La demostración

>[!general] Exactitud alrededor de la conexión
>>[!teorema] Teorema
>> La sucesión del lema de la serpiente es exacta en $\ker \gamma$ y en $\mathrm{coker}\,\alpha$.
>
>>[!demostracion] Demostración
>> **En $\ker \gamma$.** Si $c=g(b)$ con $b \in \ker \beta$, podemos usar ese $b$ en el paso 1, y entonces $\beta(b)=0$, $a'=0$ y $\delta(c)=0$. Al revés, si $\delta(c)=0$, el $a'$ construido es $\alpha(a)$ para algún $a \in A$. Sea $b_0=b-f(a)$. Entonces $g(b_0)=g(b)-g(f(a))=c$, y
>> $$
>> \beta(b_0)=\beta(b)-\beta(f(a))=f'(a')-f'(\alpha(a))=0,
>> $$
>> así que $b_0 \in \ker \beta$ y $c=g(b_0)$ está en la imagen de $\ker \beta$.
>>
>> **En $\mathrm{coker}\,\alpha$.** Si $\delta(c)=a'+\mathrm{Im}\,\alpha$, entonces $\bar{f}'(\delta(c))=f'(a')+\mathrm{Im}\,\beta=\beta(b)+\mathrm{Im}\,\beta=0$. Al revés, si $\bar{f}'(a'+\mathrm{Im}\,\alpha)=0$, entonces $f'(a')=\beta(b)$ para algún $b \in B$. Sea $c=g(b)$. Es un elemento de $\ker \gamma$, porque $\gamma(g(b))=g'(\beta(b))=g'(f'(a'))=0$, y en la construcción de $\delta(c)$ podemos usar este $b$, lo que da $\delta(c)=a'+\mathrm{Im}\,\alpha$.

La exactitud en $\ker \beta$ y en $\mathrm{coker}\,\beta$, y las dos frases del final del enunciado, se demuestran persiguiendo elementos de la misma forma, pero son más cortas. Están en los ejercicios.

## El lema de los cinco corto

La primera consecuencia dice que si los extremos de dos sucesiones exactas cortas se corresponden por isomorfismos, el centro también.

>[!general] Lema de los cinco corto
>>[!teorema] Teorema
>> Sea un diagrama conmutativo de sucesiones exactas cortas
>> $$
>> \begin{array}{ccccccc}
>> 0 \to & A & \xrightarrow{\ f\ } & B & \xrightarrow{\ g\ } & C & \to 0 \\
>> & {\scriptstyle \alpha}\big\downarrow & & \big\downarrow{\scriptstyle \beta} & & \big\downarrow{\scriptstyle \gamma} & \\
>> 0 \to & A' & \xrightarrow{\ f'\ } & B' & \xrightarrow{\ g'\ } & C' & \to 0
>> \end{array}
>> $$
>> Si $\alpha$ y $\gamma$ son isomorfismos, también lo es $\beta$.
>
>>[!demostracion] Demostración
>> Por el lema de la serpiente, $\ker \alpha \to \ker \beta \to \ker \gamma$ es exacta. Como los extremos son $0$, el centro también: todo elemento de $\ker \beta$ va a $0$ en $\ker \gamma=0$, así que viene de $\ker \alpha=0$, y es $0$. Luego $\beta$ es inyectivo. De la misma forma, $\mathrm{coker}\,\alpha \to \mathrm{coker}\,\beta \to \mathrm{coker}\,\gamma$ es exacta con extremos $0$, así que $\mathrm{coker}\,\beta=0$ y $\beta$ es sobreyectivo.

Ojo: el lema pide que exista $\beta$ haciendo conmutar el diagrama. En [[Sucesiones exactas]] vimos que $\mathbb{Z}_4$ y $\mathbb{Z}_2 \times \mathbb{Z}_2$ están armados con las mismas piezas, $\mathbb{Z}_2$ y $\mathbb{Z}_2$, y no son isomorfos. Eso no contradice el lema: lo que pasa es que no hay ningún homomorfismo $\beta$ entre ellos que haga conmutar el diagrama con las identidades en los extremos. De hecho, el propio lema lo demuestra: si existiera, sería un isomorfismo, y no lo hay.

Se puede ver también a mano. Pongamos $\mathbb{Z}_4$ arriba, con $f(1)=2$ y $g$ la reducción módulo $2$, y $\mathbb{Z}_2 \times \mathbb{Z}_2$ abajo, con $f'(1)=(1,0)$ y $g'(a,b)=b$. Un $\beta: \mathbb{Z}_4 \to \mathbb{Z}_2 \times \mathbb{Z}_2$ que haga conmutar el cuadrado de la izquierda cumple $\beta(2)=\beta(f(1))=f'(1)=(1,0)$. Pero $\beta(2)=2\beta(1)$, y en $\mathbb{Z}_2 \times \mathbb{Z}_2$ el doble de cualquier elemento es $(0,0)$. Con las filas al revés pasa algo parecido: un $\beta': \mathbb{Z}_2 \times \mathbb{Z}_2 \to \mathbb{Z}_4$ tendría que mandar $(0,1)$ en un elemento impar, por el cuadrado de la derecha, y $2·(0,1)=(0,0)$ obliga a que vaya a $0$ o a $2$.

## La multiplicación por n

Para un grupo abeliano $A$ y un entero $n \geq 1$, sea $A[n]=\{a \in A : n\,a=0\}$, los elementos cuyo orden divide a $n$. La multiplicación por $n$, $a \mapsto n\,a$, tiene núcleo $A[n]$ y conúcleo $A/nA$.

>[!general] Multiplicación por n en una sucesión exacta
>>[!teorema] Teorema
>> Si $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ es una sucesión exacta corta de grupos abelianos, entonces hay una sucesión exacta
>> $$
>> 0 \to A[n] \to B[n] \to C[n] \xrightarrow{\ \delta\ } A/nA \to B/nB \to C/nC \to 0.
>> $$
>
>>[!demostracion] Demostración
>> Se pone la sucesión dos veces, una encima de la otra, con la multiplicación por $n$ como las tres flechas verticales. El diagrama conmuta, porque $f(n\,a)=n\,f(a)$ y lo mismo para $g$. Como $f$ es inyectivo y $g$ es sobreyectivo, el lema de la serpiente da la sucesión, con los dos ceros de los extremos.

**Ejemplo.** En $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \to \mathbb{Z}_2 \to 0$, con $n=2$, la sucesión es
$$
0 \to 0 \to 0 \to \mathbb{Z}_2 \xrightarrow{\ \delta\ } \mathbb{Z}_2 \xrightarrow{\ 0\ } \mathbb{Z}_2 \to \mathbb{Z}_2 \to 0.
$$
La flecha del medio, $\mathbb{Z}/2\mathbb{Z} \to \mathbb{Z}/2\mathbb{Z}$, es la inducida por la multiplicación por $2$, que es $0$. Por la exactitud, $\delta$ tiene que ser sobreyectiva, así que es un isomorfismo: lleva $1 \in \mathbb{Z}_2$ a $1+2\mathbb{Z}$. Con la construcción: se sube $1$ a $1 \in \mathbb{Z}$, se baja multiplicando por $2$, y se retrocede dividiendo por $2$, lo que vuelve a dar $1$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que la sucesión del lema de la serpiente es exacta en $\ker \beta$.
>>[!demostracion]- Solución
>> Como $g \circ f=0$, la imagen de $\ker \alpha$ está en el núcleo de $\ker \beta \to \ker \gamma$. Al revés, si $b \in \ker \beta$ y $g(b)=0$, por la exactitud de la fila, $b=f(a)$ con $a \in A$. Entonces $f'(\alpha(a))=\beta(f(a))=\beta(b)=0$, y como $f'$ es inyectivo, $\alpha(a)=0$. Así, $a \in \ker \alpha$ y $b$ viene de $\ker \alpha$.

>[!ejercicio] Ejercicio
> Demuestra que la sucesión del lema de la serpiente es exacta en $\mathrm{coker}\,\beta$.
>>[!demostracion]- Solución
>> Como $g' \circ f'=0$, la imagen de $\bar{f}'$ está en el núcleo de $\bar{g}'$. Al revés, si $\bar{g}'(b'+\mathrm{Im}\,\beta)=0$, entonces $g'(b')=\gamma(c)$ para algún $c \in C$. Como $g$ es sobreyectivo, $c=g(b)$, y $g'(b'-\beta(b))=g'(b')-\gamma(g(b))=0$. Por la exactitud de la fila de abajo, $b'-\beta(b)=f'(a')$, así que $b'+\mathrm{Im}\,\beta=f'(a')+\mathrm{Im}\,\beta=\bar{f}'(a'+\mathrm{Im}\,\alpha)$.

>[!ejercicio] Ejercicio
> Demuestra las dos frases del final del lema: si $f$ es inyectivo, $\ker \alpha \to \ker \beta$ es inyectivo, y si $g'$ es sobreyectivo, $\mathrm{coker}\,\beta \to \mathrm{coker}\,\gamma$ es sobreyectivo.
>>[!demostracion]- Solución
>> La primera es inmediata: $\ker \alpha \to \ker \beta$ es la restricción de $f$. Para la segunda, dado $c'+\mathrm{Im}\,\gamma$, como $g'$ es sobreyectivo hay un $b'$ con $g'(b')=c'$, y $\bar{g}'(b'+\mathrm{Im}\,\beta)=c'+\mathrm{Im}\,\gamma$.

>[!ejercicio] Ejercicio
> Demuestra que si la sucesión $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ se parte, como en [[Sucesiones exactas que se parten]], el $\delta$ de **multiplicación por n en una sucesión exacta** es $0$. Después calcula $\delta$ para $0 \to \mathbb{Z}_2 \to \mathbb{Z}_4 \to \mathbb{Z}_2 \to 0$ con $n=2$, donde la primera flecha es $x \mapsto 2x$, y concluye otra vez que esa sucesión no se parte.
>>[!demostracion]- Solución
>> Sea $s:C \to B$ una sección. Para $c \in C[n]$, en el paso 1 se puede usar $b=s(c)$, y entonces $n\,b=s(n\,c)=s(0)=0$, así que $a'=0$ y $\delta(c)=0$.
>>
>> En el ejemplo, sea $c=1 \in \mathbb{Z}_2$, que está en $\mathbb{Z}_2[2]$. Se sube a $b=1 \in \mathbb{Z}_4$, se multiplica por $2$ y queda $2 \in \mathbb{Z}_4$, que es la imagen de $1 \in \mathbb{Z}_2$. Así, $\delta(1)=1+2\mathbb{Z}_2$, que no es $0$ en $\mathbb{Z}_2/2\mathbb{Z}_2=\mathbb{Z}_2$. Como $\delta \neq 0$, la sucesión no se parte.
