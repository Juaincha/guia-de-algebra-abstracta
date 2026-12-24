---
description: "Los módulos proyectivos, aquellos desde los que todo homomorfismo se puede levantar a través de una sobreyección, su caracterización como sumandos directos de módulos libres, y un módulo proyectivo que no es libre sobre Z_6."
---
En [[Funtores Hom]] vimos que $\mathrm{Hom}(M,-)$ no conserva las sobreyecciones: la identidad de $\mathbb{Z}_2$ no se puede levantar a $\mathbb{Z}$ a través de la reducción módulo $2$. Los módulos proyectivos son los que no tienen ese problema. Los módulos libres lo son, y la pregunta interesante es si hay otros.

## Definición

>[!definicion] Definición
> Un módulo $P$ es **proyectivo** si, para todo homomorfismo sobreyectivo $g: B \to C$ y todo homomorfismo $\varphi: P \to C$, existe un homomorfismo $\psi: P \to B$ con $g \circ \psi=\varphi$.

![[homologica-levantamiento.svg|Un triángulo con P arriba, B abajo a la izquierda y C abajo a la derecha; una flecha azul phi de P a C, una flecha naranja g de B a C seguida de una flecha de C a 0, y una flecha punteada psi de P a B|330]]

*Dados $\varphi$ y la sobreyección $g$, la flecha punteada $\psi$ existe y cierra el triángulo: $g \circ \psi=\varphi$.*

La palabra clave es **levantar**: $\varphi$ manda los elementos de $P$ a $C$, y $\psi$ elige para cada uno un elemento de $B$ que se proyecta en el mismo lugar, de manera compatible con las operaciones. Comparando con el teorema de exactitud a la izquierda, decir que $P$ es proyectivo es decir que, para toda sucesión exacta corta $0 \to A \to B \to C \to 0$,
$$
0 \to \mathrm{Hom}(P,A) \to \mathrm{Hom}(P,B) \to \mathrm{Hom}(P,C) \to 0
$$
también es exacta corta: lo único que faltaba era la sobreyectividad de la última flecha.

**Un levantamiento concreto.** Sea $g: \mathbb{Z} \to \mathbb{Z}_4$ la reducción módulo $4$, y sea $\varphi: \mathbb{Z} \to \mathbb{Z}_4$ el homomorfismo con $\varphi(1)=3$, es decir, $\varphi(k)=3k \bmod 4$. Un levantamiento $\psi: \mathbb{Z} \to \mathbb{Z}$ queda determinado por $\psi(1)$, y lo único que se pide es $g(\psi(1))=\varphi(1)=3$. Sirve $\psi(1)=3$, y entonces $\psi(k)=3k$, pero también sirven $\psi(1)=7$ o $\psi(1)=-1$. Así, el levantamiento casi nunca es único: dos levantamientos $\psi$ y $\psi'$ cumplen $g \circ (\psi-\psi')=0$, así que difieren en algo que cae en $\ker g$. La definición pide que exista alguno. Aquí funcionó porque en $\mathbb{Z}$ basta decidir a dónde va el $1$, y nada obliga a esa elección a cumplir alguna relación; con $\mathbb{Z}_4$ en el lugar de $P$ y $\varphi$ la identidad, el $1$ tendría que ir a un elemento $x$ con $4x=0$, y en $\mathbb{Z}$ el único es $0$.

## Los libres son proyectivos

>[!general] Todo módulo libre es proyectivo
>>[!teorema] Teorema
>> Si $F$ es un módulo libre, entonces es proyectivo.
>
>>[!demostracion] Demostración
>> Sea $\{e_i\}$ una base de $F$, sea $g: B \to C$ sobreyectivo y sea $\varphi: F \to C$. Para cada $i$, como $g$ es sobreyectivo, elegimos $b_i \in B$ con $g(b_i)=\varphi(e_i)$. Definimos $\psi\left(\sum r_ie_i\right)=\sum r_ib_i$, que es un homomorfismo por la unicidad de las coordenadas. Entonces $g\left(\psi\left(\sum r_ie_i\right)\right)=\sum r_i\varphi(e_i)=\varphi\left(\sum r_ie_i\right)$.

Es el mismo argumento con el que, en [[Sucesiones exactas que se parten]], vimos que las sucesiones que terminan en un libre se parten. En cambio, $\mathbb{Z}_n$ con $n \geq 2$ no es un $\mathbb{Z}$-módulo proyectivo: con $g: \mathbb{Z} \to \mathbb{Z}_n$ la reducción y $\varphi$ la identidad, un levantamiento sería un homomorfismo $\mathbb{Z}_n \to \mathbb{Z}$ distinto de $0$, y no hay ninguno.

## Sumandos de libres

>[!general] Caracterización de los proyectivos
>>[!teorema] Teorema
>> Un módulo $P$ es proyectivo si y solo si existe un módulo $Q$ tal que $P \oplus Q$ es libre.
>
>>[!demostracion] Demostración
>> **$\Rightarrow$.** Sea $F$ el módulo libre con una base $\{e_p\}$ indexada por los elementos $p \in P$, y sea $\pi: F \to P$ el homomorfismo que manda $e_p$ en $p$, que es sobreyectivo. Como $P$ es proyectivo, la identidad de $P$ se levanta: existe $s: P \to F$ con $\pi \circ s=\mathrm{id}_P$. Así, la sucesión exacta corta $0 \to \ker \pi \to F \xrightarrow{\pi} P \to 0$ tiene una sección, y por el **lema de partición**, $F \cong \ker \pi \oplus P$. Basta tomar $Q=\ker \pi$.
>>
>> **$\Leftarrow$.** Sea $F=P \oplus Q$ libre, sea $g: B \to C$ sobreyectivo y sea $\varphi: P \to C$. Extendemos $\varphi$ a $\tilde{\varphi}: F \to C$ con $\tilde{\varphi}(p,q)=\varphi(p)$. Como $F$ es libre, es proyectivo, y existe $\tilde{\psi}: F \to B$ con $g \circ \tilde{\psi}=\tilde{\varphi}$. Sea $\psi(p)=\tilde{\psi}(p,0)$. Entonces $g(\psi(p))=\tilde{\varphi}(p,0)=\varphi(p)$.

## Un proyectivo que no es libre

Sobre $\mathbb{Z}$, todo módulo proyectivo finitamente generado es libre: por la caracterización, es un sumando de un libre, así que no tiene torsión, y por el teorema de [[Grupos abelianos finitamente generados]] un grupo así es $\mathbb{Z}^n$. Pero sobre otros anillos hay proyectivos que no son libres.

Sea $R=\mathbb{Z}_6$, como módulo sobre sí mismo, y sean $P=\{0,3\}$ y $Q=\{0,2,4\}$. Son submódulos, porque multiplicar un múltiplo de $3$ por cualquier elemento da un múltiplo de $3$, y lo mismo con $2$. Todo elemento de $\mathbb{Z}_6$ se escribe de forma única como un elemento de $P$ más uno de $Q$: por ejemplo, $1=3+4$ y $5=3+2$. Luego $\mathbb{Z}_6=P \oplus Q$, como en el [[Teorema chino del resto]], y $\mathbb{Z}_6$ es libre con base $\{1\}$. Por la caracterización, **$P$ es proyectivo**.

Llama la atención que $2·3=0$ en $P$: el escalar $2 \neq 0$ anula a todo $P$. Sobre $\mathbb{Z}$ eso no puede pasar en un proyectivo, porque un sumando de un libre no tiene torsión. Sobre $\mathbb{Z}_6$ no es un obstáculo, porque el propio anillo, que es libre, ya tiene elementos así: $2·3=0$ en $\mathbb{Z}_6$.

Pero $P$ **no es libre**: un $\mathbb{Z}_6$-módulo libre con una base de $n$ elementos es isomorfo a $\mathbb{Z}_6^n$, que tiene $6^n$ elementos, y $P$ tiene $2$. Así, los proyectivos son una clase más amplia que los libres, y la diferencia entre ser proyectivo y ser libre depende del anillo. Medir qué tan lejos está un módulo de ser proyectivo es el punto de partida de los funtores $\mathrm{Ext}$, que miden cuánta exactitud se pierde al aplicar $\mathrm{Hom}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que si $P_1$ y $P_2$ son proyectivos, entonces $P_1 \oplus P_2$ es proyectivo.
>>[!demostracion]- Solución
>> Por la caracterización, existen $Q_1$ y $Q_2$ con $P_1 \oplus Q_1$ y $P_2 \oplus Q_2$ libres. Entonces $(P_1 \oplus P_2) \oplus (Q_1 \oplus Q_2) \cong (P_1 \oplus Q_1) \oplus (P_2 \oplus Q_2)$, que es libre: la unión de las dos bases es una base. Luego $P_1 \oplus P_2$ es proyectivo.

>[!ejercicio] Ejercicio
> Demuestra que si $P$ es proyectivo, toda sucesión exacta corta $0 \to A \to B \to P \to 0$ se parte.
>>[!demostracion]- Solución
>> Sea $g: B \to P$ la segunda flecha, que es sobreyectiva. Como $P$ es proyectivo, la identidad de $P$ se levanta: existe $s: P \to B$ con $g \circ s=\mathrm{id}_P$. Esa $s$ es una sección, así que la sucesión se parte por el **lema de partición**.

>[!ejercicio] Ejercicio
> Demuestra que $Q=\{0,2,4\}$ también es un $\mathbb{Z}_6$-módulo proyectivo que no es libre, y que $P \oplus P$ no es libre.
>>[!demostracion]- Solución
>> $Q$ es proyectivo por la misma descomposición $\mathbb{Z}_6=P \oplus Q$, y no es libre porque tiene $3$ elementos, que no es una potencia de $6$. $P \oplus P$ tiene $4$ elementos, que tampoco es una potencia de $6$, así que no es libre, aunque es proyectivo por el primer ejercicio.
