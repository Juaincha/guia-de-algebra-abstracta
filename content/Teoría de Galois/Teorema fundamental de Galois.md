---
description: "El teorema fundamental de la teoría de Galois, que pone en correspondencia los cuerpos intermedios de una extensión de Galois con los subgrupos de su grupo de Galois, con su demostración y el ejemplo de Q(√2, √3), cuyo grupo es el de Klein."
---
Este es el teorema que da nombre a la sección. Dice que, en una extensión de Galois, los cuerpos intermedios y los subgrupos del grupo de Galois son lo mismo visto desde dos lados: cada cuerpo intermedio corresponde a un subgrupo, y al revés. Así, una pregunta sobre cuerpos, que son infinitos, se convierte en una pregunta sobre un grupo finito. Los cuerpos son subcuerpos de $\mathbb{C}$.

La idea se entiende con una pregunta: ¿cuántas simetrías de $L$ dejan fijo a un cuerpo intermedio $F$? Si $F=K$, son todas, el grupo $G$ completo. Si $F=L$, solo la identidad. Entre medio, mientras más grande es $F$, más cosas hay que dejar quietas y menos simetrías sobreviven. Así, a cada cuerpo intermedio le toca un subgrupo, el de las simetrías que lo dejan fijo, y el orden se da vuelta: cuerpos grandes, grupos chicos. El teorema dice que esta asignación no pierde información.

## El enunciado

>[!general] Teorema fundamental de Galois
>>[!teorema] Teorema
>> Sea $L/K$ una extensión de Galois con grupo $G=\mathrm{Gal}(L/K)$. Las funciones
>>
>> $$
>> F \longmapsto \mathrm{Gal}(L/F), \qquad H \longmapsto L^H
>> $$
>>
>> entre los cuerpos intermedios $K \subseteq F \subseteq L$ y los subgrupos $H \leq G$ son biyecciones, cada una inversa de la otra, y cumplen:
>> 1. **Invierten las inclusiones:** $F_1 \subseteq F_2$ si y solo si $\mathrm{Gal}(L/F_2) \leq \mathrm{Gal}(L/F_1)$.
>> 2. **Grados e índices:** $[L:F]=|\mathrm{Gal}(L/F)|$ y $[F:K]=[G:\mathrm{Gal}(L/F)]$.
>> 3. **Normalidad:** $F/K$ es de Galois si y solo si $\mathrm{Gal}(L/F)$ es normal en $G$, y en ese caso $\mathrm{Gal}(F/K) \cong G/\mathrm{Gal}(L/F)$.
>
>>[!demostracion] Demostración
>> _Biyección._ Sea $F$ un cuerpo intermedio. Por **Galois sobre un cuerpo intermedio**, $L/F$ es de Galois, y por **el cuerpo fijo del grupo de Galois**, $L^{\mathrm{Gal}(L/F)}=F$. Recíprocamente, si $H \leq G$, por el **teorema de Artin**, $\mathrm{Gal}(L/L^H)=H$. Luego las dos funciones son inversas una de la otra.
>>
>> _Inclusiones._ Si $F_1 \subseteq F_2$, todo automorfismo que deja fijo a $F_2$ deja fijo a $F_1$, así que $\mathrm{Gal}(L/F_2) \leq \mathrm{Gal}(L/F_1)$. Si $H_2 \leq H_1$, todo elemento fijo por $H_1$ es fijo por $H_2$, así que $L^{H_1} \subseteq L^{H_2}$. Aplicando esto a $H_i=\mathrm{Gal}(L/F_i)$ y usando la biyección se obtiene la equivalencia.
>>
>> _Grados._ Como $L/F$ es de Galois, $[L:F]=|\mathrm{Gal}(L/F)|$. Por la **ley de la torre** y el **teorema de Lagrange**, $[F:K]=\frac{[L:K]}{[L:F]}=\frac{|G|}{|\mathrm{Gal}(L/F)|}=[G:\mathrm{Gal}(L/F)]$.
>>
>> _Normalidad._ Sea $H=\mathrm{Gal}(L/F)$. Para $\sigma \in G$, el cuerpo $\sigma(F)$ es intermedio y $\mathrm{Gal}(L/\sigma(F))=\sigma H\sigma^{-1}$: si $\tau \in H$ y $a \in F$, entonces $\sigma\tau\sigma^{-1}(\sigma(a))=\sigma(\tau(a))=\sigma(a)$, así que $\sigma H\sigma^{-1} \subseteq \mathrm{Gal}(L/\sigma(F))$. Los dos tienen la misma cantidad de elementos. Por un lado, $|\sigma H\sigma^{-1}|=|H|=[L:F]$. Por otro, $|\mathrm{Gal}(L/\sigma(F))|=[L:\sigma(F)]$, porque $L/\sigma(F)$ es de Galois, y $[L:\sigma(F)]=[L:F]$: si $v_1,\dots,v_r$ es una base de $L$ sobre $F$, entonces $\sigma(v_1),\dots,\sigma(v_r)$ es una base de $\sigma(L)=L$ sobre $\sigma(F)$, porque $\sigma$ es biyectivo y $\sigma\left(\sum a_iv_i\right)=\sum \sigma(a_i)\sigma(v_i)$. Luego $\sigma H\sigma^{-1}=\mathrm{Gal}(L/\sigma(F))$. Por la biyección, $\sigma(F)=F$ si y solo si $\sigma H\sigma^{-1}=H$.
>>
>> Ahora, todo $K$-homomorfismo $\varphi: F \to \mathbb{C}$ es la restricción de algún $\sigma \in G$: por la **cantidad de homomorfismos**, $\varphi$ se extiende a $L$, y esa extensión es un $K$-homomorfismo de $L$, que tiene imagen $L$ porque $L/K$ es de Galois, así que está en $G$. Por la **caracterización de las extensiones de Galois**, $F/K$ es de Galois si y solo si todo $\varphi$ tiene imagen $F$, si y solo si $\sigma(F)=F$ para todo $\sigma \in G$, si y solo si $\sigma H\sigma^{-1}=H$ para todo $\sigma$, es decir, si y solo si $H$ es normal, por el **criterio de normalidad** de [[Subgrupos normales y grupos cociente]].
>>
>> En ese caso, la restricción $\rho: G \to \mathrm{Gal}(F/K)$, $\rho(\sigma)=\sigma|_F$, está bien definida porque $\sigma(F)=F$, es un homomorfismo, es sobreyectiva por lo recién visto, y su núcleo son los $\sigma$ que dejan fijo a $F$, es decir, $H$. Por el [[Primer teorema de isomorfía]], $G/H \cong \mathrm{Gal}(F/K)$.

La tercera parte es la más sorprendente, porque relaciona dos ideas que parecen no tener nada que ver: que un cuerpo intermedio sea de Galois y que un subgrupo sea normal. El puente es que $F/K$ es de Galois cuando ninguna simetría de $L$ saca a $F$ de su lugar, y mover $F$ con $\sigma$ corresponde a conjugar su subgrupo por $\sigma$. En [[El grupo de Galois de x³-2]] se ve un caso donde falla: $\mathbb{Q}(\sqrt[3]{2})$ no es de Galois, y su subgrupo no es normal en $S_3$.

## El ejemplo de Q(√2, √3)

Sea $L=\mathbb{Q}(\sqrt{2},\sqrt{3})$, de grado $4$ y de Galois sobre $\mathbb{Q}$, por ser el cuerpo de descomposición de $(x^2-2)(x^2-3)$. Su grupo de Galois tiene $4$ elementos, que por un ejercicio de [[Automorfismos de cuerpos]] solo pueden ser las cuatro combinaciones de signos:

| | $\sqrt{2}$ | $\sqrt{3}$ | $\sqrt{6}$ |
| --- | :---: | :---: | :---: |
| $\mathrm{id}$ | $\sqrt{2}$ | $\sqrt{3}$ | $\sqrt{6}$ |
| $\sigma$ | $-\sqrt{2}$ | $\sqrt{3}$ | $-\sqrt{6}$ |
| $\tau$ | $\sqrt{2}$ | $-\sqrt{3}$ | $-\sqrt{6}$ |
| $\sigma\tau$ | $-\sqrt{2}$ | $-\sqrt{3}$ | $\sqrt{6}$ |

Cada elemento distinto de la identidad tiene orden $2$, así que $G$ es el grupo de Klein $V \cong \mathbb{Z}_2 \times \mathbb{Z}_2$ de [[Producto directo de grupos]]. Sus subgrupos son $\{\mathrm{id}\}$, los tres de orden $2$ y $G$. Por el teorema, hay exactamente cinco cuerpos intermedios, y se leen de la tabla: $\sigma$ deja fijo a $\sqrt{3}$, así que $L^{\langle\sigma\rangle}=\mathbb{Q}(\sqrt{3})$, que tiene grado $[G:\langle\sigma\rangle]=2$; del mismo modo $L^{\langle\tau\rangle}=\mathbb{Q}(\sqrt{2})$ y $L^{\langle\sigma\tau\rangle}=\mathbb{Q}(\sqrt{6})$.

![[galois-correspondencia-klein.svg|Dos diagramas lado a lado: a la izquierda los cinco cuerpos entre Q y Q de raíz de 2 y raíz de 3, y a la derecha los cinco subgrupos del grupo de Klein, dibujados al revés, de modo que cada cuerpo queda en la misma posición que su subgrupo|660]]

*La correspondencia de Galois para $\mathbb{Q}(\sqrt{2},\sqrt{3})$, con los cuerpos a la izquierda y los subgrupos a la derecha: cada cuerpo está en la misma posición que su subgrupo. El diagrama de subgrupos está dado vuelta, con $\{\mathrm{id}\}$ arriba, porque la correspondencia invierte las inclusiones: el cuerpo más grande corresponde al subgrupo más pequeño.*

Como $G$ es abeliano, todos sus subgrupos son normales, y por el teorema, los tres cuerpos intermedios de grado $2$ son de Galois sobre $\mathbb{Q}$, cosa que también sale de que toda extensión de grado $2$ lo es.

## Cómo se calcula un cuerpo fijo

En el ejemplo, los cuerpos fijos se leyeron de la tabla, y en general se hace igual. Para encontrar $L^H$ basta encontrar un elemento $a \in L$ que todos los elementos de $H$ dejen fijo y que tenga el grado correcto:

>[!general] Reconocer un cuerpo fijo
>>[!teorema] Teorema
>> Sean $L/K$ de Galois con grupo $G$, $H \leq G$, y $a \in L$ fijo por todo elemento de $H$. Si $[K(a):K]=[G:H]$, entonces $L^H=K(a)$.
>
>>[!demostracion] Demostración
>> Como $a \in L^H$ y $L^H$ es un cuerpo que contiene a $K$, se tiene $K(a) \subseteq L^H$. Por la parte de grados del teorema, con $F=L^H$ y $\mathrm{Gal}(L/L^H)=H$, se tiene $[L^H:K]=[G:H]=[K(a):K]$. Por la **ley de la torre**, $[L^H:K(a)]=1$, y por **grado uno**, de [[Extensiones y grado]], $L^H=K(a)$.

Por ejemplo, $\sqrt{6}$ queda fijo por $\sigma\tau$, porque $\sigma\tau(\sqrt{6})=\sigma\tau(\sqrt{2})\,\sigma\tau(\sqrt{3})=(-\sqrt{2})(-\sqrt{3})=\sqrt{6}$, y $[\mathbb{Q}(\sqrt{6}):\mathbb{Q}]=2=[G:\langle\sigma\tau\rangle]$, así que $L^{\langle\sigma\tau\rangle}=\mathbb{Q}(\sqrt{6})$. La única dificultad es adivinar un buen $a$. Una receta que suele funcionar es sumar las imágenes de un elemento por los elementos de $H$: si $b \in L$, entonces $a=\sum_{\rho \in H}\rho(b)$ queda fijo por $H$, porque aplicar un $\rho' \in H$ solo cambia el orden de los sumandos. Con $H=\langle\sigma\tau\rangle$ y $b=\sqrt{2}+\sqrt{6}$, por ejemplo, sale $a=(\sqrt{2}+\sqrt{6})+(-\sqrt{2}+\sqrt{6})=2\sqrt{6}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Q}(\sqrt{2},\sqrt{3})$ no tiene más cuerpos intermedios que los cinco del diagrama. En particular, $\mathbb{Q}(\sqrt{2}+\sqrt{3})$ debe ser uno de ellos: ¿cuál?
>>[!demostracion]- Solución
>> Por el teorema, los cuerpos intermedios están en biyección con los subgrupos del grupo de Klein, que son cinco. Como $\sqrt{2}+\sqrt{3}$ solo queda fijo por la identidad, porque los otros tres automorfismos lo mandan en $-\sqrt{2}+\sqrt{3}$, $\sqrt{2}-\sqrt{3}$ y $-\sqrt{2}-\sqrt{3}$, se tiene $\mathrm{Gal}(L/\mathbb{Q}(\sqrt{2}+\sqrt{3}))=\{\mathrm{id}\}$, y por la biyección, $\mathbb{Q}(\sqrt{2}+\sqrt{3})=L$, el de arriba.

>[!ejercicio] Ejercicio
> Sea $L/K$ de Galois con grupo $G$ cíclico de orden $n$. Demuestra que para cada divisor $d$ de $n$ hay exactamente un cuerpo intermedio $F$ con $[F:K]=d$.
>>[!demostracion]- Solución
>> Por el teorema, los cuerpos intermedios con $[F:K]=d$ corresponden a los subgrupos de índice $d$, es decir, de orden $\frac{n}{d}$. Por **subgrupos de un cíclico finito**, de [[Grupos cíclicos]], hay exactamente uno de cada orden que divide a $n$.

>[!ejercicio] Ejercicio
> Con $\zeta=e^{2\pi i/5}$, el grupo $\mathrm{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$ es cíclico de orden $4$, por un ejercicio de [[Extensiones de Galois]]. Encuentra el único cuerpo intermedio de grado $2$.
>>[!demostracion]- Solución
>> El automorfismo $\sigma(\zeta)=\zeta^4=\overline{\zeta}$ tiene orden $2$, así que el subgrupo de orden $2$ es $\{\mathrm{id},\sigma\}$, y su cuerpo fijo tiene grado $2$. El número $\eta=\zeta+\zeta^4=2\cos 72°$ queda fijo por $\sigma$, y no es racional. Como $\zeta+\zeta^2+\zeta^3+\zeta^4=-1$, se tiene $\eta^2=\zeta^2+2+\zeta^3$, así que $\eta^2+\eta=(\zeta+\zeta^2+\zeta^3+\zeta^4)+2=1$, es decir, $\eta=\frac{-1+\sqrt{5}}{2}$. El cuerpo intermedio es $\mathbb{Q}(\sqrt{5})$.
