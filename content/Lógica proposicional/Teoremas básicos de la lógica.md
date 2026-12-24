---
description: Las equivalencias básicas de la lógica proposicional demostradas a partir de los axiomas, sin tablas de verdad, incluyendo las leyes de De Morgan, la doble negación, la contrarrecíproca y la transitividad de la implicación.
---
En la [[Introducción a la lógica proposicional]] elegimos diez axiomas y definimos $\Rightarrow$, $\Leftarrow$, $\Leftrightarrow$ y $\equiv$ a partir de $\neg$, $\land$ y $\lor$. En este artículo deducimos de ellos las equivalencias que se usan en todas las demostraciones de la guía. Cada demostración es una cadena de equivalencias, donde cada paso usa un axioma, una definición o un teorema anterior, y la **propiedad de sustitución** permite aplicarlo dentro de una proposición más grande. En todo el artículo, $A$, $B$, $C$ y $D$ son proposiciones.

## Dualidad

Antes de empezar, notemos una simetría de los axiomas: si en cualquiera de ellos se intercambian $\land$ con $\lor$ y $\mathrm{V}$ con $\mathrm{F}$, se obtiene el otro axioma del mismo par. Por ejemplo, $A \lor \mathrm{F} \equiv A$ se convierte en $A \land \mathrm{V} \equiv A$. Luego, si un teorema se demuestra con una cadena de axiomas, haciendo el mismo intercambio en cada paso se obtiene una demostración de su **dual**. Por eso los teoremas vienen de a pares, y muchas veces basta demostrar uno.

## Paréntesis en cadenas largas

Por la asociatividad, $(A \lor B) \lor C$ y $A \lor (B \lor C)$ son equivalentes, así que da lo mismo dónde van los paréntesis y escribimos simplemente $A \lor B \lor C$. Lo mismo vale con más términos: aplicando la asociatividad varias veces, cualquier forma de poner paréntesis en $A \lor B \lor C \lor D$ lleva a cualquier otra. Por ejemplo,

$$
((A \lor B) \lor C) \lor D \equiv (A \lor B) \lor (C \lor D) \equiv A \lor (B \lor (C \lor D)),
$$

usando la asociatividad en cada paso, con $A \lor B$ como un solo bloque en el primero y con $C \lor D$ como un solo bloque en el segundo. Además, por la conmutatividad, dos términos vecinos se pueden intercambiar, y haciendo varios intercambios se puede reordenar los términos como se quiera, igual que se reordenan los sumandos de $a+b+c+d$. Lo mismo vale para $\land$.

Desde ahora, en una disyunción o una conjunción larga omitimos los paréntesis y reordenamos los términos sin mencionar cada vez la asociatividad y la conmutatividad. Por ejemplo, $\neg A \lor \neg B \lor A \equiv (A \lor \neg A) \lor \neg B$ es solo un reordenamiento.

## Primeras propiedades

>[!general] Idempotencia
>>[!teorema] Teorema
>> $A \land A \equiv A$ y $A \lor A \equiv A$.
>
>>[!demostracion] Demostración
>> Usando el neutro, el complemento, la distributividad, otra vez el complemento y otra vez el neutro:
>>
>> $$
>> A \equiv A \land \mathrm{V} \equiv A \land (A \lor \neg A) \equiv (A \land A) \lor (A \land \neg A) \equiv (A \land A) \lor \mathrm{F} \equiv A \land A.
>> $$
>>
>> La segunda es la dual: $A \equiv A \lor \mathrm{F} \equiv A \lor (A \land \neg A) \equiv (A \lor A) \land (A \lor \neg A) \equiv (A \lor A) \land \mathrm{V} \equiv A \lor A$.

>[!general] Complemento de las constantes
>>[!teorema] Teorema
>> $\neg \mathrm{V} \equiv \mathrm{F}$ y $\neg \mathrm{F} \equiv \mathrm{V}$.
>
>>[!demostracion] Demostración
>> Por el complemento con $A=\mathrm{V}$, $\mathrm{V} \land \neg \mathrm{V} \equiv \mathrm{F}$. Por la conmutatividad y el neutro, $\mathrm{V} \land \neg \mathrm{V} \equiv \neg \mathrm{V} \land \mathrm{V} \equiv \neg \mathrm{V}$. Luego $\neg \mathrm{V} \equiv \mathrm{F}$. Del mismo modo, por el complemento con $A=\mathrm{F}$, $\mathrm{V} \equiv \mathrm{F} \lor \neg \mathrm{F} \equiv \neg \mathrm{F} \lor \mathrm{F} \equiv \neg \mathrm{F}$.

>[!general] Dominación
>>[!teorema] Teorema
>> $A \lor \mathrm{V} \equiv \mathrm{V}$ y $A \land \mathrm{F} \equiv \mathrm{F}$.
>
>>[!demostracion] Demostración
>> Usando el complemento, la asociatividad, la **idempotencia** y otra vez el complemento:
>>
>> $$
>> A \lor \mathrm{V} \equiv A \lor (A \lor \neg A) \equiv (A \lor A) \lor \neg A \equiv A \lor \neg A \equiv \mathrm{V}.
>> $$
>>
>> La segunda es la dual: $A \land \mathrm{F} \equiv A \land (A \land \neg A) \equiv (A \land A) \land \neg A \equiv A \land \neg A \equiv \mathrm{F}$.

>[!general] Absorción
>>[!teorema] Teorema
>> $A \lor (A \land B) \equiv A$ y $A \land (A \lor B) \equiv A$.
>
>>[!demostracion] Demostración
>> Usando el neutro, la distributividad, la conmutatividad y la **dominación**:
>>
>> $$
>> A \lor (A \land B) \equiv (A \land \mathrm{V}) \lor (A \land B) \equiv A \land (\mathrm{V} \lor B) \equiv A \land \mathrm{V} \equiv A.
>> $$
>>
>> Para la segunda, por la distributividad y la **idempotencia**, $A \land (A \lor B) \equiv (A \land A) \lor (A \land B) \equiv A \lor (A \land B)$, que por la primera es $A$.

## Negaciones

>[!general] Unicidad del complemento
>>[!teorema] Teorema
>> Si $A \land B \equiv \mathrm{F}$, $A \lor B \equiv \mathrm{V}$, $A \land C \equiv \mathrm{F}$ y $A \lor C \equiv \mathrm{V}$, entonces $B \equiv C$. En particular, si $A \land B \equiv \mathrm{F}$ y $A \lor B \equiv \mathrm{V}$, entonces $B \equiv \neg A$.
>
>>[!demostracion] Demostración
>> Sean $B$ y $C$ como en el enunciado. Usando el neutro, la hipótesis $A \lor C \equiv \mathrm{V}$, la distributividad, la hipótesis $B \land A \equiv \mathrm{F}$ y otra vez el neutro:
>>
>> $$
>> B \equiv B \land \mathrm{V} \equiv B \land (A \lor C) \equiv (B \land A) \lor (B \land C) \equiv \mathrm{F} \lor (B \land C) \equiv B \land C.
>> $$
>>
>> Del mismo modo, intercambiando los papeles de $B$ y $C$, $C \equiv C \land B$. Por la conmutatividad, $B \equiv B \land C \equiv C \land B \equiv C$. Como $\neg A$ cumple $A \land \neg A \equiv \mathrm{F}$ y $A \lor \neg A \equiv \mathrm{V}$, aplicando lo anterior con $C=\neg A$ se obtiene $B \equiv \neg A$.

Este teorema es la herramienta para demostrar que algo es la negación de otra cosa: basta ver que su conjunción es $\mathrm{F}$ y su disyunción es $\mathrm{V}$.

>[!general] Doble negación
>>[!teorema] Teorema
>> $\neg(\neg A) \equiv A$.
>
>>[!demostracion] Demostración
>> Por el complemento y la conmutatividad, $\neg A \land A \equiv \mathrm{F}$ y $\neg A \lor A \equiv \mathrm{V}$. Por la **unicidad del complemento**, aplicada a $\neg A$, su negación es $A$, es decir, $\neg(\neg A) \equiv A$.

>[!general] Leyes de De Morgan
>>[!teorema] Teorema
>> $\neg(A \lor B) \equiv \neg A \land \neg B$ y $\neg(A \land B) \equiv \neg A \lor \neg B$.
>
>>[!demostracion] Demostración
>> Por la **unicidad del complemento**, basta ver que la conjunción de $A \lor B$ con $\neg A \land \neg B$ es $\mathrm{F}$ y que su disyunción es $\mathrm{V}$. Para la conjunción, usando la distributividad, la conmutatividad y la asociatividad, el complemento y la **dominación**:
>>
>> $$
>> (\neg A \land \neg B) \land (A \lor B) \equiv ((\neg A \land \neg B) \land A) \lor ((\neg A \land \neg B) \land B) \equiv ((A \land \neg A) \land \neg B) \lor (\neg A \land (B \land \neg B)) \equiv \mathrm{F} \lor \mathrm{F} \equiv \mathrm{F}.
>> $$
>>
>> Para la disyunción, usando la distributividad, el complemento y la **dominación**:
>>
>> $$
>> (\neg A \land \neg B) \lor (A \lor B) \equiv ((\neg A \lor A) \lor B) \land ((\neg B \lor B) \lor A) \equiv (\mathrm{V} \lor B) \land (\mathrm{V} \lor A) \equiv \mathrm{V} \land \mathrm{V} \equiv \mathrm{V}.
>> $$
>>
>> Luego $\neg(A \lor B) \equiv \neg A \land \neg B$. La segunda ley es la dual de la primera.

En palabras: "no ($A$ o $B$)" es "ni $A$ ni $B$", y "no ($A$ y $B$)" es "no $A$, o no $B$". Las leyes de De Morgan son las que usamos cada vez que negamos una afirmación compuesta.

## Implicaciones y equivalencias

>[!general] Contrarrecíproca
>>[!teorema] Teorema
>> $A \Rightarrow B \equiv \neg B \Rightarrow \neg A$.
>
>>[!demostracion] Demostración
>> Por la definición de $\Rightarrow$, la conmutatividad y la **doble negación**:
>>
>> $$
>> A \Rightarrow B \equiv \neg A \lor B \equiv B \lor \neg A \equiv \neg(\neg B) \lor \neg A \equiv \neg B \Rightarrow \neg A.
>> $$

Es decir, "si llueve, llevo paraguas" dice lo mismo que "si no llevo paraguas, no llueve". En cambio, $B \Rightarrow A$, que se llama la **recíproca** de $A \Rightarrow B$, no es equivalente: "si llevo paraguas, llueve" es otra afirmación.

>[!general] La equivalencia es la doble implicación
>>[!teorema] Teorema
>> $(A \equiv B) \equiv (A \Leftrightarrow B)$.
>
>>[!demostracion] Demostración
>> Por la definición de $\equiv$, la distributividad dos veces, el complemento y el neutro:
>>
>> $$
>> \begin{aligned}
>> (A \land B) \lor (\neg A \land \neg B) &\equiv ((A \land B) \lor \neg A) \land ((A \land B) \lor \neg B) \\
>> &\equiv ((A \lor \neg A) \land (B \lor \neg A)) \land ((A \lor \neg B) \land (B \lor \neg B)) \\
>> &\equiv (\mathrm{V} \land (\neg A \lor B)) \land ((A \lor \neg B) \land \mathrm{V}) \equiv (\neg A \lor B) \land (A \lor \neg B),
>> \end{aligned}
>> $$
>>
>> que por definición es $A \Leftrightarrow B$.

Por este teorema, en una demostración se puede probar $A \Leftrightarrow B$ probando por separado $A \Rightarrow B$ y $B \Rightarrow A$, como se hace con los sentidos $\Rightarrow$ y $\Leftarrow$ en toda la guía.

>[!general] Negación de una equivalencia
>>[!teorema] Teorema
>> $\neg(A \equiv B) \equiv (\neg A \equiv B)$.
>
>>[!demostracion] Demostración
>> Por la definición de $\equiv$, **De Morgan** dos veces y la **doble negación**:
>>
>> $$
>> \neg((A \land B) \lor (\neg A \land \neg B)) \equiv \neg(A \land B) \land \neg(\neg A \land \neg B) \equiv (\neg A \lor \neg B) \land (A \lor B).
>> $$
>>
>> Reordenando con la conmutatividad, esto es $(\neg(\neg A) \lor B) \land (\neg A \lor \neg B)$, que por definición es $(\neg A \Rightarrow B) \land (\neg A \Leftarrow B)$, es decir, $\neg A \Leftrightarrow B$. Por el teorema anterior, es $\neg A \equiv B$.

>[!general] Monotonía
>>[!teorema] Teorema
>> $(A \land B \equiv A) \equiv (A \Rightarrow B)$ y $(A \lor B \equiv B) \equiv (A \Rightarrow B)$.
>
>>[!demostracion] Demostración
>> Por la definición de $\equiv$, **De Morgan**, la **absorción** y la distributividad:
>>
>> $$
>> \begin{aligned}
>> (A \land B \equiv A) &\equiv ((A \land B) \land A) \lor (\neg(A \land B) \land \neg A) \equiv (A \land B) \lor ((\neg A \lor \neg B) \land \neg A) \\
>> &\equiv (A \land B) \lor \neg A \equiv (A \lor \neg A) \land (B \lor \neg A) \equiv \neg A \lor B,
>> \end{aligned}
>> $$
>>
>> usando en el primer paso que $(A \land B) \land A \equiv A \land B$ por la **idempotencia**. Del mismo modo:
>>
>> $$
>> \begin{aligned}
>> (A \lor B \equiv B) &\equiv ((A \lor B) \land B) \lor (\neg(A \lor B) \land \neg B) \equiv B \lor (\neg A \land \neg B \land \neg B) \\
>> &\equiv B \lor (\neg A \land \neg B) \equiv (B \lor \neg A) \land (B \lor \neg B) \equiv \neg A \lor B.
>> \end{aligned}
>> $$
>>
>> Como $\neg A \lor B$ es por definición $A \Rightarrow B$, por la transitividad de $\equiv$ se obtienen las dos equivalencias.

En palabras: $A$ implica $B$ exactamente cuando agregarle $B$ a $A$ no cambia nada, porque cada vez que $A$ es verdadera, $B$ ya lo es. Por ejemplo, con $A$: "$n$ es múltiplo de $4$" y $B$: "$n$ es par", decir "$n$ es múltiplo de $4$ y es par" es lo mismo que decir "$n$ es múltiplo de $4$". La versión con conjuntos es más fácil de imaginar: $X \subseteq Y$ exactamente cuando $X \cap Y=X$, como se ve en [[Álgebra de Boole]].

>[!general] Eliminación y adición
>>[!teorema] Teorema
>> $(A \land B) \Rightarrow A$ y $A \Rightarrow (A \lor B)$ son tautologías.
>
>>[!demostracion] Demostración
>> Por la definición de $\Rightarrow$, **De Morgan**, la conmutatividad, el complemento y la **dominación**:
>>
>> $$
>> (A \land B) \Rightarrow A \equiv \neg(A \land B) \lor A \equiv \neg A \lor \neg B \lor A \equiv (A \lor \neg A) \lor \neg B \equiv \mathrm{V} \lor \neg B \equiv \mathrm{V}.
>> $$
>>
>> Del mismo modo, $A \Rightarrow (A \lor B) \equiv \neg A \lor A \lor B \equiv \mathrm{V} \lor B \equiv \mathrm{V}$.

## La implicación como orden

>[!general] Transitividad de la implicación
>>[!teorema] Teorema
>> $((A \Rightarrow B) \land (B \Rightarrow C)) \Rightarrow (A \Rightarrow C)$ es una tautología.
>
>>[!demostracion] Demostración
>> Por la definición de $\Rightarrow$, la proposición es
>>
>> $$
>> \neg\big((\neg A \lor B) \land (\neg B \lor C)\big) \lor (\neg A \lor C).
>> $$
>>
>> Por **De Morgan**, la negación de la conjunción es $\neg(\neg A \lor B) \lor \neg(\neg B \lor C)$, y otra vez por **De Morgan** y la **doble negación**, $\neg(\neg A \lor B) \equiv A \land \neg B$ y $\neg(\neg B \lor C) \equiv B \land \neg C$. Luego la proposición es equivalente a
>>
>> $$
>> (A \land \neg B) \lor (B \land \neg C) \lor \neg A \lor C.
>> $$
>>
>> Por la distributividad, el complemento y el neutro, $(A \land \neg B) \lor \neg A \equiv (A \lor \neg A) \land (\neg B \lor \neg A) \equiv \neg A \lor \neg B$, y del mismo modo $(B \land \neg C) \lor C \equiv B \lor C$. Luego la proposición es equivalente a $\neg A \lor \neg B \lor B \lor C$, que por el complemento y la **dominación** es $\mathrm{V}$.

Junto con dos hechos que ya tenemos, esto dice que $\Rightarrow$ se comporta como un orden:

- **Reflexividad:** $A \Rightarrow A \equiv \neg A \lor A \equiv \mathrm{V}$.
- **Antisimetría:** $(A \Rightarrow B) \land (B \Rightarrow A) \equiv (A \Leftrightarrow B) \equiv (A \equiv B)$, por **la equivalencia es la doble implicación**.
- **Transitividad:** el teorema anterior.

Así, si se identifican las proposiciones equivalentes, "$A$ implica $B$" es una [[Relaciones de orden|relación de orden]], en la que $\mathrm{F}$ es el menor elemento y $\mathrm{V}$ el mayor, porque $\mathrm{F} \Rightarrow A$ y $A \Rightarrow \mathrm{V}$ son tautologías.

>[!general] Distributividad generalizada
>>[!teorema] Teorema
>> $(A \lor B) \land (C \lor D) \equiv (A \land C) \lor (B \land C) \lor (A \land D) \lor (B \land D)$, y dualmente, $(A \land B) \lor (C \land D) \equiv (A \lor C) \land (B \lor C) \land (A \lor D) \land (B \lor D)$.
>
>>[!demostracion] Demostración
>> Aplicando la distributividad primero con $A \lor B$ como un bloque y luego dentro de cada término:
>>
>> $$
>> (A \lor B) \land (C \lor D) \equiv ((A \lor B) \land C) \lor ((A \lor B) \land D) \equiv (A \land C) \lor (B \land C) \lor (A \land D) \lor (B \land D),
>> $$
>>
>> usando la conmutatividad para escribir $(A \lor B) \land C$ como $C \land (A \lor B)$ cuando hace falta. La segunda es la dual.

Es la misma regla que $(a+b)(c+d)=ac+bc+ad+bd$ con números, pero en lógica vale también con los papeles de $\land$ y $\lor$ intercambiados.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\neg(A \Rightarrow B) \equiv A \land \neg B$. Es decir, la única manera de que una implicación sea falsa es que la hipótesis sea verdadera y la conclusión falsa.
>>[!demostracion]- Solución
>> Por la definición de $\Rightarrow$, **De Morgan** y la **doble negación**, $\neg(A \Rightarrow B) \equiv \neg(\neg A \lor B) \equiv \neg(\neg A) \land \neg B \equiv A \land \neg B$.

>[!ejercicio] Ejercicio
> Demuestra la **exportación**: $(A \land B) \Rightarrow C \equiv A \Rightarrow (B \Rightarrow C)$.
>>[!demostracion]- Solución
>> Por la definición de $\Rightarrow$, **De Morgan** y la asociatividad:
>>
>> $$
>> (A \land B) \Rightarrow C \equiv \neg(A \land B) \lor C \equiv (\neg A \lor \neg B) \lor C \equiv \neg A \lor (\neg B \lor C) \equiv \neg A \lor (B \Rightarrow C) \equiv A \Rightarrow (B \Rightarrow C).
>> $$

>[!ejercicio] Ejercicio
> Demuestra que $A \Rightarrow (B \land C) \equiv (A \Rightarrow B) \land (A \Rightarrow C)$.
>>[!demostracion]- Solución
>> Por la definición de $\Rightarrow$ y la distributividad, $A \Rightarrow (B \land C) \equiv \neg A \lor (B \land C) \equiv (\neg A \lor B) \land (\neg A \lor C) \equiv (A \Rightarrow B) \land (A \Rightarrow C)$.
