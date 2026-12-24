---
description: Qué es una relación de equivalencia (reflexiva, simétrica y transitiva), con la igualdad, la semejanza de triángulos y la congruencia módulo n como ejemplos.
---
Muchas veces dos objetos distintos "dan lo mismo" para lo que nos interesa. Dos fracciones como $\frac{1}{2}$ y $\frac{2}{4}$ se escriben distinto pero valen lo mismo; dos horas que se diferencian en $24$ horas marcan lo mismo en el reloj; dos triángulos de distinto tamaño pero con los mismos ángulos tienen la misma forma. Una relación de equivalencia es la manera precisa de decir "dan lo mismo", y pide justamente las tres propiedades que esperamos de esa frase: todo da lo mismo que sí mismo, si $a$ da lo mismo que $b$ entonces $b$ da lo mismo que $a$, y si $a$ da lo mismo que $b$ y $b$ que $c$, entonces $a$ da lo mismo que $c$. En este artículo vemos la definición, ejemplos y no-ejemplos. En la guía aparecen en todas partes: los enteros módulo $n$, las clases laterales de un subgrupo y los grupos cociente se construyen agrupando elementos que son equivalentes.

## Definición

>[!definicion] Relación de equivalencia
>Una relación de equivalencia en un conjunto no vacío $A$ es una relación binaria $\sim$ que satisface:
>1. Para todo $a \in A$, $a \sim a$. Esta propiedad se conoce como **reflexividad**.
>2. Para todo $a,b \in A$, $a \sim b \implies b \sim a$. Esta propiedad se conoce como **simetría**.
>3. Para todo $a,b,c \in A$, $(a \sim b$ y $b \sim c) \implies a \sim c$. Esta propiedad se conoce como **transitividad**.

![[relaciones-de-equivalencia-transitividad.svg|Tres puntos a, b y c en triángulo: a está unido con b, b con c, y una línea punteada une a con c|360]]

*Transitividad: si $a \sim b$ y $b \sim c$, entonces también $a \sim c$ (línea punteada).*

## Ejemplos

La relación de equivalencia permite decir que dos cosas son equivalentes en ciertos contextos. La más evidente es la igualdad, ya que si $x=2$ entonces $x$ equivale a 2. Otro ejemplo es la semejanza de triángulos:

![[relaciones-de-equivalencia-triangulos-semejantes.svg|Tres triángulos de distinto tamaño y orientación que tienen los mismos ángulos, marcados con arcos de colores, y un cuarto con ángulos distintos|600]]

*Tres triángulos semejantes y uno que **no** lo es. Los arcos del mismo color marcan ángulos iguales.*

Pese a que los tres primeros triángulos son diferentes, ya sea por orientación o tamaño, tienen los mismos ángulos. Por lo tanto, son semejantes. El cuarto, en cambio, no lo es. En este caso, preguntar $X \sim \triangle ABC$ para un triángulo $\triangle ABC$ dado tiene infinitas respuestas para $X$, y todos ellos son equivalentes a $\triangle ABC$. Un último ejemplo tiene que ver con aritmética modular: si $x \equiv 2 \pmod{3}$ entonces $x$ puede ser $\dots, -4, -1, 2, 5, 8, 11, \dots$. Las tres son relaciones de equivalencia, ¡y lo demostramos a continuación!

![[relaciones-de-equivalencia-modulo-3.svg|Una recta numérica en la que se destacan menos 4, menos 1, 2, 5, 8 y 11, cada uno a un salto de 3 del anterior|640]]

*Los enteros $x$ con $x \equiv 2 \pmod{3}$ están separados por saltos de $3$.*

## Relaciones que no son de equivalencia

Para entender una definición ayuda ver qué pasa cuando falla cada una de sus condiciones. En $\mathbb{Z}$:
- **"$a \leq b$"** es reflexiva y transitiva, pero no simétrica: $1 \leq 2$ y no $2 \leq 1$. Las relaciones así son las [[Relaciones de orden]].
- **"$|a-b| \leq 1$"**, es decir, "están a distancia a lo más $1$", es reflexiva y simétrica, pero no transitiva: $0$ está cerca de $1$ y $1$ está cerca de $2$, pero $0$ no está cerca de $2$. Las relaciones así son las [[Relaciones de tolerancia]].
- **"$a<b$"** no es reflexiva, porque ningún número es menor que sí mismo.
- **"$ab>0$"**, es decir, "$a$ y $b$ son distintos de $0$ y tienen el mismo signo", es simétrica, porque $ab=ba$, y transitiva: si $ab>0$ y $bc>0$, entonces $a$ y $c$ tienen los dos el signo de $b$, así que $ac>0$. Pero no es reflexiva, porque $0·0=0$ no es mayor que $0$.

El último ejemplo desarma un error frecuente. Parece que la reflexividad se deduce de las otras dos: "si $a \sim b$, por simetría $b \sim a$, y por transitividad $a \sim a$". El argumento es correcto, pero solo sirve para los $a$ que están relacionados con **algún** $b$. En el ejemplo, el $0$ no está relacionado con nadie, y por eso el argumento no se puede empezar. La reflexividad es una condición aparte, y hay que verificarla.

Las tres condiciones juntas son las que permiten agrupar los elementos en bloques que no se mezclan, como se ve en [[Particiones]].

## Demostración de los ejemplos

>[!general] Igualdad $=$
>
>>[!teorema] Teorema
>>La igualdad $=$ en $\mathbb{R}$ es una relación de equivalencia.
>
>>[!demostracion] Demostración
>>Sean $a,b,c \in \mathbb{R}$. Por las propiedades definitorias de la igualdad, obtenemos directamente $a= a$, $a=b \implies b=a$, y $(a=b$ y $b=c) \implies a=c$. No se puede trabajar mucho más.


>[!general] Semejanza de triángulos $\sim$
>
>>[!teorema] Teorema
>>La semejanza de triángulos $\sim$ en el conjunto de triángulos en el plano es una relación de equivalencia.
>
>>[!demostracion] Demostración
>>Definamos la semejanza de triángulos como $\triangle ABC \sim \triangle A'B'C' \Longleftrightarrow \alpha = \alpha', \beta = \beta', \gamma = \gamma'$ como se muestra en la imagen.
>>
>>![[relaciones-de-equivalencia-angulos-correspondientes.svg|Dos triángulos semejantes de distinto tamaño, ABC y A'B'C', con cada par de ángulos correspondientes marcado del mismo color|520]]
>>
>>*Ángulos correspondientes de $\triangle ABC$ y $\triangle A'B'C'$.*
>>
>>1. Sea $\triangle ABC$ triángulo en el plano. Sea $\alpha$ el ángulo en $A$, $\beta$ el ángulo en $B$ y $\gamma$ el ángulo en $C$. Por **reflexividad** de la igualdad, $\alpha = \alpha, \beta = \beta, \gamma = \gamma$. Luego, por definición de la relación, $\triangle ABC \sim \triangle ABC$.
>>
>>2. Sean $\triangle ABC$, $\triangle DEF$ triángulos en el plano. Sean $\alpha, \beta, \gamma$ los ángulos en $A, B, C$ y $\delta, \varepsilon, \eta$ los ángulos en $D, E, F$, respectivamente. Supongamos que $\triangle ABC \sim \triangle DEF$. Luego por definición: $\alpha = \delta, \beta = \varepsilon, \gamma = \eta$. Por **simetría** de la igualdad, lo cual se justifica porque la igualdad es una relación de equivalencia, tenemos: $\delta =\alpha, \varepsilon=\beta, \eta=\gamma$. Por último, nuevamente por definición obtenemos $\triangle DEF \sim \triangle ABC$. Luego $\triangle ABC \sim \triangle DEF \implies \triangle DEF \sim \triangle ABC$.
>>
>>3. Sean $\triangle ABC$, $\triangle DEF$, $\triangle GHI$ triángulos en el plano. Sean $\alpha, \beta, \gamma$ los ángulos en $A, B, C$; $\delta, \varepsilon, \eta$ los ángulos en $D, E, F$; y $\theta, \lambda, \iota$ los ángulos en $G, H, I$, respectivamente. Supongamos que $\triangle ABC \sim \triangle DEF$ y $\triangle DEF \sim \triangle GHI$. Luego por definición: $\alpha = \delta, \beta = \varepsilon, \gamma = \eta$, $\delta =\theta, \varepsilon=\lambda, \eta=\iota$. Por **transitividad** de la igualdad, lo cual se justifica porque la igualdad es una relación de equivalencia, tenemos: $(\alpha = \delta, \delta =\theta) \implies \alpha=\theta$, $(\beta = \varepsilon, \varepsilon=\lambda) \implies \beta=\lambda$, $(\gamma = \eta, \eta=\iota) \implies \gamma=\iota$. Luego tenemos $\alpha=\theta, \beta=\lambda$ y $\gamma=\iota$. Por definición, $\triangle ABC \sim \triangle GHI$. Luego ($\triangle ABC \sim \triangle DEF$, $\triangle DEF \sim \triangle GHI$)$\implies \triangle ABC \sim \triangle GHI$.
>>
>>Reunidas las tres condiciones, la semejanza de triángulos en el plano es una relación de equivalencia.

>[!general] Congruencia módulo $n$ $\equiv \pmod{n}$
>
>>[!teorema] Teorema
>>La congruencia módulo $n$, $\equiv \pmod{n}$, en $\mathbb{Z}$ es una relación de equivalencia.
>
>>[!demostracion] Demostración
>>Sea $n \in \mathbb{Z}$ fijo. Definimos $a \equiv b \pmod{n} \iff$ existe $k \in \mathbb{Z}$ tal que $b-a=kn$. Luego:
>>1. Sea $a\in \mathbb{Z}$. Como $a-a=0=0 \cdot n$ y $0 \in \mathbb{Z}$, por definición $a \equiv a \pmod{n}$.
>>
>>2. Sean $a,b\in \mathbb{Z}$. Supongamos que $a \equiv b \pmod{n}$. Luego existe un $k \in \mathbb{Z}$ tal que $b-a=kn$. Sea $c=-k$. Como $k \in \mathbb{Z}$, $c \in \mathbb{Z}$. Sustituyendo $k=-c$ en $b-a=kn$, obtenemos $b-a=-cn$. Multiplicando por $-1$ a ambos lados se obtiene $a-b=cn$, con $c \in \mathbb{Z}$. Por definición, $b \equiv a \pmod{n}$. Luego $a \equiv b \pmod{n} \implies b \equiv a \pmod{n}$.
>>
>>3. Sean $a,b,c\in \mathbb{Z}$. Supongamos que $a \equiv b \pmod{n}$ y $b \equiv c \pmod{n}$. Por definición, existen $p,q \in \mathbb{Z}$ tales que $b-a=pn$ y $c-b=qn$. Despejando $b$ en la primera ecuación, obtenemos $b=a+pn$. Sustituyendo en la segunda ecuación, obtenemos $c-a-pn=qn$. Sumando a ambos lados $pn$ y factorizando por $n$, obtenemos $c-a=(p+q)n$. Sea $k=p+q$. Como $p,q \in \mathbb{Z}$, $k \in \mathbb{Z}$. Sustituyendo, obtenemos $c-a=kn$. Luego por definición $a \equiv c \pmod{n}$. Es decir, ($a \equiv b \pmod{n}, b \equiv c \pmod{n}$) $\implies a \equiv c \pmod{n}$.
>>
>>Reunidas las tres condiciones, la congruencia módulo $n$ es una relación de equivalencia.

## Ejercicios

Hay muchas otras relaciones de equivalencia. ¡Aquí te dejamos algunas para que las demuestres por tu cuenta!

>[!ejercicio] Ejercicio
>Demostrar que la paridad es una relación de equivalencia. Es decir, si para todo $a,b \in \mathbb{Z}$ definimos $a \sim b \iff$ ($a$ es par y $b$ es par) o ($a$ es impar y $b$ es impar), entonces $\sim$ es una relación de equivalencia.
>>[!demostracion]- Solución
>> Sean $a,b,c \in \mathbb{Z}$. Todo entero es par o impar, pero no ambas cosas.
>> 1. Si $a$ es par, "$a$ es par y $a$ es par" es verdadera; si es impar, lo es "$a$ es impar y $a$ es impar". En los dos casos $a \sim a$.
>> 2. Si $a \sim b$, entonces ($a$ y $b$ son pares) o ($a$ y $b$ son impares). Por la conmutatividad de "y", eso es ($b$ y $a$ son pares) o ($b$ y $a$ son impares), es decir, $b \sim a$.
>> 3. Supongamos $a \sim b$ y $b \sim c$. Si $b$ es par, de $a \sim b$ se obtiene que $a$ es par, porque si $a$ fuera impar, $b$ también tendría que serlo; del mismo modo, de $b \sim c$ se obtiene que $c$ es par. Luego $a$ y $c$ son pares, y $a \sim c$. Si $b$ es impar, el mismo argumento da que $a$ y $c$ son impares, y $a \sim c$.
>>
>> Otra forma de verlo: $a \sim b$ si y solo si $a \equiv b \pmod 2$, y la congruencia módulo $2$ es de equivalencia por el último teorema.

>[!ejercicio] Ejercicio
>Demostrar que la relación $\sim$ en $\mathbb{R}^2$, definida para todo par de puntos $P=(p_1,p_2)$, $Q=(q_1,q_2)$ por $P \sim Q \iff \sqrt{p_1^2+p_2^2}= \sqrt{q_1^2+q_2^2}$, es una relación de equivalencia. Pista: $P \sim Q$ significa que $P$ y $Q$ están a la misma distancia del origen.
>>[!demostracion]- Solución
>> Para cada punto $P=(p_1,p_2)$ sea $d(P)=\sqrt{p_1^2+p_2^2}$, su distancia al origen. Por definición, $P \sim Q$ si y solo si $d(P)=d(Q)$. Como la igualdad de números reales es reflexiva, simétrica y transitiva, por el primer teorema:
>> 1. $d(P)=d(P)$, así que $P \sim P$.
>> 2. Si $d(P)=d(Q)$, entonces $d(Q)=d(P)$, así que $P \sim Q$ implica $Q \sim P$.
>> 3. Si $d(P)=d(Q)$ y $d(Q)=d(R)$, entonces $d(P)=d(R)$, así que $P \sim Q$ y $Q \sim R$ implican $P \sim R$.
>>
>> Es el mismo argumento de la semejanza de triángulos: siempre que $a \sim b$ se define como "$a$ y $b$ tienen el mismo valor de algo", la relación hereda las tres propiedades de la igualdad. Las clases de equivalencia son las circunferencias centradas en el origen, más el origen solo.
