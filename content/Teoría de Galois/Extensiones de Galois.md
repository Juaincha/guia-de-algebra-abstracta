---
description: "Las extensiones de Galois, que tienen tantos automorfismos como su grado, su caracterización como cuerpos de descomposición, el cuerpo fijo de un grupo de automorfismos con el teorema de Artin, y el grupo de Galois como grupo de permutaciones de las raíces."
---
En [[Homomorfismos hacia los complejos]] vimos que $|\mathrm{Aut}(L/K)| \leq [L:K]$. Las extensiones de Galois son las que tienen la mayor cantidad posible de simetrías, y son las que estudia el [[Teorema fundamental de Galois]]. Los cuerpos son subcuerpos de $\mathbb{C}$, y todas las extensiones son finitas.

## Definición

>[!definicion] Definición
> Una extensión finita $L/K$ es **de Galois** si $|\mathrm{Aut}(L/K)|=[L:K]$. En ese caso, $\mathrm{Aut}(L/K)$ se llama el **grupo de Galois** de $L/K$ y se escribe $\mathrm{Gal}(L/K)$. Si $L$ es el cuerpo de descomposición de $f$ sobre $K$, $\mathrm{Gal}(L/K)$ se llama también el grupo de Galois de $f$.

Por [[Automorfismos de cuerpos]], $\mathbb{Q}(\sqrt{2})/\mathbb{Q}$ y $\mathbb{C}/\mathbb{R}$ son de Galois, con grupo $\mathbb{Z}_2$, y $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ no lo es.

## Caracterización

>[!general] Caracterización de las extensiones de Galois
>>[!teorema] Teorema
>> Para una extensión finita $L/K$, son equivalentes:
>> 1. $L/K$ es de Galois.
>> 2. Todo $K$-homomorfismo de $L$ en $\mathbb{C}$ tiene imagen $L$.
>> 3. $L$ es el cuerpo de descomposición sobre $K$ de algún polinomio de $K[x]$.
>
>>[!demostracion] Demostración
>> - _$1 \Leftrightarrow 2$_: Por la **cantidad de homomorfismos**, hay exactamente $[L:K]$ $K$-homomorfismos de $L$ en $\mathbb{C}$, y los elementos de $\mathrm{Aut}(L/K)$ son los que tienen imagen $L$. Luego hay $[L:K]$ automorfismos si y solo si todos tienen imagen $L$.
>> - _$3 \Rightarrow 2$_: Sea $L=K(\alpha_1,\dots,\alpha_n)$ con los $\alpha_i$ las raíces de $f \in K[x]$, y sea $\varphi$ un $K$-homomorfismo. Como $f^\varphi=f$, porque $\varphi$ deja fijos los coeficientes, $\varphi(\alpha_i)$ es raíz de $f$, es decir, otro $\alpha_j$. Como $\varphi$ respeta las operaciones, la imagen de $L$ está contenida en $L$. Además, $\varphi$ es inyectivo y $K$-lineal, así que $\varphi(L)$ es un subespacio de $L$ de la misma dimensión $[L:K]$, y por lo tanto $\varphi(L)=L$.
>> - _$2 \Rightarrow 3$_: Por el [[Teorema del elemento primitivo]], $L=K(\gamma)$. Sea $m$ el polinomio mínimo de $\gamma$ sobre $K$. Por **extensiones a $K(\alpha)$**, cada raíz $\beta$ de $m$ es $\varphi(\gamma)$ para algún $K$-homomorfismo $\varphi$, y por la condición 2, $\beta \in L$. Luego $L$ contiene a todas las raíces de $m$ y está generado por una de ellas, así que $L$ es el cuerpo de descomposición de $m$.

Así, $\mathbb{Q}(\sqrt{2},\sqrt{3})$, $\mathbb{Q}(\sqrt[3]{2},\omega)$ y $\mathbb{Q}(\zeta)$, de [[Cuerpo de descomposición]], son extensiones de Galois de $\mathbb{Q}$, de grados $4$, $6$ y $p-1$. Una consecuencia que se usa mucho:

>[!general] Galois sobre un cuerpo intermedio
>>[!teorema] Teorema
>> Si $L/K$ es de Galois y $K \subseteq F \subseteq L$, entonces $L/F$ es de Galois.
>
>>[!demostracion] Demostración
>> Si $L$ es el cuerpo de descomposición de $f \in K[x]$ sobre $K$, también lo es sobre $F$: $f \in F[x]$, y $F(\alpha_1,\dots,\alpha_n)=L$ porque $K \subseteq F \subseteq L$. Por la caracterización, $L/F$ es de Galois.

Hay que tener cuidado con lo que el teorema **no** dice. Primero, la parte de abajo, $F/K$, no tiene por qué ser de Galois: en $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt[3]{2}) \subseteq \mathbb{Q}(\sqrt[3]{2},\omega)$, la extensión de arriba es de Galois y la de abajo no. Segundo, ser de Galois no pasa de un piso al siguiente. En la torre
$$
\mathbb{Q} \subseteq \mathbb{Q}(\sqrt{2}) \subseteq \mathbb{Q}(\sqrt[4]{2}),
$$
cada paso tiene grado $2$, y por el primer ejercicio de este artículo, cada uno es de Galois. Pero $\mathbb{Q}(\sqrt[4]{2})/\mathbb{Q}$ no lo es: el $\mathbb{Q}$-homomorfismo que manda $\sqrt[4]{2}$ en $i\sqrt[4]{2}$, que existe por **extensiones a $K(\alpha)$** porque $i\sqrt[4]{2}$ es raíz del polinomio mínimo $x^4-2$, tiene una imagen que contiene a un número no real, así que no es $\mathbb{Q}(\sqrt[4]{2}) \subseteq \mathbb{R}$, y falla la condición 2 de la caracterización.

![[galois-raices-x4-menos-2.svg|A la izquierda, la torre Q, Q de raíz de 2 y Q de raíz cuarta de 2, con cada paso marcado con un 2 y el total marcado con un 4; a la derecha, el plano complejo con las cuatro raíces de x a la cuarta menos 2: raíz cuarta de 2 y su opuesto sobre el eje real resaltado, en verde, e i por raíz cuarta de 2 y su opuesto sobre el eje imaginario, como círculos grises vacíos; una flecha naranja marcada phi va de la raíz cuarta de 2 a i por raíz cuarta de 2|620]]

*Cada piso de la torre tiene grado $2$ y es de Galois, pero el total no lo es. El cuerpo $\mathbb{Q}(\sqrt[4]{2})$ vive en el eje real, en azul, y contiene solo dos de las cuatro raíces de $x^4-2$, las verdes. El homomorfismo $\varphi$, en naranjo, manda $\sqrt[4]{2}$ a la raíz gris $i\sqrt[4]{2}$, fuera del cuerpo.*

## Cuerpos fijos

>[!definicion] Definición
> Sea $H$ un grupo de automorfismos de $L$. Su **cuerpo fijo** es $L^H=\{a \in L \mid \sigma(a)=a \text{ para todo } \sigma \in H\}$.

$L^H$ es un subcuerpo de $L$, por el **criterio del subcuerpo**: contiene a $1$, y si $\sigma(a)=a$ y $\sigma(b)=b$, entonces $\sigma(a-b)=a-b$ y $\sigma(ab^{-1})=ab^{-1}$. Por ejemplo, el cuerpo fijo de la conjugación compleja es $\mathbb{R}$.

La demostración del teorema que sigue usa un truco que conviene ver antes en un caso chico. Sea $H=\{\mathrm{id},\sigma\}$ con $\sigma$ la conjugación de $\mathbb{Q}(\sqrt{2})$, y tomemos $\gamma=1+\sqrt{2}$. Sus imágenes por $H$ son $1+\sqrt{2}$ y $1-\sqrt{2}$, y el polinomio que las tiene como raíces es

$$
\big(x-(1+\sqrt{2})\big)\big(x-(1-\sqrt{2})\big)=x^2-2x-1.
$$

Aunque los factores tienen $\sqrt{2}$, los coeficientes del producto son racionales. La razón es que $\sigma$ intercambia los dos factores, así que deja igual el producto, y sus coeficientes quedan fijos. Multiplicar $x-\tau(\gamma)$ sobre todas las imágenes de $\gamma$ siempre produce un polinomio con coeficientes en el cuerpo fijo.

>[!general] Teorema de Artin
>>[!teorema] Teorema
>> Sea $L/\mathbb{Q}$ finita y sea $H$ un subgrupo de $\mathrm{Aut}(L)$. Luego $[L:L^H]=|H|$, y $\mathrm{Aut}(L/L^H)=H$. En particular, $L/L^H$ es de Galois con grupo $H$.
>
>>[!demostracion] Demostración
>> Sea $F=L^H$. Como $L/\mathbb{Q}$ es finita, también lo es $L/F$, y por el [[Teorema del elemento primitivo]], $L=F(\gamma)$. Sean $\gamma_1,\dots,\gamma_r$ los elementos distintos de $\{\sigma(\gamma) \mid \sigma \in H\}$, con $r \leq |H|$, y sea $p=(x-\gamma_1)\cdots(x-\gamma_r)$. Cada $\tau \in H$ permuta los $\gamma_j$, porque $\tau(\sigma(\gamma))=(\tau\sigma)(\gamma)$ y $\tau$ es inyectivo, así que $p^\tau=p$, es decir, los coeficientes de $p$ quedan fijos por todo $\tau \in H$ y están en $F$. Como $\gamma$ es raíz de $p \in F[x]$, su grado sobre $F$ es a lo más $r$, así que $[L:F]=[F(\gamma):F] \leq r \leq |H|$.
>>
>> Por otro lado, todo elemento de $H$ deja fijo a $F$ por definición, así que $H \subseteq \mathrm{Aut}(L/F)$, y por **el grupo de automorfismos está acotado por el grado**, $|H| \leq |\mathrm{Aut}(L/F)| \leq [L:F]$. Juntando, $|H|=|\mathrm{Aut}(L/F)|=[L:F]$, y como $H \subseteq \mathrm{Aut}(L/F)$ con el mismo tamaño, son iguales.

>[!general] El cuerpo fijo del grupo de Galois
>>[!teorema] Teorema
>> Si $L/K$ es de Galois, entonces $L^{\mathrm{Gal}(L/K)}=K$.
>
>>[!demostracion] Demostración
>> Sea $G=\mathrm{Gal}(L/K)$ y $F=L^G$. Como todo elemento de $G$ deja fijo a $K$, $K \subseteq F$. Por el **teorema de Artin**, $[L:F]=|G|=[L:K]$, y por la [[Ley de la torre]], $[F:K]=1$, así que $F=K$.

En palabras: en una extensión de Galois, los únicos elementos que ninguna simetría mueve son los del cuerpo de abajo.

## El grupo de Galois permuta las raíces

Sea $L$ el cuerpo de descomposición de $f \in K[x]$, con raíces distintas $\alpha_1,\dots,\alpha_n$. Por **un automorfismo manda raíces en raíces**, cada $\sigma \in \mathrm{Gal}(L/K)$ permuta las raíces, y como $L=K(\alpha_1,\dots,\alpha_n)$, $\sigma$ queda determinado por esa permutación. Así, $\mathrm{Gal}(L/K)$ actúa sobre las raíces, como en [[Acciones de grupo y teorema órbita-estabilizador]], y es isomorfo a un subgrupo de $S_n$, el [[Grupo simétrico]]. Por ejemplo, el grupo de Galois de $x^3-2$ es un subgrupo de $S_3$ de orden $6$, es decir, es todo $S_3$, como se ve con detalle en [[El grupo de Galois de x³-2]].

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que toda extensión $L/K$ de grado $2$ es de Galois.
>>[!demostracion]- Solución
>> Sea $\alpha \in L \setminus K$. Como $[L:K]=2$, $L=K(\alpha)$ y el polinomio mínimo de $\alpha$ es $x^2+bx+c$ con $b,c \in K$. La otra raíz es $-b-\alpha$, porque la suma de las raíces es $-b$, y está en $L$. Luego $L$ contiene a las dos raíces y es el cuerpo de descomposición de $x^2+bx+c$, así que es de Galois.

>[!ejercicio] Ejercicio
> Sea $H=\{\mathrm{id},\sigma\}$, donde $\sigma$ es el automorfismo de $\mathbb{Q}(\sqrt{2},\sqrt{3})$ que cambia el signo de $\sqrt{2}$ y deja fijo $\sqrt{3}$. Calcula el cuerpo fijo.
>>[!demostracion]- Solución
>> Un elemento $a+b\sqrt{2}+c\sqrt{3}+d\sqrt{6}$ va a dar a $a-b\sqrt{2}+c\sqrt{3}-d\sqrt{6}$, así que queda fijo si y solo si $b=d=0$. Luego el cuerpo fijo es $\mathbb{Q}(\sqrt{3})$, que tiene grado $2=\frac{4}{|H|}$ sobre $\mathbb{Q}$, como predice el **teorema de Artin**: $[L:L^H]=|H|=2$.

>[!ejercicio] Ejercicio
> Demuestra que el grupo de Galois de $x^p-1$ sobre $\mathbb{Q}$, con $p$ primo, es isomorfo al grupo de unidades de $\mathbb{Z}_p$.
>>[!demostracion]- Solución
>> Sea $\zeta=e^{2\pi i/p}$ y $G=\mathrm{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$. Cada $\sigma \in G$ manda $\zeta$ en otra raíz del polinomio mínimo $1+x+\cdots+x^{p-1}$, es decir, en $\zeta^{a}$ con $a \in \{1,\dots,p-1\}$. Sea $\psi(\sigma)=[a] \in \mathbb{Z}_p \setminus \{[0]\}$. Es un homomorfismo: si $\sigma(\zeta)=\zeta^a$ y $\tau(\zeta)=\zeta^b$, entonces $\sigma\tau(\zeta)=\sigma(\zeta^b)=\zeta^{ab}$. Es inyectivo, porque $\sigma$ queda determinado por $\sigma(\zeta)$. Como $|G|=[\mathbb{Q}(\zeta):\mathbb{Q}]=p-1$, también es sobreyectivo. Por lo tanto $G \cong \mathbb{Z}_p \setminus \{[0]\}$, que es un grupo cíclico de orden $p-1$, por [[Cuerpos finitos]].
