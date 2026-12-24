---
description: Los elementos algebraicos y trascendentes, el polinomio mínimo de un elemento algebraico, y el teorema central de que K(α) tiene base 1, α, ..., α^(n-1), donde n es el grado del polinomio mínimo, con Q(∛2) como ejemplo.
---
En [[Extensiones y grado]] vimos que $[\mathbb{Q}(\sqrt{2}):\mathbb{Q}]=2$. El número $2$ no es casual: $\sqrt{2}$ es raíz de $x^2-2$, de grado $2$, y de ningún polinomio racional de grado $1$. En este artículo demostramos que siempre es así: el grado de $K(\alpha)$ es el grado del polinomio más pequeño que anula a $\alpha$. En todo el artículo, $L/K$ es una extensión de cuerpos y $\alpha \in L$.

## Elementos algebraicos

>[!definicion] Definición
> Decimos que $\alpha$ es **algebraico** sobre $K$ si existe un polinomio $f \in K[x]$ distinto de $0$ con $f(\alpha)=0$. Si no, decimos que es **trascendente** sobre $K$.

Por ejemplo, $\sqrt{2}$, $i$ y $\sqrt[3]{2}$ son algebraicos sobre $\mathbb{Q}$, como raíces de $x^2-2$, $x^2+1$ y $x^3-2$. Todo $c \in K$ es algebraico sobre $K$, como raíz de $x-c$. Los números $\pi$ y $e$ son trascendentes sobre $\mathbb{Q}$, aunque demostrarlo es difícil; en [[Números trascendentes]] vemos un ejemplo más sencillo. Y todo número complejo $z=a+bi$ es algebraico sobre $\mathbb{R}$, como raíz de $(x-z)(x-\overline{z})=x^2-2ax+(a^2+b^2)$, que tiene coeficientes reales.

>[!general] Las extensiones finitas son algebraicas
>>[!teorema] Teorema
>> Si $[L:K]=n$ es finito, todo $\alpha \in L$ es algebraico sobre $K$, y es raíz de un polinomio de grado a lo más $n$.
>
>>[!demostracion] Demostración
>> Los $n+1$ elementos $1,\alpha,\alpha^2,\dots,\alpha^n$ de $L$ no pueden ser linealmente independientes sobre $K$, por el **lema del intercambio** de [[Espacios vectoriales sobre un cuerpo]]. Luego existen $c_0,\dots,c_n \in K$, no todos $0$, con $c_0+c_1\alpha+\cdots+c_n\alpha^n=0$. El polinomio $f=c_0+c_1x+\cdots+c_nx^n$ no es $0$ y tiene grado a lo más $n$, y $f(\alpha)=0$.

## El polinomio mínimo

>[!general] Polinomio mínimo
>>[!teorema] Teorema
>> Sea $\alpha$ algebraico sobre $K$. Existe un único polinomio mónico $m \in K[x]$ de grado mínimo entre los polinomios no nulos que tienen a $\alpha$ como raíz. Además:
>> 1. $m$ es irreducible en $K[x]$.
>> 2. Si $f \in K[x]$ y $f(\alpha)=0$, entonces $m$ divide a $f$.
>
>>[!demostracion] Demostración
>> Entre los polinomios no nulos con raíz $\alpha$, sea $m$ uno de grado mínimo, y dividiéndolo por su coeficiente principal, podemos suponerlo mónico.
>> - _Divide a los demás_: Sea $f$ con $f(\alpha)=0$. Por la **división con resto** de [[Polinomios sobre un cuerpo]], $f=q·m+r$ con $r=0$ o $\deg r<\deg m$. Evaluando en $\alpha$, $r(\alpha)=f(\alpha)-q(\alpha)m(\alpha)=0$. Por la minimalidad de $\deg m$, no puede ser $\deg r<\deg m$, así que $r=0$ y $m \mid f$.
>> - _Unicidad_: Si $m'$ es otro mónico del mismo grado mínimo con raíz $\alpha$, por lo anterior $m \mid m'$, y como tienen el mismo grado, $m'=c·m$ con $c \in K$. Como ambos son mónicos, $c=1$.
>> - _Irreducible_: Si $m=g·h$ con $\deg g,\deg h \geq 1$, entonces $0=m(\alpha)=g(\alpha)h(\alpha)$, así que, por **no hay divisores de cero**, $g(\alpha)=0$ o $h(\alpha)=0$. Pero $g$ y $h$ tienen grado menor que $m$, lo cual contradice la minimalidad.

>[!definicion] Definición
> El polinomio $m$ del teorema es el **polinomio mínimo** de $\alpha$ sobre $K$, y su grado es el **grado** de $\alpha$ sobre $K$.

En la práctica, para encontrar el polinomio mínimo basta encontrar un polinomio mónico irreducible con raíz $\alpha$: por el teorema, el mínimo lo divide, y como es irreducible, son iguales. Por ejemplo, el polinomio mínimo de $i$ sobre $\mathbb{R}$ es $x^2+1$, que es irreducible por el **criterio de las raíces**, y el de $\sqrt{2}$ sobre $\mathbb{Q}$ es $x^2-2$. Sobre $\mathbb{R}$, en cambio, el polinomio mínimo de $\sqrt{2}$ es $x-\sqrt{2}$: depende del cuerpo $K$.

## El teorema central

>[!general] Base de K(α)
>>[!teorema] Teorema
>> Sea $\alpha$ algebraico sobre $K$, con polinomio mínimo $m$ de grado $n$. Luego
>>
>> $$
>> K(\alpha)=\{c_0+c_1\alpha+\cdots+c_{n-1}\alpha^{n-1} \mid c_i \in K\},
>> $$
>>
>> los elementos $1,\alpha,\dots,\alpha^{n-1}$ forman una base de $K(\alpha)$ sobre $K$, y $[K(\alpha):K]=n$.
>
>>[!demostracion] Demostración
>> Sea $E=\{f(\alpha) \mid f \in K[x]\}$. Como $f(\alpha)-g(\alpha)=(f-g)(\alpha)$ y $f(\alpha)g(\alpha)=(fg)(\alpha)$, $E$ es cerrado bajo restas y productos, y contiene a $K$ y a $\alpha$.
>>
>> _$E$ es un cuerpo._ Sea $f(\alpha) \neq 0$. Entonces $m \nmid f$, porque si $f=q·m$, sería $f(\alpha)=0$. Como $m$ es irreducible, por **la combinación que da uno** de [[Polinomios sobre un cuerpo]], existen $u,v$ con $u·f+v·m=1$. Evaluando en $\alpha$, $u(\alpha)f(\alpha)=1$, así que $f(\alpha)^{-1}=u(\alpha) \in E$. Por el **criterio del subcuerpo**, $E$ es un subcuerpo de $L$ que contiene a $K$ y a $\alpha$. Como todo subcuerpo que contenga a $K$ y a $\alpha$ contiene a todos los $f(\alpha)$, $E=K(\alpha)$.
>>
>> _Generan._ Sea $f(\alpha) \in K(\alpha)$. Por la **división con resto**, $f=q·m+r$ con $r=0$ o $\deg r<n$, y $f(\alpha)=r(\alpha)$, que es combinación de $1,\alpha,\dots,\alpha^{n-1}$.
>>
>> _Son independientes._ Si $c_0+c_1\alpha+\cdots+c_{n-1}\alpha^{n-1}=0$ con algún $c_i \neq 0$, el polinomio $c_0+c_1x+\cdots+c_{n-1}x^{n-1}$ sería no nulo, de grado menor que $n$ y con raíz $\alpha$, lo cual contradice la minimalidad de $m$.
>>
>> Por lo tanto $1,\alpha,\dots,\alpha^{n-1}$ es una base y $[K(\alpha):K]=n$.

Lo sorprendente del teorema es que en $K(\alpha)$ no hacen falta fracciones. La definición de $K(\alpha)$ permite dividir, así que uno esperaría encontrar expresiones como $\frac{1}{1+\alpha}$; pero cuando $\alpha$ es algebraico, cada una de ellas es igual a un polinomio en $\alpha$, de grado menor que $n$, como se ve en el ejemplo de abajo. Eso falla para un $\alpha$ trascendente: $\frac{1}{\pi}$ no es un polinomio en $\pi$ con coeficientes racionales.

La demostración da además una receta para calcular en $K(\alpha)$: se opera con polinomios en $\alpha$ y se reduce con la regla $m(\alpha)=0$. En [[Anillos de polinomios]] y en [[Ideales primos y maximales]], esto se expresa diciendo que $K(\alpha)$ es isomorfo al cociente $K[x]/\langle m \rangle$.

## El ejemplo de Q(∛2)

Sea $\alpha=\sqrt[3]{2} \in \mathbb{R}$. Es raíz de $x^3-2$, que es irreducible en $\mathbb{Q}[x]$ por el **criterio de las raíces**: si $\frac{p}{q}$ con $\mathrm{mcd}(p,q)=1$ fuera raíz, entonces $p^3=2q^3$, así que $p$ es par, $p=2k$, y $8k^3=2q^3$, es decir, $q^3=4k^3$, así que $q$ también es par, una contradicción. Luego $x^3-2$ es el polinomio mínimo de $\alpha$, y por el teorema,

$$
\mathbb{Q}(\sqrt[3]{2})=\{a+b\sqrt[3]{2}+c\sqrt[3]{4} \mid a,b,c \in \mathbb{Q}\}, \qquad [\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3.
$$

Para multiplicar se usa $\alpha^3=2$. Por ejemplo, $(1+\alpha)(1-\alpha+\alpha^2)=1+\alpha^3=3$, así que $(1+\sqrt[3]{2})^{-1}=\frac{1}{3}-\frac{1}{3}\sqrt[3]{2}+\frac{1}{3}\sqrt[3]{4}$.

**Un inverso sin trucos.** En el ejemplo anterior adivinamos el factor $1-\alpha+\alpha^2$ gracias a la fórmula $1+a^3=(1+a)(1-a+a^2)$. Cuando no se ve un truco así, la demostración del teorema da un método que siempre funciona: encontrar $u,v$ con $u·f+v·m=1$ dividiendo como en el algoritmo de Euclides, y entonces $f(\alpha)^{-1}=u(\alpha)$. Hagámoslo para $f=x^2+1$, es decir, para invertir $1+\sqrt[3]{4}$, con $m=x^3-2$:

$$
x^3-2=x\,(x^2+1)+(-x-2), \qquad x^2+1=(-x+2)(-x-2)+5.
$$

El último resto es la constante $5$. Despejando hacia atrás,

$$
5=(x^2+1)-(-x+2)(-x-2)=(x^2+1)-(-x+2)\big((x^3-2)-x(x^2+1)\big)=(-x^2+2x+1)(x^2+1)+(x-2)(x^3-2).
$$

Evaluando en $\alpha$, el último término se anula porque $\alpha^3-2=0$, y queda $5=(-\alpha^2+2\alpha+1)(\alpha^2+1)$. Luego

$$
(1+\sqrt[3]{4})^{-1}=\frac{1}{5}+\frac{2}{5}\sqrt[3]{2}-\frac{1}{5}\sqrt[3]{4}.
$$

Se puede comprobar multiplicando y usando $\alpha^3=2$ y $\alpha^4=2\alpha$: $(\alpha^2+1)(-\alpha^2+2\alpha+1)=-\alpha^4+2\alpha^3+2\alpha+1=-2\alpha+4+2\alpha+1=5$.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra el polinomio mínimo de $1+\sqrt{2}$ sobre $\mathbb{Q}$.
>>[!demostracion]- Solución
>> Sea $\beta=1+\sqrt{2}$. Luego $\beta-1=\sqrt{2}$, y elevando al cuadrado, $\beta^2-2\beta+1=2$, es decir, $\beta^2-2\beta-1=0$. El polinomio $x^2-2x-1$ es mónico, y no tiene raíces racionales, porque sus raíces son $1 \pm \sqrt{2}$, que son irracionales. Por el **criterio de las raíces** es irreducible, así que es el polinomio mínimo.

>[!ejercicio] Ejercicio
> Demuestra que si $\alpha$ tiene grado $n$ sobre $K$, entonces $\alpha^n$ es una combinación lineal de $1,\alpha,\dots,\alpha^{n-1}$, y escríbela para $\alpha=\sqrt[3]{2}$ y para $\alpha^4$.
>>[!demostracion]- Solución
>> Si $m=x^n+c_{n-1}x^{n-1}+\cdots+c_0$, entonces $m(\alpha)=0$ da $\alpha^n=-c_{n-1}\alpha^{n-1}-\cdots-c_0$. Para $\alpha=\sqrt[3]{2}$, $m=x^3-2$, así que $\alpha^3=2$, y $\alpha^4=\alpha·\alpha^3=2\alpha$.

>[!ejercicio] Ejercicio
> Calcula $(\sqrt[3]{4})^{-1}$ en la base $1,\sqrt[3]{2},\sqrt[3]{4}$.
>>[!demostracion]- Solución
>> Con $\alpha=\sqrt[3]{2}$, se busca el inverso de $\alpha^2$. Como $\alpha^2·\alpha=\alpha^3=2$, se tiene $(\alpha^2)^{-1}=\frac{\alpha}{2}$, es decir, $(\sqrt[3]{4})^{-1}=\frac{1}{2}\sqrt[3]{2}$.
