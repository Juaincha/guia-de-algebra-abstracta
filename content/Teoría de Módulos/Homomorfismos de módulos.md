---
description: "Los homomorfismos de módulos, que son las funciones lineales con escalares en un anillo, su núcleo y su imagen, el primer teorema de isomorfía para módulos, y por qué todo módulo cíclico es un cociente R/I."
---
Un homomorfismo de módulos es una función que respeta la suma y la multiplicación por escalares, igual que una función lineal entre espacios vectoriales. Como es en particular un homomorfismo de grupos abelianos, todo lo de [[Homomorfismos e isomorfismos]] y del [[Primer teorema de isomorfía]] se aplica, y solo hay que agregar los escalares. En todo el artículo, $R$ es un anillo conmutativo y $M$, $N$ son $R$-módulos.

## Definición

>[!definicion] Definición
> Un **homomorfismo de $R$-módulos** es una función $\varphi: M \to N$ tal que, para todo $m,m' \in M$ y $r \in R$:
> 1. $\varphi(m+m')=\varphi(m)+\varphi(m')$.
> 2. $\varphi(rm)=r\varphi(m)$.
>
> Si es biyectivo, es un **isomorfismo**, y escribimos $M \cong N$.

Si $R$ es un cuerpo, son las funciones lineales. Si $R=\mathbb{Z}$, la segunda condición se deduce de la primera, así que los homomorfismos de $\mathbb{Z}$-módulos son los homomorfismos de grupos abelianos. Por la primera condición, $\varphi(0)=0$ y $\varphi(-m)=-\varphi(m)$, por las **propiedades de los homomorfismos**.

**Ejemplos.**
- **La proyección.** Si $N \subseteq M$ es un submódulo, $\pi: M \to M/N$, $\pi(m)=m+N$, es un homomorfismo sobreyectivo, por la definición de las operaciones del cociente de [[Submódulos y cocientes de módulos]].
- **Multiplicar por un escalar.** Para $a \in R$, la función $M \to M$, $m \mapsto am$, es un homomorfismo, porque $a(rm)=r(am)$ al ser $R$ conmutativo.
- **Mandar $1$ a un elemento.** Para $m \in M$, la función $R \to M$, $r \mapsto rm$, es un homomorfismo, y su imagen es el submódulo cíclico $\langle m \rangle$.

## Núcleo e imagen

>[!general] El núcleo y la imagen son submódulos
>>[!teorema] Teorema
>> Sea $\varphi: M \to N$ un homomorfismo. Luego $\ker \varphi=\{m \in M \mid \varphi(m)=0\}$ es un submódulo de $M$, $\mathrm{Im}\,\varphi=\varphi(M)$ es un submódulo de $N$, y $\varphi$ es inyectivo si y solo si $\ker \varphi=\{0\}$.
>
>>[!demostracion] Demostración
>> Por **el núcleo y la imagen son subgrupos** de [[Homomorfismos e isomorfismos]], ambos son subgrupos, y por **inyectividad y núcleo**, $\varphi$ es inyectivo si y solo si el núcleo es trivial. Son cerrados bajo escalares: si $\varphi(m)=0$, entonces $\varphi(rm)=r\varphi(m)=0$, y $r\varphi(m)=\varphi(rm) \in \mathrm{Im}\,\varphi$.

## El primer teorema de isomorfía

>[!general] Primer teorema de isomorfía para módulos
>>[!teorema] Teorema
>> Sea $\varphi: M \to N$ un homomorfismo de módulos. Luego $\overline{\varphi}: M/\ker \varphi \to \mathrm{Im}\,\varphi$, $\overline{\varphi}(m+\ker \varphi)=\varphi(m)$, es un isomorfismo de módulos. En particular, $M/\ker \varphi \cong \mathrm{Im}\,\varphi$.
>
>>[!demostracion] Demostración
>> Por el [[Primer teorema de isomorfía]] para grupos, $\overline{\varphi}$ está bien definida, es biyectiva y respeta la suma. Respeta los escalares: $\overline{\varphi}(r(m+\ker\varphi))=\overline{\varphi}(rm+\ker\varphi)=\varphi(rm)=r\varphi(m)$.

>[!general] Los módulos cíclicos son cocientes de R
>>[!teorema] Teorema
>> Si $M=\langle m \rangle$ es cíclico, entonces $M \cong R/I$, donde $I=\{r \in R \mid rm=0\}$ es un ideal de $R$, llamado el **anulador** de $m$.
>
>>[!demostracion] Demostración
>> El homomorfismo $\varphi: R \to M$, $\varphi(r)=rm$, es sobreyectivo porque $M=\langle m \rangle$, y su núcleo es $I$. Por el teorema anterior, $I$ es un submódulo de $R$, es decir, un ideal, y $R/I \cong M$.

Por ejemplo, el $\mathbb{Z}$-módulo $\mathbb{Z}_6$ está generado por $[1]$, cuyo anulador es $6\mathbb{Z}$, y el teorema da $\mathbb{Z}/6\mathbb{Z} \cong \mathbb{Z}_6$. En el $\mathbb{R}[x]$-módulo de la rotación $T$ de [[Definición de módulo]], el vector $e_1=(1,0)$ genera todo $\mathbb{R}^2$, porque $x·e_1=T(e_1)=(0,1)$, y su anulador es $\langle x^2+1 \rangle$, así que ese módulo es isomorfo a $\mathbb{R}[x]/\langle x^2+1 \rangle$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que la composición de homomorfismos de módulos es un homomorfismo, y que la inversa de un isomorfismo también lo es.
>>[!demostracion]- Solución
>> Si $\varphi: M \to N$ y $\psi: N \to P$ son homomorfismos, $\psi(\varphi(rm+m'))=\psi(r\varphi(m)+\varphi(m'))=r\psi(\varphi(m))+\psi(\varphi(m'))$. Si $\varphi$ es biyectivo y $n=\varphi(m)$, $n'=\varphi(m')$, entonces $\varphi^{-1}(rn+n')=\varphi^{-1}(\varphi(rm+m'))=rm+m'=r\varphi^{-1}(n)+\varphi^{-1}(n')$.

>[!ejercicio] Ejercicio
> Demuestra que no existe ningún homomorfismo de $\mathbb{Z}$-módulos distinto de $0$ de $\mathbb{Z}_3$ en $\mathbb{Z}$.
>>[!demostracion]- Solución
>> Si $\varphi: \mathbb{Z}_3 \to \mathbb{Z}$ es un homomorfismo, entonces $3\varphi([1])=\varphi(3·[1])=\varphi([0])=0$, así que $\varphi([1])=0$ en $\mathbb{Z}$, y como $[1]$ genera $\mathbb{Z}_3$, $\varphi=0$. En general, un homomorfismo manda elementos de torsión en elementos de torsión, y $\mathbb{Z}$ no tiene torsión salvo el $0$.

>[!ejercicio] Ejercicio
> Sea $\varphi: \mathbb{Z}^2 \to \mathbb{Z}$, $\varphi(a,b)=2a+3b$. Calcula su núcleo e imagen, y deduce un isomorfismo.
>>[!demostracion]- Solución
>> La imagen contiene a $\varphi(-1,1)=1$, así que es todo $\mathbb{Z}$. El núcleo son los $(a,b)$ con $2a=-3b$, es decir, $b=2k$ y $a=-3k$: es $\langle (-3,2) \rangle$. Por el **primer teorema de isomorfía para módulos**, $\mathbb{Z}^2/\langle(-3,2)\rangle \cong \mathbb{Z}$.
