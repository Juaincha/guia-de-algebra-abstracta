---
description: "Los submódulos, el submódulo generado por un conjunto, los módulos cíclicos y finitamente generados, y el módulo cociente M/N, con los ejemplos de los ideales y de Z_n."
---
Como en [[Subgrupos]] y en [[Subgrupos normales y grupos cociente]], dentro de un módulo hay módulos más pequeños, y cada uno da un cociente. Para los módulos todo es más simple que para los grupos, porque la suma es conmutativa: todo submódulo sirve para formar un cociente. En todo el artículo, $R$ es un anillo conmutativo y $M$ es un $R$-módulo, como en [[Definición de módulo]].

## Submódulos

>[!definicion] Definición
> Un **submódulo** de $M$ es un subconjunto $N \subseteq M$ que es un subgrupo de $(M,+)$ y es cerrado bajo la multiplicación por escalares: $rn \in N$ para todo $r \in R$ y $n \in N$.

>[!general] Criterio del submódulo
>>[!teorema] Teorema
>> Un subconjunto $N \subseteq M$ es un submódulo si y solo si $0 \in N$ y, para todo $r \in R$ y $n,n' \in N$, $n+rn' \in N$.
>
>>[!demostracion] Demostración
>> Si $N$ es un submódulo, contiene a $0$, a $rn'$ y a la suma $n+rn'$. Recíprocamente, con $r=-1$, $n-n' \in N$, así que, por el **criterio en un paso** de [[Subgrupos]], $N$ es un subgrupo; y con $n=0$, $rn' \in N$.

**Ejemplos.**
- Los submódulos de $R$, como $R$-módulo, son exactamente sus ideales.
- Si $R=K$ es un cuerpo, los submódulos son los subespacios.
- Si $R=\mathbb{Z}$, los submódulos de un grupo abeliano son sus subgrupos, porque un subgrupo ya es cerrado bajo $na=a+\cdots+a$.
- En el $K[x]$-módulo que define un operador $T$ sobre $V$, los submódulos son los subespacios $W$ con $T(W) \subseteq W$, llamados **invariantes**: ser cerrado bajo la multiplicación por $x$ es ser cerrado bajo $T$.

**No ejemplos.** Ser subgrupo no basta, porque la condición sobre los escalares depende del anillo.
- $\mathbb{Z}^2$ es un subgrupo de $\mathbb{R}^2$, pero no un $\mathbb{R}$-submódulo: $(1,0) \in \mathbb{Z}^2$ y $\frac{1}{2}·(1,0)=\left(\frac{1}{2},0\right) \notin \mathbb{Z}^2$. Como $\mathbb{Z}$-módulo, en cambio, sí es un submódulo de $\mathbb{R}^2$.
- Con $T(a,b)=(2a,3b)$ en $\mathbb{R}^2$, la recta $W=\{(t,t) \mid t \in \mathbb{R}\}$ es un subespacio, pero no un submódulo del $\mathbb{R}[x]$-módulo: $x·(1,1)=T(1,1)=(2,3) \notin W$. Los ejes sí lo son, porque $T$ manda $(a,0)$ en $(2a,0)$ y $(0,b)$ en $(0,3b)$.

## Generadores

>[!definicion] Definición
> Sean $m_1,\dots,m_k \in M$. El **submódulo generado** por ellos es $\langle m_1,\dots,m_k \rangle=\{r_1m_1+\cdots+r_km_k \mid r_i \in R\}$. Si $M=\langle m_1,\dots,m_k \rangle$, decimos que $M$ es **finitamente generado**, y si $M=\langle m \rangle$ para un solo $m$, que es **cíclico**.

Por el **criterio del submódulo**, $\langle m_1,\dots,m_k \rangle$ es un submódulo, y es el más pequeño que contiene a los $m_i$, porque todo submódulo que los contenga contiene a sus combinaciones.

**Ejemplos.** $R^n$ es finitamente generado por los vectores $e_1=(1,0,\dots,0),\dots,e_n=(0,\dots,0,1)$. El $\mathbb{Z}$-módulo $\mathbb{Z}_n$ es cíclico, generado por $[1]$. El $\mathbb{Z}$-módulo $\mathbb{Q}$ no es finitamente generado: si $\frac{a_1}{b_1},\dots,\frac{a_k}{b_k}$ lo generaran, toda combinación entera tendría denominador que divide a $b_1\cdots b_k$, y $\frac{1}{2b_1\cdots b_k}$ no la tiene.

## Cocientes

Sea $N$ un submódulo de $M$. Como $(M,+)$ es abeliano, $N$ es un subgrupo normal, y el grupo cociente $M/N$, formado por las clases $m+N$ con $(m+N)+(m'+N)=(m+m')+N$, ya existe, por **el cociente es un grupo** de [[Subgrupos normales y grupos cociente]].

>[!general] El módulo cociente
>>[!teorema] Teorema
>> $M/N$ es un $R$-módulo con $r(m+N)=rm+N$.
>
>>[!demostracion] Demostración
>> Está bien definida: si $m+N=m'+N$, entonces $m-m' \in N$, y como $N$ es cerrado bajo escalares, $rm-rm'=r(m-m') \in N$, así que $rm+N=rm'+N$. Los cuatro axiomas valen en $M/N$ porque valen en $M$: por ejemplo, $r((m+N)+(m'+N))=r(m+m')+N=(rm+rm')+N=r(m+N)+r(m'+N)$.

Por ejemplo, con $M=R$ y $N=I$ un ideal, se obtiene el módulo $R/I$ de [[Definición de módulo]]; con $R=\mathbb{Z}$, $M=\mathbb{Z}$ y $N=n\mathbb{Z}$, se obtiene $\mathbb{Z}_n$. Con $M=\mathbb{Z}^2$ y $N=\langle (2,0),(0,3) \rangle$, las clases están determinadas por $(a \bmod 2, b \bmod 3)$, y $\mathbb{Z}^2/N$ es, como grupo, $\mathbb{Z}_2 \times \mathbb{Z}_3$.

![[modulos-cociente-z2-z3.svg|La cuadrícula de puntos enteros del plano, dividida en rectángulos de 2 por 3 cuyos vértices son los puntos de N, en naranjo; los demás puntos tienen seis colores según su clase, y el rectángulo destacado contiene un punto de cada color|420]]

*Los puntos naranjos forman $N=\langle (2,0),(0,3) \rangle$. Dos puntos están en la misma clase de $\mathbb{Z}^2/N$ cuando su diferencia está en $N$, es decir, cuando tienen el mismo color. Hay seis colores, y el rectángulo destacado tiene un representante de cada uno: el cociente tiene $6$ elementos.*

La figura muestra la idea de un cociente: se declaran iguales a $0$ todos los elementos de $N$, y entonces el plano infinito se enrolla en una cantidad finita de clases.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que si $N_1$ y $N_2$ son submódulos de $M$, entonces $N_1 \cap N_2$ y $N_1+N_2=\{n_1+n_2 \mid n_i \in N_i\}$ también lo son.
>>[!demostracion]- Solución
>> Ambos contienen a $0$. Si $n,n' \in N_1 \cap N_2$, entonces $n+rn'$ está en $N_1$ y en $N_2$. Si $n_1+n_2$ y $n_1'+n_2'$ están en $N_1+N_2$, entonces $(n_1+n_2)+r(n_1'+n_2')=(n_1+rn_1')+(n_2+rn_2')$, que está en $N_1+N_2$. Por el **criterio del submódulo**, ambos son submódulos.

>[!ejercicio] Ejercicio
> En el $\mathbb{R}[x]$-módulo que define la rotación $T(a,b)=(-b,a)$ en $\mathbb{R}^2$, demuestra que los únicos submódulos son $\{0\}$ y $\mathbb{R}^2$.
>>[!demostracion]- Solución
>> Un submódulo es un subespacio invariante por $T$. Los subespacios de $\mathbb{R}^2$ distintos de $\{0\}$ y $\mathbb{R}^2$ son rectas por el origen, y una rotación en $90°$ no deja fija a ninguna recta: si $v \neq 0$, $T(v)$ es perpendicular a $v$, así que no es múltiplo de $v$.

>[!ejercicio] Ejercicio
> Demuestra que todo cociente de un módulo finitamente generado es finitamente generado.
>>[!demostracion]- Solución
>> Si $M=\langle m_1,\dots,m_k \rangle$, todo elemento de $M/N$ es $m+N$ con $m=\sum r_im_i$, así que $m+N=\sum r_i(m_i+N)$. Luego $M/N=\langle m_1+N,\dots,m_k+N \rangle$.
