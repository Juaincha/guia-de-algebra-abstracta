---
description: "Los módulos inyectivos, que son la versión con las flechas al revés de los proyectivos: todo homomorfismo hacia ellos se extiende, Hom(-,I) es exacto, las sucesiones que empiezan en ellos se parten, y sobre Z son exactamente los grupos divisibles."
---
Un módulo proyectivo es uno desde el que todo homomorfismo se puede **levantar** a través de una sobreyección. Si se dan vuelta todas las flechas de esa definición, las sobreyecciones se convierten en inyecciones y levantar se convierte en **extender**. El resultado son los módulos inyectivos. Muchas cosas de [[Módulos proyectivos]] tienen una versión inyectiva, con la misma demostración y las flechas al revés, pero los ejemplos son muy distintos.

## Definición

>[!definicion] Definición
> Un módulo $I$ es **inyectivo** si, para todo homomorfismo inyectivo $f: A \to B$ y todo homomorfismo $\varphi: A \to I$, existe un homomorfismo $\psi: B \to I$ con $\psi \circ f=\varphi$.

![[homologica-extension-inyectivo.svg|Un triángulo con I arriba a la izquierda, A abajo a la izquierda y B abajo a la derecha; una flecha de 0 a A, una flecha naranja f de A a B, una flecha azul phi de A hacia arriba hasta I, y una flecha punteada psi de B a I|330]]

*Dados la inyección naranja $f$ y el homomorfismo azul $\varphi$, la flecha punteada $\psi$ existe y cierra el triángulo: $\psi \circ f=\varphi$. Es el triángulo del levantamiento de los proyectivos, con las flechas al revés.*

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

El recíproco también es cierto: todo grupo abeliano divisible es inyectivo. El problema es que la definición pide extender homomorfismos desde **cualquier** submódulo de **cualquier** módulo, y eso es mucho para comprobar. El **criterio de Baer** dice que basta un caso muy particular: los submódulos de $R$, es decir, sus ideales.

## El criterio de Baer

>[!general] Criterio de Baer
>>[!teorema] Teorema
>> Un módulo $I$ es inyectivo si y solo si, para todo ideal $J$ de $R$, todo homomorfismo $J \to I$ se extiende a un homomorfismo $R \to I$.
>
>>[!demostracion] Demostración
>> **$\Rightarrow$.** Es la definición aplicada a la inclusión $J \to R$, que es inyectiva.
>>
>> **$\Leftarrow$.** Sea $f: A \to B$ inyectivo y sea $\varphi: A \to I$. Identificando $A$ con su imagen $f(A)$, podemos suponer que $A$ es un submódulo de $B$ y que $f$ es la inclusión. La idea es extender $\varphi$ de a un elemento a la vez, y usar el [[Lema de Zorn]] para llegar a todo $B$.
>>
>> Sea $\mathcal{E}$ el conjunto de los pares $(A',\varphi')$, con $A'$ un submódulo de $B$ que contiene a $A$ y $\varphi': A' \to I$ un homomorfismo que extiende a $\varphi$. Lo ordenamos diciendo que $(A',\varphi') \preceq (A'',\varphi'')$ si $A' \subseteq A''$ y $\varphi''$ extiende a $\varphi'$. No es vacío, porque contiene a $(A,\varphi)$. Si $\mathcal{C}$ es una cadena no vacía, la unión $U$ de sus submódulos es un submódulo, porque dos elementos de $U$ están en un mismo $A'$ de la cadena, y en $U$ se define $\varphi_U(x)=\varphi'(x)$ para cualquier $(A',\varphi')$ de la cadena con $x \in A'$. No depende de cuál, porque de dos pares de la cadena uno extiende al otro. Así, $(U,\varphi_U)$ es una cota superior. Por el lema de Zorn, hay un par maximal $(A_0,\varphi_0)$.
>>
>> Falta ver que $A_0=B$. Supongamos que no, y sea $b \in B$ con $b \notin A_0$. Sea
>> $$
>> J=\{r \in R \mid rb \in A_0\},
>> $$
>> que es un ideal de $R$, y sea $h: J \to I$, $h(r)=\varphi_0(rb)$, que es un homomorfismo. Por la hipótesis, $h$ se extiende a $H: R \to I$. Sea $x=H(1)$, de modo que $h(r)=H(r·1)=rx$ para todo $r \in J$. Definimos en el submódulo $A_0+Rb$
>> $$
>> \varphi_1(a+rb)=\varphi_0(a)+rx.
>> $$
>> Está bien definido: si $a+rb=a'+r'b$, entonces $(r-r')b=a'-a \in A_0$, así que $r-r' \in J$, y
>> $$
>> \varphi_0(a')-\varphi_0(a)=\varphi_0((r-r')b)=h(r-r')=(r-r')x,
>> $$
>> es decir, $\varphi_0(a)+rx=\varphi_0(a')+r'x$. Es un homomorfismo y extiende a $\varphi_0$, pero $A_0+Rb$ es más grande que $A_0$, lo que contradice que $(A_0,\varphi_0)$ sea maximal. Luego $A_0=B$, y $\psi=\varphi_0$ es la extensión buscada.

El paso clave es el último: para extender $\varphi_0$ a un elemento nuevo $b$, hay que decidir a dónde va $b$, y la única restricción es que los múltiplos $rb$ que ya estaban en $A_0$ vayan a donde ya iban. Esa restricción es un homomorfismo definido en el ideal $J$, y la hipótesis de Baer es justo lo que permite cumplirla.

Sobre $\mathbb{Z}$, los ideales son los $n\mathbb{Z}$, y extender un homomorfismo $n\mathbb{Z} \to I$ es exactamente dividir por $n$ en $I$. Eso da la caracterización completa.

>[!general] Inyectivos sobre los enteros
>>[!teorema] Teorema
>> Un grupo abeliano es inyectivo si y solo si es divisible.
>
>>[!demostracion] Demostración
>> Que los inyectivos son divisibles es el teorema **los inyectivos sobre Z son divisibles**. Al revés, sea $I$ divisible. Por el criterio de Baer, basta extender cada homomorfismo $h: n\mathbb{Z} \to I$ a $\mathbb{Z}$. Si $n=0$, el homomorfismo $0$ sirve. Si $n \geq 1$, sea $x=h(n)$ y, como $I$ es divisible, sea $y$ con $ny=x$. Entonces $H(k)=ky$ es un homomorfismo $\mathbb{Z} \to I$, y $H(nk)=nky=kx=k\,h(n)=h(nk)$, así que $H$ extiende a $h$.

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
