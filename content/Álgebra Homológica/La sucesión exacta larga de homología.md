---
description: "Cómo una sucesión exacta corta de complejos da una sucesión exacta larga que une sus homologías, demostrada con dos usos del lema de la serpiente, con el ejemplo de un complejo que se corta en dos y la relación con las sucesiones largas de Ext y Tor."
---
En [[Resoluciones proyectivas]] vimos que la homología de un complejo mide cuánto le falta para ser exacto. Ahora queremos comparar la homología de complejos distintos. Si un complejo está armado con un subcomplejo y un cociente, como un módulo armado con un submódulo y un cociente en [[Sucesiones exactas]], sus tres homologías quedan unidas en una sola sucesión exacta, que sigue para siempre hacia abajo. En este artículo vemos esa sucesión, su demostración con el [[El lema de la serpiente|lema de la serpiente]], y un ejemplo.

En todo el artículo, los módulos son sobre un anillo $R$.

## Repaso

- Un **complejo** $C$ es una sucesión $\cdots \to C_{n+1} \xrightarrow{d_{n+1}} C_n \xrightarrow{d_n} C_{n-1} \to \cdots$ con $d_n \circ d_{n+1}=0$.
- Su **homología** es $H_n(C)=\ker d_n/\mathrm{Im}\,d_{n+1}$. Los elementos de $\ker d_n$ se llaman **ciclos**, y los de $\mathrm{Im}\,d_{n+1}$, **bordes**.
- El **lema de la serpiente**: dado un diagrama conmutativo de filas exactas $A \to B \to C \to 0$ y $0 \to A' \to B' \to C'$ con flechas verticales $\alpha,\beta,\gamma$, hay una sucesión exacta
$$
\ker \alpha \to \ker \beta \to \ker \gamma \xrightarrow{\ \delta\ } \mathrm{coker}\,\alpha \to \mathrm{coker}\,\beta \to \mathrm{coker}\,\gamma.
$$

## Homomorfismos de complejos

>[!definicion] Definición
> Un **homomorfismo de complejos** $\varphi:A \to B$ es una familia de homomorfismos $\varphi_n:A_n \to B_n$ que conmutan con las diferenciales: $d_n^B \circ \varphi_n=\varphi_{n-1} \circ d_n^A$ para todo $n$.

Un homomorfismo de complejos lleva ciclos en ciclos y bordes en bordes: si $d\,a=0$, entonces $d\,\varphi(a)=\varphi(d\,a)=0$, y $\varphi(d\,a)=d\,\varphi(a)$. Por eso induce un homomorfismo en la homología,
$$
\varphi_*:H_n(A) \to H_n(B), \qquad \varphi_*(a+\mathrm{Im}\,d)=\varphi(a)+\mathrm{Im}\,d.
$$
Para no cargar la notación, escribimos $d$ para todas las diferenciales cuando no hay confusión.

>[!definicion] Definición
> Una **sucesión exacta corta de complejos** $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ es un par de homomorfismos de complejos tales que, para cada $n$, la sucesión de módulos $0 \to A_n \xrightarrow{f_n} B_n \xrightarrow{g_n} C_n \to 0$ es exacta.

El ejemplo modelo es el de un subcomplejo: si $A \subseteq B$ es un subcomplejo, es decir, $A_n \subseteq B_n$ y $d(A_n) \subseteq A_{n-1}$, el cociente $C_n=B_n/A_n$ hereda una diferencial, y $0 \to A \to B \to C \to 0$ es una sucesión exacta corta de complejos.

## El enunciado

>[!general] Sucesión exacta larga de homología
>>[!teorema] Teorema
>> Toda sucesión exacta corta de complejos $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ da una sucesión exacta
>> $$
>> \cdots \to H_n(A) \xrightarrow{\ f_*\ } H_n(B) \xrightarrow{\ g_*\ } H_n(C) \xrightarrow{\ \partial\ } H_{n-1}(A) \xrightarrow{\ f_*\ } H_{n-1}(B) \xrightarrow{\ g_*\ } H_{n-1}(C) \xrightarrow{\ \partial\ } H_{n-2}(A) \to \cdots
>> $$
>> donde $\partial$, el **homomorfismo de conexión**, se calcula así: dado un ciclo $c \in C_n$, se elige $b \in B_n$ con $g(b)=c$, y entonces $d\,b=f(a)$ para un único $a \in A_{n-1}$, que es un ciclo, y $\partial(c+\mathrm{Im}\,d)=a+\mathrm{Im}\,d$.

![[homologica-sucesion-larga.svg|Una cuadrícula de tres columnas, rotuladas H de A, H de B y H de C, y tres filas, para los índices n, n menos 1 y n menos 2; flechas horizontales grises unen cada fila de izquierda a derecha, y flechas naranjas en diagonal bajan desde el final de cada fila al comienzo de la siguiente|520]]

*La sucesión larga recorre cada fila de izquierda a derecha, y la conexión $\partial$, en naranja, baja de un índice al siguiente.*

La sucesión dice, por ejemplo, que si dos de los tres complejos son exactos, el tercero también: si $H_n(A)=0$ y $H_n(C)=0$ para todo $n$, la exactitud en $H_n(B)$ obliga a $H_n(B)=0$.

## La demostración

La idea es usar el lema de la serpiente dos veces. La primera vez da dos sucesiones exactas cortas a medias, una de ciclos y otra de cocientes por los bordes. La segunda vez las une.

Escribamos $Z_n(A)=\ker d_n$ para los ciclos de $A$, y $A_n/\mathrm{Im}\,d_{n+1}$ para el cociente de $A_n$ por los bordes, y lo mismo para $B$ y $C$.

>[!general] Ciclos y cocientes por bordes
>>[!teorema] Teorema
>> Para todo $n$, las sucesiones
>> $$
>> 0 \to Z_n(A) \to Z_n(B) \to Z_n(C)
>> \qquad\text{y}\qquad
>> A_n/\mathrm{Im}\,d \to B_n/\mathrm{Im}\,d \to C_n/\mathrm{Im}\,d \to 0
>> $$
>> son exactas.
>
>>[!demostracion] Demostración
>> Se aplica el lema de la serpiente al diagrama cuyas filas son $0 \to A_n \to B_n \to C_n \to 0$ y $0 \to A_{n-1} \to B_{n-1} \to C_{n-1} \to 0$, con las diferenciales $d_n$ como flechas verticales. El diagrama conmuta porque $f$ y $g$ son homomorfismos de complejos. Los núcleos de las verticales son los $Z_n$, y como $f_n$ es inyectivo, la sucesión de núcleos empieza con $0$. Eso da la primera sucesión. Los conúcleos son los $A_{n-1}/\mathrm{Im}\,d_n$, y como $g_{n-1}$ es sobreyectivo, la sucesión de conúcleos termina con $0$. Eso da la segunda, con $n-1$ en vez de $n$, y como $n$ es cualquiera, vale para todo $n$.

>[!general] La sucesión larga es exacta
>>[!teorema] Teorema
>> La sucesión de **sucesión exacta larga de homología** es exacta, y la conexión se calcula con la receta del enunciado.
>
>>[!demostracion] Demostración
>> La diferencial $d_n:A_n \to A_{n-1}$ manda los bordes $\mathrm{Im}\,d_{n+1}$ en $0$ y cae dentro de los ciclos $Z_{n-1}(A)$, porque $d \circ d=0$. Así, induce un homomorfismo
>> $$
>> \bar{d}:A_n/\mathrm{Im}\,d \to Z_{n-1}(A).
>> $$
>> Su núcleo son las clases de los $a$ con $d\,a=0$, es decir, $Z_n(A)/\mathrm{Im}\,d=H_n(A)$. Su conúcleo es $Z_{n-1}(A)/\mathrm{Im}\,d=H_{n-1}(A)$.
>>
>> Lo mismo vale para $B$ y $C$, y se arma el diagrama
>> $$
>> \begin{array}{ccccccc}
>> & A_n/\mathrm{Im}\,d & \to & B_n/\mathrm{Im}\,d & \to & C_n/\mathrm{Im}\,d & \to 0 \\
>> & \big\downarrow{\scriptstyle \bar{d}} & & \big\downarrow{\scriptstyle \bar{d}} & & \big\downarrow{\scriptstyle \bar{d}} & \\
>> 0 \to & Z_{n-1}(A) & \to & Z_{n-1}(B) & \to & Z_{n-1}(C) &
>> \end{array}
>> $$
>> que conmuta y tiene filas exactas, por **ciclos y cocientes por bordes**. El lema de la serpiente da la sucesión exacta
>> $$
>> H_n(A) \to H_n(B) \to H_n(C) \xrightarrow{\ \partial\ } H_{n-1}(A) \to H_{n-1}(B) \to H_{n-1}(C).
>> $$
>> Las flechas entre núcleos y entre conúcleos son las inducidas por $f$ y $g$, es decir, $f_*$ y $g_*$. Pegando estas sucesiones para todos los $n$, cada una se superpone con la siguiente en $H_{n-1}(A) \to H_{n-1}(B) \to H_{n-1}(C)$, y se obtiene la sucesión larga.
>>
>> Por último, la conexión $\delta$ del lema de la serpiente se calcula como en el enunciado: se sube $c$ a $b$, se baja con $\bar{d}$ a $d\,b$, y se retrocede a $a$ con $f(a)=d\,b$. Ese $a$ es un ciclo porque $f(d\,a)=d\,f(a)=d\,d\,b=0$ y $f$ es inyectivo.

## Un ejemplo

Sea $B$ el complejo $0 \to \mathbb{Z} \xrightarrow{\ \mathrm{id}\ } \mathbb{Z} \to 0$, con los $\mathbb{Z}$ en las posiciones $1$ y $0$. Es exacto, así que toda su homología es $0$. Sea $A$ el subcomplejo que se queda solo con la posición $0$: $A_1=0$ y $A_0=\mathbb{Z}$. El cociente $C=B/A$ tiene $C_1=\mathbb{Z}$ y $C_0=0$.

Las homologías son $H_0(A)=\mathbb{Z}$, $H_1(C)=\mathbb{Z}$, y todas las demás son $0$. La sucesión larga queda
$$
0 \to H_1(B)=0 \to H_1(C)=\mathbb{Z} \xrightarrow{\ \partial\ } H_0(A)=\mathbb{Z} \to H_0(B)=0,
$$
así que $\partial$ es un isomorfismo. Con la receta: se toma $1 \in C_1$, se sube a $1 \in B_1$, se le aplica $d$ y queda $1 \in B_0$, que viene de $1 \in A_0$. Así, $\partial(1)=1$.

El nombre de "borde" para los elementos de $\mathrm{Im}\,d$ viene de la topología, donde la diferencial lleva un segmento a sus extremos, y un triángulo a sus tres lados. En este ejemplo, $\partial$ hace lo mismo: lleva el generador de la posición $1$ al de la posición $0$.

## Ext y Tor

Las resoluciones proyectivas de [[Los funtores Ext]] y [[Los funtores Tor]] dan complejos, y una sucesión exacta corta de módulos $0 \to M' \to M \to M'' \to 0$ da, con un poco más de trabajo, una sucesión exacta corta de esos complejos. Por el teorema de este artículo, se obtienen sucesiones exactas largas, por ejemplo
$$
\cdots \to \mathrm{Tor}_1(M',N) \to \mathrm{Tor}_1(M,N) \to \mathrm{Tor}_1(M'',N) \to M' \otimes N \to M \otimes N \to M'' \otimes N \to 0.
$$
Ese paso intermedio, armar la sucesión exacta corta de complejos, lo usamos aquí sin demostración. La sucesión dice cuánto deja de ser exacto el producto tensorial: el núcleo de $M' \otimes N \to M \otimes N$ es la imagen de $\mathrm{Tor}_1(M'',N)$.

**Un ejemplo.** Con $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z} \to \mathbb{Z}_n \to 0$ y un grupo abeliano $N$, el término $\mathrm{Tor}_1(\mathbb{Z},N)$ es $0$, porque $\mathbb{Z}$ es libre y se puede usar la resolución $0 \to \mathbb{Z} \xrightarrow{\mathrm{id}} \mathbb{Z} \to 0$, que tiene $P_1=0$. Usando $\mathbb{Z} \otimes N \cong N$, la flecha $\mathbb{Z} \otimes N \to \mathbb{Z} \otimes N$ es la multiplicación por $n$ en $N$, y la sucesión larga queda
$$
0 \to \mathrm{Tor}_1(\mathbb{Z}_n,N) \to N \xrightarrow{\ \cdot n\ } N \to \mathbb{Z}_n \otimes N \to 0.
$$
Leyendo la exactitud lugar por lugar, $\mathrm{Tor}_1(\mathbb{Z}_n,N)$ es el núcleo de multiplicar por $n$, es decir, $\{x \in N \mid nx=0\}$, y $\mathbb{Z}_n \otimes N$ es su conúcleo, $N/nN$. Es el mismo resultado que el cálculo directo de [[Los funtores Tor]], ahora leído de la sucesión larga.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que si $0 \to A \to B \to C \to 0$ es una sucesión exacta corta de complejos y $A$ es exacto, entonces $g_*:H_n(B) \to H_n(C)$ es un isomorfismo para todo $n$.
>>[!demostracion]- Solución
>> En la sucesión larga, $H_n(A) \to H_n(B) \to H_n(C) \to H_{n-1}(A)$ es exacta con $H_n(A)=0$ y $H_{n-1}(A)=0$. La exactitud en $H_n(B)$ dice que $g_*$ es inyectivo, porque su núcleo es la imagen de $0$. La exactitud en $H_n(C)$ dice que $g_*$ es sobreyectivo, porque su imagen es el núcleo de $H_n(C) \to 0$, que es todo.

>[!ejercicio] Ejercicio
> Sea $B$ el complejo $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \to 0$, en las posiciones $1$ y $0$, y sea $A$ el subcomplejo con $A_1=0$ y $A_0=\mathbb{Z}$. Calcula las homologías de $A$, $B$ y $C=B/A$ y comprueba la sucesión larga.
>>[!demostracion]- Solución
>> $H_1(B)=\ker(\cdot 2)=0$ y $H_0(B)=\mathbb{Z}/2\mathbb{Z} \cong \mathbb{Z}_2$. Para $A$: $H_0(A)=\mathbb{Z}$ y lo demás es $0$. Para $C$: $C_1=\mathbb{Z}$, $C_0=0$, así que $H_1(C)=\mathbb{Z}$. La sucesión larga es
>> $$
>> 0 \to 0 \to \mathbb{Z} \xrightarrow{\ \partial\ } \mathbb{Z} \to \mathbb{Z}_2 \to 0.
>> $$
>> Con la receta, $\partial(1)$: se sube $1$ a $1 \in B_1$, se aplica $d$ y da $2 \in B_0$, que viene de $2 \in A_0$. Así, $\partial$ es la multiplicación por $2$, que es inyectiva, con conúcleo $\mathbb{Z}_2$, y la sucesión es exacta.

>[!ejercicio] Ejercicio
> Demuestra directamente, sin usar el lema de la serpiente, que $\partial$ no depende del $b$ elegido.
>>[!demostracion]- Solución
>> Si $b_1$ y $b_2$ cumplen $g(b_1)=g(b_2)=c$, por la exactitud de $0 \to A_n \to B_n \to C_n \to 0$, hay un $x \in A_n$ con $b_1-b_2=f(x)$. Entonces $d\,b_1-d\,b_2=d\,f(x)=f(d\,x)$, y como $f$ es inyectivo, los $a$ que resultan difieren en $d\,x$, que es un borde. Así dan la misma clase en $H_{n-1}(A)$.
