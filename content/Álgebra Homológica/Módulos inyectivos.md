---
description: "Los módulos inyectivos, que son la versión con las flechas al revés de los proyectivos: todo homomorfismo hacia ellos se extiende, Hom(-,I) es exacto, las sucesiones que empiezan en ellos se parten, y sobre Z son exactamente los grupos divisibles."
---
Un módulo proyectivo es uno desde el que todo homomorfismo se puede **levantar** a través de una sobreyección. Si se dan vuelta todas las flechas de esa definición, las sobreyecciones se convierten en inyecciones y levantar se convierte en **extender**. El resultado son los módulos inyectivos. Muchas cosas de [[Módulos proyectivos]] tienen una versión inyectiva, con la misma demostración y las flechas al revés, pero los ejemplos son muy distintos.

## Definición

>[!definicion] Definición
> Un módulo $I$ es **inyectivo** si, para todo homomorfismo inyectivo $f: A \to B$ y todo homomorfismo $\varphi: A \to I$, existe un homomorfismo $\psi: B \to I$ con $\psi \circ f=\varphi$.

Pensando en $A$ como un submódulo de $B$, mediante $f$, la definición dice que todo homomorfismo definido en el submódulo $A$ se puede **extender** a todo $B$. Por ejemplo, en álgebra lineal, toda función lineal definida en un subespacio se extiende a todo el espacio: se completa una base del subespacio a una base del espacio y se manda el resto de la base a $0$. Así, **todo espacio vectorial es inyectivo** sobre su cuerpo. Sobre $\mathbb{Z}$ pasa algo muy distinto.

**$\mathbb{Z}$ no es inyectivo.** Sea $f: \mathbb{Z} \to \mathbb{Z}$ multiplicar por $2$, que es inyectivo, y sea $\varphi=\mathrm{id}: \mathbb{Z} \to \mathbb{Z}$. Una extensión $\psi$ cumpliría $\psi(2)=\psi(f(1))=\varphi(1)=1$, pero $\psi(2)=2\psi(1)$ es par. En palabras: el homomorfismo identidad del subgrupo $2\mathbb{Z} \cong \mathbb{Z}$, que manda $2$ en $1$, no se extiende a $\mathbb{Z}$, porque haría falta "dividir $1$ por $2$" dentro de $\mathbb{Z}$.

## Propiedades

Comparando con el teorema **Hom(-,N) es exacto a la izquierda** de [[Funtores Hom]], decir que $I$ es inyectivo es decir que, para toda sucesión exacta corta $0 \to A \xrightarrow{f} B \to C \to 0$, la flecha $f^*: \mathrm{Hom}(B,I) \to \mathrm{Hom}(A,I)$ es sobreyectiva. Es decir, $\mathrm{Hom}(-,I)$ conserva las sucesiones exactas cortas.

>[!general] Las sucesiones que empiezan en un inyectivo se parten
>>[!teorema] Teorema
>> Si $I$ es inyectivo, toda sucesión exacta corta $0 \to I \xrightarrow{f} B \xrightarrow{g} C \to 0$ se parte.
>
>>[!demostracion] Demostración
>> Como $f$ es inyectivo e $I$ es inyectivo, la identidad $\mathrm{id}_I: I \to I$ se extiende: existe $r: B \to I$ con $r \circ f=\mathrm{id}_I$. Es una retracción, así que la sucesión se parte por el **lema de partición** de [[Sucesiones exactas que se parten]].

Para los proyectivos, la sección venía de levantar la identidad del módulo del final. Para los inyectivos, la retracción viene de extender la identidad del módulo del comienzo. Es la misma demostración, con las flechas al revés.

>[!general] Los inyectivos sobre Z son divisibles
>>[!teorema] Teorema
>> Todo grupo abeliano inyectivo es divisible: para todo $x$ y todo $n \geq 1$ existe $y$ con $ny=x$.
>
>>[!demostracion] Demostración
>> Sea $I$ inyectivo, $x \in I$ y $n \geq 1$. Sea $f: \mathbb{Z} \to \mathbb{Z}$ multiplicar por $n$, que es inyectivo, y sea $\varphi: \mathbb{Z} \to I$ el homomorfismo con $\varphi(1)=x$. Por ser inyectivo, existe $\psi: \mathbb{Z} \to I$ con $\psi(n)=\psi(f(1))=\varphi(1)=x$. Con $y=\psi(1)$ se tiene $ny=\psi(n)=x$.

El recíproco también es cierto: todo grupo abeliano divisible es inyectivo. Se demuestra con el **criterio de Baer**, que dice que, para que un módulo $I$ sea inyectivo, basta poder extender los homomorfismos definidos en los ideales de $R$ a todo $R$. Sobre $\mathbb{Z}$, los ideales son los $n\mathbb{Z}$, y extender un homomorfismo $n\mathbb{Z} \to I$ es exactamente dividir por $n$ en $I$. La demostración del criterio de Baer usa el [[Lema de Zorn]] de una forma más delicada, así que no la incluimos. Con él:

>[!general] Inyectivos sobre los enteros
>>[!teorema] Teorema
>> Un grupo abeliano es inyectivo si y solo si es divisible.

Los ejemplos de [[Grupos divisibles]], como $\mathbb{Q}$ y $\mathbb{Q}/\mathbb{Z}$, son entonces grupos inyectivos. Los grupos finitos distintos de $0$ nunca lo son: en $\mathbb{Z}_n$, el $1$ no es $n$ veces nada, porque $n·y=0$ para todo $y$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que si $I_1$ e $I_2$ son inyectivos, entonces $I_1 \oplus I_2$ es inyectivo.
>>[!demostracion]- Solución
>> Sean $f: A \to B$ inyectivo y $\varphi: A \to I_1 \oplus I_2$, con coordenadas $\varphi_1$ y $\varphi_2$. Cada $\varphi_k$ se extiende a $\psi_k: B \to I_k$ con $\psi_k \circ f=\varphi_k$. Entonces $\psi(b)=(\psi_1(b),\psi_2(b))$ cumple $\psi \circ f=\varphi$.

>[!ejercicio] Ejercicio
> Demuestra que si $I$ es inyectivo y $I \subseteq B$, entonces $B \cong I \oplus B/I$.
>>[!demostracion]- Solución
>> La sucesión $0 \to I \to B \to B/I \to 0$, con la inclusión y la proyección, es exacta corta y empieza en un inyectivo, así que se parte por el teorema anterior, y el lema de partición da $B \cong I \oplus B/I$. Dicho de otra manera: un inyectivo siempre es un sumando directo de cualquier módulo que lo contenga.

>[!ejercicio] Ejercicio
> Demuestra que $\mathrm{Ext}^1(C,I)=0$ para todo $C$ si $I$ es inyectivo.
>>[!demostracion]- Solución
>> Sea $\cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \to C \to 0$ una resolución proyectiva, y sea $\beta: P_1 \to I$ con $\beta \circ d_2=0$. Entonces $\beta$ se anula en $\mathrm{Im}\,d_2=\ker d_1$, así que define $\bar{\beta}: P_1/\ker d_1 \to I$. Por el primer teorema de isomorfía, $P_1/\ker d_1 \cong \mathrm{Im}\,d_1 \subseteq P_0$, así que $\bar{\beta}$ es un homomorfismo definido en un submódulo de $P_0$. Como $I$ es inyectivo, se extiende a $h: P_0 \to I$, y entonces $h \circ d_1=\beta$. Luego $\beta \in \mathrm{Im}\,d_1^*$, y la homología en ese lugar, $\mathrm{Ext}^1(C,I)$, es $0$.
