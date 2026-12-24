---
description: "Los cuerpos cuadráticos Q(√d), su conjugación, la norma y la traza, y el cálculo de su anillo de enteros: Z[√d] si d ≡ 2 o 3 módulo 4, y Z[(1+√d)/2] si d ≡ 1 módulo 4."
---
Los ejemplos más simples de cuerpos de números son los de grado $2$ sobre $\mathbb{Q}$. En ellos todo se puede calcular a mano, y aun así aparecen todos los fenómenos de la teoría: anillos de enteros que no son los que uno espera, unidades infinitas y factorizaciones que no son únicas.

## Los cuerpos

Sea $d \neq 0,1$ un entero **libre de cuadrados**: ningún primo al cuadrado lo divide. Por ejemplo, $d=-1,2,-5$, pero no $d=8$, porque $\sqrt{8}=2\sqrt{2}$ da el mismo cuerpo que $d=2$. El **cuerpo cuadrático** es

$$
\mathbb{Q}(\sqrt{d})=\{a+b\sqrt{d} \mid a,b \in \mathbb{Q}\},
$$

donde, si $d<0$, $\sqrt{d}=\sqrt{|d|}\,i$. Por [[Extensiones y grado]], tiene grado $2$ sobre $\mathbb{Q}$, con base $1,\sqrt{d}$, porque $\sqrt{d} \notin \mathbb{Q}$. Si $d<0$ se llama **imaginario**, y si $d>0$, **real**.

La **conjugación** $\sigma(a+b\sqrt{d})=a-b\sqrt{d}$ es un automorfismo de $\mathbb{Q}(\sqrt{d})$, por [[Automorfismos de cuerpos]]: respeta sumas, y respeta productos porque $\sqrt{d}$ y $-\sqrt{d}$ tienen el mismo cuadrado. Escribimos $\bar{\alpha}=\sigma(\alpha)$; si $d<0$, es la conjugación compleja.

>[!definicion] Definición
> Para $\alpha=a+b\sqrt{d}$, la **norma** y la **traza** son
>
> $$
> N(\alpha)=\alpha\bar{\alpha}=a^2-db^2, \qquad T(\alpha)=\alpha+\bar{\alpha}=2a.
> $$

Ambas son racionales, y como $\sigma$ es un automorfismo, la norma es **multiplicativa**: $N(\alpha\beta)=\alpha\beta\bar{\alpha}\bar{\beta}=N(\alpha)N(\beta)$. Además, $\alpha$ es raíz de $(x-\alpha)(x-\bar{\alpha})=x^2-T(\alpha)x+N(\alpha)$, que tiene coeficientes racionales.

## El anillo de enteros

>[!general] Enteros y norma
>>[!teorema] Teorema
>> Sea $\alpha \in \mathbb{Q}(\sqrt{d})$. Luego $\alpha$ es un entero algebraico si y solo si $T(\alpha) \in \mathbb{Z}$ y $N(\alpha) \in \mathbb{Z}$.
>
>>[!demostracion] Demostración
>> Si la traza y la norma son enteras, $\alpha$ es raíz del polinomio mónico $x^2-T(\alpha)x+N(\alpha)$ de coeficientes enteros. Al revés, si $\alpha$ es raíz de un polinomio mónico $f \in \mathbb{Z}[x]$, entonces $\bar{\alpha}$ también lo es, porque $f(\bar{\alpha})=\sigma(f(\alpha))=0$. Luego $\bar{\alpha}$ es entero algebraico, y como **los enteros algebraicos forman un anillo**, $T(\alpha)=\alpha+\bar{\alpha}$ y $N(\alpha)=\alpha\bar{\alpha}$ son enteros algebraicos racionales. Por **los enteros algebraicos racionales son enteros**, están en $\mathbb{Z}$.

Uno esperaría que los enteros de $\mathbb{Q}(\sqrt{d})$ fueran los $a+b\sqrt{d}$ con $a,b$ enteros, pero a veces hay más. La razón áurea $\varphi=\frac{1+\sqrt{5}}{2}$ tiene traza $1$ y norma $\frac{1-5}{4}=-1$, ambas enteras, así que es un entero algebraico aunque tenga un $2$ en el denominador. En cambio, $\frac{1+\sqrt{3}}{2}$ tiene norma $\frac{1-3}{4}=-\frac{1}{2}$, y no lo es. La diferencia está en el resto de $d$ al dividir por $4$: $5 \equiv 1$ y $3 \equiv 3 \pmod 4$. El teorema que sigue muestra que eso es lo único que importa.

>[!general] Anillo de enteros de un cuerpo cuadrático
>>[!teorema] Teorema
>> Sea $\mathcal{O}$ el anillo de enteros de $\mathbb{Q}(\sqrt{d})$.
>> 1. Si $d \equiv 2$ o $d \equiv 3 \pmod 4$, entonces $\mathcal{O}=\mathbb{Z}[\sqrt{d}]=\{a+b\sqrt{d} \mid a,b \in \mathbb{Z}\}$.
>> 2. Si $d \equiv 1 \pmod 4$, entonces $\mathcal{O}=\mathbb{Z}\left[\frac{1+\sqrt{d}}{2}\right]=\left\{\frac{a+b\sqrt{d}}{2} \mid a,b \in \mathbb{Z},\ a \equiv b \pmod 2\right\}$.
>
>>[!demostracion] Demostración
>> Sea $\alpha=a+b\sqrt{d}$ con $a,b \in \mathbb{Q}$. Por **enteros y norma**, $\alpha \in \mathcal{O}$ si y solo si $2a \in \mathbb{Z}$ y $a^2-db^2 \in \mathbb{Z}$. Escribamos $a=\frac{A}{2}$ con $A \in \mathbb{Z}$. Entonces $4(a^2-db^2)=A^2-d(2b)^2$ es entero, así que $d(2b)^2 \in \mathbb{Z}$. Veamos que eso obliga a $2b \in \mathbb{Z}$. Escribamos $2b=\frac{u}{v}$ con $\mathrm{mcd}(u,v)=1$ y $v \geq 1$. Que $\frac{du^2}{v^2}$ sea entero dice que $v^2 \mid du^2$, y como $v$ no tiene factores comunes con $u$, $v^2 \mid d$. Como $d$ es libre de cuadrados, $v=1$. Así, $2b=B \in \mathbb{Z}$. La condición queda $A^2-dB^2 \equiv 0 \pmod 4$.
>>
>> Los cuadrados módulo $4$ son $0$ y $1$, según la paridad.
>> - Si $d \equiv 2$ o $3 \pmod 4$: si $B$ es impar, $A^2-dB^2 \equiv A^2-d$, que es $A^2-2$ o $A^2-3$ módulo $4$, y nunca es $0$. Luego $B$ es par, y entonces $A^2 \equiv 0$, así que $A$ es par. Es decir, $a,b \in \mathbb{Z}$.
>> - Si $d \equiv 1 \pmod 4$: la condición es $A^2 \equiv B^2 \pmod 4$, que vale si y solo si $A$ y $B$ tienen la misma paridad. Esos son los $\frac{A+B\sqrt{d}}{2}$ del enunciado, que son $\frac{A-B}{2}+B·\frac{1+\sqrt{d}}{2}$, con $\frac{A-B}{2} \in \mathbb{Z}$.
>>
>> Como $d$ es libre de cuadrados, $d \not\equiv 0 \pmod 4$, así que los casos cubren todo.

**Ejemplos.** $\mathcal{O}_{\mathbb{Q}(i)}=\mathbb{Z}[i]$, los enteros de Gauss de [[Enteros de Gauss]]. $\mathcal{O}_{\mathbb{Q}(\sqrt{-5})}=\mathbb{Z}[\sqrt{-5}]$, porque $-5 \equiv 3 \pmod 4$. En cambio, $\mathcal{O}_{\mathbb{Q}(\sqrt{-3})}=\mathbb{Z}[\omega]$ con $\omega=\frac{-1+\sqrt{-3}}{2}$, que es más grande que $\mathbb{Z}[\sqrt{-3}]$, y $\mathcal{O}_{\mathbb{Q}(\sqrt{5})}=\mathbb{Z}[\varphi]$, con la razón áurea.

![[numeros-redes-cuadraticas.svg|Dos redes de puntos en el plano complejo: a la izquierda los enteros de Gauss formando una cuadrícula de cuadrados, y a la derecha los enteros de Q de raíz de menos 3 formando una red de triángulos equiláteros, con los puntos de Z de raíz de menos 3 marcados más grandes|560]]

*A la izquierda, $\mathbb{Z}[i]$. A la derecha, $\mathbb{Z}[\omega]$: los puntos grandes forman $\mathbb{Z}[\sqrt{-3}]$, que deja fuera la mitad de los enteros del cuerpo.*

## Por qué hay que tomar todos los enteros

Podría parecer más cómodo trabajar siempre con $\mathbb{Z}[\sqrt{d}]$ y olvidarse de los denominadores. El caso $d=-3$ muestra que eso sale caro. En $\mathbb{Z}[\sqrt{-3}]$,

$$
4=2·2=(1+\sqrt{-3})(1-\sqrt{-3}).
$$

Los tres factores tienen norma $4$, y en $\mathbb{Z}[\sqrt{-3}]$ no hay elementos de norma $2$, porque $a^2+3b^2=2$ no tiene soluciones enteras. Así, ninguno se puede partir en dos factores que no sean unidades, porque las normas de esos factores tendrían que ser $2$ y $2$. Además, $2$ y $1 \pm \sqrt{-3}$ no se obtienen uno del otro multiplicando por $\pm 1$, que son las únicas unidades de $\mathbb{Z}[\sqrt{-3}]$. Son dos factorizaciones de $4$ que no tienen nada que ver.

En $\mathbb{Z}[\omega]$ el problema desaparece. El número $\frac{1+\sqrt{-3}}{2}=-\omega^2$ tiene norma $\frac{1+3}{4}=1$, así que es una unidad, y

$$
1+\sqrt{-3}=2·\frac{1+\sqrt{-3}}{2}, \qquad 1-\sqrt{-3}=2·\frac{1-\sqrt{-3}}{2},
$$

con ambos factores de la derecha unidades. Es decir, en $\mathbb{Z}[\omega]$, $1+\sqrt{-3}$ y $1-\sqrt{-3}$ son $2$ multiplicado por una unidad, y las dos factorizaciones de $4$ son la misma. De hecho, $\mathbb{Z}[\omega]$ tiene factorización única, como se ve en [[Factorización de ideales]]. Los denominadores que agrega el teorema no son un detalle técnico: son los elementos que le faltaban a $\mathbb{Z}[\sqrt{-3}]$ para que su aritmética funcione.

## Ejercicios

>[!ejercicio] Ejercicio
> ¿Cuál es el anillo de enteros de $\mathbb{Q}(\sqrt{-7})$? Verifica que $\frac{1+\sqrt{-7}}{2}$ es un entero algebraico.
>>[!demostracion]- Solución
>> $-7 \equiv 1 \pmod 4$, así que el anillo es $\mathbb{Z}\left[\frac{1+\sqrt{-7}}{2}\right]$. Para $\alpha=\frac{1+\sqrt{-7}}{2}$, $T(\alpha)=1$ y $N(\alpha)=\frac{1+7}{4}=2$, así que es raíz de $x^2-x+2$.

>[!ejercicio] Ejercicio
> Demuestra que la norma de un entero algebraico de $\mathbb{Q}(\sqrt{d})$ es un entero, y que $\alpha \in \mathcal{O}$ es una unidad de $\mathcal{O}$ si y solo si $N(\alpha)=\pm 1$.
>>[!demostracion]- Solución
>> La primera parte es **enteros y norma**. Si $\alpha\beta=1$ con $\beta \in \mathcal{O}$, entonces $N(\alpha)N(\beta)=1$ con ambos enteros, así que $N(\alpha)=\pm 1$. Al revés, si $\alpha\bar{\alpha}=\pm 1$, entonces $\alpha·(\pm\bar{\alpha})=1$, y $\pm\bar{\alpha} \in \mathcal{O}$ porque tiene la misma traza, salvo signo, y la misma norma que $\alpha$.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Z}[\sqrt{2}]$ tiene infinitas unidades.
>>[!demostracion]- Solución
>> $N(1+\sqrt{2})=1-2=-1$, así que $u=1+\sqrt{2}$ es una unidad, y también lo son todas sus potencias. Como $u>1$, las potencias $u,u^2,u^3,\dots$ son números reales distintos, cada vez más grandes. Así, a diferencia de los cuerpos cuadráticos imaginarios, los reales pueden tener infinitas unidades.
