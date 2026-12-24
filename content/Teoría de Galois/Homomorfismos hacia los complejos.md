---
description: "Los homomorfismos de un cuerpo en C que dejan fijo a un subcuerpo, y el teorema de que hay exactamente [L:K] de ellos, con la consecuencia de que el grupo de automorfismos tiene a lo más [L:K] elementos."
---
En [[Automorfismos de cuerpos]] vimos que un automorfismo de $K(\alpha)$ manda $\alpha$ en otra raíz de su polinomio mínimo, pero que esa raíz puede no estar en $K(\alpha)$, como pasa con $\mathbb{Q}(\sqrt[3]{2})$. Si dejamos que el automorfismo "salga" del cuerpo y caiga en $\mathbb{C}$, la cuenta queda exacta: hay tantas formas de hacerlo como el grado. Este es el resultado técnico central de la sección. Los cuerpos son subcuerpos de $\mathbb{C}$.

## Definición

>[!definicion] Definición
> Sea $L/K$ una extensión. Un **$K$-homomorfismo** de $L$ en $\mathbb{C}$ es un homomorfismo de cuerpos $\varphi: L \to \mathbb{C}$ que deja fijo a cada elemento de $K$. Más en general, si $\tau: K \to \mathbb{C}$ es un homomorfismo, una **extensión** de $\tau$ a $L$ es un homomorfismo $\varphi: L \to \mathbb{C}$ con $\varphi(a)=\tau(a)$ para todo $a \in K$.

Un homomorfismo de cuerpos respeta sumas, productos y el $1$, y por **los homomorfismos de cuerpos son inyectivos**, de [[Subcuerpos y homomorfismos de cuerpos]], siempre es inyectivo. Todo elemento de $\mathrm{Aut}(L/K)$ es un $K$-homomorfismo de $L$ en $\mathbb{C}$ cuya imagen es $L$.

Si $\tau: K \to \mathbb{C}$ es un homomorfismo y $f=\sum c_ix^i \in K[x]$, escribimos $f^\tau=\sum \tau(c_i)x^i$, el polinomio con los coeficientes transformados. Como $\tau$ respeta sumas y productos, $(fg)^\tau=f^\tau g^\tau$, y si $\varphi$ extiende a $\tau$, entonces $\varphi(f(\alpha))=f^\tau(\varphi(\alpha))$, con la misma cuenta de **un automorfismo manda raíces en raíces**.

Por ejemplo, si $K=\mathbb{Q}(\sqrt{2})$, $\tau$ es la conjugación $a+b\sqrt{2} \mapsto a-b\sqrt{2}$ y $f=x^2-\sqrt{2}$, entonces $f^\tau=x^2+\sqrt{2}$. Las raíces de $f$ son $\pm\sqrt[4]{2}$ y las de $f^\tau$ son $\pm i\sqrt[4]{2}$: al cambiar los coeficientes, las raíces también cambian, y una extensión de $\tau$ tiene que mandar las primeras en las segundas.

¿Por qué extender un $\tau$ cualquiera, y no solo la identidad de $K$? Porque la cuenta se hace por pisos. Para contar los homomorfismos de $\mathbb{Q}(\sqrt{2},\sqrt{3})$ en $\mathbb{C}$, primero se elige a dónde va $\sqrt{2}$, lo que da dos homomorfismos de $\mathbb{Q}(\sqrt{2})$ en $\mathbb{C}$: la identidad y la conjugación. Después hay que extender **cada uno** de ellos al piso de arriba. La conjugación ya no deja fijo al cuerpo de abajo, $\mathbb{Q}(\sqrt{2})$, así que hace falta un teorema que sepa extender homomorfismos que mueven el cuerpo de abajo. Ese es el papel de $\tau$.

## El caso de un solo elemento

>[!general] Extensiones a K(α)
>>[!teorema] Teorema
>> Sea $\alpha$ algebraico sobre $K$ con polinomio mínimo $m$ de grado $n$, y sea $\tau: K \to \mathbb{C}$ un homomorfismo. Luego $\tau$ tiene exactamente $n$ extensiones a $K(\alpha)$, una por cada raíz $\beta$ de $m^\tau$, y la correspondiente manda $\alpha$ en $\beta$.
>
>>[!demostracion] Demostración
>> Si $\varphi$ extiende a $\tau$, entonces $m^\tau(\varphi(\alpha))=\varphi(m(\alpha))=0$, así que $\varphi(\alpha)$ es raíz de $m^\tau$, y $\varphi$ queda determinado por $\varphi(\alpha)$, porque todo elemento de $K(\alpha)$ es $\sum_{i<n} c_i\alpha^i$ y $\varphi$ lo manda en $\sum \tau(c_i)\varphi(\alpha)^i$.
>>
>> Recíprocamente, sea $\beta$ una raíz de $m^\tau$, y definamos $\varphi\left(\sum_{i<n} c_i\alpha^i\right)=\sum_{i<n} \tau(c_i)\beta^i$. Está bien definida porque $1,\alpha,\dots,\alpha^{n-1}$ es una base, y respeta sumas y el $1$. Para los productos, si $f,g \in K[x]$ tienen grado menor que $n$, por la **división con resto**, $fg=qm+r$ con $\deg r<n$, así que $f(\alpha)g(\alpha)=r(\alpha)$. Aplicando $\tau$ a los coeficientes, $f^\tau g^\tau=q^\tau m^\tau+r^\tau$, y evaluando en $\beta$, $f^\tau(\beta)g^\tau(\beta)=r^\tau(\beta)$, porque $m^\tau(\beta)=0$. Es decir, $\varphi(f(\alpha))\varphi(g(\alpha))=\varphi(r(\alpha))=\varphi(f(\alpha)g(\alpha))$.
>>
>> Falta contar las raíces de $m^\tau$. Como $\tau: K \to \tau(K)$ es un isomorfismo que respeta productos de polinomios, $m^\tau$ es irreducible en $\tau(K)[x]$, porque una factorización de $m^\tau$ daría, aplicando $\tau^{-1}$, una de $m$. Por **los irreducibles no tienen raíces repetidas**, de [[Cuerpo de descomposición]], $m^\tau$ tiene $n$ raíces distintas. Por lo tanto hay exactamente $n$ extensiones.

Volviendo al ejemplo de $K=\mathbb{Q}(\sqrt{2})$ con $\tau$ la conjugación: $\alpha=\sqrt[4]{2}$ tiene polinomio mínimo $m=x^2-\sqrt{2}$ sobre $K$, y $m^\tau=x^2+\sqrt{2}$ tiene las raíces $\pm i\sqrt[4]{2}$. Por el teorema, la conjugación se extiende de exactamente dos maneras a $K(\sqrt[4]{2})=\mathbb{Q}(\sqrt[4]{2})$: mandando $\sqrt[4]{2}$ en $i\sqrt[4]{2}$ o en $-i\sqrt[4]{2}$. Ninguna de las dos puede dejar $\sqrt[4]{2}$ en su lugar, y es razonable: si $\varphi(\sqrt[4]{2})=\sqrt[4]{2}$, entonces $\varphi(\sqrt{2})=\varphi(\sqrt[4]{2})^2=\sqrt{2}$, y $\varphi$ no extendería a la conjugación.

## El caso general

>[!general] Cantidad de homomorfismos
>>[!teorema] Teorema
>> Sea $L/K$ una extensión finita y sea $\tau: K \to \mathbb{C}$ un homomorfismo. Luego $\tau$ tiene exactamente $[L:K]$ extensiones a $L$. En particular, hay exactamente $[L:K]$ homomorfismos de $L$ en $\mathbb{C}$ que dejan fijo a $K$.
>
>>[!demostracion] Demostración
>> Por inducción fuerte sobre $[L:K]$. Si $[L:K]=1$, entonces $L=K$, por **grado uno** de [[Extensiones y grado]], y la única extensión es $\tau$. Si $[L:K]>1$, sea $\alpha \in L \setminus K$, de grado $n>1$ sobre $K$. Por el teorema anterior, $\tau$ tiene $n$ extensiones $\tau_1,\dots,\tau_n$ a $K(\alpha)$. Como $[L:K(\alpha)]=\frac{[L:K]}{n}<[L:K]$, por la [[Ley de la torre]], cada $\tau_j$ tiene, por la hipótesis de inducción, exactamente $[L:K(\alpha)]$ extensiones a $L$. Toda extensión de $\tau$ a $L$, restringida a $K(\alpha)$, es uno de los $\tau_j$, y extensiones de $\tau_j$ distintos son distintas. Luego $\tau$ tiene $n·[L:K(\alpha)]=[L:K]$ extensiones a $L$.

>[!general] El grupo de automorfismos está acotado por el grado
>>[!teorema] Teorema
>> Si $L/K$ es finita, entonces $|\mathrm{Aut}(L/K)| \leq [L:K]$.
>
>>[!demostracion] Demostración
>> Cada elemento de $\mathrm{Aut}(L/K)$ es un $K$-homomorfismo de $L$ en $\mathbb{C}$, y hay exactamente $[L:K]$ de ellos.

La igualdad se da justo cuando todos los $K$-homomorfismos caen dentro de $L$. Esas son las extensiones de Galois, el tema de [[Extensiones de Galois]].

La demostración cuenta como un árbol: primero se elige dónde va $\alpha$, y para cada elección, de cuántas formas se sigue. Para $L=\mathbb{Q}(\sqrt[3]{2},\omega)$ sobre $\mathbb{Q}$, con $\alpha=\sqrt[3]{2}$, hay $3$ formas de elegir la imagen de $\sqrt[3]{2}$, y para cada una, $2$ de elegir la de $\omega$, que es raíz de $x^2+x+1$:

![[galois-arbol-homomorfismos.svg|Un árbol que parte de Q, se divide en tres ramas según la imagen de la raíz cúbica de 2, y cada rama se divide en dos según la imagen de omega, dando seis hojas|560]]

*Los $3·2=6$ homomorfismos de $\mathbb{Q}(\sqrt[3]{2},\omega)$ en $\mathbb{C}$. Cada camino desde la raíz es uno de ellos, y arriba, $\times 3$ y $\times 2$ indican cuántas opciones hay en cada paso, y la cuenta es la **ley de la torre**: $[L:\mathbb{Q}]=[L:\mathbb{Q}(\sqrt[3]{2})]·[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]$.*

## El ejemplo de Q(∛2)

Hay $[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3$ homomorfismos de $\mathbb{Q}(\sqrt[3]{2})$ en $\mathbb{C}$, uno por cada raíz de $x^3-2$:

$$
\sqrt[3]{2} \mapsto \sqrt[3]{2}, \qquad \sqrt[3]{2} \mapsto \sqrt[3]{2}\,\omega, \qquad \sqrt[3]{2} \mapsto \sqrt[3]{2}\,\omega^2.
$$

Solo el primero tiene imagen $\mathbb{Q}(\sqrt[3]{2})$. Los otros dos mandan el cuerpo real $\mathbb{Q}(\sqrt[3]{2})$ en los cuerpos no reales $\mathbb{Q}(\sqrt[3]{2}\,\omega)$ y $\mathbb{Q}(\sqrt[3]{2}\,\omega^2)$. Por eso hay un solo automorfismo.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Cuántos homomorfismos hay de $\mathbb{Q}(\sqrt{2},\sqrt{3})$ en $\mathbb{C}$? Descríbelos.
>>[!demostracion]- Solución
>> Por la **cantidad de homomorfismos**, hay $[\mathbb{Q}(\sqrt{2},\sqrt{3}):\mathbb{Q}]=4$. Cada uno manda $\sqrt{2}$ en $\pm\sqrt{2}$ y $\sqrt{3}$ en $\pm\sqrt{3}$, y queda determinado por esas imágenes, así que son las cuatro combinaciones de signos. Todos tienen imagen $\mathbb{Q}(\sqrt{2},\sqrt{3})$.

>[!ejercicio] Ejercicio
> Sea $\alpha$ algebraico sobre $K$ con polinomio mínimo $m$. Demuestra que $|\mathrm{Aut}(K(\alpha)/K)|$ es la cantidad de raíces de $m$ que están en $K(\alpha)$.
>>[!demostracion]- Solución
>> Por **extensiones a $K(\alpha)$** con $\tau$ la identidad, los $K$-homomorfismos de $K(\alpha)$ en $\mathbb{C}$ son los $\varphi_\beta$, con $\varphi_\beta(\alpha)=\beta$ para cada raíz $\beta$ de $m$. La imagen de $\varphi_\beta$ es $K(\beta)$. Si $\beta \in K(\alpha)$, entonces $K(\beta) \subseteq K(\alpha)$, y como ambos tienen grado $\deg m$ sobre $K$, son iguales, así que $\varphi_\beta$ es un automorfismo. Si $\beta \notin K(\alpha)$, la imagen no es $K(\alpha)$. Luego los automorfismos son los $\varphi_\beta$ con $\beta \in K(\alpha)$.
