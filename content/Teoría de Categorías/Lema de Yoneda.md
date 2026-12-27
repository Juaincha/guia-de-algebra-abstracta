---
description: "Los funtores representables, como el olvido de los grupos, que es Hom(Z,-), y el lema de Yoneda, que dice que un objeto queda determinado por las flechas que salen de él: las transformaciones naturales de Hom(A,-) a un funtor F corresponden a los elementos de F(A)."
---
La teoría de categorías propone estudiar un objeto por sus flechas hacia y desde los demás objetos, en vez de por sus elementos. El lema de Yoneda dice que esa propuesta no pierde nada: un objeto queda completamente determinado, salvo isomorfismo, por las flechas que salen de él. Es el resultado más básico y más usado de la teoría, y aunque su enunciado parece abstracto, la demostración es corta y casi obligada.

## Funtores representables

Sea $A$ un objeto de una categoría $\mathcal{C}$. El **funtor Hom** $\mathrm{Hom}(A,-): \mathcal{C} \to \mathbf{Set}$ manda cada objeto $X$ al conjunto $\mathrm{Hom}(A,X)$ de las flechas $A \to X$, y cada flecha $f: X \to Y$ a la función $f_*: \mathrm{Hom}(A,X) \to \mathrm{Hom}(A,Y)$, $\varphi \mapsto f \circ \varphi$. Es un funtor, como en [[Funtores]], porque $(g \circ f)_*=g_* \circ f_*$ y $(\mathrm{id})_*=\mathrm{id}$, por la asociatividad de la composición. En [[Funtores Hom]] vimos su versión para módulos.

>[!definicion] Definición
> Un funtor $F: \mathcal{C} \to \mathbf{Set}$ es **representable** si es naturalmente isomorfo a $\mathrm{Hom}(A,-)$ para algún objeto $A$, que se dice que **representa** a $F$.

Varios funtores conocidos son representables:
- **El olvido de los grupos.** El funtor $U: \mathbf{Grp} \to \mathbf{Set}$ que olvida la operación está representado por $\mathbb{Z}$: un homomorfismo $\mathbb{Z} \to G$ es lo mismo que elegir la imagen de $1$, así que $\mathrm{Hom}(\mathbb{Z},G) \cong U(G)$, y la biyección $\varphi \mapsto \varphi(1)$ es natural en $G$.
- **El olvido de los anillos.** El funtor $\mathbf{Ring} \to \mathbf{Set}$ está representado por $\mathbb{Z}[x]$: un homomorfismo de anillos $\mathbb{Z}[x] \to R$ es evaluar en un elemento de $R$, como en [[Objetos libres y adjunciones]].
- **Los elementos de orden que divide a $n$.** El funtor que manda cada grupo $G$ al conjunto $\{g \in G \mid g^n=e\}$ está representado por $\mathbb{Z}_n$: un homomorfismo $\mathbb{Z}_n \to G$ es lo mismo que elegir la imagen $g$ de $1$, con la única condición $g^n=e$.

## El lema de Yoneda

Dados dos funtores $F,G: \mathcal{C} \to \mathcal{D}$, escribimos $\mathrm{Nat}(F,G)$ para el conjunto de las [[Transformaciones naturales]] $F \Rightarrow G$. El lema responde una pregunta concreta: ¿cuántas transformaciones naturales hay de $\mathrm{Hom}(A,-)$ a otro funtor $F$, y cómo se describen?

>[!general] Lema de Yoneda
>>[!teorema] Teorema
>> Sean $F: \mathcal{C} \to \mathbf{Set}$ un funtor y $A$ un objeto de $\mathcal{C}$. La función
>> $$
>> \Phi: \mathrm{Nat}(\mathrm{Hom}(A,-),F) \to F(A), \qquad \eta \mapsto \eta_A(\mathrm{id}_A),
>> $$
>> que manda cada transformación natural en la imagen de la identidad de $A$, es una biyección.
>
>>[!demostracion] Demostración
>> **Una transformación natural queda determinada por $\eta_A(\mathrm{id}_A)$.** Sea $\eta: \mathrm{Hom}(A,-) \Rightarrow F$ natural, y sea $u=\eta_A(\mathrm{id}_A) \in F(A)$. Para cualquier objeto $X$ y cualquier flecha $\varphi: A \to X$, la naturalidad para la flecha $\varphi$ dice que $\eta_X \circ \varphi_*=F(\varphi) \circ \eta_A$. Aplicando los dos lados a $\mathrm{id}_A$:
>> $$
>> \eta_X(\varphi)=\eta_X(\varphi \circ \mathrm{id}_A)=F(\varphi)\big(\eta_A(\mathrm{id}_A)\big)=F(\varphi)(u).
>> $$
>> Así, todos los $\eta_X$ quedan determinados por $u$, y $\Phi$ es inyectiva.
>>
>> **Todo elemento viene de una transformación natural.** Dado $u \in F(A)$, definimos $\eta_X(\varphi)=F(\varphi)(u)$. Es natural: para $f: X \to Y$ y $\varphi: A \to X$,
>> $$
>> \eta_Y(f \circ \varphi)=F(f \circ \varphi)(u)=F(f)\big(F(\varphi)(u)\big)=F(f)\big(\eta_X(\varphi)\big),
>> $$
>> que es la condición de naturalidad. Y $\eta_A(\mathrm{id}_A)=F(\mathrm{id}_A)(u)=u$. Luego $\Phi$ es sobreyectiva.

La idea es que la identidad $\mathrm{id}_A$ es un elemento "universal" de $\mathrm{Hom}(A,A)$: toda flecha $\varphi: A \to X$ se obtiene de ella aplicando $\varphi_*$, así que basta saber a dónde va ella.

![[categorias-yoneda-cuadrado.svg|A la izquierda, un cuadrado con Hom de A A arriba a la izquierda, Hom de A X arriba a la derecha, F de A abajo a la izquierda y F de X abajo a la derecha; las flechas horizontales azules son phi estrella y F de phi, y las verticales naranjas son eta sub A y eta sub X. A la derecha, el mismo cuadrado con elementos: la identidad de A va a phi, la identidad de A va a u, phi va a F de phi aplicado a u, y u va a F de phi aplicado a u|680]]

*A la izquierda, la condición de naturalidad para $\varphi: A \to X$; a la derecha, lo que le pasa a $\mathrm{id}_A$ por los dos caminos. Yendo primero a la derecha, en azul, y luego hacia abajo, en naranjo, se llega a $\eta_X(\varphi)$; yendo primero hacia abajo y luego a la derecha, se llega a $F(\varphi)(u)$, en verde. Como el cuadrado conmuta, $\eta_X(\varphi)=F(\varphi)(u)$.*

**Un ejemplo: las operaciones naturales en los anillos.** Sea $U: \mathbf{Ring} \to \mathbf{Set}$ el olvido, que está representado por $\mathbb{Z}[x]$. Una transformación natural $\eta: U \Rightarrow U$ es una "operación" que en cada anillo $R$ da una función $\eta_R: R \to R$, compatible con todos los homomorfismos: $\eta_S(\varphi(a))=\varphi(\eta_R(a))$ para todo $\varphi: R \to S$. Por ejemplo, $a \mapsto a^2+3a$ es una, porque los homomorfismos respetan sumas y productos. El lema dice que no hay otras: todas son de la forma $a \mapsto p(a)$ con $p \in \mathbb{Z}[x]$. La demostración, en este caso, es la del lema. Sea $p=\eta_{\mathbb{Z}[x]}(x)$, la imagen de la variable en el anillo de polinomios. Dado $a \in R$, sea $\varphi_a: \mathbb{Z}[x] \to R$ el homomorfismo de evaluación, con $\varphi_a(x)=a$. La naturalidad para $\varphi_a$ da
$$
\eta_R(a)=\eta_R(\varphi_a(x))=\varphi_a\big(\eta_{\mathbb{Z}[x]}(x)\big)=\varphi_a(p)=p(a).
$$
Así, una operación que funciona igual en todos los anillos queda determinada por lo que hace con la variable $x$ en el anillo "más general" $\mathbb{Z}[x]$, que juega el papel de $\mathrm{id}_A$. Por eso, por ejemplo, no hay ninguna operación natural que en $\mathbb{R}$ sea $a \mapsto |a|$: tendría que ser $a \mapsto p(a)$ para un polinomio $p$, y entonces $p(a)=a$ para infinitos $a>0$ y $p(a)=-a$ para infinitos $a<0$, lo que obliga a $p=x$ y a $p=-x$ a la vez.

## Consecuencia: un objeto es sus flechas

>[!general] Objetos con los mismos Hom
>>[!teorema] Teorema
>> Si $\mathrm{Hom}(A,-)$ y $\mathrm{Hom}(B,-)$ son naturalmente isomorfos, entonces $A \cong B$.
>
>>[!demostracion] Demostración
>> Sea $\eta: \mathrm{Hom}(A,-) \Rightarrow \mathrm{Hom}(B,-)$ un isomorfismo natural, con inverso $\theta$. Por el lema de Yoneda con $F=\mathrm{Hom}(B,-)$, $\eta$ está determinado por $g=\eta_A(\mathrm{id}_A) \in \mathrm{Hom}(B,A)$, y $\eta_X(\varphi)=\varphi \circ g$. Del mismo modo, $\theta_X(\psi)=\psi \circ f$ con $f=\theta_B(\mathrm{id}_B) \in \mathrm{Hom}(A,B)$. Como $\theta \circ \eta$ es la identidad, $\mathrm{id}_A=\theta_A(\eta_A(\mathrm{id}_A))=g \circ f$, y del mismo modo $\eta \circ \theta=\mathrm{id}$ da $f \circ g=\mathrm{id}_B$. Luego $f: A \to B$ es un isomorfismo.

Así, en particular, el objeto que representa un funtor es único salvo isomorfismo. Por ejemplo, si un grupo $G$ cumple que los homomorfismos $G \to H$ corresponden de manera natural a los elementos de $H$, entonces $G \cong \mathbb{Z}$. Las propiedades universales de [[Productos y coproductos]] y de [[Objetos libres y adjunciones]] son casos de esta misma idea: cada una dice que cierto funtor es representable, y la unicidad salvo isomorfismo sale de este teorema.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Qué objeto de $\mathbf{Grp}$ representa al funtor que manda cada grupo $G$ al conjunto de pares $(g,h) \in G \times G$?
>>[!demostracion]- Solución
>> El grupo libre $F_2$ con dos letras $a$ y $b$: por su propiedad universal, de [[Grupos libres]], un homomorfismo $F_2 \to G$ es lo mismo que elegir las imágenes de $a$ y $b$, es decir, un par $(g,h)$.

>[!ejercicio] Ejercicio
> Usa el lema de Yoneda para contar las transformaciones naturales del olvido $U: \mathbf{Grp} \to \mathbf{Set}$ en sí mismo.
>>[!demostracion]- Solución
>> Como $U \cong \mathrm{Hom}(\mathbb{Z},-)$, las transformaciones naturales $U \Rightarrow U$ corresponden a los elementos de $U(\mathbb{Z})=\mathbb{Z}$. La que corresponde a $n$ manda cada $g \in G$ en $g^n$. Son infinitas, una por cada entero.

>[!ejercicio] Ejercicio
> Demuestra que el funtor que manda cada anillo $R$ al conjunto de sus elementos con $a^2=a$ está representado por $\mathbb{Z}[x]/\langle x^2-x \rangle$.
>>[!demostracion]- Solución
>> Un homomorfismo $\mathbb{Z}[x] \to R$ es evaluar en un $a \in R$, y baja al cociente por $\langle x^2-x \rangle$ si y solo si $x^2-x$ va a $0$, es decir, si $a^2=a$. Así, los homomorfismos $\mathbb{Z}[x]/\langle x^2-x \rangle \to R$ corresponden a los $a$ con $a^2=a$, de manera natural en $R$.
