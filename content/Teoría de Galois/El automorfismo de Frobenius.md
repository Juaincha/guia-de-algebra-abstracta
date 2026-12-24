---
description: "El grupo de Galois de un cuerpo finito: por qué es cíclico y lo genera el automorfismo de Frobenius a ↦ a^p, por qué F_(p^n) tiene exactamente un subcuerpo con p^d elementos para cada divisor d de n, y cómo esto es el teorema fundamental de Galois para cuerpos finitos."
---
En el resto de la sección todos los cuerpos son subcuerpos de $\mathbb{C}$. Los cuerpos finitos no lo son, porque en $\mathbb{C}$ sumar $1$ consigo mismo nunca da $0$. Aun así, la idea de Galois funciona igual de bien con ellos, y de hecho de forma más sencilla: el grupo de Galois de un cuerpo finito siempre es cíclico, y lo genera un solo automorfismo muy concreto, elevar a $p$.

Las definiciones y los primeros resultados de [[Automorfismos de cuerpos]], que $\mathrm{Aut}(L/K)$ es un grupo, que **un automorfismo manda raíces en raíces**, y los **automorfismos de K(α)**, solo usan que $K$ y $L$ son cuerpos, así que valen también aquí. Escribimos $\mathbb{F}_q$ para el cuerpo con $q$ elementos, que es único por la **unicidad de los cuerpos finitos**, de [[Existencia y unicidad de los cuerpos finitos]].

## El automorfismo de Frobenius

Por el **homomorfismo de Frobenius** de [[Característica y cuerpo primo]], en un cuerpo finito $K$ de característica $p$ la función

$$
F: K \to K, \qquad F(a)=a^p,
$$

es un automorfismo. Además deja fijo a $\mathbb{Z}_p$, porque todo $c \in \mathbb{Z}_p$ cumple $c^p=c$, por el **pequeño teorema de Fermat**. En realidad **todo** automorfismo de $K$ deja fijo a $\mathbb{Z}_p$: como $\sigma(1)=1$, también $\sigma(1+\cdots+1)=1+\cdots+1$. Así, $\mathrm{Aut}(K)=\mathrm{Aut}(K/\mathbb{Z}_p)$.

**En $\mathbb{F}_4$.** Con $\mathbb{F}_4=\{0,1,\alpha,\alpha+1\}$ y $\alpha^2=\alpha+1$, el automorfismo $F$ eleva al cuadrado: deja fijos a $0$ y a $1$, y $F(\alpha)=\alpha+1$, $F(\alpha+1)=\alpha^2+1=\alpha$. Intercambia las dos raíces de $x^2+x+1$, igual que la conjugación compleja intercambia $i$ y $-i$. Como $\alpha$ tiene grado $2$, por los **automorfismos de K(α)** hay a lo más dos automorfismos, así que $\mathrm{Aut}(\mathbb{F}_4)=\{\mathrm{id},F\} \cong \mathbb{Z}_2$.

## El grupo de Galois es cíclico

>[!general] El grupo de Galois de un cuerpo finito
>>[!teorema] Teorema
>> $\mathrm{Aut}(\mathbb{F}_{p^n}/\mathbb{Z}_p)$ es un grupo cíclico de orden $n$, generado por $F(a)=a^p$.
>
>>[!demostracion] Demostración
>> _A lo más $n$ automorfismos._ Por **el grupo multiplicativo de un cuerpo finito es cíclico**, de [[Cuerpos finitos]], hay un $g$ cuyas potencias recorren $\mathbb{F}_{p^n} \setminus \{0\}$, así que $\mathbb{F}_{p^n}=\mathbb{Z}_p(g)$. Como $[\mathbb{F}_{p^n}:\mathbb{Z}_p]=n$, el polinomio mínimo de $g$ tiene grado $n$, y por los **automorfismos de K(α)** hay a lo más $n$ automorfismos.
>>
>> _$F$ tiene orden $n$._ Aplicar $F$ $k$ veces da $F^k(a)=a^{p^k}$. Como todo $a \in \mathbb{F}_{p^n}$ cumple $a^{p^n}=a$, por el primer ejercicio de [[Cuerpos finitos]], $F^n=\mathrm{id}$. Si fuera $F^k=\mathrm{id}$ con $1 \leq k<n$, los $p^n$ elementos serían raíces de $x^{p^k}-x$, que tiene grado $p^k<p^n$. Eso contradice la **cantidad de raíces** de [[Polinomios sobre un cuerpo]]. Así, $F$ tiene orden $n$.
>>
>> Luego $\langle F \rangle$ ya tiene $n$ elementos, y como el grupo tiene a lo más $n$, $\mathrm{Aut}(\mathbb{F}_{p^n}/\mathbb{Z}_p)=\langle F \rangle \cong \mathbb{Z}_n$.

En particular, la extensión $\mathbb{F}_{p^n}/\mathbb{Z}_p$ tiene tantos automorfismos como su grado, que es lo que pide la definición de [[Extensiones de Galois]]. Su grupo de Galois es $\mathbb{Z}_n$, el grupo más sencillo posible de orden $n$.

En la figura de [[Polinomios irreducibles sobre cuerpos finitos]] se ve cómo actúa $F$ en $\mathbb{F}_{16}$: cada flecha es $a \mapsto a^2$. Los ciclos son las raíces de cada polinomio irreducible, y $F^4=\mathrm{id}$ porque todos los ciclos tienen largo $1$, $2$ o $4$.

## Los subcuerpos

En $\mathbb{F}_{16}$, los elementos que quedan fijos al aplicar $F$ dos veces, es decir, los que cumplen $a^4=a$, son los de los ciclos de largo $1$ o $2$: $0$, $1$, $\gamma^5$ y $\gamma^{10}$. Son cuatro elementos y forman un cuerpo, una copia de $\mathbb{F}_4$ dentro de $\mathbb{F}_{16}$. Esto es un caso del teorema siguiente.

>[!general] Subcuerpos de un cuerpo finito
>>[!teorema] Teorema
>> Para cada divisor positivo $d$ de $n$, $\mathbb{F}_{p^n}$ tiene exactamente un subcuerpo con $p^d$ elementos, que es
>>
>> $$
>> \{a \in \mathbb{F}_{p^n} \mid a^{p^d}=a\},
>> $$
>>
>> el conjunto de los elementos fijos por $F^d$. Además, $\mathbb{F}_{p^n}$ no tiene otros subcuerpos.
>
>>[!demostracion] Demostración
>> Sea $E_d=\{a \mid a^{p^d}=a\}$. Por **las raíces de x^q − x forman un subcuerpo**, de [[Existencia y unicidad de los cuerpos finitos]], $E_d$ es un subcuerpo.
>>
>> _$E_d$ tiene $p^d$ elementos._ Sea $N=p^n-1$, el orden del grupo cíclico $G=\mathbb{F}_{p^n} \setminus \{0\}$, y sea $k=p^d-1$. Como $d \mid n$, $p^n-1=(p^d)^{n/d}-1$ es divisible por $p^d-1$, por la factorización $y^m-1=(y-1)(y^{m-1}+\cdots+y+1)$ con $y=p^d$. Así, $k \mid N$. Por **subgrupos de un cíclico finito**, de [[Grupos cíclicos]], $G$ tiene un subgrupo $H$ con exactamente $k$ elementos, y por el **teorema de Lagrange** todo $a \in H$ cumple $a^k=1$. Como $x^k-1$ tiene a lo más $k$ raíces, $H$ es exactamente el conjunto de soluciones de $a^k=1$. Los elementos no nulos de $E_d$ son los $a \neq 0$ con $a^{p^d}=a$, es decir, con $a^k=1$. Luego $E_d \setminus \{0\}=H$ y $|E_d|=k+1=p^d$.
>>
>> _Es el único._ Si $E$ es un subcuerpo con $p^d$ elementos, todo $a \in E$ cumple $a^{p^d}=a$, por el primer ejercicio de [[Cuerpos finitos]]. Así, $E \subseteq E_d$, y como tienen la misma cantidad de elementos, $E=E_d$.
>>
>> _No hay otros._ Por el tercer ejercicio de [[Cuerpos finitos]], todo subcuerpo de $\mathbb{F}_{p^n}$ tiene $p^d$ elementos con $d \mid n$.

Así, los subcuerpos de $\mathbb{F}_{p^n}$ corresponden a los divisores de $n$, y $\mathbb{F}_{p^d} \subseteq \mathbb{F}_{p^e}$ dentro de $\mathbb{F}_{p^n}$ si y solo si $d \mid e$. Por ejemplo, $\mathbb{F}_{2^6}$ contiene a $\mathbb{F}_4$ y a $\mathbb{F}_8$, pero $\mathbb{F}_8$ no contiene a $\mathbb{F}_4$.

## La correspondencia de Galois

Los subgrupos de $\langle F \rangle \cong \mathbb{Z}_n$ también corresponden a los divisores de $n$: por **subgrupos de un cíclico finito**, para cada $d \mid n$ hay exactamente un subgrupo con $n/d$ elementos, que es $\langle F^d \rangle$. El teorema anterior dice que el subcuerpo $\mathbb{F}_{p^d}$ es justamente el conjunto de los elementos fijos por $\langle F^d \rangle$. Esta es la correspondencia del [[Teorema fundamental de Galois]]:

$$
\mathbb{F}_{p^d} \longleftrightarrow \langle F^d \rangle, \qquad [\mathbb{F}_{p^n}:\mathbb{F}_{p^d}]=\frac{n}{d}=|\langle F^d \rangle|.
$$

El grado sale de la **ley de la torre**: $n=[\mathbb{F}_{p^n}:\mathbb{F}_{p^d}]·d$. Como en las otras correspondencias de la sección, un cuerpo más grande corresponde a un subgrupo más chico.

![[galois-frobenius-12.svg|Dos diagramas lado a lado: a la izquierda los seis subcuerpos del cuerpo con p a la 12 elementos, uno por cada divisor de 12, y a la derecha los seis subgrupos generados por potencias de F, cada uno en la misma posición que su cuerpo|560]]

*A la izquierda, los subcuerpos de $\mathbb{F}_{p^{12}}$; a la derecha, los subgrupos de su grupo de Galois $\langle F \rangle \cong \mathbb{Z}_{12}$. Los dos diagramas tienen la forma del diagrama de los divisores de $12$.*

La parte de normalidad también se ve. Como $\mathbb{Z}_n$ es abeliano, todos sus subgrupos son normales, y en efecto cada $\mathbb{F}_{p^d}/\mathbb{Z}_p$ es de Galois, por el teorema de este artículo aplicado a $\mathbb{F}_{p^d}$. Su grupo es $\mathbb{Z}_d$, que es el cociente de $\mathbb{Z}_n$ por el subgrupo de $n/d$ elementos, y lo genera otra vez $a \mapsto a^p$: el Frobenius de $\mathbb{F}_{p^d}$ es la restricción del de $\mathbb{F}_{p^n}$.

## Ejercicios

>[!ejercicio] Ejercicio
> En $\mathbb{F}_8$, con $\alpha^3=\alpha+1$, calcula $F(\alpha)$, $F^2(\alpha)$ y $F^3(\alpha)$, y comprueba que $F^3(\alpha)=\alpha$.
>>[!demostracion]- Solución
>> $F(\alpha)=\alpha^2$. $F^2(\alpha)=\alpha^4=\alpha·\alpha^3=\alpha^2+\alpha$. $F^3(\alpha)=(\alpha^2+\alpha)^2=\alpha^4+\alpha^2=\alpha^2+\alpha+\alpha^2=\alpha$, usando el **homomorfismo de Frobenius** y que $2\alpha^2=0$. Así, $\alpha$, $\alpha^2$ y $\alpha^2+\alpha$ son las tres raíces de $x^3+x+1$.

>[!ejercicio] Ejercicio
> Dibuja el diagrama de los subcuerpos de $\mathbb{F}_{2^{30}}$ que contienen a $\mathbb{F}_{2^{5}}$. ¿Cuál es el grupo de Galois de $\mathbb{F}_{2^{30}}$ sobre $\mathbb{F}_{2^5}$?
>>[!demostracion]- Solución
>> Los subcuerpos de $\mathbb{F}_{2^{30}}$ que contienen a $\mathbb{F}_{2^5}$ son los $\mathbb{F}_{2^e}$ con $5 \mid e$ y $e \mid 30$, es decir, $e=5,10,15,30$. El diagrama es un rombo: $\mathbb{F}_{2^5}$ abajo, $\mathbb{F}_{2^{10}}$ y $\mathbb{F}_{2^{15}}$ en el medio, y $\mathbb{F}_{2^{30}}$ arriba. Por la correspondencia, el grupo es $\langle F^5 \rangle$, que tiene $30/5=6$ elementos y es cíclico, así que es $\mathbb{Z}_6$, generado por $a \mapsto a^{32}$.

>[!ejercicio] Ejercicio
> Demuestra que en un cuerpo finito de característica $p$ todo elemento tiene exactamente una raíz $p$-ésima.
>>[!demostracion]- Solución
>> Una raíz $p$-ésima de $b$ es un $a$ con $a^p=b$, es decir, con $F(a)=b$. Como $F$ es un automorfismo, es biyectivo, así que existe exactamente un tal $a$.
