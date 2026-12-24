---
description: "Qué significa resolver una ecuación por radicales, el teorema de Galois de que entonces el grupo de Galois es resoluble, y la demostración de que x⁵-6x+3 no se puede resolver con raíces, porque su grupo de Galois es S_5."
---
Las ecuaciones de grado $2$ se resuelven con la fórmula $\frac{-b \pm \sqrt{b^2-4ac}}{2a}$, y en el siglo XVI se encontraron fórmulas parecidas, con raíces cúbicas y cuartas, para los grados $3$ y $4$. Durante casi trescientos años se buscó una para el grado $5$, hasta que Ruffini y Abel demostraron que no existe. Galois explicó por qué: una ecuación se puede resolver con raíces si y solo si su grupo de Galois es resoluble, y el de muchas ecuaciones de grado $5$ es $S_5$, que no lo es. En este artículo demostramos la mitad del teorema de Galois que hace falta para eso. Los cuerpos son subcuerpos de $\mathbb{C}$.

## Extensiones por radicales

>[!definicion] Definición
> Una extensión $F/K$ es **por radicales** si existe una cadena $K=F_0 \subseteq F_1 \subseteq \cdots \subseteq F_r=F$ con $F_i=F_{i-1}(a_i)$, donde $a_i^{n_i} \in F_{i-1}$ para algún $n_i \geq 1$. Un polinomio $f \in K[x]$ es **resoluble por radicales** si todas sus raíces están en alguna extensión por radicales de $K$.

Es decir, las raíces de $f$ se escriben a partir de elementos de $K$ con sumas, restas, productos, divisiones y raíces $n$-ésimas, posiblemente anidadas. Por ejemplo, las raíces de $x^2+bx+c$ están en $K(\sqrt{b^2-4c})$, y la de $x^3-2$ en $\mathbb{Q}(\sqrt[3]{2},\omega)$, donde $\omega=\frac{-1+\sqrt{-3}}{2}$, que es por radicales: $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt{-3}) \subseteq \mathbb{Q}(\sqrt{-3},\sqrt[3]{2})$.

## Dos tipos de pasos abelianos

Sea $\zeta_n=e^{2\pi i/n}$. Las raíces de $x^n-1$ son las potencias $\zeta_n^k$, las **raíces $n$-ésimas de la unidad**.

>[!general] Agregar raíces de la unidad
>>[!teorema] Teorema
>> Para todo cuerpo $K$ y todo $n \geq 1$, la extensión $K(\zeta_n)/K$ es de Galois con grupo abeliano.
>
>>[!demostracion] Demostración
>> $K(\zeta_n)$ contiene a todas las potencias de $\zeta_n$, así que es el cuerpo de descomposición de $x^n-1$, y es de Galois por la **caracterización de las extensiones de Galois** de [[Extensiones de Galois]]. Cada automorfismo $\sigma$ manda $\zeta_n$ en una raíz de $x^n-1$, es decir, $\sigma(\zeta_n)=\zeta_n^{a}$ para algún entero $a$. Si $\sigma(\zeta_n)=\zeta_n^a$ y $\tau(\zeta_n)=\zeta_n^b$, entonces $\sigma\tau(\zeta_n)=\sigma(\zeta_n^b)=\zeta_n^{ab}=\tau\sigma(\zeta_n)$. Como un automorfismo de $K(\zeta_n)/K$ queda determinado por la imagen de $\zeta_n$, $\sigma\tau=\tau\sigma$.

>[!general] Agregar una raíz cuando ya están las de la unidad
>>[!teorema] Teorema
>> Sea $K$ un cuerpo que contiene a $\zeta_n$, sea $a \in K$ y sea $b \neq 0$ con $b^n=a$. Luego $K(b)/K$ es de Galois con grupo abeliano.
>
>>[!demostracion] Demostración
>> Las raíces de $x^n-a$ son $b\zeta_n^k$, porque $(b\zeta_n^k)^n=a$, y como $\zeta_n \in K$, todas están en $K(b)$. Luego $K(b)$ es el cuerpo de descomposición de $x^n-a$ y es de Galois. Cada automorfismo manda $b$ en $b\zeta_n^{k}$ para algún $k$. Si $\sigma(b)=b\zeta_n^k$ y $\tau(b)=b\zeta_n^l$, como $\zeta_n \in K$ queda fijo, $\sigma\tau(b)=\sigma(b)\zeta_n^l=b\zeta_n^{k+l}=\tau\sigma(b)$. Luego $\sigma\tau=\tau\sigma$.

## El teorema de Galois

La idea de la demostración es simple: cada radical agregado es un paso abeliano, por los dos teoremas anteriores, y por el [[Teorema fundamental de Galois]] los pasos abelianos de cuerpos se convierten en pasos abelianos de grupos. Pero hay dos obstáculos, y la demostración se dedica a esquivarlos.

1. **Faltan raíces de la unidad.** El paso $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt[3]{2})$ no es de Galois, porque le faltan las raíces $\sqrt[3]{2}\,\omega$ y $\sqrt[3]{2}\,\omega^2$. Se arregla agregando primero las raíces de la unidad que se van a necesitar: así cada radical posterior es un paso del segundo tipo.
2. **La torre no es de Galois sobre $K$.** El teorema fundamental pide trabajar dentro de una extensión de Galois de $K$. Se arregla agregando, junto con cada radical $a_i$, todas sus imágenes $\sigma(a_i)$ por los automorfismos, que también son radicales.

Recordemos, de [[Grupos resolubles]], que un grupo $G$ es **resoluble** si tiene una cadena de subgrupos $\{e\}=G_t \trianglelefteq \cdots \trianglelefteq G_1 \trianglelefteq G_0=G$, cada uno normal en el anterior, con todos los cocientes $G_k/G_{k+1}$ abelianos. (Aquí numeramos la cadena desde arriba, porque así calza con una torre de cuerpos que crece.)

Antes de la demostración, veamos el caso de $x^3-2$, donde no aparece ninguno de los dos obstáculos si se agregan los radicales en el orden correcto. La torre
$$
\mathbb{Q} \subseteq \mathbb{Q}(\omega) \subseteq \mathbb{Q}(\omega,\sqrt[3]{2})=L
$$
agrega primero la raíz de la unidad $\omega$, con $\omega^3=1$, y después $\sqrt[3]{2}$, con $(\sqrt[3]{2})^3=2$. Por el [[Teorema fundamental de Galois]], a esa torre le corresponde la cadena de subgrupos
$$
S_3=\mathrm{Gal}(L/\mathbb{Q}) \ \trianglerighteq\ \mathrm{Gal}(L/\mathbb{Q}(\omega))=A_3 \ \trianglerighteq\ \mathrm{Gal}(L/L)=\{\mathrm{id}\},
$$
como vimos en [[El grupo de Galois de x³-2]], y los cocientes son $S_3/A_3 \cong \mathbb{Z}_2 \cong \mathrm{Gal}(\mathbb{Q}(\omega)/\mathbb{Q})$ y $A_3 \cong \mathbb{Z}_3 \cong \mathrm{Gal}(L/\mathbb{Q}(\omega))$, los dos abelianos. Cada piso de la torre de radicales se convirtió en un piso abeliano de la cadena de subgrupos. La demostración hace exactamente esto en general, después de arreglar los dos obstáculos.

>[!general] Teorema de Galois sobre la resolubilidad
>>[!teorema] Teorema
>> Si $f \in K[x]$ es resoluble por radicales, entonces el grupo de Galois de $f$ sobre $K$ es resoluble.
>
>>[!demostracion] Demostración
>> Sean las raíces de $f$ elementos de $F_r$, con una cadena $F_i=F_{i-1}(a_i)$ y $a_i^{n_i} \in F_{i-1}$ como en la definición. Sea $N=n_1n_2\cdots n_r$ y $\zeta=\zeta_N$.
>>
>> _Un cuerpo de Galois que lo contiene todo._ Sea $m_i$ el polinomio mínimo de $a_i$ sobre $K$, y sea $E$ el cuerpo de descomposición sobre $K$ de $h=(x^N-1)\,m_1\cdots m_r$. Entonces $E/K$ es de Galois, y contiene a $\zeta$ y a todos los $a_i$, así que contiene a $F_r$ y a las raíces de $f$. Sea $G=\mathrm{Gal}(E/K)=\{\sigma_1,\dots,\sigma_s\}$. Toda raíz $\beta$ de $m_i$ es $\sigma_j(a_i)$ para algún $j$: por **extensiones a $K(\alpha)$**, hay un $K$-homomorfismo de $K(a_i)$ en $\mathbb{C}$ que manda $a_i$ en $\beta$; por la **cantidad de homomorfismos** se extiende a $E$, y como $E/K$ es de Galois, esa extensión es un elemento de $G$.
>>
>> _Una cadena de pasos abelianos._ Construimos una cadena de cuerpos $K=E_0 \subseteq E_1 \subseteq \cdots \subseteq E_t$: primero $E_1=K(\zeta)$, y luego agregamos, uno por uno, los elementos $\sigma_1(a_1),\dots,\sigma_s(a_1)$, después $\sigma_1(a_2),\dots,\sigma_s(a_2)$, y así hasta $\sigma_s(a_r)$. El primer paso es abeliano por **agregar raíces de la unidad**. En los demás, el elemento $c=\sigma_j(a_i)$ cumple
>>
>> $$
>> c^{n_i}=\sigma_j(a_i^{n_i}) \in \sigma_j(F_{i-1})=K\big(\sigma_j(a_1),\dots,\sigma_j(a_{i-1})\big),
>> $$
>>
>> que ya está contenido en el cuerpo anterior de la cadena. Como ese cuerpo contiene a $\zeta$, contiene a $\zeta_{n_i}=\zeta^{N/n_i}$, y por **agregar una raíz cuando ya están las de la unidad**, el paso es de Galois con grupo abeliano. El último cuerpo $E_t$ contiene a $\zeta$, cuyas potencias son las raíces de $x^N-1$, y a todos los $\sigma_j(a_i)$, que son las raíces de los $m_i$. Luego $E_t=E$.
>>
>> _El grupo es resoluble._ Sea $G_k=\mathrm{Gal}(E/E_k)$, de modo que $G_0=G$ y $G_t=\{\mathrm{id}\}$. Como $E/E_k$ es de Galois, por **Galois sobre un cuerpo intermedio**, y $E_{k+1}/E_k$ es de Galois, el [[Teorema fundamental de Galois]] aplicado a $E/E_k$ dice que $G_{k+1} \trianglelefteq G_k$ y $G_k/G_{k+1} \cong \mathrm{Gal}(E_{k+1}/E_k)$, que es abeliano. Luego $G$ es resoluble.
>>
>> _El grupo de $f$._ Sea $L \subseteq E$ el cuerpo de descomposición de $f$. Como $L/K$ es de Galois, por el teorema fundamental, $\mathrm{Gal}(L/K) \cong G/\mathrm{Gal}(E/L)$, que es un cociente de un grupo resoluble, y por **los cocientes de un resoluble son resolubles**, de [[Grupos resolubles]], es resoluble.

El recíproco también es cierto: si el grupo de Galois de $f$ es resoluble, $f$ es resoluble por radicales. Su demostración es más larga y no la necesitamos aquí. Como todo subgrupo de $S_4$ es resoluble, por [[Grupos resolubles]], esto explica que existan fórmulas para los grados $2$, $3$ y $4$.

## Una quíntica que no se resuelve con raíces

Sea $f=x^5-6x+3 \in \mathbb{Q}[x]$.

**Es irreducible.** Por el **criterio de Eisenstein** de [[Polinomios irreducibles]], con $p=3$: $3 \nmid 1$, $3$ divide a $-6$ y a $3$, y $9 \nmid 3$.

**Tiene exactamente tres raíces reales.** Como $f(-2)=-17$, $f(-1)=8$, $f(1)=-2$ y $f(2)=23$, por el teorema del valor intermedio hay una raíz en cada uno de los intervalos $(-2,-1)$, $(-1,1)$ y $(1,2)$. No hay más: entre dos raíces reales hay un cero de la derivada, por el teorema de Rolle, y $f'=5x^4-6$ tiene solo dos ceros reales, así que $f$ tiene a lo más tres raíces reales. Las otras dos raíces son complejas no reales, y son conjugadas entre sí, porque $f$ tiene coeficientes reales.

![[galois-quintica.svg|El gráfico de x a la quinta menos 6x más 3 entre menos 2 y 2, que cruza el eje horizontal tres veces, con las tres raíces reales marcadas|460]]

*El gráfico de $x^5-6x+3$ cruza el eje tres veces: tiene tres raíces reales y dos complejas conjugadas.*

**Su grupo de Galois es $S_5$.** Sea $L$ el cuerpo de descomposición y $G=\mathrm{Gal}(L/\mathbb{Q})$, que actúa sobre las cinco raíces como un subgrupo de $S_5$, por [[Extensiones de Galois]].
- Si $\alpha$ es una raíz, $[\mathbb{Q}(\alpha):\mathbb{Q}]=5$, y por la **ley de la torre**, $5$ divide a $[L:\mathbb{Q}]=|G|$. Por el **teorema de Cauchy** de [[Teorema de Cauchy]], $G$ tiene un elemento de orden $5$. En $S_5$, el orden de una permutación es el mínimo común múltiplo de los largos de sus ciclos, así que un elemento de orden $5$ es un ciclo de largo $5$.
- La conjugación compleja manda $L$ en $L$, porque $L/\mathbb{Q}$ es de Galois, así que se restringe a un elemento de $G$. Deja fijas las tres raíces reales e intercambia las dos no reales: es una transposición.

>[!general] Un 5-ciclo y una transposición generan S_5
>>[!teorema] Teorema
>> Un subgrupo $G \leq S_5$ que contiene un ciclo de largo $5$ y una transposición es todo $S_5$.
>
>>[!demostracion] Demostración
>> Sea $(a\ b)$ la transposición y $c$ el $5$-ciclo. Como $c$ es un ciclo de largo $5$, recorre los cinco números: $a,c(a),c^2(a),c^3(a),c^4(a)$ son todos distintos. Luego alguna potencia $d=c^k$, con $1 \leq k \leq 4$, manda $a$ en $b$, y como $5$ es primo, $d$ también es un $5$-ciclo: tiene orden $5/\mathrm{mcd}(k,5)=5$. Renombrando los números, podemos suponer que $a=1$, $b=2$ y $d=(1\,2\,3\,4\,5)$. Por **conjugar un ciclo es renombrar sus elementos**, de [[Grupos simples]], $d^k(1\,2)d^{-k}=(k+1\ \ k+2)$, así que $G$ contiene a $(1\,2)$, $(2\,3)$, $(3\,4)$ y $(4\,5)$. Conjugando, $(j\ \ j+1)(i\ \ j)(j\ \ j+1)=(i\ \ j+1)$, así que, por inducción, $G$ contiene a todas las transposiciones $(i\ j)$. Como todo ciclo es producto de transposiciones, por [[Signo de una permutación y grupo alternante]], y toda permutación es producto de ciclos, por [[Grupo simétrico]], $G=S_5$.

Por lo tanto $G=S_5$, que no es resoluble, por **$S_n$ no es resoluble para $n \geq 5$**, de [[Grupos resolubles]]. Por el **teorema de Galois sobre la resolubilidad**, $x^5-6x+3$ no es resoluble por radicales: no hay ninguna fórmula con sumas, productos, divisiones y raíces que dé sus raíces a partir de números racionales. En particular, no puede existir una fórmula general para las ecuaciones de grado $5$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que todo polinomio de grado a lo más $4$ tiene grupo de Galois resoluble.
>>[!demostracion]- Solución
>> Si $f$ tiene grado $n \leq 4$, su grupo de Galois es isomorfo a un subgrupo de $S_n$, que es un subgrupo de $S_4$, copiando $S_n$ dentro de $S_4$ como las permutaciones que dejan fijos a los demás números. Como $S_4$ es resoluble, por **los subgrupos de un resoluble son resolubles**, el grupo de Galois es resoluble.

>[!ejercicio] Ejercicio
> Demuestra que $x^5-4x+2$ no es resoluble por radicales.
>>[!demostracion]- Solución
>> Es irreducible por el criterio de Eisenstein con $p=2$. Como $f(-2)=-22$, $f(-1)=5$, $f(1)=-1$ y $f(2)=26$, tiene al menos tres raíces reales, y como $f'=5x^4-4$ tiene dos ceros reales, por Rolle tiene exactamente tres. El mismo argumento que para $x^5-6x+3$ muestra que su grupo de Galois es $S_5$, que no es resoluble.

>[!ejercicio] Ejercicio
> Demuestra que el grupo de Galois de $x^5-1$ sobre $\mathbb{Q}$ es resoluble, y escribe sus raíces con radicales.
>>[!demostracion]- Solución
>> Su cuerpo de descomposición es $\mathbb{Q}(\zeta_5)$, que por **agregar raíces de la unidad** tiene grupo de Galois abeliano, y por lo tanto resoluble. Para escribirlas, sea $\eta=\zeta_5+\zeta_5^4=2\cos 72°$, que por un ejercicio de [[Teorema fundamental de Galois]] es $\frac{-1+\sqrt{5}}{2}$. Como $\zeta_5$ es raíz de $x^2-\eta x+1$, porque $\zeta_5+\zeta_5^{-1}=\eta$ y $\zeta_5·\zeta_5^{-1}=1$, se tiene $\zeta_5=\frac{\eta+\sqrt{\eta^2-4}}{2}$, una expresión con raíces cuadradas anidadas.
