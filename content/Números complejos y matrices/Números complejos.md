---
description: "Los números complejos desde cero: por qué hacen falta, su definición como pares de reales, la suma y el producto, el plano complejo, el conjugado, el módulo, el inverso 1/z y sus propiedades básicas."
---
La ecuación $x^2+1=0$ no tiene solución en los números reales: el cuadrado de un real nunca es negativo, así que $x^2+1 \geq 1$. Durante siglos esto se aceptó sin problema, hasta que en el siglo XVI apareció una situación incómoda. La fórmula de Cardano para resolver $x^3=15x+4$ da
$$
x=\sqrt[3]{2+\sqrt{-121}}+\sqrt[3]{2-\sqrt{-121}},
$$
con una raíz cuadrada de un número negativo en medio, aunque la ecuación tiene la solución real $x=4$, porque $4^3=64=15·4+4$. Bombelli se atrevió a calcular con $\sqrt{-1}$ como si fuera un número más, con la única regla $\sqrt{-1}·\sqrt{-1}=-1$, y obtuvo exactamente $4$, como vemos en un ejercicio al final. Es decir, para encontrar soluciones *reales* hacía falta pasar por números que no son reales.

Los números complejos son la forma ordenada de hacer eso: se agrega un número $i$ con $i^2=-1$ y se calcula con las reglas de siempre. En este artículo vemos cómo se definen, cómo se suman y multiplican, cómo se dibujan en un plano, y tres herramientas que la guía usa todo el tiempo: el conjugado, el módulo y el inverso $1/z$.

## La definición

Queremos un número $i$ con $i^2=-1$ y poder sumar y multiplicar como siempre. Si eso fuera posible, un número como $a+bi$, con $a,b$ reales, se multiplicaría con otro distribuyendo:
$$
(a+bi)(c+di)=ac+adi+bci+bd\,i^2=(ac-bd)+(ad+bc)i.
$$
Esta cuenta no demuestra que $i$ exista, pero dice cuál tiene que ser la regla del producto. La definición toma esa regla como punto de partida, usando solo pares de números reales, que sabemos que existen.

>[!definicion] Definición
> Un **número complejo** es un par ordenado $(a,b)$ de números reales. El conjunto de los números complejos se denota $\mathbb{C}$, y en él se definen la suma y el producto
> $$
> (a,b)+(c,d)=(a+c,\;b+d), \qquad (a,b)·(c,d)=(ac-bd,\;ad+bc).
> $$

Los pares de la forma $(a,0)$ se suman y multiplican igual que los reales: $(a,0)+(c,0)=(a+c,0)$ y $(a,0)(c,0)=(ac,0)$. Por eso identificamos el real $a$ con el par $(a,0)$, y así $\mathbb{R} \subseteq \mathbb{C}$. Llamamos $i=(0,1)$. Entonces
$$
i^2=(0,1)(0,1)=(0·0-1·1,\;0·1+1·0)=(-1,0)=-1,
$$
y todo par se escribe como $(a,b)=(a,0)+(b,0)(0,1)=a+bi$. Desde ahora escribimos siempre $a+bi$. El número $a$ es la **parte real** de $z=a+bi$, y se escribe $\mathrm{Re}(z)$, y $b$ es la **parte imaginaria**, $\mathrm{Im}(z)$. Dos complejos son iguales si y solo si tienen la misma parte real y la misma parte imaginaria, porque son pares ordenados.

En la práctica, la definición dice que se calcula como con polinomios en la letra $i$, reemplazando $i^2$ por $-1$ cada vez que aparece. Por ejemplo,
$$
(2+3i)(1-i)=2-2i+3i-3i^2=2+i+3=5+i.
$$
Las potencias de $i$ se repiten cada cuatro: $i^1=i$, $i^2=-1$, $i^3=-i$, $i^4=1$, y luego $i^5=i$ otra vez.

Con estas operaciones, $\mathbb{C}$ cumple todas las reglas usuales del cálculo: la suma y el producto son conmutativos y asociativos, el producto distribuye sobre la suma, $0$ y $1$ son neutros, y todo $z$ tiene un opuesto $-z=-a-bi$. La conmutatividad se ve directamente en la fórmula del producto, que no cambia si se intercambian $(a,b)$ y $(c,d)$. La asociatividad del producto es una cuenta: los dos lados de $\big((a+bi)(c+di)\big)(e+fi)=(a+bi)\big((c+di)(e+fi)\big)$ dan
$$
(ace-adf-bcf-bde)+(acf+ade+bce-bdf)\,i.
$$
Lo único que falta para tener un **cuerpo**, en el sentido de [[Definición de cuerpo]], es que todo $z \neq 0$ tenga inverso. Lo vemos más abajo, con el conjugado.

## El plano complejo

Como un complejo es un par de reales, se puede dibujar como un punto del plano: $a+bi$ es el punto de coordenadas $(a,b)$. El eje horizontal tiene a los reales y se llama **eje real**; el vertical tiene a los múltiplos reales de $i$ y se llama **eje imaginario**.

![[complejos-plano-y-conjugado.svg|El plano complejo con el punto azul z igual a 3 más 2i, su conjugado naranjo 3 menos 2i reflejado bajo el eje horizontal, y un segmento verde desde el origen hasta z que mide raíz de 13|360]]

*El número $z=3+2i$ (azul) es el punto $(3,2)$. Su conjugado $\overline{z}=3-2i$ (naranjo) es su reflejo en el eje real, y el segmento verde mide $|z|=\sqrt{13}$.*

La suma tiene una interpretación geométrica inmediata: se suman las coordenadas, así que $z+w$ es el cuarto vértice del paralelogramo que tiene como lados los segmentos de $0$ a $z$ y de $0$ a $w$. Es la misma regla con que se suman los vectores en física.

![[complejos-suma-paralelogramo.svg|Las flechas azul hacia z igual a 1 más 2i y naranja hacia w igual a 3 más i forman un paralelogramo turquesa cuya diagonal verde llega a z más w igual a 4 más 3i|400]]

*La suma $z+w$ (verde) es la diagonal del paralelogramo formado por $z$ (azul) y $w$ (naranjo).*

El producto también tiene un significado geométrico, que es más sorprendente: multiplicar por un complejo gira y estira el plano. Lo vemos en [[Forma polar y raíces de la unidad]]. Por ahora, un caso: $i(a+bi)=-b+ai$, y el punto $(-b,a)$ es el punto $(a,b)$ girado un cuarto de vuelta en torno al origen. Multiplicar por $i$ es girar en $90°$.

## El conjugado

>[!definicion] Definición
> El **conjugado** de $z=a+bi$ es $\overline{z}=a-bi$.

En el plano, $\overline{z}$ es el reflejo de $z$ en el eje real, como en la primera figura. Conjugar dos veces devuelve el número original, $\overline{\overline{z}}=z$. El conjugado se lleva bien con todas las operaciones.

>[!general] Propiedades del conjugado
>>[!teorema] Teorema
>> Para todo $z,w \in \mathbb{C}$, con $z=a+bi$:
>> 1. $\overline{z+w}=\overline{z}+\overline{w}$ y $\overline{zw}=\overline{z}\;\overline{w}$.
>> 2. $z+\overline{z}=2a$ y $z\,\overline{z}=a^2+b^2$. En particular, $z\,\overline{z}$ es un real mayor o igual que $0$, y es $0$ solo si $z=0$.
>> 3. $z$ es real si y solo si $z=\overline{z}$.
>
>>[!demostracion] Demostración
>> Sea $w=c+di$.
>> 1. $\overline{z+w}=(a+c)-(b+d)i=(a-bi)+(c-di)$. Para el producto, $zw=(ac-bd)+(ad+bc)i$, así que $\overline{zw}=(ac-bd)-(ad+bc)i$, y por otro lado $\overline{z}\;\overline{w}=(a-bi)(c-di)=(ac-bd)+(-ad-bc)i$, que es lo mismo.
>> 2. $z+\overline{z}=(a+bi)+(a-bi)=2a$ y $z\,\overline{z}=(a+bi)(a-bi)=a^2-abi+abi-b^2i^2=a^2+b^2$. Una suma de cuadrados de reales es $\geq 0$, y es $0$ solo si $a=b=0$.
>> 3. $z=\overline{z}$ dice $a+bi=a-bi$, es decir, $2b=0$, o sea $b=0$.

La primera propiedad tiene una consecuencia que la guía usa mucho. Si $f(x)=c_nx^n+\cdots+c_1x+c_0$ tiene coeficientes reales y $f(z)=0$, entonces, conjugando y usando que $\overline{c_k}=c_k$,
$$
0=\overline{f(z)}=c_n\overline{z}^n+\cdots+c_1\overline{z}+c_0=f(\overline{z}).
$$
Es decir, **las raíces no reales de un polinomio real vienen en pares conjugados**. Por ejemplo, las raíces de $x^2+2x+5$ son $-1+2i$ y $-1-2i$. Esto reaparece en [[Polinomios con coeficientes reales]].

## El módulo

>[!definicion] Definición
> El **módulo** de $z=a+bi$ es el real $|z|=\sqrt{a^2+b^2}$.

Por el teorema de Pitágoras, $|z|$ es la distancia del punto $(a,b)$ al origen, y $|z-w|$ es la distancia entre $z$ y $w$. Si $z$ es real, $|z|=\sqrt{a^2}$ es el valor absoluto de siempre. Por la propiedad 2 del conjugado,
$$
|z|^2=z\,\overline{z},
$$
y esta igualdad es la forma más cómoda de trabajar con el módulo, porque evita las raíces cuadradas.

>[!general] Propiedades del módulo
>>[!teorema] Teorema
>> Para todo $z,w \in \mathbb{C}$:
>> 1. $|z| \geq 0$, y $|z|=0$ si y solo si $z=0$.
>> 2. $|zw|=|z|\,|w|$ y $|\overline{z}|=|z|$.
>> 3. $|\mathrm{Re}(z)| \leq |z|$.
>> 4. **Desigualdad triangular:** $|z+w| \leq |z|+|w|$.
>
>>[!demostracion] Demostración
>> 1. Es la propiedad 2 del conjugado.
>> 2. Por las propiedades del conjugado, $|zw|^2=zw\,\overline{zw}=z\,\overline{z}\,w\,\overline{w}=|z|^2|w|^2$. Como los dos módulos son $\geq 0$, se puede sacar raíz. Además, $|\overline{z}|^2=a^2+(-b)^2=|z|^2$.
>> 3. $|a|=\sqrt{a^2} \leq \sqrt{a^2+b^2}$.
>> 4. Usando $|u|^2=u\,\overline{u}$,
>> $$
>> |z+w|^2=(z+w)(\overline{z}+\overline{w})=|z|^2+|w|^2+z\overline{w}+\overline{z\overline{w}}=|z|^2+|w|^2+2\,\mathrm{Re}(z\overline{w}),
>> $$
>> donde usamos $u+\overline{u}=2\,\mathrm{Re}(u)$ con $u=z\overline{w}$. Por la parte 3 y la parte 2, $\mathrm{Re}(z\overline{w}) \leq |z\overline{w}|=|z|\,|w|$, así que $|z+w|^2 \leq |z|^2+|w|^2+2|z||w|=(|z|+|w|)^2$. Sacando raíz se obtiene la desigualdad.

La desigualdad triangular dice, en el dibujo del paralelogramo, que la diagonal no es más larga que los dos lados juntos: ir de $0$ a $z+w$ en línea recta no es más largo que ir pasando por $z$. Es una de las herramientas de la demostración del [[Teorema fundamental del álgebra]].

La regla $|zw|=|z||w|$ esconde una identidad de números enteros. Escribiéndola al cuadrado con $z=a+bi$ y $w=c+di$:
$$
(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2.
$$
El producto de dos sumas de dos cuadrados es otra vez una suma de dos cuadrados. Por ejemplo, $5=1^2+2^2$ y $13=2^2+3^2$, y con $a=1,b=2,c=2,d=3$ se obtiene $65=(2-6)^2+(3+4)^2=4^2+7^2$. Esta identidad es el punto de partida de [[Sumas de dos cuadrados]].

## El inverso

Para dividir por $z=a+bi \neq 0$, la idea es multiplicar arriba y abajo por el conjugado, que convierte el denominador en el número real $z\,\overline{z}=|z|^2$.

>[!general] Inverso de un número complejo
>>[!teorema] Teorema
>> Todo $z \neq 0$ tiene un inverso multiplicativo, que es
>> $$
>> \frac{1}{z}=\frac{\overline{z}}{|z|^2}=\frac{a}{a^2+b^2}-\frac{b}{a^2+b^2}\,i.
>> $$
>> En consecuencia, $\mathbb{C}$ es un cuerpo.
>
>>[!demostracion] Demostración
>> Como $z \neq 0$, $|z|^2=a^2+b^2$ es un real distinto de $0$, y $z·\dfrac{\overline{z}}{|z|^2}=\dfrac{z\,\overline{z}}{|z|^2}=\dfrac{|z|^2}{|z|^2}=1$. Las demás reglas de un cuerpo ya las vimos al comienzo.

Por ejemplo, $\dfrac{1}{3+4i}=\dfrac{3-4i}{25}=\dfrac{3}{25}-\dfrac{4}{25}i$, y para dividir dos complejos se multiplica por el conjugado del denominador:
$$
\frac{1+2i}{3-i}=\frac{(1+2i)(3+i)}{(3-i)(3+i)}=\frac{3+i+6i+2i^2}{9+1}=\frac{1+7i}{10}.
$$
Del inverso sale también $\left|\frac{1}{z}\right|=\frac{1}{|z|}$, porque $|z|·\left|\frac{1}{z}\right|=\left|z·\frac{1}{z}\right|=1$. En particular, si $|z|=1$, entonces $\frac{1}{z}=\overline{z}$: para los puntos de la circunferencia de radio $1$, invertir es lo mismo que conjugar. Este hecho se usa en [[Grupo diedral]] y en [[Extensiones ciclotómicas]].

## Ecuaciones de segundo grado

Con $i$ disponible, toda ecuación $ax^2+bx+c=0$ con coeficientes reales y $a \neq 0$ tiene solución. Completando el cuadrado, la ecuación equivale a $\left(x+\frac{b}{2a}\right)^2=\frac{b^2-4ac}{4a^2}$. Si $\Delta=b^2-4ac<0$, el lado derecho es $-\frac{|\Delta|}{4a^2}$, y sus raíces cuadradas son $\pm i\frac{\sqrt{|\Delta|}}{2a}$, porque $\left(i\frac{\sqrt{|\Delta|}}{2a}\right)^2=-\frac{|\Delta|}{4a^2}$. Luego
$$
x=\frac{-b \pm i\sqrt{|\Delta|}}{2a}.
$$
Para $x^2+2x+5$, $\Delta=4-20=-16$ y $x=\frac{-2 \pm 4i}{2}=-1 \pm 2i$, dos raíces conjugadas, como predice la sección del conjugado. Que *todo* polinomio, de cualquier grado y aun con coeficientes complejos, tenga raíces en $\mathbb{C}$ es el [[Teorema fundamental del álgebra]].

## Ejercicios

>[!ejercicio] Ejercicio
> Verifica que $(2+i)^3=2+11i$ y que $(2-i)^3=2-11i$. Como $\sqrt{-121}=11i$, deduce que la fórmula de Cardano del comienzo da $x=(2+i)+(2-i)=4$.
>>[!demostracion]- Solución
>> $(2+i)^2=4+4i+i^2=3+4i$, y $(3+4i)(2+i)=6+3i+8i+4i^2=2+11i$. Conjugando, $(2-i)^3=\overline{(2+i)^3}=2-11i$. Así, $2+\sqrt{-121}=2+11i$ tiene a $2+i$ como raíz cúbica y $2-\sqrt{-121}=2-11i$ tiene a $2-i$, y la suma es $(2+i)+(2-i)=4$.

>[!ejercicio] Ejercicio
> Escribe en la forma $a+bi$ los números $(1+i)^4$, $\dfrac{2-i}{1+i}$ e $i^{2027}$.
>>[!demostracion]- Solución
>> $(1+i)^2=1+2i+i^2=2i$, así que $(1+i)^4=(2i)^2=-4$. Luego, $\dfrac{2-i}{1+i}=\dfrac{(2-i)(1-i)}{(1+i)(1-i)}=\dfrac{2-2i-i+i^2}{2}=\dfrac{1-3i}{2}$. Por último, las potencias de $i$ se repiten cada $4$ y $2027=4·506+3$, así que $i^{2027}=i^3=-i$.

>[!ejercicio] Ejercicio
> Encuentra los $z \in \mathbb{C}$ con $z^2=-8+6i$.
>>[!demostracion]- Solución
>> Sea $z=a+bi$. Entonces $z^2=(a^2-b^2)+2ab\,i$, y hay que resolver $a^2-b^2=-8$ y $ab=3$. Además, tomando módulos, $|z|^2=|z^2|=|-8+6i|=\sqrt{64+36}=10$, es decir, $a^2+b^2=10$. Sumando y restando con $a^2-b^2=-8$ se obtiene $a^2=1$ y $b^2=9$. Como $ab=3>0$, $a$ y $b$ tienen el mismo signo, y las soluciones son $z=1+3i$ y $z=-1-3i$. En efecto, $(1+3i)^2=1+6i+9i^2=-8+6i$.

>[!ejercicio] Ejercicio
> Demuestra que $|z|=1$ si y solo si $z \neq 0$ y $\dfrac{1}{z}=\overline{z}$. Deduce que si $|z|=|w|=1$, entonces $|zw|=1$ y $\left|\frac{1}{z}\right|=1$.
>>[!demostracion]- Solución
>> Si $|z|=1$, entonces $z \neq 0$ y $\frac{1}{z}=\frac{\overline{z}}{|z|^2}=\overline{z}$. Al revés, si $\frac{1}{z}=\overline{z}$, entonces $z\,\overline{z}=1$, es decir, $|z|^2=1$, y $|z|=1$. Si $|z|=|w|=1$, por las propiedades del módulo $|zw|=|z||w|=1$ y $\left|\frac{1}{z}\right|=|\overline{z}|=|z|=1$. Esto dice que los complejos de módulo $1$ son cerrados bajo productos e inversos; en [[Forma polar y raíces de la unidad]] vemos que forman un grupo.

>[!ejercicio] Ejercicio
> Demuestra que $|z+w|^2+|z-w|^2=2|z|^2+2|w|^2$, e interprétalo en el paralelogramo de $z$ y $w$.
>>[!demostracion]- Solución
>> Como en la demostración de la desigualdad triangular, $|z+w|^2=|z|^2+|w|^2+2\,\mathrm{Re}(z\overline{w})$, y cambiando $w$ por $-w$, $|z-w|^2=|z|^2+|w|^2-2\,\mathrm{Re}(z\overline{w})$. Sumando, los términos con $\mathrm{Re}$ se cancelan. En el paralelogramo, $|z+w|$ y $|z-w|$ son las dos diagonales, y $|z|$ y $|w|$ son los lados: la suma de los cuadrados de las diagonales es la suma de los cuadrados de los cuatro lados.
