---
description: "Qué es una categoría: objetos, flechas entre ellos y una composición asociativa con identidades, con los ejemplos de los conjuntos, los grupos, los anillos y los espacios vectoriales, y los isomorfismos como flechas invertibles."
---
A lo largo de la guía aparece una y otra vez el mismo patrón: hay estructuras, como los grupos, los anillos o los módulos, y funciones entre ellas que respetan la estructura, los homomorfismos. Los homomorfismos se componen, la identidad es uno de ellos, y un isomorfismo es un homomorfismo con inverso. La teoría de categorías toma ese patrón como objeto de estudio. En vez de mirar qué hay dentro de un grupo, mira cómo se relaciona con los demás grupos a través de sus flechas.

## La definición

>[!definicion] Definición
> Una **categoría** $\mathcal{C}$ consiste en:
> 1. Una colección de **objetos**.
> 2. Para cada par de objetos $A,B$, un conjunto $\mathrm{Hom}(A,B)$ de **flechas** o **morfismos** de $A$ en $B$. Una flecha $f \in \mathrm{Hom}(A,B)$ se escribe $f: A \to B$.
> 3. Para cada $f: A \to B$ y $g: B \to C$, una **composición** $g \circ f: A \to C$.
> 4. Para cada objeto $A$, una flecha **identidad** $\mathrm{id}_A: A \to A$.
>
> Esto debe cumplir:
> - **Asociatividad:** $h \circ (g \circ f)=(h \circ g) \circ f$ cuando las composiciones tienen sentido.
> - **Identidades:** $f \circ \mathrm{id}_A=f$ y $\mathrm{id}_B \circ f=f$ para toda $f: A \to B$.

![[categorias-composicion.svg|Tres objetos A, B y C en fila, con una flecha f de A a B, una flecha g de B a C, y una flecha curva g compuesta con f que va directamente de A a C|420]]

*Dos flechas que se encadenan, $f: A \to B$ y $g: B \to C$, se componen en una flecha $g \circ f: A \to C$. Se lee de derecha a izquierda, como la composición de funciones: primero $f$, después $g$.*

Para ver la definición en un caso conocido: en los grupos, los objetos son los grupos, las flechas son los homomorfismos, componer es componer funciones, y la identidad es la función $a \mapsto a$. La asociatividad y las reglas de las identidades son las de siempre para funciones. La definición se queda solo con eso: no dice qué son los objetos por dentro, solo cómo se encadenan las flechas.

Se dice "colección" y no "conjunto" porque, por ejemplo, no existe el conjunto de todos los conjuntos; para lo que haremos aquí, esa diferencia no importa.

## Ejemplos

- **Conjuntos.** La categoría $\mathbf{Set}$ tiene como objetos los conjuntos y como flechas las funciones, con la composición usual.
- **Grupos.** La categoría $\mathbf{Grp}$ tiene como objetos los grupos y como flechas los homomorfismos de [[Homomorfismos e isomorfismos]]. La composición de homomorfismos es un homomorfismo: $(g \circ f)(ab)=g(f(a)f(b))=g(f(a))\,g(f(b))$. La categoría $\mathbf{Ab}$ de los grupos abelianos se define igual.
- **Anillos.** La categoría $\mathbf{Ring}$ de los anillos conmutativos con uno y los homomorfismos de anillos de [[Homomorfismos de anillos]].
- **Espacios vectoriales y módulos.** Para un cuerpo $K$, $\mathbf{Vect}_K$ tiene los espacios vectoriales sobre $K$ y las funciones lineales. Para un anillo $R$, $R\text{-}\mathbf{Mod}$ tiene los $R$-módulos y sus homomorfismos, de [[Homomorfismos de módulos]].
- **Un conjunto ordenado.** Un conjunto con una relación de orden $\leq$, como en [[Relaciones de orden]], es una categoría: los objetos son sus elementos, y hay una única flecha $a \to b$ si $a \leq b$, y ninguna si no. La identidad existe por la reflexividad y la composición por la transitividad.
- **Un grupo.** Un grupo $G$ es una categoría con un solo objeto $\ast$, con $\mathrm{Hom}(\ast,\ast)=G$ y la composición dada por la operación del grupo. La identidad es el neutro, y la asociatividad es la del grupo.

Los dos últimos ejemplos muestran que las flechas no tienen por qué ser funciones.

Para que algo sea una categoría hay que revisar las cuatro piezas, y es fácil que falle alguna. Dos no-ejemplos:
- **Los enteros con el orden estricto.** Si ponemos una flecha $a \to b$ cuando $a<b$, la composición existe, porque $a<b$ y $b<c$ dan $a<c$. Pero no hay identidades: necesitaríamos una flecha $a \to a$, es decir, $a<a$, que es falso. Por eso en el ejemplo de los conjuntos ordenados se usa $\leq$ y no $<$.
- **Los grupos con los homomorfismos que no son isomorfismos.** Tampoco hay identidades, porque $\mathrm{id}_G$ es un isomorfismo. Y además la composición puede salirse: la inclusión $i: \mathbb{Z} \to \mathbb{Z} \times \mathbb{Z}$, $i(n)=(n,0)$, y la proyección $p: \mathbb{Z} \times \mathbb{Z} \to \mathbb{Z}$, $p(m,n)=m$, no son isomorfismos, pero $p \circ i=\mathrm{id}_{\mathbb{Z}}$ sí lo es.

## Isomorfismos

>[!definicion] Definición
> Una flecha $f: A \to B$ es un **isomorfismo** si existe $g: B \to A$ con $g \circ f=\mathrm{id}_A$ y $f \circ g=\mathrm{id}_B$. En ese caso, $A$ y $B$ son **isomorfos**, y se escribe $A \cong B$.

>[!general] El inverso es único
>>[!teorema] Teorema
>> Si $f: A \to B$ es un isomorfismo, la flecha $g$ de la definición es única. Se llama la **inversa** de $f$ y se escribe $f^{-1}$.
>
>>[!demostracion] Demostración
>> Sean $g$ y $g'$ dos flechas con esa propiedad. Luego $g=g \circ \mathrm{id}_B=g \circ (f \circ g')=(g \circ f) \circ g'=\mathrm{id}_A \circ g'=g'$.

Es la misma cuenta que demuestra que el inverso en un grupo es único, en [[Propiedades básicas]]. En $\mathbf{Grp}$, los isomorfismos son los isomorfismos de grupos de siempre: un homomorfismo biyectivo tiene una función inversa, y esa inversa es automáticamente un homomorfismo. En la categoría de un grupo $G$, toda flecha es un isomorfismo.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que la composición de dos isomorfismos es un isomorfismo, con $(g \circ f)^{-1}=f^{-1} \circ g^{-1}$.
>>[!demostracion]- Solución
>> Por la asociatividad, $(f^{-1} \circ g^{-1}) \circ (g \circ f)=f^{-1} \circ (g^{-1} \circ g) \circ f=f^{-1} \circ f=\mathrm{id}$, y del mismo modo en el otro orden.

>[!ejercicio] Ejercicio
> En la categoría de un conjunto ordenado, ¿cuándo es $a \to b$ un isomorfismo?
>>[!demostracion]- Solución
>> Necesitamos una flecha $b \to a$, es decir, $b \leq a$. Como también $a \leq b$, la antisimetría da $a=b$. Luego los únicos isomorfismos son las identidades.

>[!ejercicio] Ejercicio
> Sean $f,g: \mathbb{Q} \to R$ homomorfismos de anillos que coinciden en $\mathbb{Z}$. Demuestra que $f=g$.
>>[!demostracion]- Solución
>> Sea $\frac{a}{b} \in \mathbb{Q}$. Como $f(b)f\left(\frac{1}{b}\right)=f(1)=1$, se tiene $f\left(\frac{1}{b}\right)=f(b)^{-1}$, y lo mismo con $g$. Como $f(a)=g(a)$ y $f(b)=g(b)$, se obtiene $f\left(\frac{a}{b}\right)=f(a)f(b)^{-1}=g(a)g(b)^{-1}=g\left(\frac{a}{b}\right)$. Así, la inclusión $\mathbb{Z} \to \mathbb{Q}$ se comporta como si fuera sobreyectiva, aunque no lo es: las propiedades de las flechas en una categoría no siempre coinciden con las de las funciones.
