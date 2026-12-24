---
description: Los dieciséis conectivos binarios posibles, entre ellos NAND, NOR y el o excluyente, la forma normal disyuntiva y la demostración de que todos se pueden escribir con negación, conjunción y disyunción, o incluso solo con NAND.
---
En la [[Introducción a la lógica proposicional]] usamos $\neg$, $\land$ y $\lor$ como conectivos básicos y definimos los demás a partir de ellos. Es natural preguntarse cuántos conectivos distintos existen y si de verdad bastan esos tres para escribirlos todos. En este artículo respondemos ambas preguntas. En todo el artículo, $A$ y $B$ son proposiciones.

## Cuántos conectivos hay

Un **conectivo binario** queda determinado por su tabla de verdad, es decir, por el valor que da en cada uno de los cuatro casos $(A,B)=(\mathrm{V},\mathrm{V})$, $(\mathrm{V},\mathrm{F})$, $(\mathrm{F},\mathrm{V})$ y $(\mathrm{F},\mathrm{F})$. Como en cada caso el valor puede ser V o F, hay $2^4=16$ conectivos binarios distintos, salvo equivalencia.

![[logica-dieciseis-conectivos.svg|Una tabla con cuatro filas, una por cada combinación de valores de A y B, y dieciséis columnas de casillas verdes y rojas, una por cada conectivo binario, con una proposición equivalente escrita debajo de cada columna|720]]

*Las dieciséis columnas posibles de una tabla de verdad de dos proposiciones. Cada una es un conectivo, y debajo está escrita una proposición equivalente en términos de $\neg$, $\land$, $\lor$, $\Rightarrow$ y $\equiv$. Las casillas verdes son V y las rojas son F, también en las columnas de $A$ y $B$. Las constantes se escriben $\top$ (siempre V) y $\bot$ (siempre F).*

Algunos de ellos tienen nombre propio, que se usa sobre todo en computación, donde se llaman **compuertas lógicas**:

| Nombre | Se lee | Proposición equivalente | Es V cuando |
| --- | --- | :---: | --- |
| AND | "$A$ y $B$" | $A \land B$ | ambas son V |
| OR | "$A$ o $B$" | $A \lor B$ | al menos una es V |
| NAND | "no ambas" | $\neg(A \land B)$ | al menos una es F |
| NOR | "ni $A$ ni $B$" | $\neg(A \lor B)$ | ambas son F |
| XOR | "o $A$ o $B$" | $\neg(A \equiv B)$ | exactamente una es V |
| XNOR | "$A$ equivale a $B$" | $A \equiv B$ | ambas tienen el mismo valor |

XOR es el "o" excluyente, "uno de los dos, pero no ambos". Los otros diez conectivos son las dos constantes $\mathrm{V}$ y $\mathrm{F}$, las proyecciones $A$ y $B$, que ignoran a una de las dos proposiciones, sus negaciones $\neg A$ y $\neg B$, las dos implicaciones $A \Rightarrow B$ y $A \Leftarrow B$, y sus negaciones $A \land \neg B$ y $\neg A \land B$. La negación $\neg$, en cambio, no es binaria, porque depende de una sola proposición.

## Forma normal disyuntiva

Para escribir cualquier tabla con $\neg$, $\land$ y $\lor$ basta leerla fila por fila. Veamos el caso de XOR, que es V en las filas $(\mathrm{V},\mathrm{F})$ y $(\mathrm{F},\mathrm{V})$. La proposición $A \land \neg B$ es V exactamente en la fila $(\mathrm{V},\mathrm{F})$, y $\neg A \land B$ exactamente en la fila $(\mathrm{F},\mathrm{V})$. Su disyunción es V exactamente en esas dos filas, así que:

$$
\neg(A \equiv B) \equiv (A \land \neg B) \lor (\neg A \land B).
$$

Este procedimiento funciona para cualquier tabla, con cualquier cantidad de proposiciones.

>[!general] Forma normal disyuntiva
>>[!teorema] Teorema
>> Toda tabla de verdad con las proposiciones $A_1,\dots,A_n$ es la tabla de alguna proposición escrita solo con $\neg$, $\land$ y $\lor$.
>
>>[!demostracion] Demostración
>> Si la tabla tiene F en todas las filas, es la tabla de $A_1 \land \neg A_1$. Si no, para cada fila $f$ en que la tabla vale V, sea $P_f$ la conjunción de $n$ términos cuyo término $i$-ésimo es $A_i$ si en la fila $f$ la proposición $A_i$ es V, y $\neg A_i$ si es F. Una conjunción es V solo si todos sus términos lo son, así que $P_f$ es V en la fila $f$ y F en todas las demás, porque en cualquier otra fila alguna $A_i$ tiene el valor opuesto y su término es F. Sea $P$ la disyunción de todos los $P_f$. Una disyunción es V si y solo si alguno de sus términos lo es, así que $P$ es V exactamente en las filas en que la tabla vale V. Por lo tanto $P$ tiene la tabla dada.

La proposición que construye la demostración se llama la **forma normal disyuntiva** de la tabla. Este teorema justifica la elección de la [[Introducción a la lógica proposicional|introducción]]: con $\neg$, $\land$ y $\lor$ se puede escribir cualquier conectivo, así que no se pierde nada al tomarlos como básicos.

**Ejemplo con tres letras.** Tres jueces votan, y $A$, $B$ y $C$ dicen si cada uno vota a favor. La propuesta se aprueba si al menos dos votan a favor. La tabla de "se aprueba" tiene $8$ filas, y vale V en cuatro de ellas:

| $A$ | $B$ | $C$ | Se aprueba | $P_f$ |
| :---: | :---: | :---: | :---: | :---: |
| V | V | V | V | $A \land B \land C$ |
| V | V | F | V | $A \land B \land \neg C$ |
| V | F | V | V | $A \land \neg B \land C$ |
| V | F | F | F | |
| F | V | V | V | $\neg A \land B \land C$ |
| F | V | F | F | |
| F | F | V | F | |
| F | F | F | F | |

La forma normal disyuntiva es la disyunción de los cuatro $P_f$:

$$
(A \land B \land C) \lor (A \land B \land \neg C) \lor (A \land \neg B \land C) \lor (\neg A \land B \land C).
$$

Es larga, pero se obtuvo sin pensar, leyendo la tabla. Con los teoremas básicos se puede simplificar. Por la **idempotencia**, podemos escribir tres veces el primer término, $A \land B \land C$, y juntar una copia con cada uno de los otros tres. Por la distributividad, el complemento y el neutro:

- $(A \land B \land C) \lor (A \land B \land \neg C) \equiv (A \land B) \land (C \lor \neg C) \equiv A \land B$.
- $(A \land B \land C) \lor (A \land \neg B \land C) \equiv (A \land C) \land (B \lor \neg B) \equiv A \land C$.
- $(A \land B \land C) \lor (\neg A \land B \land C) \equiv (B \land C) \land (A \lor \neg A) \equiv B \land C$.

Luego toda la proposición es equivalente a $(A \land B) \lor (A \land C) \lor (B \land C)$, que dice justamente "algún par de jueces vota a favor".

## Conjuntos completos de conectivos

>[!definicion] Definición
> Un conjunto de conectivos es **completo** si toda tabla de verdad es la tabla de alguna proposición escrita solo con ellos.

Por la **forma normal disyuntiva**, $\{\neg,\land,\lor\}$ es completo. Pero se puede ahorrar todavía más.

>[!general] Dos conectivos bastan
>>[!teorema] Teorema
>> Los conjuntos $\{\neg,\land\}$ y $\{\neg,\lor\}$ son completos.
>
>>[!demostracion] Demostración
>> Por las **leyes de De Morgan** y la **doble negación** de [[Teoremas básicos de la lógica]], $A \lor B \equiv \neg(\neg A \land \neg B)$. Luego, en cualquier proposición escrita con $\neg$, $\land$ y $\lor$, se puede reemplazar cada $\lor$ usando solo $\neg$ y $\land$, y por la propiedad de sustitución se obtiene una proposición equivalente. Como $\{\neg,\land,\lor\}$ es completo, $\{\neg,\land\}$ también lo es. Del mismo modo, como $A \land B \equiv \neg(\neg A \lor \neg B)$, $\{\neg,\lor\}$ es completo.

Lo sorprendente es que basta un solo conectivo. Escribamos $A \uparrow B$ para NAND, es decir, $A \uparrow B \coloneqq \neg(A \land B)$.

>[!general] NAND basta
>>[!teorema] Teorema
>> El conjunto $\{\uparrow\}$ es completo.
>
>>[!demostracion] Demostración
>> Por la **idempotencia**, $A \uparrow A \equiv \neg(A \land A) \equiv \neg A$. Luego la negación se escribe con $\uparrow$. Por la **doble negación**, $A \land B \equiv \neg(\neg(A \land B)) \equiv \neg(A \uparrow B) \equiv (A \uparrow B) \uparrow (A \uparrow B)$. Luego la conjunción también se escribe con $\uparrow$. Como $\{\neg,\land\}$ es completo, por lo tanto $\{\uparrow\}$ también lo es.

Por eso, en electrónica, todo circuito digital se puede construir combinando compuertas NAND de un solo tipo.

En cambio, no todo conjunto es completo. Por ejemplo, $\{\land,\lor\}$ no lo es: si todas las proposiciones simples son V, cualquier proposición construida con $\land$ y $\lor$ también es V, porque $\mathrm{V} \land \mathrm{V}$ y $\mathrm{V} \lor \mathrm{V}$ son V. Luego ninguna de ellas tiene la tabla de $\neg A$, que es F cuando $A$ es V.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Cuántos conectivos distintos hay que dependan de tres proposiciones $A$, $B$ y $C$? ¿Y de $n$ proposiciones?
>>[!demostracion]- Solución
>> Una tabla con tres proposiciones tiene $2^3=8$ filas, y en cada una el valor puede ser V o F, así que hay $2^8=256$ conectivos. Con $n$ proposiciones, la tabla tiene $2^n$ filas, así que hay $2^{2^n}$ conectivos. Para $n=2$ esto da los $2^4=16$ de la figura.

>[!ejercicio] Ejercicio
> Escribe la forma normal disyuntiva de $A \Rightarrow B$, y simplifícala con los teoremas básicos hasta llegar a $\neg A \lor B$.
>>[!demostracion]- Solución
>> $A \Rightarrow B$ es V en las filas $(\mathrm{V},\mathrm{V})$, $(\mathrm{F},\mathrm{V})$ y $(\mathrm{F},\mathrm{F})$, así que su forma normal disyuntiva es $(A \land B) \lor (\neg A \land B) \lor (\neg A \land \neg B)$. Por la **idempotencia**, podemos escribir dos veces el término del medio y agrupar:
>>
>> $$
>> ((A \land B) \lor (\neg A \land B)) \lor ((\neg A \land B) \lor (\neg A \land \neg B)).
>> $$
>>
>> Por la distributividad, el complemento y el neutro, el primer grupo es $(A \lor \neg A) \land B \equiv \mathrm{V} \land B \equiv B$, y el segundo es $\neg A \land (B \lor \neg B) \equiv \neg A \land \mathrm{V} \equiv \neg A$. Por lo tanto la proposición es equivalente a $B \lor \neg A$, es decir, a $\neg A \lor B$.

>[!ejercicio] Ejercicio
> Escribe $A \downarrow B \coloneqq \neg(A \lor B)$ para NOR. Demuestra que $\{\downarrow\}$ es completo.
>>[!demostracion]- Solución
>> Por la **idempotencia**, $A \downarrow A \equiv \neg(A \lor A) \equiv \neg A$. Por la **doble negación**, $A \lor B \equiv \neg(\neg(A \lor B)) \equiv \neg(A \downarrow B) \equiv (A \downarrow B) \downarrow (A \downarrow B)$. Luego $\neg$ y $\lor$ se escriben con $\downarrow$, y como $\{\neg,\lor\}$ es completo, $\{\downarrow\}$ también lo es.
