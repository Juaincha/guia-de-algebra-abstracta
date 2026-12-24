---
description: "Por qué la suma, el producto y el cociente de números algebraicos son algebraicos, aunque no sea fácil encontrar su polinomio: los números algebraicos forman un cuerpo, de grado infinito sobre Q, y todo polinomio con coeficientes algebraicos tiene sus raíces ahí."
---
Los números $\sqrt{2}$ y $\sqrt{3}$ son algebraicos sobre $\mathbb{Q}$, como raíces de $x^2-2$ y $x^2-3$. ¿Lo es $\sqrt{2}+\sqrt{3}$? Sí: si $\gamma=\sqrt{2}+\sqrt{3}$, entonces $\gamma^2=5+2\sqrt{6}$, así que $(\gamma^2-5)^2=24$, y $\gamma$ es raíz de $x^4-10x^2+1$. Para $\sqrt{2}+\sqrt[3]{5}$ o $\sqrt[3]{2}·\sqrt[5]{7}$ la cuenta se vuelve larga, y no está claro que siempre se pueda hacer. En este artículo vemos que sí se puede, con un argumento que no calcula ningún polinomio: solo usa grados y la [[Ley de la torre]].

En todo el artículo, $K \subseteq L$ son cuerpos, y algebraico significa algebraico sobre $K$, como en [[Elementos algebraicos y polinomio mínimo]].

## Los algebraicos forman un cuerpo

>[!general] Sumas y productos de algebraicos
>>[!teorema] Teorema
>> Si $\alpha,\beta \in L$ son algebraicos sobre $K$, entonces $\alpha+\beta$, $\alpha-\beta$, $\alpha\beta$ y, si $\beta \neq 0$, $\alpha/\beta$ también lo son.
>
>>[!demostracion] Demostración
>> Sea $m$ el grado de $\alpha$ sobre $K$ y $n$ el de $\beta$. Por la **base de K(α)**, $[K(\alpha):K]=m$. Como $\beta$ es algebraico sobre $K$, también lo es sobre $K(\alpha)$, con el mismo polinomio, porque $K \subseteq K(\alpha)$. Su polinomio mínimo sobre $K(\alpha)$ divide a ese polinomio, por el **polinomio mínimo**, así que su grado sobre $K(\alpha)$ es a lo más $n$. Además, $K(\alpha,\beta)=K(\alpha)(\beta)$, porque los dos son el subcuerpo más pequeño de $L$ que contiene a $K$, a $\alpha$ y a $\beta$. Por la **base de K(α)** aplicada sobre $K(\alpha)$, $[K(\alpha,\beta):K(\alpha)] \leq n$, y por la **ley de la torre**,
>>
>> $$
>> [K(\alpha,\beta):K]=[K(\alpha,\beta):K(\alpha)]·[K(\alpha):K] \leq nm.
>> $$
>>
>> El cuerpo $K(\alpha,\beta)$ contiene a $\alpha+\beta$, $\alpha-\beta$, $\alpha\beta$ y $\alpha/\beta$, y es una extensión finita de $K$. Por **las extensiones finitas son algebraicas**, todos sus elementos son algebraicos.

La demostración da además una cota: el grado de $\alpha+\beta$ es a lo más $mn$, porque divide a $[K(\alpha,\beta):K]$. Para $\sqrt{2}+\sqrt{3}$ la cota es $4$, y el polinomio $x^4-10x^2+1$ que encontramos tiene ese grado. La cota no siempre se alcanza: $\sqrt{2}$ y $\sqrt{8}$ tienen grado $2$, y su suma $3\sqrt{2}$ también tiene grado $2$, no $4$, porque $\sqrt{8}=2\sqrt{2}$ ya está en $\mathbb{Q}(\sqrt{2})$; y $\sqrt{2}+(-\sqrt{2})=0$ tiene grado $1$.

Lo valioso de la demostración es que no construye ningún polinomio. Saber que $\sqrt{2}+\sqrt[3]{5}$ es algebraico, y de grado a lo más $6$, no requiere ninguna cuenta: basta con que $K(\alpha,\beta)$ sea un espacio vectorial de dimensión finita, porque entonces las potencias $1,\gamma,\gamma^2,\dots$ de cualquiera de sus elementos $\gamma$ terminan siendo linealmente dependientes, y una dependencia lineal entre potencias es un polinomio que se anula en $\gamma$.

>[!definicion] Definición
> El conjunto de los números complejos algebraicos sobre $\mathbb{Q}$ se escribe $\overline{\mathbb{Q}}$, y sus elementos se llaman **números algebraicos**.

Por el teorema, $\overline{\mathbb{Q}}$ es un subcuerpo de $\mathbb{C}$, por el **criterio del subcuerpo** de [[Subcuerpos y homomorfismos de cuerpos]]. Contiene a todos los cuerpos que hemos visto en las secciones de cuerpos y de Galois, como $\mathbb{Q}(\sqrt{2})$, $\mathbb{Q}(i)$ y $\mathbb{Q}(\sqrt[3]{2},\omega)$, pero no a $\mathbb{R}$ ni a $\mathbb{C}$, porque hay números reales que no son algebraicos, como vemos en [[Números trascendentes]].

![[cuerpos-numeros-algebraicos.svg|Un diagrama de cuerpos de abajo hacia arriba: Q abajo; encima, Q de raíz de 2 y Q de i; encima, los algebraicos reales y Q barra; arriba de todo, R y C; líneas unen cada cuerpo con los que lo contienen|480]]

*Algunos subcuerpos de $\mathbb{C}$. Los números algebraicos $\overline{\mathbb{Q}}$ están entre los cuerpos de grado finito sobre $\mathbb{Q}$ y los complejos.*

## Grado infinito

$\overline{\mathbb{Q}}$ no es una extensión finita de $\mathbb{Q}$: para cada $n$, el número $\sqrt[n]{2}$ es algebraico de grado $n$, porque $x^n-2$ es irreducible por el **criterio de Eisenstein** con $p=2$, de [[Polinomios irreducibles]]. Si fuera $[\overline{\mathbb{Q}}:\mathbb{Q}]=N$, por **el grado de un elemento divide al de la extensión** de [[Ley de la torre]], todo $n$ dividiría a $N$, lo cual es imposible.

## Algebraico sobre algebraico

Un número que es raíz de un polinomio cuyos coeficientes son algebraicos, como $\sqrt{1+\sqrt{2}}$, es raíz de $x^2-(1+\sqrt{2})$. ¿Es algebraico sobre $\mathbb{Q}$?

>[!general] Algebraico sobre algebraicos es algebraico
>>[!teorema] Teorema
>> Si $\gamma$ es raíz de un polinomio $c_0+c_1x+\cdots+c_nx^n$ distinto de $0$ cuyos coeficientes $c_i$ son algebraicos sobre $K$, entonces $\gamma$ es algebraico sobre $K$.
>
>>[!demostracion] Demostración
>> Sea $F=K(c_0,\dots,c_n)$. Agreguemos los coeficientes de a uno: $F_0=K$ y $F_{i+1}=F_i(c_i)$, de modo que $F_{n+1}=F$. Cada $c_i$ es algebraico sobre $K$, así que también sobre $F_i \supseteq K$, y por la **base de K(α)**, $[F_{i+1}:F_i]$ es finito. Por la **ley de la torre**, aplicada paso a paso, $[F:K]=[F_{n+1}:F_n]\cdots[F_1:F_0]$ es finito. Como $\gamma$ es raíz de un polinomio con coeficientes en $F$, es algebraico sobre $F$, y $[F(\gamma):F]$ es finito. Por la **ley de la torre**, $[F(\gamma):K]$ es finito, y por **las extensiones finitas son algebraicas**, $\gamma$ es algebraico sobre $K$.

Con esto, $\overline{\mathbb{Q}}$ tiene una propiedad que $\mathbb{Q}$ y $\mathbb{R}$ no tienen: todo polinomio con coeficientes en $\overline{\mathbb{Q}}$ tiene todas sus raíces en $\overline{\mathbb{Q}}$. En efecto, por el [[Teorema fundamental del álgebra]], sus raíces están en $\mathbb{C}$, y por el teorema son algebraicas. Un cuerpo con esta propiedad se llama **algebraicamente cerrado**: $\mathbb{C}$ lo es, y $\overline{\mathbb{Q}}$ es el más pequeño que contiene a $\mathbb{Q}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra un polinomio con coeficientes enteros que tenga a $\sqrt{2}+i$ como raíz.
>>[!demostracion]- Solución
>> Si $\gamma=\sqrt{2}+i$, entonces $\gamma-\sqrt{2}=i$, y elevando al cuadrado, $\gamma^2-2\sqrt{2}\gamma+2=-1$, es decir, $\gamma^2+3=2\sqrt{2}\gamma$. Elevando otra vez, $(\gamma^2+3)^2=8\gamma^2$, y $\gamma$ es raíz de $x^4-2x^2+9$.

>[!ejercicio] Ejercicio
> Demuestra que si $\alpha$ es algebraico y $\tau$ es trascendente sobre $K$, entonces $\alpha+\tau$ es trascendente.
>>[!demostracion]- Solución
>> Si $\alpha+\tau$ fuera algebraico, entonces $\tau=(\alpha+\tau)-\alpha$ sería una resta de algebraicos, y por **sumas y productos de algebraicos**, sería algebraico.

>[!ejercicio] Ejercicio
> Demuestra que el grado de $\sqrt{2}+\sqrt[3]{2}$ sobre $\mathbb{Q}$ es $6$.
>>[!demostracion]- Solución
>> Sea $F=\mathbb{Q}(\sqrt{2},\sqrt[3]{2})$. Sus subcuerpos $\mathbb{Q}(\sqrt{2})$ y $\mathbb{Q}(\sqrt[3]{2})$ tienen grados $2$ y $3$, que dividen a $[F:\mathbb{Q}]$, así que $6 \mid [F:\mathbb{Q}] \leq 6$ y el grado es $6$. Sea $\gamma=\sqrt{2}+\sqrt[3]{2} \in F$. Entonces $(\gamma-\sqrt{2})^3=2$ dice que $\sqrt[3]{2}=\gamma-\sqrt{2} \in \mathbb{Q}(\gamma,\sqrt{2})$, así que $F=\mathbb{Q}(\gamma,\sqrt{2})$ y $[F:\mathbb{Q}(\gamma)] \leq 2$. Además, desarrollando $(\gamma-\sqrt{2})^3=2$ y despejando, $\sqrt{2}=\frac{\gamma^3+6\gamma-2}{3\gamma^2+2} \in \mathbb{Q}(\gamma)$, así que $F=\mathbb{Q}(\gamma)$ y el grado de $\gamma$ es $6$.
