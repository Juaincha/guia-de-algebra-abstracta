---
description: "La forma polar de un número complejo, por qué multiplicar complejos es girar y estirar, la fórmula de De Moivre, las raíces n-ésimas de la unidad como vértices de un polígono regular, las raíces primitivas, el grupo cíclico que forman y las raíces n-ésimas de cualquier complejo."
---
En [[Números complejos]] vimos que la suma de complejos es la suma de vectores del plano, y que multiplicar por $i$ gira el plano un cuarto de vuelta. Pero en la forma $a+bi$ el producto general, $(ac-bd)+(ad+bc)i$, no deja ver ninguna geometría. Para verla hay que describir cada punto de otra manera: no por sus dos coordenadas, sino por su distancia al origen y por su ángulo. Con esa descripción, el producto se vuelve muy simple: las distancias se multiplican y los ángulos se suman.

En este artículo vemos esa **forma polar**, la fórmula de De Moivre para las potencias, y su consecuencia más importante para el álgebra: las soluciones de $z^n=1$, que son los vértices de un polígono regular y forman un grupo cíclico. Esas raíces de la unidad aparecen en [[Grupo diedral]], en [[Extensiones ciclotómicas]] y en los caracteres de [[Definición de representación]]. Usamos el seno y el coseno con sus fórmulas de la suma, y medimos los ángulos en radianes: una vuelta completa es $2\pi$.

## El argumento y la forma polar

Sea $z=a+bi \neq 0$ y $r=|z|=\sqrt{a^2+b^2}$. El punto $\frac{z}{r}=\frac{a}{r}+\frac{b}{r}i$ tiene módulo $1$, así que está en la circunferencia de radio $1$ centrada en el origen. Todo punto de esa circunferencia es de la forma $(\cos\theta,\sin\theta)$ para algún ángulo $\theta$, medido desde el eje real positivo en sentido antihorario. Luego $\frac{a}{r}=\cos\theta$ y $\frac{b}{r}=\sin\theta$, y
$$
z=r(\cos\theta+i\sin\theta).
$$

>[!definicion] Definición
> Sea $z \neq 0$. Un **argumento** de $z$ es un ángulo $\theta$ tal que $z=|z|(\cos\theta+i\sin\theta)$. Esta escritura es la **forma polar** de $z$.

El argumento no es único: si $\theta$ sirve, también sirven $\theta+2\pi$, $\theta-2\pi$ y en general $\theta+2\pi k$ con $k \in \mathbb{Z}$, porque dar una vuelta completa vuelve al mismo punto. Al revés, dos argumentos de $z$ dan el mismo punto de la circunferencia, así que difieren en un múltiplo entero de $2\pi$. Con esa salvedad, $z$ queda determinado por su módulo y su argumento: dos complejos no nulos son iguales si y solo si tienen el mismo módulo y sus argumentos difieren en un múltiplo de $2\pi$.

**Ejemplos.**
- $1+i$ tiene módulo $\sqrt{2}$ y forma un ángulo de $45°$ con el eje real: $1+i=\sqrt{2}\left(\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}\right)$.
- $-2=2(\cos\pi+i\sin\pi)$, e $i=\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}$.
- $-1+\sqrt{3}\,i$ tiene módulo $\sqrt{1+3}=2$, y $\cos\theta=-\frac12$, $\sin\theta=\frac{\sqrt3}{2}$ dan $\theta=\frac{2\pi}{3}$: $-1+\sqrt3\,i=2\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right)$.

## Multiplicar es girar y estirar

>[!general] Producto en forma polar
>>[!teorema] Teorema
>> Si $z=r(\cos\alpha+i\sin\alpha)$ y $w=s(\cos\beta+i\sin\beta)$, entonces
>> $$
>> zw=rs\big(\cos(\alpha+\beta)+i\sin(\alpha+\beta)\big).
>> $$
>> Es decir, el módulo del producto es el producto de los módulos, y un argumento del producto es la suma de los argumentos.
>
>>[!demostracion] Demostración
>> Multiplicando,
>> $$
>> (\cos\alpha+i\sin\alpha)(\cos\beta+i\sin\beta)=(\cos\alpha\cos\beta-\sin\alpha\sin\beta)+i(\sin\alpha\cos\beta+\cos\alpha\sin\beta).
>> $$
>> Por las fórmulas de la suma, la parte real es $\cos(\alpha+\beta)$ y la imaginaria es $\sin(\alpha+\beta)$. Multiplicando por $rs$ se obtiene el resultado.

![[complejos-producto-rotacion.svg|Tres flechas desde el origen: azul hacia z con ángulo alfa, naranja hacia w con ángulo beta, y verde hacia zw con ángulo alfa más beta y más larga que las otras dos|400]]

*El producto $zw$ (verde) tiene como ángulo la suma de los ángulos de $z$ (azul) y $w$ (naranjo), y como largo el producto de sus largos. La línea punteada es la circunferencia de radio $1$.*

Visto como función, multiplicar por un $w$ fijo, $z \mapsto wz$, toma cada punto del plano, lo gira en el ángulo $\beta$ de $w$ y lo aleja del origen multiplicando su distancia por $|w|$. Si $|w|=1$, es solo un giro. Así, multiplicar por $i=\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}$ es girar en $90°$, como vimos en [[Números complejos]], y multiplicar por $-1$ es girar en $180°$. Ahora se entiende por qué $i^2=-1$: dos giros de $90°$ son un giro de $180°$.

La fórmula del producto también da la del inverso. Como $(\cos\theta+i\sin\theta)(\cos(-\theta)+i\sin(-\theta))=\cos 0+i\sin 0=1$,
$$
\frac{1}{r(\cos\theta+i\sin\theta)}=\frac{1}{r}\big(\cos(-\theta)+i\sin(-\theta)\big),
$$
y como $\cos(-\theta)=\cos\theta$ y $\sin(-\theta)=-\sin\theta$, si $r=1$ esto es el conjugado, de acuerdo con [[Números complejos]].

**Notación exponencial.** Es costumbre abreviar
$$
e^{i\theta}=\cos\theta+i\sin\theta.
$$
Para nosotros es solo una abreviatura, aunque está elegida para que coincida con la función exponencial del cálculo: lo que la justifica es que, con ella, el teorema anterior se lee $e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$, la misma regla que cumplen las potencias. Con esta notación, todo $z \neq 0$ se escribe $z=r\,e^{i\theta}$ con $r=|z|$, y se cumplen $e^{i·0}=1$, $e^{i\pi}=-1$, $e^{2\pi i}=1$, $\overline{e^{i\theta}}=e^{-i\theta}$ y $|e^{i\theta}|=1$. Es la notación que usan, por ejemplo, [[Grupo diedral]] y el [[Teorema fundamental del álgebra]].

## La fórmula de De Moivre

Si multiplicar por $z$ suma su ángulo, multiplicar $n$ veces por $z$ suma $n$ veces su ángulo.

>[!general] Fórmula de De Moivre
>>[!teorema] Teorema
>> Para todo ángulo $\theta$ y todo entero $n$,
>> $$
>> (\cos\theta+i\sin\theta)^n=\cos(n\theta)+i\sin(n\theta),
>> $$
>> es decir, $(e^{i\theta})^n=e^{in\theta}$. En consecuencia, $(r\,e^{i\theta})^n=r^n e^{in\theta}$.
>
>>[!demostracion] Demostración
>> Para $n=0$ los dos lados son $1$. Si vale para $n \geq 0$, por el **producto en forma polar** $(e^{i\theta})^{n+1}=e^{in\theta}e^{i\theta}=e^{i(n+1)\theta}$, así que por inducción vale para todo $n \geq 0$. Para $n=-m$ con $m>0$, como $e^{im\theta}e^{-im\theta}=e^{0}=1$, se tiene $(e^{i\theta})^{-m}=\big((e^{i\theta})^m\big)^{-1}=(e^{im\theta})^{-1}=e^{-im\theta}$. La última afirmación sale de $(r\,e^{i\theta})^n=r^n(e^{i\theta})^n$, que vale porque el producto es conmutativo.

**Ejemplos.**
- Como $1+i=\sqrt2\,e^{i\pi/4}$, se tiene $(1+i)^8=(\sqrt2)^8e^{2\pi i}=16$, y $(1+i)^{10}=32\,e^{i\,10\pi/4}=32\,e^{i\pi/2}·e^{2\pi i}=32i$. Hacer estas cuentas con la forma $a+bi$ requeriría multiplicar diez veces.
- **Fórmulas trigonométricas.** Con $n=3$ y $c=\cos\theta$, $s=\sin\theta$, desarrollando el cubo,
$$
\cos 3\theta+i\sin 3\theta=(c+is)^3=(c^3-3cs^2)+i(3c^2s-s^3).
$$
Igualando partes reales y usando $s^2=1-c^2$, $\cos 3\theta=c^3-3c(1-c^2)=4c^3-3c$. Es la fórmula con que se demuestra en [[Construcciones con regla y compás]] que no se puede trisecar un ángulo de $60°$.

## Las raíces de la unidad

>[!definicion] Definición
> Sea $n \geq 1$. Una **raíz $n$-ésima de la unidad** es un $z \in \mathbb{C}$ con $z^n=1$.

En los reales, $z^n=1$ tiene solo las soluciones $1$, y $-1$ si $n$ es par. En los complejos hay exactamente $n$.

>[!general] Las raíces n-ésimas de la unidad
>>[!teorema] Teorema
>> Sea $n \geq 1$ y $\zeta_n=e^{2\pi i/n}$. Las raíces $n$-ésimas de la unidad son exactamente los $n$ números distintos
>> $$
>> 1,\ \zeta_n,\ \zeta_n^2,\ \dots,\ \zeta_n^{n-1}, \qquad \zeta_n^k=e^{2\pi i k/n}=\cos\frac{2\pi k}{n}+i\sin\frac{2\pi k}{n}.
>> $$
>> Son los vértices de un polígono regular de $n$ lados inscrito en la circunferencia de radio $1$, con un vértice en $1$.
>
>>[!demostracion] Demostración
>> Por **De Moivre**, $(\zeta_n^k)^n=e^{2\pi i k}=\cos(2\pi k)+i\sin(2\pi k)=1$, así que todos son raíces. Son distintos porque sus argumentos $\frac{2\pi k}{n}$, con $0 \leq k \leq n-1$, están en $[0,2\pi)$: dos de ellos distintos difieren en un número entre $0$ y $2\pi$, que no es un múltiplo de $2\pi$.
>>
>> Al revés, sea $z^n=1$. Tomando módulos, $|z|^n=1$, y como $|z|$ es un real positivo, $|z|=1$. Escribimos $z=e^{i\theta}$. Por **De Moivre**, $e^{in\theta}=1=e^{i·0}$, así que $n\theta$ es un argumento de $1$ y por lo tanto $n\theta=2\pi m$ para algún entero $m$. Dividiendo $m$ por $n$, $m=nq+k$ con $0 \leq k \leq n-1$, y entonces $\theta=\frac{2\pi k}{n}+2\pi q$, que es un argumento de $\zeta_n^k$. Luego $z=\zeta_n^k$.
>>
>> Por último, los $\zeta_n^k$ tienen módulo $1$ y argumentos $\frac{2\pi k}{n}$ separados por el mismo ángulo $\frac{2\pi}{n}$, así que son los vértices de un polígono regular.

![[complejos-raices-sextas.svg|Un hexágono regular inscrito en la circunferencia unitaria con vértices 1 en gris, zeta y zeta a la quinta en naranjo, zeta cuadrado y zeta a la cuarta en azul, y zeta al cubo en verde; un arco naranjo marca el ángulo 2 pi sextos|380]]

*Las raíces sextas de la unidad, con $\zeta=\zeta_6$. Cada una tiene el color de su orden: $1$ (gris) tiene orden $1$, $\zeta^3=-1$ (verde) orden $2$, $\zeta^2$ y $\zeta^4$ (azul) orden $3$, y $\zeta$ y $\zeta^5$ (naranjo) orden $6$.*

Por ejemplo, $\zeta_4=i$ y las raíces cuartas son $1,i,-1,-i$, los vértices de un cuadrado. Las raíces sextas son $\pm1$ y $\pm\frac12\pm\frac{\sqrt3}{2}i$. Las raíces cúbicas son $1$ y $-\frac12\pm\frac{\sqrt3}{2}i$, que son las raíces sextas $1,\zeta_6^2,\zeta_6^4$: en general, toda raíz $d$-ésima de la unidad es también raíz $n$-ésima cuando $d \mid n$.

## El grupo de las raíces de la unidad

Llamemos $\mu_n$ al conjunto de las raíces $n$-ésimas de la unidad. Si $z^n=1$ y $w^n=1$, entonces $(zw)^n=z^nw^n=1$ y $\left(\frac1z\right)^n=\frac{1}{z^n}=1$. Así, $\mu_n$ contiene al $1$, y es cerrado bajo productos e inversos. Además, el producto de $\mu_n$ es asociativo y conmutativo porque lo es el de $\mathbb{C}$. Un conjunto con una operación así, asociativa, con neutro y con inversos, es lo que se llama un **grupo**, que se estudia a fondo desde [[Definiciones de grupo]].

Lo especial de $\mu_n$ es que todos sus elementos son potencias de uno solo, $\zeta_n$, y que multiplicarlos es sumar exponentes:
$$
\zeta_n^k\,\zeta_n^l=\zeta_n^{k+l}, \qquad \zeta_n^{k}=\zeta_n^{l} \text{ si y solo si } k \equiv l \pmod n.
$$
La segunda regla sale de la demostración anterior: $\zeta_n^k=\zeta_n^l$ significa $\zeta_n^{k-l}=1$, y eso pasa si y solo si $\frac{2\pi(k-l)}{n}$ es un múltiplo de $2\pi$, es decir, si $n \mid k-l$. Por lo tanto, multiplicar en $\mu_n$ es lo mismo que sumar exponentes módulo $n$, como en el reloj de $\mathbb{Z}_n$ de [[Grupo aditivo de enteros mod n]] y en las [[Congruencias]]. Un grupo cuyos elementos son todos potencias de un mismo elemento se llama **cíclico**; los grupos cíclicos se estudian en [[Grupos cíclicos]], y $\mu_n$ es el ejemplo que conviene tener en mente.

## Raíces primitivas

No solo $\zeta_n$ genera a $\mu_n$. En la figura, las potencias de $\zeta^5$ son $\zeta^5,\zeta^{10}=\zeta^4,\zeta^{15}=\zeta^3,\zeta^2,\zeta,1$, todas las raíces, pero las de $\zeta^2$ son solo $\zeta^2,\zeta^4,1$.

>[!definicion] Definición
> El **orden** de una raíz de la unidad $w$ es el menor entero $m \geq 1$ con $w^m=1$. Una raíz $n$-ésima de la unidad es **primitiva** si su orden es $n$.

Que $w$ tenga orden $m$ significa que sus potencias $1,w,\dots,w^{m-1}$ son distintas y que después se repiten, así que $w$ genera $m$ raíces. Una raíz $n$-ésima es primitiva cuando sus potencias recorren todo $\mu_n$.

>[!general] Orden de una raíz de la unidad
>>[!teorema] Teorema
>> Sea $d=\mathrm{mcd}(k,n)$. Entonces $\zeta_n^k$ tiene orden $\frac{n}{d}$. En particular, $\zeta_n^k$ es primitiva si y solo si $\mathrm{mcd}(k,n)=1$, y hay exactamente $\varphi(n)$ raíces primitivas, donde $\varphi(n)$ es la cantidad de enteros entre $1$ y $n$ coprimos con $n$.
>
>>[!demostracion] Demostración
>> Sea $m \geq 1$. Por la regla de los exponentes, $(\zeta_n^k)^m=\zeta_n^{km}=1$ si y solo si $n \mid km$. Escribimos $n=dn'$ y $k=dk'$, con $\mathrm{mcd}(n',k')=1$. Entonces $n \mid km$ equivale a $n' \mid k'm$, y por el **lema de Euclides**, de [[Máximo común divisor]], eso equivale a $n' \mid m$. El menor $m \geq 1$ que cumple esto es $m=n'=\frac{n}{d}$. El orden es $n$ exactamente cuando $d=1$, y los $k$ entre $0$ y $n-1$ con $\mathrm{mcd}(k,n)=1$ son $\varphi(n)$ (para $n=1$, el único es $k=0$).

Para $n=6$, los $k$ coprimos con $6$ son $1$ y $5$, así que las primitivas son $\zeta_6$ y $\zeta_6^5$, las naranjas de la figura; $\zeta_6^2$ tiene orden $\frac{6}{2}=3$ y $\zeta_6^3$ tiene orden $\frac63=2$. Para $n=12$, las primitivas son $\zeta_{12}^k$ con $k=1,5,7,11$. Las raíces primitivas son las protagonistas de [[Extensiones ciclotómicas]], donde se ve que el grupo de Galois de $\mathbb{Q}(\zeta_n)$ las permuta entre sí.

## Raíces n-ésimas de cualquier complejo

El mismo razonamiento resuelve $z^n=w$ para cualquier $w \neq 0$.

>[!general] Raíces n-ésimas
>>[!teorema] Teorema
>> Sea $w=s\,e^{i\varphi}$ con $s>0$, y $n \geq 1$. La ecuación $z^n=w$ tiene exactamente $n$ soluciones,
>> $$
>> z_k=\sqrt[n]{s}\;e^{i(\varphi+2\pi k)/n}, \qquad k=0,1,\dots,n-1,
>> $$
>> donde $\sqrt[n]{s}$ es la raíz real positiva. Equivalentemente, son $z_0\,\zeta_n^k$: una solución cualquiera multiplicada por las raíces $n$-ésimas de la unidad.
>
>>[!demostracion] Demostración
>> Sea $z_0=\sqrt[n]{s}\,e^{i\varphi/n}$. Por **De Moivre**, $z_0^n=s\,e^{i\varphi}=w$, así que $z_0 \neq 0$. Para cualquier $z$, $z^n=w=z_0^n$ si y solo si $\left(\frac{z}{z_0}\right)^n=1$, es decir, si y solo si $\frac{z}{z_0}=\zeta_n^k$ para algún $0 \leq k \leq n-1$. Las soluciones son entonces los $n$ números distintos $z_0\zeta_n^k=\sqrt[n]{s}\,e^{i\varphi/n}e^{2\pi ik/n}=z_k$.

Geométricamente, las raíces $n$-ésimas de $w$ también forman un polígono regular de $n$ lados, ahora de radio $\sqrt[n]{s}$ y girado. Por ejemplo, $8i=8\,e^{i\pi/2}$, y sus raíces cúbicas son $2e^{i\pi/6}=\sqrt3+i$, $2e^{i5\pi/6}=-\sqrt3+i$ y $2e^{i3\pi/2}=-2i$, los vértices de un triángulo equilátero. Se puede comprobar una: $(-2i)^3=-8i^3=8i$.

## Ejercicios

>[!ejercicio] Ejercicio
> Escribe $\sqrt3+i$ en forma polar y calcula $(\sqrt3+i)^6$.
>>[!demostracion]- Solución
>> Su módulo es $\sqrt{3+1}=2$, y $\cos\theta=\frac{\sqrt3}{2}$, $\sin\theta=\frac12$ dan $\theta=\frac{\pi}{6}$. Así, $\sqrt3+i=2e^{i\pi/6}$, y por **De Moivre** $(\sqrt3+i)^6=2^6e^{i\pi}=-64$.

>[!ejercicio] Ejercicio
> Sea $n \geq 2$. Demuestra que la suma de las raíces $n$-ésimas de la unidad es $0$: $1+\zeta_n+\zeta_n^2+\cdots+\zeta_n^{n-1}=0$.
>>[!demostracion]- Solución
>> Sea $S$ la suma. Multiplicando por $\zeta_n$, cada término pasa al siguiente y $\zeta_n^{n-1}$ pasa a $\zeta_n^n=1$, así que $\zeta_nS=S$. Luego $(\zeta_n-1)S=0$, y como $\zeta_n \neq 1$ cuando $n \geq 2$, se puede dividir por $\zeta_n-1$ y $S=0$. Geométricamente, los vértices de un polígono regular centrado en el origen tienen su centro de gravedad en el origen.

>[!ejercicio] Ejercicio
> Encuentra las cuatro raíces de $z^4=-4$ y usa el resultado para factorizar $x^4+4$ como producto de dos polinomios de grado $2$ con coeficientes enteros.
>>[!demostracion]- Solución
>> $-4=4e^{i\pi}$, así que las raíces son $\sqrt2\,e^{i(\pi+2\pi k)/4}$ para $k=0,1,2,3$, con argumentos $\frac{\pi}{4},\frac{3\pi}{4},\frac{5\pi}{4},\frac{7\pi}{4}$. Como $\sqrt2\,e^{i\pi/4}=1+i$, las raíces son $1+i$, $-1+i$, $-1-i$ y $1-i$. Agrupando cada raíz con su conjugada, $(x-(1+i))(x-(1-i))=x^2-2x+2$ y $(x-(-1+i))(x-(-1-i))=x^2+2x+2$. Luego $x^4+4=(x^2-2x+2)(x^2+2x+2)$, lo que se comprueba multiplicando.

>[!ejercicio] Ejercicio
> ¿Cuáles son las raíces primitivas de orden $8$? Escríbelas en la forma $a+bi$. ¿Qué orden tiene $\zeta_8^6$?
>>[!demostracion]- Solución
>> Los $k$ entre $0$ y $7$ coprimos con $8$ son $1,3,5,7$, así que las primitivas son $\zeta_8,\zeta_8^3,\zeta_8^5,\zeta_8^7$, con argumentos $45°,135°,225°,315°$: son $\pm\frac{\sqrt2}{2}\pm\frac{\sqrt2}{2}i$. Como $\mathrm{mcd}(6,8)=2$, $\zeta_8^6$ tiene orden $\frac82=4$; en efecto, $\zeta_8^6=e^{3\pi i/2}=-i$.
