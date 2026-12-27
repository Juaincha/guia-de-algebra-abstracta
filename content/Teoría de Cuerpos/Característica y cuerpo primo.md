---
description: La característica de un cuerpo, que es 0 o un número primo, el cuerpo primo, que es una copia de Q o de Z_p dentro de todo cuerpo, y el homomorfismo de Frobenius, que hace que (a+b)^p=a^p+b^p en característica p.
---
En $\mathbb{Q}$, sumar $1$ consigo mismo nunca da $0$: $1+1+1+\cdots$ crece sin parar. En $\mathbb{Z}_5$, en cambio, $[1]+[1]+[1]+[1]+[1]=[0]$. Esta diferencia separa a todos los cuerpos en dos familias, y dentro de cada cuerpo hay una copia de $\mathbb{Q}$ o de algún $\mathbb{Z}_p$. En todo el artículo, $K$ es un cuerpo, como en [[Definición de cuerpo]].

## La característica

Para $n \in \mathbb{N}$ y $a \in K$, escribimos $n·a=a+a+\cdots+a$, con $n$ sumandos, como en la notación aditiva de [[Grupo aditivo de enteros mod n]], y $0·a=0$, $(-n)·a=-(n·a)$. Por la distributividad, $(m·1)·(n·1)=(mn)·1$ y $(n·1)·a=n·a$. Por ejemplo, con $m=2$ y $n=3$,

$$
(1+1)·(1+1+1)=1·(1+1+1)+1·(1+1+1)=\underbrace{1+1+1+1+1+1}_{6}=6·1,
$$

y en general, al distribuir $(1+\cdots+1)·(1+\cdots+1)$ aparecen $m·n$ productos $1·1=1$. Esto vale también con $m$ o $n$ negativos, usando las **reglas de los signos** de [[Definición de cuerpo]].

>[!definicion] Definición
> La **característica** de $K$, escrita $\mathrm{car}(K)$, es el menor $n \in \mathbb{N}$ tal que $n·1=0$, si existe. Si $n·1 \neq 0$ para todo $n \in \mathbb{N}$, decimos que $K$ tiene característica $0$.

Es decir, la característica es el orden de $1$ en el grupo $(K,+)$, o $0$ si ese orden es infinito. Por ejemplo, $\mathbb{Q}$, $\mathbb{R}$ y $\mathbb{C}$ tienen característica $0$, y $\mathbb{Z}_p$ tiene característica $p$.

![[cuerpos-caracteristica-sumar-uno.svg|A la izquierda, los cinco elementos de Z5 en un círculo, del 0 al 4, unidos por flechas azules que suman 1, y la flecha roja del 4 vuelve al 0; a la derecha, los números 0, 1, 2, 3, 4, 5 en una recta, con flechas azules que suman 1 y siguen sin volver nunca al 0|640]]

*Sumar $1$ una y otra vez. En $\mathbb{Z}_5$ el camino da la vuelta y la quinta flecha, en rojo, vuelve al $0$, así que la característica es $5$. En $\mathbb{Q}$ el camino sigue para siempre sin volver al $0$, y la característica es $0$.*

>[!general] La característica es cero o un primo
>>[!teorema] Teorema
>> La característica de un cuerpo es $0$ o un número primo.
>
>>[!demostracion] Demostración
>> Supongamos que $\mathrm{car}(K)=n \neq 0$. Como $1·1=1 \neq 0$, $n \geq 2$. Si $n$ no fuera primo, $n=r·s$ con $1<r,s<n$. Luego $(r·1)·(s·1)=(rs)·1=n·1=0$, y por **no hay divisores de cero**, de [[Definición de cuerpo]], $r·1=0$ o $s·1=0$. Esto contradice que $n$ sea el menor natural con $n·1=0$. Por lo tanto $n$ es primo.

>[!general] Múltiplos en característica p
>>[!teorema] Teorema
>> Si $\mathrm{car}(K)=p$, entonces $p·a=0$ para todo $a \in K$.
>
>>[!demostracion] Demostración
>> Por la distributividad, $p·a=(p·1)·a=0·a=0$.

En característica $2$, por ejemplo, $a+a=0$, es decir, $-a=a$ para todo $a$: restar es lo mismo que sumar.

## El cuerpo primo

Por la **intersección de subcuerpos**, de [[Subcuerpos y homomorfismos de cuerpos]], la intersección de todos los subcuerpos de $K$ es un subcuerpo, el más pequeño de todos. Se llama el **cuerpo primo** de $K$. Todo subcuerpo contiene a $1$ y es cerrado bajo sumas, restas y divisiones, así que el cuerpo primo contiene a todos los $n·1$ y a todos sus cocientes.

>[!general] El cuerpo primo en característica p
>>[!teorema] Teorema
>> Si $\mathrm{car}(K)=p$, el cuerpo primo de $K$ es $\{0,1,2·1,\dots,(p-1)·1\}$, y es isomorfo a $\mathbb{Z}_p$.
>
>>[!demostracion] Demostración
>> Sea $\varphi: \mathbb{Z}_p \to K$, $\varphi([k])=k·1$. Está bien definida: si $[k]=[k']$, entonces $k-k'=mp$ para algún $m \in \mathbb{Z}$, y $(k-k')·1=m·(p·1)=0$. Es un homomorfismo de cuerpos, porque $(k+l)·1=k·1+l·1$, $(kl)·1=(k·1)·(l·1)$ y $\varphi([1])=1$. Por **los homomorfismos de cuerpos son inyectivos**, $\varphi$ es inyectivo, y su imagen $\{0,1,\dots,(p-1)·1\}$ es un subcuerpo isomorfo a $\mathbb{Z}_p$. Como todo subcuerpo de $K$ contiene a los $k·1$, esta imagen está contenida en todos los subcuerpos, así que es el cuerpo primo.

>[!general] El cuerpo primo en característica cero
>>[!teorema] Teorema
>> Si $\mathrm{car}(K)=0$, el cuerpo primo de $K$ es $\{(m·1)·(n·1)^{-1} \mid m,n \in \mathbb{Z},\ n \neq 0\}$, y es isomorfo a $\mathbb{Q}$.
>
>>[!demostracion] Demostración
>> Como la característica es $0$, $n·1 \neq 0$ para todo $n \neq 0$, así que tiene inverso. Sea $\varphi: \mathbb{Q} \to K$, $\varphi\left(\frac{m}{n}\right)=(m·1)·(n·1)^{-1}$. Está bien definida: si $\frac{m}{n}=\frac{m'}{n'}$, entonces $mn'=m'n$, así que $(m·1)(n'·1)=(m'·1)(n·1)$, y dividiendo por $(n·1)(n'·1)$, las dos imágenes coinciden. Es un homomorfismo de cuerpos, porque las fórmulas $\frac{m}{n}+\frac{m'}{n'}=\frac{mn'+m'n}{nn'}$ y $\frac{m}{n}·\frac{m'}{n'}=\frac{mm'}{nn'}$ valen igual en $K$ para los cocientes $(m·1)(n·1)^{-1}$. Para la suma, escribiendo $\bar{k}=k·1$ y usando que $\bar{k}\,\bar{l}=\overline{kl}$ y $\bar{k}+\bar{l}=\overline{k+l}$,
>>
>> $$
>> \bar{m}\,\bar{n}^{-1}+\overline{m'}\,\overline{n'}^{\,-1}=\big(\bar{m}\,\overline{n'}+\overline{m'}\,\bar{n}\big)\,(\bar{n}\,\overline{n'})^{-1}=\overline{mn'+m'n}\;\overline{nn'}^{\,-1},
>> $$
>>
>> que es $\varphi\left(\frac{mn'+m'n}{nn'}\right)$, y el producto es más directo: $\bar{m}\,\bar{n}^{-1}\,\overline{m'}\,\overline{n'}^{\,-1}=\overline{mm'}\;\overline{nn'}^{\,-1}$. Además $\varphi(1)=1$. Por **los homomorfismos de cuerpos son inyectivos**, su imagen es un subcuerpo isomorfo a $\mathbb{Q}$, y como todo subcuerpo contiene a los $m·1$ y a sus cocientes, esa imagen es el cuerpo primo.

Así, todo cuerpo contiene una copia de $\mathbb{Q}$ o de algún $\mathbb{Z}_p$, y cuál de las dos lo decide la característica. Por ejemplo, el cuerpo primo de $\mathbb{R}$ y de $\mathbb{Q}(\sqrt{2})$ es $\mathbb{Q}$. Como $\mathbb{Q}$ es infinito, un cuerpo finito no puede tener característica $0$:

>[!general] Los cuerpos finitos tienen característica prima
>>[!teorema] Teorema
>> Si $K$ es finito, $\mathrm{car}(K)=p$ para algún primo $p$, y $K$ contiene una copia de $\mathbb{Z}_p$.
>
>>[!demostracion] Demostración
>> Si la característica fuera $0$, por el teorema anterior $K$ contendría una copia de $\mathbb{Q}$, que es infinito. Luego la característica es un primo $p$, y por **el cuerpo primo en característica p**, $K$ contiene una copia de $\mathbb{Z}_p$.

## El homomorfismo de Frobenius

En característica $p$ ocurre algo que en $\mathbb{R}$ sería un error clásico: elevar a $p$ una suma es sumar las potencias. Veámoslo primero con $p=5$. Por el binomio, $(a+b)^5=a^5+5a^4b+10a^3b^2+10a^2b^3+5ab^4+b^5$, y los coeficientes del medio, $5$, $10$, $10$ y $5$, son todos múltiplos de $5$. En característica $5$ esos términos valen $0$, y queda $(a+b)^5=a^5+b^5$. El teorema dice que lo mismo pasa con cualquier primo.

>[!general] Homomorfismo de Frobenius
>>[!teorema] Teorema
>> Si $\mathrm{car}(K)=p$, entonces $(a+b)^p=a^p+b^p$ para todo $a,b \in K$. En particular, $F(a)=a^p$ es un homomorfismo inyectivo de $K$ en sí mismo, y si $K$ es finito, es un automorfismo.
>
>>[!demostracion] Demostración
>> Como la multiplicación es conmutativa, vale el binomio de Newton, con la misma demostración que en $\mathbb{R}$:
>>
>> $$
>> (a+b)^p=\sum_{k=0}^{p} \binom{p}{k} a^k b^{p-k}.
>> $$
>>
>> Para $0<k<p$, el número $\binom{p}{k}=\frac{p!}{k!\,(p-k)!}$ es entero y $p$ divide al numerador $p!$. El primo $p$ no divide a $k!\,(p-k)!$, porque todos sus factores son menores que $p$, así que, por el **lema de Euclides** de [[Grupos cíclicos]], $p$ divide a $\binom{p}{k}$. Por **múltiplos en característica p**, esos términos son $0$, y quedan solo $k=0$ y $k=p$: $(a+b)^p=a^p+b^p$. Además, $(ab)^p=a^pb^p$ y $1^p=1$, así que $F$ es un homomorfismo de cuerpos, inyectivo por **los homomorfismos de cuerpos son inyectivos**. Si $K$ es finito, una función inyectiva de $K$ en $K$ es biyectiva, así que $F$ es un automorfismo.

En $\mathbb{Z}_p$, el homomorfismo de Frobenius es la identidad, como se pide demostrar en el primer ejercicio. Se vuelve interesante en cuerpos más grandes. En el cuerpo de cuatro elementos $\{0,1,\alpha,\alpha+1\}$ de [[Polinomios irreducibles]], con la regla $\alpha^2=\alpha+1$, se tiene $F(\alpha)=\alpha^2=\alpha+1$ y $F(\alpha+1)=\alpha^2+1=\alpha$: el automorfismo intercambia $\alpha$ y $\alpha+1$ y deja fijos a $0$ y $1$, igual que la conjugación compleja intercambia $i$ y $-i$.

**Característica $p$ no es lo mismo que finito.** Hay cuerpos infinitos de característica $p$, y en ellos la hipótesis "si $K$ es finito" del teorema importa. Un ejemplo es el cuerpo $\mathbb{Z}_p(t)$ de las fracciones $\frac{f}{g}$ de polinomios con coeficientes en $\mathbb{Z}_p$, con $g \neq 0$, que se suman y multiplican como las fracciones de siempre; es el **cuerpo de fracciones** de $\mathbb{Z}_p[t]$, de [[Cuerpo de fracciones]]. Tiene característica $p$, porque su $1$ es el polinomio constante $1$, y es infinito, porque contiene a $1,t,t^2,\dots$ En él, $F$ no es sobreyectivo: $t$ no es una potencia $p$-ésima. Si fuera $\left(\frac{f}{g}\right)^p=t$, entonces $f^p=t\,g^p$, y comparando grados, con el **grado de un producto** de [[Polinomios sobre un cuerpo]], $p\deg f=1+p\deg g$. El lado izquierdo es múltiplo de $p$ y el derecho deja resto $1$ al dividirlo por $p$, lo cual es imposible.

## Ejercicios

>[!ejercicio] Ejercicio
> Usa el homomorfismo de Frobenius para demostrar el **pequeño teorema de Fermat**: si $p$ es primo, $a^p \equiv a \pmod p$ para todo $a \in \mathbb{Z}$.
>>[!demostracion]- Solución
>> Basta ver que $[k]^p=[k]$ en $\mathbb{Z}_p$ para $k=0,1,\dots,p-1$. Por inducción sobre $k$: $[0]^p=[0]$, y si $[k]^p=[k]$, entonces, por el **homomorfismo de Frobenius**, $[k+1]^p=([k]+[1])^p=[k]^p+[1]^p=[k]+[1]=[k+1]$.

>[!ejercicio] Ejercicio
> Sea $K$ un cuerpo de característica $3$. Simplifica $(a+b)^3$ y $(a+b)^9$.
>>[!demostracion]- Solución
>> Por el **homomorfismo de Frobenius**, $(a+b)^3=a^3+b^3$. Aplicándolo dos veces, $(a+b)^9=((a+b)^3)^3=(a^3+b^3)^3=a^9+b^9$.

>[!ejercicio] Ejercicio
> Demuestra que si $L$ es un subcuerpo de $K$, entonces $\mathrm{car}(L)=\mathrm{car}(K)$.
>>[!demostracion]- Solución
>> El $1$ de $L$ es el $1$ de $K$, y la suma de $L$ es la de $K$, así que $n·1$ es el mismo elemento calculado en $L$ o en $K$. Luego el menor $n$ con $n·1=0$, si existe, es el mismo en ambos.
