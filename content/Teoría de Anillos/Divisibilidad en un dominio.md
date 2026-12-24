---
description: La divisibilidad en un dominio de integridad, los elementos asociados, los irreducibles y los primos, y un anillo donde 6 se factoriza de dos maneras distintas.
---
En los enteros, todo número mayor que $1$ se escribe como producto de primos de una sola manera, salvo el orden. Esta parte estudia qué anillos tienen esa propiedad. Lo primero es definir qué significa dividir, y qué hace el papel de los números primos, en un anillo cualquiera. Ahí aparece una sorpresa: la idea de "primo" se separa en dos conceptos distintos. En todo el artículo, $R$ es un dominio de integridad, como en [[Dominios de integridad y cuerpos]].

## Divisibilidad

>[!definicion] Definición
> Sean $a,b \in R$. Decimos que $a$ **divide** a $b$, y escribimos $a \mid b$, si existe $c \in R$ tal que $b=a·c$.

Por ejemplo, en $\mathbb{Z}$, $3 \mid 12$ y $-3 \mid 12$, y en $\mathbb{R}[x]$, $x-1 \mid x^2-1$, porque $x^2-1=(x-1)(x+1)$. Toda unidad $u$ divide a cualquier $b$, porque $b=u·(u^{-1}b)$. La divisibilidad se puede leer con ideales: $a \mid b$ si y solo si $b \in \langle a \rangle$, es decir, si y solo si $\langle b \rangle \subseteq \langle a \rangle$. El que divide tiene el ideal más grande.

## Asociados

En $\mathbb{Z}$, $3$ y $-3$ se dividen mutuamente, y para la factorización son "el mismo primo". En general, dos elementos que difieren en una unidad se comportan igual respecto de la divisibilidad.

>[!definicion] Definición
> Sean $a,b \in R$. Decimos que $a$ y $b$ son **asociados**, y escribimos $a \approx b$, si existe una unidad $u \in R^{\times}$ tal que $a=u·b$.

>[!general] Caracterización de los asociados
>>[!teorema] Teorema
>> Sean $a,b \in R$. Son equivalentes:
>> 1. $a \approx b$.
>> 2. $a \mid b$ y $b \mid a$.
>> 3. $\langle a \rangle=\langle b \rangle$.
>
>>[!demostracion] Demostración
>> - _$1 \Rightarrow 2$_: Si $a=u·b$ con $u$ unidad, entonces $b \mid a$, y como $b=u^{-1}·a$, también $a \mid b$.
>> - _$2 \Rightarrow 3$_: Por lo visto arriba, $a \mid b$ da $\langle b \rangle \subseteq \langle a \rangle$ y $b \mid a$ da $\langle a \rangle \subseteq \langle b \rangle$.
>> - _$3 \Rightarrow 1$_: Como $\langle a \rangle=\langle b \rangle$, existen $c,d \in R$ con $a=c·b$ y $b=d·a$. Luego $a=c·d·a$, es decir, $a·(1-c·d)=0$. Si $a=0$, entonces $b=d·0=0$ y $a=1·b$. Si $a \neq 0$, como $R$ es un dominio, $c·d=1$, así que $c$ es una unidad y $a=c·b$. Por lo tanto $a \approx b$.

En la última implicación se usó que $R$ no tiene divisores de cero. Por la tercera condición, ser asociados es una [[Relaciones de equivalencia|relación de equivalencia]]. En $\mathbb{Z}$, como $\mathbb{Z}^{\times}=\{1,-1\}$, los asociados de $a$ son $a$ y $-a$. En $K[x]$, como las unidades son las constantes no nulas, los asociados de $f$ son sus múltiplos por constantes, y cada clase tiene exactamente un polinomio **mónico**, es decir, con coeficiente principal $1$.

## Irreducibles y primos

En $\mathbb{Z}$, un número primo $p$ tiene dos propiedades. La primera es que no se puede descomponer: si $p=a·b$, entonces $a$ o $b$ es $\pm 1$. La segunda es el **lema de Euclides** de [[Grupos cíclicos]]: si $p \mid a·b$, entonces $p \mid a$ o $p \mid b$. En un anillo cualquiera, estas dos propiedades dan dos definiciones distintas.

>[!definicion] Definición
> Sea $p \in R$, con $p \neq 0$ y $p$ no unidad.
> 1. $p$ es **irreducible** si, cada vez que $p=a·b$, $a$ o $b$ es una unidad.
> 2. $p$ es **primo** si, cada vez que $p \mid a·b$, se tiene $p \mid a$ o $p \mid b$.

Como el $0$ y las unidades quedan fuera de ambas definiciones, $1$ no es primo ni irreducible, igual que en $\mathbb{Z}$. La definición de primo es la de ideal primo de [[Ideales primos y maximales]] escrita con elementos: $p \mid a·b$ significa $a·b \in \langle p \rangle$. Así, un $p \neq 0$ es primo si y solo si $\langle p \rangle$ es un ideal primo.

>[!general] Todo primo es irreducible
>>[!teorema] Teorema
>> En un dominio de integridad, todo elemento primo es irreducible.
>
>>[!demostracion] Demostración
>> Sea $p$ primo y supongamos que $p=a·b$. Luego $p \mid a·b$, así que $p \mid a$ o $p \mid b$. Supongamos que $p \mid a$, es decir, $a=p·c$ para algún $c$. Entonces $p=p·c·b$, es decir, $p·(1-c·b)=0$. Como $p \neq 0$ y $R$ es un dominio, $c·b=1$, así que $b$ es una unidad. El caso $p \mid b$ es simétrico y da que $a$ es una unidad. Por lo tanto $p$ es irreducible.

En $\mathbb{Z}$ vale también el recíproco: por el lema de Euclides, los irreducibles son primos, y unos y otros son los $\pm p$ con $p$ un número primo. En [[Dominios de ideales principales]] veremos que el recíproco vale en una familia grande de anillos. Pero no vale siempre.

## Un anillo donde la factorización falla

Sea $\mathbb{Z}[\sqrt{-5}]=\{a+b\sqrt{-5} \mid a,b \in \mathbb{Z}\}$, donde $\sqrt{-5}=\sqrt{5}\,i$. Es un subanillo de $\mathbb{C}$, por el **criterio del subanillo** de [[Subanillos e ideales]], porque contiene a $1$ y

$$
(a+b\sqrt{-5})(c+d\sqrt{-5})=(ac-5bd)+(ad+bc)\sqrt{-5},
$$

y por ser subanillo de un cuerpo, es un dominio. Para estudiarlo usamos la **norma** $N(a+b\sqrt{-5})=a^2+5b^2$, que es el cuadrado del módulo $|a+b\sqrt{5}\,i|^2$. Como $|zw|^2=|z|^2|w|^2$ para números complejos, la norma es multiplicativa: $N(z·w)=N(z)·N(w)$.

La norma convierte preguntas sobre $\mathbb{Z}[\sqrt{-5}]$ en preguntas sobre enteros, que sabemos responder. La razón es que si $z \mid w$ en $\mathbb{Z}[\sqrt{-5}]$, es decir, $w=z·c$, entonces $N(w)=N(z)·N(c)$, así que $N(z) \mid N(w)$ en $\mathbb{Z}$. Leído al revés, si $N(z)$ no divide a $N(w)$, entonces $z$ no divide a $w$. Por ejemplo, $2$ no divide a $1+\sqrt{-5}$, porque $N(2)=4$ no divide a $N(1+\sqrt{-5})=1+5=6$. Cuidado: el recíproco no vale. Que $N(z)$ divida a $N(w)$ no garantiza que $z$ divida a $w$; por ejemplo, $N(1+\sqrt{-5})=N(1-\sqrt{-5})=6$, y sin embargo ninguno divide al otro, porque $\frac{1+\sqrt{-5}}{1-\sqrt{-5}}=\frac{(1+\sqrt{-5})^2}{6}=\frac{-4+2\sqrt{-5}}{6}$ no tiene coeficientes enteros, y el cociente en el otro orden es su conjugado, $\frac{-4-2\sqrt{-5}}{6}$, que tampoco.

**Las unidades son $\pm 1$.** Si $u·v=1$, entonces $N(u)·N(v)=N(1)=1$, y como las normas son enteros no negativos, $N(u)=1$. Pero $a^2+5b^2=1$ solo si $b=0$ y $a=\pm 1$.

**$2$, $3$ y $1 \pm \sqrt{-5}$ son irreducibles.** Sus normas son $4$, $9$ y $6$. Si uno de ellos fuera $z·w$ sin que $z$ ni $w$ sean unidades, entonces $N(z)$ sería un divisor de la norma distinto de $1$ y de la norma misma, es decir, $N(z)=2$ o $N(z)=3$. Pero $a^2+5b^2=2$ y $a^2+5b^2=3$ no tienen soluciones enteras: si $b \neq 0$, la suma es al menos $5$, y si $b=0$, $a^2$ no puede ser $2$ ni $3$.

La figura muestra por qué. Los elementos de $\mathbb{Z}[\sqrt{-5}]$ forman una red de puntos en el plano complejo, con filas separadas por $\sqrt{5}$, y la norma de un punto es el cuadrado de su distancia al origen. Los círculos de norma $2$ y $3$, punteados, no pasan por ningún punto de la red.

![[anillos-normas-z-raiz-menos-5.svg|Los puntos a más b raíz de 5 i del plano complejo forman una red de filas separadas por raíz de 5; hay círculos centrados en el origen de norma 2 y 3 punteados en rojo que no pasan por ningún punto, y círculos de norma 4, 6 y 9 que pasan por 2, por 1 más y menos raíz de menos 5, y por 3|460]]

*Los círculos de norma $4$, en azul, $6$, en verde, y $9$, en naranjo, pasan por $2$, por $1 \pm \sqrt{-5}$ y por $3$. Los de norma $2$ y $3$, punteados, no pasan por ningún elemento del anillo.*

Ahora bien:

$$
6=2·3=(1+\sqrt{-5})(1-\sqrt{-5}).
$$

Son dos factorizaciones de $6$ en irreducibles, y son distintas de verdad: como las únicas unidades son $\pm 1$, $2$ no es asociado de $1+\sqrt{-5}$ ni de $1-\sqrt{-5}$. En particular, **$2$ es irreducible pero no primo**: divide al producto $(1+\sqrt{-5})(1-\sqrt{-5})=6$, pero no divide a ninguno de los factores, porque $\frac{1 \pm \sqrt{-5}}{2}$ no tiene coeficientes enteros, o también porque $N(2)=4$ no divide a $N(1 \pm \sqrt{-5})=6$.

En [[Factorización única]] veremos que esto es justo lo que falla: cuando todos los irreducibles son primos, la factorización es única.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que si $a \approx a'$ y $b \approx b'$, entonces $a \mid b$ si y solo si $a' \mid b'$.
>>[!demostracion]- Solución
>> Sean $a=u·a'$ y $b=v·b'$ con $u,v$ unidades. Si $a \mid b$, es decir, $b=a·c$, entonces $b'=v^{-1}·b=v^{-1}·u·a'·c=a'·(v^{-1}uc)$, así que $a' \mid b'$. El recíproco es igual, intercambiando los papeles, porque $a'=u^{-1}·a$ y $b'=v^{-1}·b$.

>[!ejercicio] Ejercicio
> Demuestra que un asociado de un irreducible es irreducible.
>>[!demostracion]- Solución
>> Sea $p$ irreducible y $q=u·p$ con $u$ unidad. Luego $q \neq 0$, y $q$ no es unidad, porque si lo fuera, $p=u^{-1}·q$ también lo sería. Si $q=a·b$, entonces $p=(u^{-1}a)·b$, y como $p$ es irreducible, $u^{-1}a$ o $b$ es una unidad. Si $u^{-1}a$ es una unidad, $a=u·(u^{-1}a)$ también lo es. Por lo tanto $q$ es irreducible.

>[!ejercicio] Ejercicio
> Demuestra que $3$ no es primo en $\mathbb{Z}[\sqrt{-5}]$.
>>[!demostracion]- Solución
>> Como $3·2=6=(1+\sqrt{-5})(1-\sqrt{-5})$, $3$ divide al producto $(1+\sqrt{-5})(1-\sqrt{-5})$. Pero no divide a ninguno de los factores, porque $\frac{1 \pm \sqrt{-5}}{3}$ no tiene coeficientes enteros. Luego $3$ no es primo, aunque, como vimos, es irreducible.
