---
description: "El grupo diedral, formado por las simetrías de un polígono regular de n lados: rotaciones, reflexiones y cómo se componen."
---
El grupo diedral $(D_n,\circ)$ es el grupo de simetrías de un polígono regular de $n$ lados. Consideremos un $n$-gono y fijémonos en sus vértices. Luego, una simetría es una transformación del polígono que mantiene su forma general, aunque puede cambiar la posición de sus vértices. Las dos simetrías básicas que cumplen esto son la rotación y la reflexión. Generalmente, nombramos los vértices del polígono en sentido antihorario, en orden alfabético o numérico.

![[grupo-diedral-pentagono.svg|Un pentágono regular con los vértices A, B, C, D y E en sentido antihorario, cada uno de un color|280]]

*Un pentágono regular con sus vértices nombrados en sentido antihorario.*

## Rotaciones

Para encadenar varias simetrías, podemos considerar que cada simetría es una función que toma como entrada el polígono y da como salida el polígono con los vértices alterados. Por esto, la composición de simetrías se hace de derecha a izquierda, igual que la composición de funciones. Por ejemplo, hacer la simetría $a$ y después la simetría $b$ es igual a hacer la simetría $b \circ a$. Si llamamos $r$ a la rotación más pequeña en sentido antihorario que preserva la forma del polígono, notamos que esta mueve cada vértice una posición en sentido antihorario. Si hacemos dos veces esta rotación, $r \circ r=r^2$ mueve cada vértice dos posiciones en sentido antihorario. De esta forma, $r^k$ mueve cada vértice $k$ posiciones en sentido antihorario. Como el polígono tiene $n$ vértices, $r^n$ es equivalente a no hacer nada. Si llamamos $e$ a la simetría de no hacer nada, tenemos $r^n=e$. Además, como rotar en sentido antihorario y luego en sentido horario equivale a no hacer nada, podemos decir que rotar en sentido horario es $r^{-1}$. Pero como $r^n=e$, $r^{n-1}\circ r=e$ y por lo tanto $r^{-1}=r^{n-1}$.

## Reflexiones

Ahora, si llamamos $s_A$ a la reflexión respecto al eje que pasa por el vértice $A$ y el centro, notamos que reflejar dos veces no hace nada. Es decir, $s_A^2=e$. Lo mismo ocurre con cada vértice: $s_B^2=e$, $s_C^2=e$, etc. También podemos reflejar respecto al eje que pasa por el medio de una arista y el centro. Si llamamos $s_{AB}$ a la reflexión por el eje que pasa por el punto medio de la arista $\overline{AB}$ y el centro, nuevamente $s^2_{AB}=e$.

![[grupo-diedral-rotacion-y-reflexiones.svg|El pentágono con una flecha de giro de 72 grados y dos ejes punteados, uno por A y otro por el punto medio de AB|300]]

*La rotación $r$ gira el pentágono 72° en sentido antihorario. La reflexión $s_A$ es respecto al eje que pasa por $A$, y $s_{AB}$, respecto al que pasa por el punto medio de $\overline{AB}$.*

Una observación importante es que reflejar a través del eje que pasa por cualquier vértice y el centro es equivalente a hacer una serie de rotaciones y después reflejar a través del eje que pasa por $A$ y el centro. Por ejemplo, en el pentágono de la figura, $s_B = s_A \circ r^{3}$. Para verificarlo, sigamos a los vértices $A$ y $B$. La rotación $r^3$ lleva $A$ a la posición de $D$, y $s_A$ intercambia la posición de $D$ con la de $C$, así que $s_A \circ r^3$ deja $A$ donde estaba $C$, igual que $s_B$. Del mismo modo, $r^3$ lleva $B$ a la posición de $E$, y $s_A$ la devuelve a la posición de $B$, así que $B$ no se mueve, igual que con $s_B$. Seguir dos vértices vecinos basta, porque una simetría queda determinada por dónde los deja. Para evitar trabajar con tantos símbolos, no se escribe el símbolo de composición y se asume que si dos elementos están juntos es porque hay que hacer su composición. Esto se llama yuxtaposición. Luego tenemos $s_B=s_A \: r^{3}$. De esta misma forma, podemos obtener $s_C =s_A \: r$, $s_{AB}=s_Ar^4$, etc. Esto no es una demostración, pero se intuye que todas las reflexiones se pueden escribir como combinación de rotaciones y $s_A$. Por eso, lo que se suele hacer es olvidar el resto de reflexiones y llamar $s_A=s$.

Con todo esto, el conjunto de todas las rotaciones y reflexiones del $n$-gono es $\{e,r,r^2,\dots,s_A,s_{AB},\dots\}=\{e,r,r^2,\dots,r^{n-1},s,sr,sr^2,\dots,sr^{n-1}\}$. Las potencias de $r$ llegan hasta $r^{n-1}$ porque $r^n=e$ y, por lo tanto, para cualquier $k$, $r^{n+k}=r^k$, de modo que ir más allá de $r^{n-1}$ da una potencia de $r$ que ya había aparecido en el conjunto.

## Cuántas simetrías hay

La lista anterior tiene $2n$ nombres. Veamos que corresponden a $2n$ simetrías distintas y que no hay otras, de modo que $D_n$ tiene exactamente $2n$ elementos.

Primero, una simetría queda determinada por dónde deja dos vértices vecinos, como $A$ y $B$. Una simetría no deforma el polígono, así que dos vértices unidos por una arista siguen unidos por una arista. Si sabemos dónde quedan $A$ y $B$, el vértice $C$, que es el otro vecino de $B$, tiene que quedar en la otra posición vecina a la de $B$. Con $C$ ubicado, lo mismo pasa con $D$, que es el otro vecino de $C$, y así sucesivamente hasta recorrer todo el polígono.

Ahora contemos. El vértice $A$ puede quedar en cualquiera de las $n$ posiciones. Una vez ubicado $A$, el vértice $B$ tiene que quedar en una de las dos posiciones vecinas. Luego hay a lo más $n·2=2n$ simetrías.

![[grupo-diedral-contar-simetrias.svg|Tres pentágonos con los vértices A, B, C, D y E en círculos de colores y una flecha gris en el centro; en el segundo y el tercero, A está en la misma esquina y B en esquinas vecinas distintas, y la flecha del tercero gira al revés|640]]

*A la izquierda, el pentágono original. Al centro, después de $r^2$, y a la derecha, después de la reflexión $s_B$. En ambos casos $A$ quedó en la misma esquina, pero $B$ quedó en vecinos distintos. Con $r^2$ las letras se siguen leyendo en sentido antihorario, como indica la flecha gris, y con $s_B$ se leen en sentido horario. Una vez ubicados $A$ y $B$, las demás letras quedan obligadas.*

Por último, los $2n$ elementos de la lista son distintos. Las rotaciones $e,r,\dots,r^{n-1}$ son distintas entre sí, porque mueven $A$ a posiciones distintas. Las rotaciones mantienen el sentido antihorario en que se leen $A,B,C,\dots$, mientras que $s$ lo invierte, así que cada $sr^k$ también lo invierte, y ninguna $sr^k$ es una rotación. Y si $sr^j=sr^k$, multiplicando por $s$ por la izquierda y usando $s^2=e$, obtenemos $r^j=r^k$. Por lo tanto $D_n$ tiene exactamente $2n$ elementos: el pentágono tiene $10$ simetrías y el triángulo, como vimos en [[Introducción]], tiene $6$.

## Propiedad mixta

Falta una propiedad fundamental del grupo diedral que es más fácil de explicar visualmente.

![[grupo-diedral-srs.svg|Pentágonos que pasan por una reflexión, una rotación y otra reflexión, y abajo por una sola rotación, con íconos bajo las flechas|640]]

*Arriba se aplican $s$, $r$ y $s$, en ese orden, y abajo se aplica $r^{-1}$. Los dos caminos terminan igual, así que $srs=r^{-1}$.*

Al reflejar, rotar y volver a reflejar, obtenemos lo mismo que rotar en el sentido contrario. Es decir, $srs=r^{-1}$. Con esto tenemos tres propiedades fundamentales de las rotaciones y reflexiones: $r^n=e$, $s^2=e$ y $srs=r^{-1}$, con las cuales se puede describir completamente el grupo diedral. Por ejemplo, en $D_3$, para calcular $(sr)(sr^2)$ no hace falta mover el triángulo: reagrupando, $(sr)(sr^2)=(srs)r^2=r^{-1}r^2=r$. Las tres reglas permiten reducir cualquier producto a la forma $r^k$ o $sr^k$.

Una consecuencia inmediata es que $D_n$ no es abeliano cuando $n \geq 3$. Multiplicando $srs=r^{-1}$ por $s$ por la izquierda y usando $s^2=e$, obtenemos $rs=sr^{-1}$. Si fuera $rs=sr$, tendríamos $sr=sr^{-1}$, y multiplicando otra vez por $s$ por la izquierda, $r=r^{-1}$, es decir, $r^2=e$. Pero $r^2$ mueve cada vértice dos posiciones, así que no es $e$ cuando $n \geq 3$. En palabras: rotar y después reflejar no es lo mismo que reflejar y después rotar.

## Demostración con números complejos

Hasta ahora no se ha demostrado ninguna de estas afirmaciones. Hay varias formas de demostrar las tres propiedades fundamentales, pero prefiero hacerlo utilizando números complejos (ver [[Números complejos]] y [[Forma polar y raíces de la unidad]]).

>[!teorema] Teorema
> Sea $P$ un polígono regular de $n$ lados en el plano. Luego:
> 1. $(R_{360^\circ/n})^n=e_N$
> 2. $S^2=e_N$
> 3. $SR_{360^\circ/n}S=(R_{360^\circ/n})^{-1}$
>
> Donde $R_{360^\circ/n}$ corresponde a la rotación en sentido antihorario de $\frac{360^\circ}{n}$, $S$ a la reflexión respecto al eje formado por un vértice y el origen, $e_N$ a la transformación que mantiene constantes todos los vértices, y la operación es la composición de simetrías.

>[!demostracion] Demostración
> Se utiliza $e_N$ en vez de $e$ como neutro para no confundirlo con el número de Euler. Representemos $P$ en el plano complejo. Situemos un vértice, al cual llamaremos vértice principal, en $1$. Representaremos el polígono de manera tal que todos sus vértices yazcan en la circunferencia unitaria de ecuación $z=e^{i\theta}$, donde $\theta$ es de la forma $\frac{2\pi k}{n}$, con $0 \leq k \leq n-1$. Decimos que la posición del vértice es $k$. Definimos $R_{360^\circ/n}: \mathbb{C} \rightarrow \mathbb{C}$ tal que, para todo $z \in \mathbb{C}$, $R_{360^\circ/n}(z)=z·e^{2\pi i/n}$. Esto efectivamente es una rotación, ya que si $z=e^{2\pi ik/n}$, entonces $R_{360^\circ/n}(z)=e^{2\pi ik/n}·e^{2\pi i/n}=e^{2\pi(k+1) i/n}$. Para $0 \leq k \leq n-2$, cada $k+1$ representa el vértice en la siguiente posición. Para $k=n-1$, $e^{2\pi(k+1) i/n}=e^{2\pi n i/n}=e^{2\pi i}=e^{0i}$, por lo que va a $k=0$. Es decir, cada vértice va a la posición siguiente en sentido antihorario.
>
>![[grupo-diedral-plano-complejo.svg|Un pentágono inscrito en la circunferencia unitaria del plano complejo, con un vértice en 1 y una flecha de giro de 72 grados|380]]
>
>*El pentágono en el plano complejo. Sus vértices están en la circunferencia unitaria, con el vértice principal en $1$, y $R_{360^\circ/n}$ los gira 72° en sentido antihorario.*
>
> Ahora, definimos $S: \mathbb{C} \rightarrow \mathbb{C}$ tal que, para todo $z \in \mathbb{C}$, $S(z)=\overline{z}$, el conjugado de $z$. Para un vértice $z=e^{i\theta}$, esto da $S(z)=e^{-i\theta}$. Esto corresponde a una reflexión a través del eje formado por el vértice principal y el origen, es decir, el eje horizontal, porque $e^{-i\theta}=\cos(-\theta)+i\,\mathrm{sen}(-\theta)=\cos(\theta)-i\,\mathrm{sen}(\theta)$. Como la parte imaginaria cambia de signo, estamos reflejando respecto al eje real. Con estas dos funciones:
>
>1. Sea $Q(m): ({R_{360^\circ/n}})^m(z)=z·e^{2\pi im/n}$. $Q(1): R_{360^\circ/n}(z)=z·e^{2\pi i/n}$, que es la definición, por lo que $Q(1)$ es verdadera. Sea $Q(m)$ verdadera. Luego, $({R_{360^\circ/n}})^m(z)=z·e^{2\pi im/n}$. Componiendo ambos lados con $R_{360^\circ/n}$, obtenemos $({R_{360^\circ/n}})^{m+1}(z)=R_{360^\circ/n}(z·e^{2\pi im/n})=z·e^{2\pi im/n}·e^{2\pi i/n}=z·e^{2\pi i(m+1)/n}$, que es precisamente $Q(m+1)$. Como $Q(1)$ es verdadera y $Q(m) \implies Q(m+1)$, por inducción, para todo $m\in \mathbb{N}$, $({R_{360^\circ/n}})^m(z)=z·e^{2\pi im/n}$. Con esta identidad, tenemos $({R_{360^\circ/n}})^n(z)=z·e^{2\pi in/n}=z·e^{2\pi i}=z$. Luego $({R_{360^\circ/n}})^n$ deja constante cada vértice, por lo que $({R_{360^\circ/n}})^n=e_N$.
>
>2. $S^2(z)=S \circ S(z)$. Sea $z=e^{i\theta}$. Luego, $S(z)=e^{-i\theta}=e^{i(-\theta)}$. Como $S(z)$ es de la forma $e^{i\alpha}$ con $\alpha=-\theta$, $S \circ S(z)=e^{-i\alpha}=e^{-i(-\theta)}=e^{i\theta}=z$. Como $S^2$ deja constante cada vértice, $S^2=e_N$.
>
>3. $SR_{360^\circ/n}S(z)=S \circ R_{360^\circ/n} \circ S(z)$. Sea $z=e^{i\theta}$. Luego, $S \circ R_{360^\circ/n} \circ S(z) = S \circ R_{360^\circ/n}(e^{-i\theta})=S(e^{-i\theta}·e^{2\pi i/n})=S(e^{i((2\pi /n)-\theta)})=e^{-i((2\pi /n)-\theta)}=e^{i(\theta-2\pi /n)}=z·e^{-i2\pi /n}$. Para verificar que es el inverso, podemos componer con $R_{360^\circ/n}$. $SR_{360^\circ/n}S \circ R_{360^\circ/n}(z)=SR_{360^\circ/n}S(e^{i\theta}·e^{2\pi i/n})= SR_{360^\circ/n} S(e^{i((2\pi /n)+\theta)})=e^{i((2\pi /n)+\theta)}·e^{-i2\pi /n}=e^{i((2\pi /n)+\theta -(2\pi /n))}=e^{i\theta}=z$. Luego $(SR_{360^\circ/n}S) R_{360^\circ/n}=e_N$, por lo que $SR_{360^\circ/n}S=(R_{360^\circ/n})^{-1}$.
>
> Con esto, se obtiene $({R_{360^\circ/n}})^n=e_N$, $S^2=e_N$ y $SR_{360^\circ/n}S=(R_{360^\circ/n})^{-1}$.

## Por qué es un grupo

Ahora viene la parte más importante: demostrar que, a partir de las relaciones $r^n=e$, $s^2=e$ y $srs=r^{-1}$, el conjunto $D_n$ es un grupo.

>[!teorema] Teorema
> Sea $D_n=\{e,r,r^2,\dots,r^{n-1},s,sr,sr^2,\dots,sr^{n-1}\}$ tal que se cumplen:
> 1. $\circ$ es una operación asociativa en $D_n$, que también denotamos por yuxtaposición.
> 2. Para todo $a\in D_n$, $ea=a$.
> 3. $r^n=e$, $s^2=e$ y $srs=r^{n-1}$.
>
> Luego, $(D_n,\circ)$ es un grupo.

>[!demostracion] Demostración
> Sea $D_n=\{e,r,r^2,\dots,r^{n-1},s,sr,sr^2,\dots,sr^{n-1}\}$ y $r^n=e$, $s^2=e$, $srs=r^{n-1}$. Queremos mostrar que se cumplen los cuatro axiomas de grupo. Dejamos la clausura para el final porque usa una propiedad que demostraremos al estudiar el inverso. Para efectos de esta demostración, $x\in [0,n-1]$ indica que $x$ es un entero entre $0$ y $n-1$.
> 
> 1. Por hipótesis, la operación $\circ$ es asociativa. Por lo tanto se cumple el axioma de asociatividad en $(D_n,\circ)$.
> 2. Para el neutro, por hipótesis $e$ es el neutro. Por lo tanto se cumple el axioma de neutro en $(D_n,\circ)$.
> 3. Para el inverso, como todo elemento de $D_n$ se puede escribir como $r^k$ o $sr^k$ con $k \in [0,n-1]$, podemos separar el problema en dos casos:
>
> 3.1. Sea $k \in [0,n-1]$. Tengamos $r^k$. Como $k \in [0,n-1]$, $n-k \in [1,n]$. Como $r^n=e=r^0$, $r^{n-k}$ se puede escribir como $r^w$ con $w \in [0,n-1]$, por lo que $r^{n-k} \in D_n$. Además, $r^{n-k}r^k=r^n=e$. Por lo tanto $(r^k)^{-1}=r^{n-k} \in D_n$.
>
> Antes del siguiente caso, demostraremos una propiedad que será útil en un momento. Por el caso anterior, $r^{-1}=r^{n-1}$ y, en general, escribimos $r^{-t}=(r^t)^{-1}=r^{n-t}$. Ahora, como $srs=r^{n-1}=r^{-1}$, multiplicando por $s$ a la izquierda y a la derecha a ambos lados, $s^2rs^2=sr^{-1}s$, por lo tanto $r=sr^{-1}s$. Sea $P(t):r^t=sr^{-t}s$. $P(0): r^0=sr^{0}s$, luego $e=ss$, por lo que $P(0)$ es verdadera. Ahora, sea $P(x)$ verdadera para algún $x \in [0,n-2]$. Luego: $r^x=sr^{-x}s$. Multiplicando por la izquierda por $r$ al lado izquierdo y por $sr^{-1}s$ al lado derecho, lo cual es válido porque son equivalentes: $rr^x=sr^{-1}ssr^{-x}s$, luego $r^{x+1}=sr^{-1}r^{-x}s$. Como $r^{-1}r^{-x}=r^{n-1}r^{n-x}=r^nr^{n-(x+1)}=r^{-(x+1)}$, obtenemos $r^{x+1}=sr^{-(x+1)}s$. Luego $P(x) \implies P(x+1)$. Como $x+1$ recorre $[1,n-1]$, por inducción, para todo $t\in [0,n-1]$ se cumple $r^t=sr^{-t}s$.
>
> 3.2. Sea $k \in [0,n-1]$. Tengamos $(sr^k)(sr^k)=(sr^ks)r^k$. Por el punto anterior, $r^k=sr^{-k}s$. Multiplicando por $s$ a la izquierda y a la derecha, obtenemos rápidamente $sr^ks=r^{-k}$. Sustituyendo: $(sr^ks)r^k=r^{-k}r^k=e$. Luego $(sr^k)(sr^k)=e$, por lo tanto $(sr^k)^{-1}=sr^k$.
>
> Como estos dos casos abarcan todos los elementos de $D_n$, se demostró que para todo elemento en $D_n$ existe un inverso. Por lo tanto, se cumple el axioma de inverso en $(D_n,\circ)$.
>
> 4. Para la clausura, queremos demostrar que la operación de dos elementos cualesquiera de $D_n$ resulta en un elemento de $D_n$. Como todo elemento de $D_n$ se puede escribir como $r^k$ o $sr^k$ con $0\leq k \leq n-1$, podemos separar el problema en casos:
>
> 4.1. Sean $p,q \in [0,n-1]$. Luego, $r^p \circ r^q=r^{p+q}$. Sea $p+q=kn+c$, con $k \in \mathbb{Z}$ y $c \in [0,n-1]$. Luego: $r^{p+q}=r^{kn+c}=r^{kn}·r^c=(r^n)^k·r^c$. Como $r^n=e$, sustituyendo: $(r^n)^k·r^c=(e)^k·r^c=r^c$. Como $c \in [0,n-1]$, $r^c \in D_n$. Por lo tanto $r^p \circ r^q \in D_n$.
>
> 4.2. Sean $p,q \in [0,n-1]$. Tengamos $r^p \circ sr^q$. Como se demostró previamente, para todo $t\in [0,n-1]$ se cumple $r^t=sr^{-t}s$, y en particular para $p$. Luego, $r^p=sr^{-p}s$. Sustituyendo en $r^p \circ sr^q$, obtenemos $sr^{-p}ssr^q=sr^{-p}r^q=sr^{q-p}$. Sea $q-p=kn+c$, con $k \in \mathbb{Z}$ y $c \in [0,n-1]$. Luego $sr^{q-p}=sr^{kn+c}=s(r^n)^kr^c=sr^c$. Como $c \in [0,n-1]$, $sr^c \in D_n$. Por lo tanto $r^p\circ sr^q \in D_n$.
>
> 4.3. Sean $p,q \in [0,n-1]$. Tengamos $sr^p \circ r^q$. Sabemos que para todo $t\in [0,n-1]$ se cumple $r^t=sr^{-t}s$, y en particular para $p$. Luego, $r^p=sr^{-p}s$. Sustituyendo en $sr^p \circ r^q$, obtenemos $ssr^{-p}sr^q=r^{-p}sr^q$. Sea $-p=kn+c$, con $k \in \mathbb{Z}$ y $c \in [0,n-1]$. Luego: $r^{-p}sr^q=r^{kn+c}sr^q=(r^n)^kr^csr^q=r^csr^q$. Como $c,q \in [0,n-1]$, en el caso anterior se demostró $r^c\circ sr^q \in D_n$. Por lo tanto $sr^p \circ r^q \in D_n$.
>
> 4.4. Sean $p,q \in [0,n-1]$. Tengamos $sr^p \circ sr^q$. Sabemos que para todo $t\in [0,n-1]$ se cumple $r^t=sr^{-t}s$, y en particular para $p$. Luego, $r^p=sr^{-p}s$. Sustituyendo en $sr^p \circ sr^q$, obtenemos $ssr^{-p}ssr^q=r^{-p}r^q$. Sea $-p=kn+c$, con $k \in \mathbb{Z}$ y $c \in [0,n-1]$. Luego: $r^{-p}r^q=r^{kn+c}r^q=(r^n)^kr^cr^q=r^cr^q$. Como $c,q \in [0,n-1]$, en el primer caso se demostró $r^c\circ r^q \in D_n$. Por lo tanto $sr^p \circ sr^q \in D_n$.
>
> Como se han cubierto todos los casos de operación de dos elementos del conjunto, queda demostrada la clausura en $(D_n,\circ)$. Comprobados los cuatro axiomas, $(D_n,\circ)$ es un grupo.

## Consecuencias

Este teorema nos permitió concluir varios resultados del grupo diedral:

- $r^k=sr^{-k}s$
- $r^{-k}=sr^ks$
- $(r^k)^{-1}=r^{n-k}$
- $(sr^k)^{-1}=sr^k$

También nos deja algunos resultados más profundos. Como la demostración se hizo de forma abstracta sin recurrir a las propiedades geométricas de $r$ y $s$, las tres propiedades fundamentales, $r^n=e$, $s^2=e$ y $srs=r^{n-1}$, bastan para que $D_n$ sea un grupo. En particular, cualquier combinación de rotaciones y reflexiones siempre resulta en una rotación o una reflexión, y las simetrías de un polígono regular obedecen las leyes de la teoría de grupos, por lo que se pueden usar todas las propiedades que vimos en capítulos anteriores. Para mantener la práctica, te dejo un ejercicio sobre este grupo.

## Ejercicio

>[!ejercicio] Ejercicio
> Tengamos $(D_n,\circ)$ con $n$ par mayor que $2$. Demuestra que para todo $a\in D_n$, se cumple que $ar^{n/2}=r^{n/2}a$. Es decir, $r^{n/2}$ conmuta con todo elemento de $D_n$.
>>[!demostracion]- Solución
>> Tengamos $(D_n,\circ)$ con $n$ par mayor que $2$. Como $r^{n/2}r^{n/2}=r^n=e$, $(r^{n/2})^{-1}=r^{n/2}$. Sea $a \in D_n$. Podemos separar dos casos según la forma de $a$:
>>
>> 1. Sea $a=r^t$ con $t \in [0,n-1]$. Luego, $ar^{n/2}=r^tr^{n/2} =r^{t+n/2} =r^{n/2+t}=r^{n/2}r^t=r^{n/2}a$. Por lo tanto, $ar^{n/2}=r^{n/2}a$.
>>
>> 2. Sea $a=sr^t$ con $t \in [0,n-1]$. Luego, $ar^{n/2}=sr^tr^{n/2}=sr^{n/2+t}=sr^{n/2}r^t$. Sabemos que $sr^ks=r^{-k}$. Multiplicando por $s$ por la derecha a ambos lados, obtenemos $sr^ks^2 =r^{-k}s$, que equivale a $sr^k=(r^{k})^{-1}s$. Con $k=n/2$, obtenemos $sr^{n/2}=(r^{n/2})^{-1}s$, por lo tanto $sr^{n/2}=r^{n/2}s$. Sustituyendo, $sr^{n/2}r^t=r^{n/2}sr^t$. Como $a=sr^t$, obtenemos $ar^{n/2}=r^{n/2}a$.
>>
>> Como se abarcaron todos los casos, para todo $a\in D_n$ se tiene $ar^{n/2}=r^{n/2}a$. Por lo tanto $r^{n/2}$ conmuta con todo elemento de $D_n$.
