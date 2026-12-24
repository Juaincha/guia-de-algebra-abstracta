---
description: "Los objetos iniciales y terminales, la propiedad universal más simple, con los ejemplos de los conjuntos, los grupos, los anillos y los conjuntos ordenados, por qué son únicos salvo isomorfismo, y cómo el producto es un objeto terminal en una categoría auxiliar."
---
En [[Productos y coproductos]] definimos el producto por una propiedad universal: hay una única flecha hacia él que cumple ciertas condiciones. En este artículo vemos la propiedad universal más simple de todas, sin condiciones: un objeto al que llega exactamente una flecha desde cada objeto, o del que sale exactamente una flecha hacia cada objeto. Son pocos objetos, pero aparecen en todas las categorías conocidas, y muchas propiedades universales se pueden reescribir en esta forma.

## Repaso

Una **categoría** tiene objetos, conjuntos de flechas $\mathrm{Hom}(A,B)$, una composición asociativa e identidades $\mathrm{id}_A$, como en [[Definición de categoría]]. Una flecha $f:A \to B$ es un **isomorfismo** si tiene una inversa $g:B \to A$, con $g \circ f=\mathrm{id}_A$ y $f \circ g=\mathrm{id}_B$.

## La definición

>[!definicion] Definición
> Sea $\mathcal{C}$ una categoría.
> 1. Un objeto $I$ es **inicial** si para todo objeto $X$ hay exactamente una flecha $I \to X$.
> 2. Un objeto $T$ es **terminal** si para todo objeto $X$ hay exactamente una flecha $X \to T$.

![[categorias-inicial-terminal.svg|Dos diagramas. A la izquierda, un objeto I al centro con una flecha que sale hacia cada uno de cuatro objetos alrededor. A la derecha, un objeto T al centro con una flecha que llega desde cada uno de cuatro objetos alrededor|560]]

*A la izquierda, un objeto inicial $I$: de él sale exactamente una flecha hacia cada objeto. A la derecha, un objeto terminal $T$: a él llega exactamente una flecha desde cada objeto.*

## Ejemplos

**En conjuntos.** En $\mathbf{Set}$, el conjunto vacío $\emptyset$ es inicial: hay exactamente una función $\emptyset \to X$, la que no tiene que mandar nada a ningún lado. Todo conjunto de un elemento $\{\ast\}$ es terminal: hay exactamente una función $X \to \{\ast\}$, la que manda todo en $\ast$. El vacío no es terminal, porque no hay funciones de un conjunto no vacío en $\emptyset$.

**En grupos.** En $\mathbf{Grp}$, el grupo trivial $\{e\}$ es inicial y terminal a la vez. Un homomorfismo $\{e\} \to G$ tiene que mandar $e$ en el neutro de $G$, así que hay uno solo, y un homomorfismo $G \to \{e\}$ manda todo en $e$. Un objeto que es inicial y terminal se llama **objeto cero**. Los módulos tienen el mismo objeto cero, el módulo $\{0\}$.

**En anillos.** En $\mathbf{Ring}$, los anillos conmutativos con uno, $\mathbb{Z}$ es inicial: un homomorfismo $\varphi:\mathbb{Z} \to R$ cumple $\varphi(1)=1$, así que $\varphi(n)=1+\cdots+1$ para $n>0$ y $\varphi(-n)=-\varphi(n)$, y queda determinado. El anillo cero $\{0\}$, donde $1=0$, es terminal. Pero $\{0\}$ no es inicial, porque un homomorfismo $\{0\} \to \mathbb{Z}$ tendría que mandar $1=0$ en $1$ y en $0$ a la vez.

Ser inicial depende de las flechas de la categoría, no solo del objeto. El mismo $\mathbb{Z}$, mirado en $\mathbf{Grp}$, no es inicial: un homomorfismo de grupos $\mathbb{Z} \to G$ no tiene que mandar $1$ en nada en particular, y hay uno por cada elemento de $G$, el que manda $n \mapsto g^n$. En $\mathbf{Ring}$ la condición $\varphi(1)=1$ elimina todas las opciones menos una.

**En un conjunto ordenado.** Como una categoría, un conjunto ordenado tiene una flecha $a \to b$ justo cuando $a \leq b$. Un objeto inicial es un elemento que está debajo de todos, es decir, el **mínimo**, y uno terminal es el **máximo**, como en [[Elementos maximales y cadenas]]. Por ejemplo, en los divisores de $12$ ordenados por la divisibilidad, $1$ es inicial y $12$ es terminal, y en $(\mathbb{Z},\leq)$ no hay ninguno.

## Unicidad

>[!general] Unicidad del objeto inicial
>>[!teorema] Teorema
>> Si $I$ e $I'$ son objetos iniciales, hay un único isomorfismo $I \to I'$. Lo mismo vale para los terminales.
>
>>[!demostracion] Demostración
>> Como $I$ es inicial, hay una única flecha $f:I \to I'$, y como $I'$ es inicial, hay una única $g:I' \to I$. La composición $g \circ f$ es una flecha $I \to I$, y la identidad $\mathrm{id}_I$ también. Como $I$ es inicial, hay una sola flecha $I \to I$, así que $g \circ f=\mathrm{id}_I$. Del mismo modo, $f \circ g=\mathrm{id}_{I'}$. Luego $f$ es un isomorfismo, y es el único porque es la única flecha $I \to I'$. Para los terminales, el argumento es el mismo con las flechas al revés.

El truco de la demostración, usar que la identidad es la única flecha de un objeto en sí mismo, es el mismo que en **unicidad del producto** de [[Productos y coproductos]]. No es casualidad.

## El producto es un objeto terminal

Sean $A$ y $B$ objetos de $\mathcal{C}$. Formamos una categoría auxiliar, cuyos objetos son las ternas $(X,f,g)$ con $f:X \to A$ y $g:X \to B$, y cuyas flechas $(X,f,g) \to (Y,f',g')$ son las flechas $h:X \to Y$ de $\mathcal{C}$ con $f' \circ h=f$ y $g' \circ h=g$. La composición y las identidades son las de $\mathcal{C}$.

>[!general] El producto como objeto terminal
>>[!teorema] Teorema
>> $(P,p_A,p_B)$ es un producto de $A$ y $B$ si y solo si es un objeto terminal de la categoría auxiliar.
>
>>[!demostracion] Demostración
>> Que $(P,p_A,p_B)$ sea terminal dice que para cada $(X,f,g)$ hay exactamente una $h:X \to P$ con $p_A \circ h=f$ y $p_B \circ h=g$. Eso es, palabra por palabra, la definición de producto.

Por eso la unicidad del producto es un caso de la **unicidad del objeto inicial**, en su versión terminal. Lo mismo pasa con el coproducto, que es un objeto inicial en una categoría parecida, y con los objetos libres de [[Objetos libres y adjunciones]]. Casi toda propiedad universal dice que un objeto es inicial o terminal en la categoría adecuada.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Tiene $\mathbf{Ring}$ un objeto cero? ¿Y la categoría de los cuerpos con los homomorfismos de cuerpos?
>>[!demostracion]- Solución
>> En $\mathbf{Ring}$, el inicial es $\mathbb{Z}$ y el terminal es $\{0\}$, que no son isomorfos, así que no hay objeto cero. En los cuerpos no hay inicial ni terminal: un homomorfismo de cuerpos respeta la característica, como en [[Característica y cuerpo primo]], así que no hay flechas entre $\mathbb{Q}$ y $\mathbb{Z}_2$ en ningún sentido, y un objeto inicial tendría que tener flechas hacia los dos.

>[!ejercicio] Ejercicio
> En $\mathbf{Set}$, ¿qué son las flechas desde el objeto terminal $\{\ast\}$ hacia un conjunto $X$?
>>[!demostracion]- Solución
>> Una función $\{\ast\} \to X$ queda determinada por la imagen de $\ast$, que es cualquier elemento de $X$. Así, las flechas $\{\ast\} \to X$ son, en la práctica, los elementos de $X$. Por eso a veces se dice que en $\mathbf{Set}$ los elementos de un conjunto son las flechas que salen del terminal.

>[!ejercicio] Ejercicio
> Demuestra que si $T$ es terminal, $A \times T \cong A$ para todo objeto $A$, suponiendo que el producto existe.
>>[!demostracion]- Solución
>> Veamos que $(A,\mathrm{id}_A,t)$, con $t:A \to T$ la única flecha, es un producto de $A$ y $T$. Dados $f:X \to A$ y $g:X \to T$, buscamos $h:X \to A$ con $\mathrm{id}_A \circ h=f$ y $t \circ h=g$. La primera obliga a $h=f$, y la segunda se cumple siempre, porque hay una sola flecha $X \to T$. Así, $h$ existe y es única. Por **unicidad del producto**, $A \times T \cong A$.
