---
description: "Las cinco representaciones irreducibles del grupo alternante A_5, el grupo de rotaciones del icosaedro: la trivial, una de grado 4 por permutar cinco puntos, dos de grado 3 por girar el icosaedro, que se intercambian con un automorfismo externo, y una de grado 5, con la razón áurea en la tabla."
---
El grupo $A_5$ es el grupo simple no abeliano más pequeño, como vimos en [[Grupos simples]], y es el grupo de rotaciones del icosaedro. En este artículo armamos su tabla de caracteres. Tiene cinco irreducibles, y como $A_5$ es simple, solo una tiene grado $1$. Las de grado $3$ vienen de girar el icosaedro, y por eso aparece en la tabla la razón áurea, que está en todas las medidas del icosaedro.

En todo el artículo, $\varphi=\frac{1+\sqrt{5}}{2}$ es la razón áurea, que cumple $\varphi^2=\varphi+1$, y $1-\varphi=-\frac{1}{\varphi}$ es la otra raíz de $x^2-x-1$.

## Repaso

- Por **centralizadores en A_n** de [[Grupos simples]], las clases de conjugación de $A_5$ son las de $e$, $(12)(34)$, $(123)$, $(12345)$ y $(13524)=(12345)^2$, con $1$, $15$, $20$, $12$ y $12$ elementos.
- Hay tantas irreducibles como clases, y si $d_1,\dots,d_5$ son sus grados, $\chi_{\mathrm{reg}}=\sum d_i\chi_i$, donde $\chi_{\mathrm{reg}}$ vale $60$ en $e$ y $0$ en el resto, por [[La representación regular]].
- Una representación es irreducible si y solo si $\langle \chi,\chi \rangle=1$, por [[Relaciones de ortogonalidad]].

## Los grados

Una representación de grado $1$ es un homomorfismo $\lambda:A_5 \to \mathbb{C}^\times$. Su núcleo es un subgrupo normal, y como $A_5$ es simple, es $\{e\}$ o $A_5$. No puede ser $\{e\}$, porque entonces $A_5$ sería isomorfo a un subgrupo de $\mathbb{C}^\times$, que es abeliano. Luego $\lambda$ es la trivial, y hay **una sola** de grado $1$.

Los otros cuatro grados son al menos $2$ y sus cuadrados suman $60-1=59$. Como veremos, son $3$, $3$, $4$ y $5$: $9+9+16+25=59$.

## La de grado 4

$A_5$ permuta los cinco números $1,\dots,5$. La representación de permutación tiene como carácter la cantidad de puntos fijos: $5$, $1$, $2$, $0$ y $0$ en las cinco clases. Contiene una vez a la trivial, y restándola queda
$$
\chi_4=(4,\,0,\,1,\,-1,\,-1),
$$
con $\langle \chi_4,\chi_4 \rangle=\frac{1}{60}\big(16+15·0+20·1+12·1+12·1\big)=\frac{60}{60}=1$. Así, $\chi_4$ es irreducible.

## Las de grado 3

Si se ve $A_5$ como el grupo de rotaciones del icosaedro, cosa que usamos sin demostración, cada elemento es una rotación del espacio, y eso es una representación de grado $3$. Una rotación de ángulo $\theta$ tiene traza $1+2\cos\theta$, porque en una base con el eje primero su matriz tiene un $1$ y un bloque de rotación del plano. Los tipos de rotación del icosaedro son:
- La identidad, con traza $3$.
- Medias vueltas en torno a ejes por los puntos medios de aristas opuestas, que son los $15$ elementos de orden $2$: traza $1+2\cos\pi=-1$.
- Tercios de vuelta en torno a ejes por los centros de caras opuestas, que son los $20$ de orden $3$: traza $1+2\cos\frac{2\pi}{3}=0$.
- Quintos de vuelta en torno a ejes por vértices opuestos, que son los $24$ de orden $5$. Si un elemento $g$ gira en $\frac{2\pi}{5}$, su cuadrado gira en $\frac{4\pi}{5}$, así que las dos clases de orden $5$ corresponden a esos dos ángulos.

Elegimos la identificación de modo que $(12345)$ gire en $\frac{2\pi}{5}$. Los dos cosenos que aparecen se calculan sin trigonometría. Sea $\zeta=e^{2\pi i/5}$, y sean $c=\zeta+\zeta^4=2\cos\frac{2\pi}{5}$ y $c'=\zeta^2+\zeta^3=2\cos\frac{4\pi}{5}$. Como $1+\zeta+\zeta^2+\zeta^3+\zeta^4=0$, porque $\zeta$ es raíz de $x^5-1=(x-1)(x^4+x^3+x^2+x+1)$ y no es $1$,
$$
c+c'=\zeta+\zeta^2+\zeta^3+\zeta^4=-1, \qquad cc'=\zeta^3+\zeta^4+\zeta^6+\zeta^7=\zeta^3+\zeta^4+\zeta+\zeta^2=-1.
$$
Así, $c$ y $c'$ son las raíces de $x^2+x-1$, que son $\frac{-1 \pm \sqrt{5}}{2}$. Como $\frac{2\pi}{5}<\frac{\pi}{2}$, $c>0$, así que
$$
2\cos\frac{2\pi}{5}=\frac{\sqrt{5}-1}{2}=\varphi-1, \qquad 2\cos\frac{4\pi}{5}=-\frac{1+\sqrt{5}}{2}=-\varphi.
$$
Con esto, el carácter es
$$
\chi_3=(3,\,-1,\,0,\,\varphi,\,1-\varphi).
$$

![[representaciones-icosaedro.svg|Tres icosaedros, cada uno con un eje de rotación en color: en el primero, un eje naranja por dos vértices opuestos, rotulado 72 grados; en el segundo, un eje verde por los centros de dos caras opuestas, rotulado 120 grados; en el tercero, un eje azul por los puntos medios de dos aristas opuestas, rotulado 180 grados|620]]

*Los tres tipos de ejes del icosaedro, con el menor ángulo de giro en torno a cada uno. Las rotaciones en torno a ellos son los elementos de orden $5$, $3$ y $2$ de $A_5$.*

La segunda de grado $3$ sale de un automorfismo. Conjugar por la transposición $(12)$, que no está en $A_5$, es un automorfismo $c$ de $A_5$, porque $A_5$ es normal en $S_5$. No es interno, como en [[Automorfismos internos]], porque lleva la clase de $(12345)$ a la otra clase de orden $5$, la de $(13524)$. En efecto, si $c(\sigma)=(12)\sigma(12)$ fuera $\alpha\sigma\alpha^{-1}$ con $\alpha \in A_5$, para $\sigma=(12345)$, la permutación $\alpha^{-1}(12)$ conmutaría con $\sigma$, y en [[Grupos simples]] vimos que todo lo que conmuta con $\sigma$ en $S_5$ es par, mientras que $\alpha^{-1}(12)$ es impar. Componer una representación con un automorfismo da otra representación, del mismo grado y también irreducible, y su carácter es $\chi_3 \circ c$, que intercambia los valores en las dos clases de orden $5$:
$$
\chi_3'=(3,\,-1,\,0,\,1-\varphi,\,\varphi).
$$
Las dos son irreducibles, porque
$$
\langle \chi_3,\chi_3 \rangle=\frac{1}{60}\Big(9+15+0+12\big(\varphi^2+(1-\varphi)^2\big)\Big)=\frac{1}{60}(24+12·3)=1,
$$
usando $\varphi^2+(1-\varphi)^2=2\varphi^2-2\varphi+1=2(\varphi+1)-2\varphi+1=3$. Y no son equivalentes, porque sus caracteres son distintos.

## La de grado 5

El último carácter sale de la representación regular: $\chi_{\mathrm{reg}}=\chi_1+4\chi_4+3\chi_3+3\chi_3'+5\chi_5$. En cada clase distinta de $e$, el lado izquierdo es $0$, así que $\chi_5=-\frac{1}{5}\big(1+4\chi_4+3\chi_3+3\chi_3'\big)$:
- En $(12)(34)$: $-\frac{1}{5}(1+0-3-3)=1$.
- En $(123)$: $-\frac{1}{5}(1+4+0+0)=-1$.
- En las clases de orden $5$: $\chi_3+\chi_3'=\varphi+(1-\varphi)=1$, así que $-\frac{1}{5}(1-4+3)=0$.

Así $\chi_5=(5,\,1,\,-1,\,0,\,0)$, con $\langle \chi_5,\chi_5 \rangle=\frac{1}{60}(25+15+20)=1$. Esto confirma que el último grado es $5$, como dijimos.

## La tabla

| tamaño | $1$ | $15$ | $20$ | $12$ | $12$ |
|---|---|---|---|---|---|
| | $e$ | $(12)(34)$ | $(123)$ | $(12345)$ | $(13524)$ |
| $\chi_1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_3$ | $3$ | $-1$ | $0$ | $\varphi$ | $1-\varphi$ |
| $\chi_3'$ | $3$ | $-1$ | $0$ | $1-\varphi$ | $\varphi$ |
| $\chi_4$ | $4$ | $0$ | $1$ | $-1$ | $-1$ |
| $\chi_5$ | $5$ | $1$ | $-1$ | $0$ | $0$ |

## Ejercicios

>[!ejercicio] Ejercicio
> Comprueba que $\chi_3$ y $\chi_3'$ son ortogonales, usando $\varphi(1-\varphi)=-1$.
>>[!demostracion]- Solución
>> $\langle \chi_3,\chi_3' \rangle=\frac{1}{60}\big(9+15+0+12\,\varphi(1-\varphi)+12\,(1-\varphi)\varphi\big)=\frac{1}{60}(24-12-12)=0$. Y $\varphi(1-\varphi)=\varphi-\varphi^2=\varphi-(\varphi+1)=-1$.

>[!ejercicio] Ejercicio
> Calcula $\chi_3^2$ y descompónlo en irreducibles.
>>[!demostracion]- Solución
>> $\chi_3^2=(9,1,0,\varphi^2,(1-\varphi)^2)=(9,1,0,\varphi+1,2-\varphi)$. Los productos son $\langle \chi_3^2,\chi_1 \rangle=\frac{1}{60}\big(9+15+12(\varphi+1)+12(2-\varphi)\big)=\frac{60}{60}=1$, $\langle \chi_3^2,\chi_3 \rangle=\frac{1}{60}\big(27-15+12\varphi(\varphi+1)+12(1-\varphi)(2-\varphi)\big)=\frac{1}{60}(12+12·4)=1$, porque $\varphi(\varphi+1)+(1-\varphi)(2-\varphi)=\varphi^2+\varphi+2-3\varphi+\varphi^2=2(\varphi+1)-2\varphi+2=4$, y $\langle \chi_3^2,\chi_5 \rangle=\frac{1}{60}(45+15)=1$. Los de $\chi_3'$ y $\chi_4$ dan $0$. Así, $\chi_3^2=\chi_1+\chi_3+\chi_5$, y los grados confirman: $9=1+3+5$.

>[!ejercicio] Ejercicio
> Sin usar la tabla, demuestra que los grados de las irreducibles de $A_5$ son $1$, $3$, $3$, $4$ y $5$, sabiendo que hay cinco y que solo una tiene grado $1$.
>>[!demostracion]- Solución
>> Los otros cuatro grados $d_i$ cumplen $d_i \geq 2$ y $d_1^2+d_2^2+d_3^2+d_4^2=59$, así que cada uno es a lo más $7$. Revisando los casos, la única forma de escribir $59$ como suma de cuatro cuadrados de números entre $2$ y $7$ es $9+9+16+25$. Por ejemplo, con un $7$ quedaría $10$ para tres cuadrados de al menos $4$, que suman al menos $12$; con un $6$ quedaría $23$, y ninguna suma de tres de $4,9,16,25$ da $23$.
