---
description: Cómo se construye la lógica proposicional, desde el lenguaje que traduce frases a símbolos, pasando por las tablas de verdad, hasta los axiomas desde los que se demuestra todo lo demás.
---
Toda demostración de esta guía está hecha de frases como "si $a \in H$, entonces $a^{-1} \in H$" o "$H$ es normal si y solo si $gH=Hg$ para todo $g$". La lógica proposicional estudia cómo se combinan esas frases y cuándo una combinación es verdadera. En este artículo la construimos en tres pasos: primero el lenguaje, que traduce frases a símbolos; luego las tablas de verdad, que dicen cuándo una frase compuesta es verdadera; y por último los axiomas, que permiten demostrar propiedades sin hacer tablas.

## El lenguaje

Una **proposición** es una afirmación que es verdadera o falsa, pero no ambas. Por ejemplo, "$7$ es primo" es una proposición verdadera y "$4$ es impar" es una proposición falsa. En cambio, "¿qué hora es?" o "$x+1=3$", sin decir quién es $x$, no son proposiciones.

Para hablar de proposiciones cualesquiera usamos letras como $A$, $B$ y $C$. Escribimos $A \equiv \mathrm{V}$ cuando $A$ es verdadera y $A \equiv \mathrm{F}$ cuando es falsa. Toda proposición cumple exactamente una de las dos.

A partir de proposiciones simples se construyen otras más complejas con las palabras del lenguaje, que se traducen a símbolos llamados **conectivos**:

| Frase | Símbolo | Nombre |
| --- | :---: | --- |
| "no $A$" | $\neg A$ | negación |
| "$A$ y $B$" | $A \land B$ | conjunción |
| "$A$ o $B$" | $A \lor B$ | disyunción |
| "$A$ implica $B$" | $A \Rightarrow B$ | implicación |
| "$A$ si $B$" | $A \Leftarrow B$ | implicación recíproca |
| "$A$ si y solo si $B$" | $A \Leftrightarrow B$ | doble implicación |
| "$A$ es equivalente a $B$" | $A \equiv B$ | equivalencia |

Los conectivos se pueden anidar, usando paréntesis para indicar el orden. Por ejemplo, "no es cierto que $A$ y $B$, o $C$" se escribe $\neg(A \land B) \lor C$. Para ahorrar paréntesis, se acuerda que $\neg$ afecta solo a lo que tiene justo a su derecha, así que $\neg A \land B$ significa $(\neg A) \land B$ y no $\neg(A \land B)$.

![[logica-arbol-de-una-formula.svg|Un árbol con la disyunción en la raíz; a su izquierda una negación que cuelga de una conjunción de A y B, y a su derecha la letra C|420]]

*La proposición $\neg(A \land B) \lor C$ como un árbol. Cada conectivo combina las proposiciones que cuelgan de él, y para saber si la proposición completa es verdadera se resuelve de abajo hacia arriba.*

## Tablas de verdad

Para saber si una proposición compuesta es verdadera, basta saber si lo son sus partes. Por ejemplo, para $A \land B$, la frase "si $A$ es $\underline{\ (1)\ }$ y $B$ es $\underline{\ (2)\ }$, entonces $A$ y $B$ es $\underline{\ (3)\ }$" se completa según el sentido común de la palabra "y":

- Si $A$ es V y $B$ es V, entonces "$A$ y $B$" es V.
- Si $A$ es V y $B$ es F, entonces "$A$ y $B$" es F.
- Si $A$ es F y $B$ es V, entonces "$A$ y $B$" es F.
- Si $A$ es F y $B$ es F, entonces "$A$ y $B$" es F.

Esto se ordena en una **tabla de verdad**, donde las primeras columnas recorren todos los casos de $(1)$ y $(2)$, y la última da $(3)$. Haciendo lo mismo con "no" y con "o" se obtienen las tablas de los tres conectivos básicos:

| $A$ | $B$ | $\neg A$ | $A \land B$ | $A \lor B$ |
| :---: | :---: | :---: | :---: | :---: |
| V | V | F | V | V |
| V | F | F | F | V |
| F | V | V | F | V |
| F | F | V | F | F |

Notemos que $A \lor B$ es verdadera también cuando ambas lo son. En matemáticas, "o" significa "uno de los dos, o ambos". El "o" excluyente, "uno de los dos, pero no ambos", es otro conectivo que veremos en [[Los dieciséis conectivos]].

Con $n$ proposiciones simples, la tabla tiene $2^n$ filas, porque cada una puede ser V o F. Para una proposición compuesta, se agrega una columna por cada parte, de adentro hacia afuera, como en el árbol de la figura.

>[!definicion] Definición
> Dos proposiciones son **equivalentes**, y escribimos $P \equiv Q$, si tienen la misma columna en una tabla de verdad, es decir, si son verdaderas exactamente en los mismos casos. Una proposición es una **tautología** si es equivalente a $\mathrm{V}$, es decir, si es verdadera en todos los casos, y es una **contradicción** si es equivalente a $\mathrm{F}$.

Por ejemplo, la tabla

| $A$ | $A \land A$ |
| :---: | :---: |
| V | V |
| F | F |

muestra que $A \land A \equiv A$.

## La implicación

La tabla de $A \Rightarrow B$ es la menos intuitiva. Pensemos en $A \Rightarrow B$ como una promesa: "si llueve, llevo paraguas". La promesa solo se rompe si llueve y no llevo paraguas. Si no llueve, la promesa no dice nada, así que no se rompe, lleve o no paraguas. Luego $A \Rightarrow B$ es falsa solo cuando $A$ es V y $B$ es F:

| $A$ | $B$ | $A \Rightarrow B$ | $\neg A \lor B$ | $A \Leftarrow B$ | $A \lor \neg B$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| V | V | V | V | V | V |
| V | F | F | F | V | V |
| F | V | V | V | F | F |
| F | F | V | V | V | V |

Las dos filas con $A$ falsa son las que más cuesta aceptar, pero son las que hacen funcionar las afirmaciones matemáticas. Pensemos en "si $n$ es múltiplo de $4$, entonces $n$ es par", que queremos que sea verdadera **para todo** entero $n$. Probemos con tres valores:

- Con $n=8$, la hipótesis es V y la conclusión es V. Es la primera fila.
- Con $n=6$, la hipótesis es F y la conclusión es V. Es la tercera fila.
- Con $n=3$, la hipótesis es F y la conclusión es F. Es la cuarta fila.

Si las filas tercera y cuarta dieran F, la afirmación sería falsa para $n=6$ y para $n=3$, y no podríamos decir que "todo múltiplo de $4$ es par". Lo único que nunca ocurre es la segunda fila: un múltiplo de $4$ que no sea par. Eso es exactamente lo que afirma la implicación.

Notemos también que $A \Rightarrow B$ no dice que $A$ sea la causa de $B$, ni que tengan algo que ver: "si $2+2=4$, entonces $7$ es primo" es verdadera, porque ambas partes lo son. La implicación solo habla de los valores de verdad.

La tabla muestra que $A \Rightarrow B \equiv \neg A \lor B$ y que $A \Leftarrow B \equiv A \lor \neg B$. La implicación recíproca $A \Leftarrow B$ es simplemente $B \Rightarrow A$. Por último, "$A$ si y solo si $B$" significa que $A$ implica $B$ y que $A$ se deduce de $B$, así que $A \Leftrightarrow B$ es $(A \Rightarrow B) \land (A \Leftarrow B)$.

## Los axiomas

Las tablas de verdad bastan para decidir cualquier equivalencia, pero con muchas proposiciones crecen rápido: con $5$ letras ya hay $32$ filas. Por eso conviene elegir unas pocas equivalencias básicas, verificarlas con tablas una sola vez, y deducir todas las demás a partir de ellas, igual que en [[Definiciones de grupo]] se deducen las propiedades de un grupo a partir de cuatro axiomas.

Hay muchas axiomatizaciones posibles de la lógica proposicional. Usaremos una basada en $\neg$, $\land$, $\lor$ y $\equiv$, que consiste en cinco pares de equivalencias:

>[!definicion] Axiomas de la lógica proposicional
> Para todas las proposiciones $A$, $B$ y $C$:
> 1. **Conmutatividad:** $A \lor B \equiv B \lor A$ y $A \land B \equiv B \land A$.
> 2. **Asociatividad:** $(A \lor B) \lor C \equiv A \lor (B \lor C)$ y $(A \land B) \land C \equiv A \land (B \land C)$.
> 3. **Distributividad:** $A \land (B \lor C) \equiv (A \land B) \lor (A \land C)$ y $A \lor (B \land C) \equiv (A \lor B) \land (A \lor C)$.
> 4. **Elementos neutros:** $A \lor \mathrm{F} \equiv A$ y $A \land \mathrm{V} \equiv A$.
> 5. **Complementos:** $A \land \neg A \equiv \mathrm{F}$ y $A \lor \neg A \equiv \mathrm{V}$.
>
> Además, $\equiv$ es una relación de equivalencia, es decir, es reflexiva, simétrica y transitiva, y tiene la **propiedad de sustitución**: si $A \equiv B$, entonces en cualquier proposición se puede reemplazar $A$ por $B$ y se obtiene una proposición equivalente.

Cada uno de los diez axiomas se verifica con una tabla. Por ejemplo, para la primera distributividad:

| $A$ | $B$ | $C$ | $B \lor C$ | $A \land (B \lor C)$ | $A \land B$ | $A \land C$ | $(A \land B) \lor (A \land C)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| V | V | V | V | V | V | V | V |
| V | V | F | V | V | V | F | V |
| V | F | V | V | V | F | V | V |
| V | F | F | F | F | F | F | F |
| F | V | V | V | F | F | F | F |
| F | V | F | V | F | F | F | F |
| F | F | V | V | F | F | F | F |
| F | F | F | F | F | F | F | F |

Las columnas quinta y octava son iguales, así que $A \land (B \lor C) \equiv (A \land B) \lor (A \land C)$.

Los demás conectivos se definen a partir de $\neg$, $\land$ y $\lor$, usando las equivalencias que mostraron las tablas:

>[!definicion] Definición
> - $A \Rightarrow B \coloneqq \neg A \lor B$.
> - $A \Leftarrow B \coloneqq A \lor \neg B$.
> - $A \Leftrightarrow B \coloneqq (A \Rightarrow B) \land (A \Leftarrow B)$, es decir, $(\neg A \lor B) \land (A \lor \neg B)$.

## La equivalencia como proposición

El símbolo $\equiv$ se usa de dos maneras. Por un lado, $A \equiv B$ es una afirmación **sobre** $A$ y $B$: dice que tienen la misma tabla. Por otro, para cada caso concreto, $A \equiv B$ es en sí misma una proposición, verdadera cuando $A$ y $B$ tienen el mismo valor y falsa cuando no. Con esta segunda lectura se pueden operar equivalencias como cualquier otra proposición, y su tabla es:

| $A$ | $B$ | $A \land B$ | $\neg A \land \neg B$ | $A \equiv B$ | $(A \land B) \lor (\neg A \land \neg B)$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| V | V | V | F | V | V |
| V | F | F | F | F | F |
| F | V | F | F | F | F |
| F | F | F | V | V | V |

Las columnas quinta y sexta son iguales, así que podemos definir la equivalencia con los conectivos básicos:

>[!definicion] Definición
> $A \equiv B \coloneqq (A \land B) \lor (\neg A \land \neg B)$.

Si se compara con la tabla de la implicación, la columna de $A \equiv B$ es V en las filas $(\mathrm{V},\mathrm{V})$ y $(\mathrm{F},\mathrm{F})$, igual que la de $A \Leftrightarrow B$: las dos son verdaderas cuando $A$ y $B$ "van juntas". En [[Teoremas básicos de la lógica]] se demuestra, sin tablas, que $(A \equiv B) \equiv (A \Leftrightarrow B)$. Por eso en la práctica se usan casi como sinónimos.

Con los axiomas y estas definiciones, todas las propiedades de la lógica proposicional se pueden demostrar con cadenas de equivalencias, sin volver a hacer tablas. Eso es lo que hacemos en [[Teoremas básicos de la lógica]].

## Ejercicios

>[!ejercicio] Ejercicio
> Haz la tabla de verdad de $\neg(A \land B) \lor C$, la proposición de la figura.
>>[!demostracion]- Solución
>> Agregamos una columna por cada nodo del árbol, de abajo hacia arriba:
>>
>> | $A$ | $B$ | $C$ | $A \land B$ | $\neg(A \land B)$ | $\neg(A \land B) \lor C$ |
>> | :---: | :---: | :---: | :---: | :---: | :---: |
>> | V | V | V | V | F | V |
>> | V | V | F | V | F | F |
>> | V | F | V | F | V | V |
>> | V | F | F | F | V | V |
>> | F | V | V | F | V | V |
>> | F | V | F | F | V | V |
>> | F | F | V | F | V | V |
>> | F | F | F | F | V | V |
>>
>> La proposición solo es falsa cuando $A$ y $B$ son verdaderas y $C$ es falsa.

>[!ejercicio] Ejercicio
> Demuestra con una tabla que $(A \land (A \Rightarrow B)) \Rightarrow B$ es una tautología. Esta tautología se llama **modus ponens**, y es la regla que usamos cada vez que concluimos algo a partir de una implicación.
>>[!demostracion]- Solución
>>
>> | $A$ | $B$ | $A \Rightarrow B$ | $A \land (A \Rightarrow B)$ | $(A \land (A \Rightarrow B)) \Rightarrow B$ |
>> | :---: | :---: | :---: | :---: | :---: |
>> | V | V | V | V | V |
>> | V | F | F | F | V |
>> | F | V | V | F | V |
>> | F | F | V | F | V |
>>
>> La última columna es siempre V. Por lo tanto es una tautología.

>[!ejercicio] Ejercicio
> Verifica con una tabla el axioma de asociatividad $(A \lor B) \lor C \equiv A \lor (B \lor C)$.
>>[!demostracion]- Solución
>>
>> | $A$ | $B$ | $C$ | $A \lor B$ | $(A \lor B) \lor C$ | $B \lor C$ | $A \lor (B \lor C)$ |
>> | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
>> | V | V | V | V | V | V | V |
>> | V | V | F | V | V | V | V |
>> | V | F | V | V | V | V | V |
>> | V | F | F | V | V | F | V |
>> | F | V | V | V | V | V | V |
>> | F | V | F | V | V | V | V |
>> | F | F | V | F | V | V | V |
>> | F | F | F | F | F | F | F |
>>
>> Las columnas quinta y séptima son iguales. En ambas, la proposición es falsa solo cuando $A$, $B$ y $C$ son falsas.
