---
description: "El ejemplo completo del polinomio x³-2: su grupo de Galois es S_3, cómo actúa sobre las tres raíces, los seis cuerpos intermedios que corresponden a sus seis subgrupos, y por qué Q(ω) es de Galois y Q(∛2) no."
---
El polinomio $x^3-2$ es el ejemplo más pequeño donde el grupo de Galois no es abeliano, y en él se ven todas las partes del [[Teorema fundamental de Galois]], incluida la de normalidad. Como vimos en [[Cuerpo de descomposición]], sus raíces son $r_0=\sqrt[3]{2}$, $r_1=\sqrt[3]{2}\,\omega$ y $r_2=\sqrt[3]{2}\,\omega^2$, con $\omega=e^{2\pi i/3}$, y su cuerpo de descomposición es $L=\mathbb{Q}(\sqrt[3]{2},\omega)$, de grado $6$.

## El grupo

Como $L$ es un cuerpo de descomposición, $L/\mathbb{Q}$ es de Galois, por la **caracterización de las extensiones de Galois** de [[Extensiones de Galois]], así que $G=\mathrm{Gal}(L/\mathbb{Q})$ tiene $6$ elementos. Cada uno queda determinado por las imágenes de $\sqrt[3]{2}$, que es una de las tres raíces $r_k$, y de $\omega$, que es $\omega$ o $\omega^2$. Hay $3·2=6$ combinaciones posibles y el grupo tiene $6$ elementos, cada uno con una combinación distinta, así que cada combinación es un automorfismo. No hace falta comprobar a mano que, por ejemplo, $\sqrt[3]{2} \mapsto \sqrt[3]{2}\,\omega^2$, $\omega \mapsto \omega^2$ respeta sumas y productos: la cuenta lo garantiza. Dos de ellos generan el grupo:

- $\sigma$: $\sqrt[3]{2} \mapsto \sqrt[3]{2}\,\omega$ y $\omega \mapsto \omega$.
- $\tau$: la conjugación compleja, que deja fijo $\sqrt[3]{2}$ y manda $\omega \mapsto \overline{\omega}=\omega^2$.

Sobre las raíces, $\sigma$ hace $r_0 \mapsto r_1$, $r_1=r_0\omega \mapsto r_1\omega=r_2$ y $r_2 \mapsto r_0$: es el ciclo $(r_0\ r_1\ r_2)$. Y $\tau$ deja fija $r_0$ e intercambia $r_1$ y $r_2$: es la transposición $(r_1\ r_2)$. Así, $\sigma$ tiene orden $3$, $\tau$ tiene orden $2$, y como el grupo de Galois es isomorfo a un subgrupo de $S_3$ de orden $6$, es todo el [[Grupo simétrico]] $S_3$. También es el grupo diedral $D_3$ de [[Grupo diedral]]: en la figura de [[Cuerpo de descomposición]], $\sigma$ gira el triángulo de las raíces y $\tau$ lo refleja en el eje real.

Conviene tener los seis elementos a la vista. Para saber cómo permuta las raíces un automorfismo $\rho$, basta usar que $r_j=\sqrt[3]{2}\,\omega^j$, así que $\rho(r_j)=\rho(\sqrt[3]{2})\,\rho(\omega)^j$. Por ejemplo, $\sigma\tau$ manda $\sqrt[3]{2} \mapsto \sigma(\sqrt[3]{2})=\sqrt[3]{2}\,\omega$ y $\omega \mapsto \sigma(\omega^2)=\omega^2$, así que $r_1=\sqrt[3]{2}\,\omega \mapsto \sqrt[3]{2}\,\omega·\omega^2=r_0$. Haciendo la misma cuenta con todos:

| Automorfismo | $\sqrt[3]{2} \mapsto$ | $\omega \mapsto$ | Permutación de las raíces |
| --- | :---: | :---: | :---: |
| $\mathrm{id}$ | $\sqrt[3]{2}$ | $\omega$ | identidad |
| $\sigma$ | $\sqrt[3]{2}\,\omega$ | $\omega$ | $(r_0\ r_1\ r_2)$ |
| $\sigma^2$ | $\sqrt[3]{2}\,\omega^2$ | $\omega$ | $(r_0\ r_2\ r_1)$ |
| $\tau$ | $\sqrt[3]{2}$ | $\omega^2$ | $(r_1\ r_2)$ |
| $\sigma\tau$ | $\sqrt[3]{2}\,\omega$ | $\omega^2$ | $(r_0\ r_1)$ |
| $\sigma^2\tau$ | $\sqrt[3]{2}\,\omega^2$ | $\omega^2$ | $(r_0\ r_2)$ |

Las tres rotaciones dejan fijo a $\omega$, y las tres reflexiones lo mandan en $\omega^2$. Cada reflexión deja fija exactamente una raíz, y eso es lo que se usa en la tabla que sigue.

## Los cuerpos intermedios

$S_3$ tiene seis subgrupos: el trivial, los tres de orden $2$ generados por las transposiciones, el de orden $3$ generado por $\sigma$, y el grupo completo. Para cada uno, el cuerpo fijo se encuentra buscando un elemento que el subgrupo no mueva y que tenga el grado correcto:

| Subgrupo $H$ | Acción sobre las raíces | Cuerpo fijo $L^H$ | $[L^H:\mathbb{Q}]$ |
| --- | --- | --- | :---: |
| $\{\mathrm{id}\}$ | ninguna | $L$ | $6$ |
| $\langle\tau\rangle$ | fija $r_0$ | $\mathbb{Q}(\sqrt[3]{2})$ | $3$ |
| $\langle\sigma^2\tau\rangle$ | fija $r_1$ | $\mathbb{Q}(\sqrt[3]{2}\,\omega)$ | $3$ |
| $\langle\sigma\tau\rangle$ | fija $r_2$ | $\mathbb{Q}(\sqrt[3]{2}\,\omega^2)$ | $3$ |
| $\langle\sigma\rangle$ | gira las tres | $\mathbb{Q}(\omega)$ | $2$ |
| $G$ | todas | $\mathbb{Q}$ | $1$ |

Por ejemplo, $\sigma\tau$ manda $r_0 \mapsto \sigma(r_0)=r_1$, $r_1 \mapsto \sigma(r_2)=r_0$ y $r_2 \mapsto \sigma(r_1)=r_2$, así que deja fija $r_2$. Como $\mathbb{Q}(r_2)$ tiene grado $3$, que es $[G:\langle\sigma\tau\rangle]$, por el teorema es exactamente el cuerpo fijo. Para $\langle\sigma\rangle$, $\sigma(\omega)=\omega$, y $\mathbb{Q}(\omega)$ tiene grado $2=[G:\langle\sigma\rangle]$.

![[galois-correspondencia-s3.svg|Dos diagramas lado a lado: a la izquierda los seis cuerpos entre Q y Q de raíz cúbica de 2 y omega, y a la derecha los seis subgrupos de S3 dibujados al revés, de modo que cada cuerpo queda en la misma posición que su subgrupo|760]]

*La correspondencia de Galois para $x^3-2$, con los cuerpos a la izquierda y los subgrupos a la derecha. Los tres cuerpos de grado $3$ corresponden a los tres subgrupos de orden $2$, y $\mathbb{Q}(\omega)$, de grado $2$, al subgrupo de orden $3$.*

## Normalidad

El subgrupo $\langle\sigma\rangle=A_3$ tiene índice $2$, así que es normal, por **los subgrupos de índice 2 son normales**, de [[Subgrupos normales y grupos cociente]]. Por el teorema, $\mathbb{Q}(\omega)/\mathbb{Q}$ es de Galois, con grupo $S_3/A_3 \cong \mathbb{Z}_2$: es el cuerpo de descomposición de $x^2+x+1$.

En cambio, $\langle\tau\rangle$ no es normal: $\sigma\tau\sigma^{-1}$ fija $\sigma(r_0)=r_1$, así que es $\sigma^2\tau$, que no está en $\langle\tau\rangle$. Por el teorema, $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ no es de Galois, como ya sabíamos de [[Automorfismos de cuerpos]]. La conjugación por $\sigma$ mueve el subgrupo $\langle\tau\rangle$ a $\langle\sigma^2\tau\rangle$, igual que $\sigma$ mueve el cuerpo $\mathbb{Q}(r_0)$ al cuerpo $\mathbb{Q}(r_1)$.

## Ejercicios

>[!ejercicio] Ejercicio
> Verifica que $\tau\sigma\tau=\sigma^{-1}$, calculando ambos lados en $\sqrt[3]{2}$ y en $\omega$.
>>[!demostracion]- Solución
>> En $\sqrt[3]{2}$: $\tau\sigma\tau(\sqrt[3]{2})=\tau\sigma(\sqrt[3]{2})=\tau(\sqrt[3]{2}\,\omega)=\sqrt[3]{2}\,\omega^2$, y $\sigma^{-1}=\sigma^2$ manda $\sqrt[3]{2} \mapsto \sqrt[3]{2}\,\omega^2$. En $\omega$: $\tau\sigma\tau(\omega)=\tau\sigma(\omega^2)=\tau(\omega^2)=\omega$, y $\sigma^{-1}(\omega)=\omega$. Coinciden en los generadores, así que son iguales. Es la relación $srs^{-1}=r^{-1}$ del [[Grupo diedral]].

>[!ejercicio] Ejercicio
> Demuestra que el grupo de Galois de un polinomio irreducible de grado $3$ sobre $\mathbb{Q}$ es $S_3$ o $A_3$.
>>[!demostracion]- Solución
>> El grupo $G$ es un subgrupo de $S_3$. Si $\alpha$ es una raíz, $[\mathbb{Q}(\alpha):\mathbb{Q}]=3$, y por la **ley de la torre**, $3$ divide a $[L:\mathbb{Q}]=|G|$. Los subgrupos de $S_3$ con orden múltiplo de $3$ son $A_3$, de orden $3$, y $S_3$.

>[!ejercicio] Ejercicio
> ¿Cuál es el grupo de Galois de $x^3-3x-1$ sobre $\mathbb{Q}$, sabiendo que sus tres raíces son reales y que $\mathbb{Q}(\alpha)$ las contiene a todas, si $\alpha$ es una de ellas?
>>[!demostracion]- Solución
>> El polinomio es irreducible, como se vio en [[Construcciones con regla y compás]]. Si $\mathbb{Q}(\alpha)$ contiene a las tres raíces, es el cuerpo de descomposición, que entonces tiene grado $3$. Luego el grupo de Galois tiene orden $3$, y por el ejercicio anterior es $A_3 \cong \mathbb{Z}_3$.
