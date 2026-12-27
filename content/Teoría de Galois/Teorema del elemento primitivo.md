---
description: "El teorema del elemento primitivo, que dice que toda extensión finita de subcuerpos de C se genera con un solo elemento, con su demostración y los ejemplos Q(√2, √3) = Q(√2 + √3) y Q(∛2, ω)."
---
Los cuerpos que aparecen en la teoría de Galois se suelen generar con varios elementos, como $\mathbb{Q}(\sqrt{2},\sqrt{3})$ o $\mathbb{Q}(\sqrt[3]{2},\omega)$. El teorema del elemento primitivo dice que siempre basta con uno solo, bien elegido. Es una herramienta que simplifica varias demostraciones de [[Extensiones de Galois]]. Los cuerpos son subcuerpos de $\mathbb{C}$.

>[!definicion] Definición
> Si $L=K(\gamma)$, decimos que $\gamma$ es un **elemento primitivo** de la extensión $L/K$.

## El teorema

>[!general] Teorema del elemento primitivo
>>[!teorema] Teorema
>> Toda extensión finita $L/K$ tiene un elemento primitivo. Más precisamente, si $L=K(\alpha,\beta)$, entonces $L=K(\alpha+c\beta)$ para todos los $c \in K$ salvo una cantidad finita.
>
>>[!demostracion] Demostración
>> Primero el caso $L=K(\alpha,\beta)$. Sea $n=[L:K]$, y sean $\varphi_1,\dots,\varphi_n$ los $n$ homomorfismos de $L$ en $\mathbb{C}$ que dejan fijo a $K$, por la **cantidad de homomorfismos** de [[Homomorfismos hacia los complejos]]. Como cada $\varphi_i$ queda determinado por $\varphi_i(\alpha)$ y $\varphi_i(\beta)$, para $i \neq j$ se tiene $\varphi_i(\alpha) \neq \varphi_j(\alpha)$ o $\varphi_i(\beta) \neq \varphi_j(\beta)$.
>>
>> Para $c \in K$, sea $\gamma=\alpha+c\beta$, de modo que $\varphi_i(\gamma)=\varphi_i(\alpha)+c\,\varphi_i(\beta)$. Si $\varphi_i(\gamma)=\varphi_j(\gamma)$ con $i \neq j$, entonces $\varphi_i(\alpha)-\varphi_j(\alpha)=-c\big(\varphi_i(\beta)-\varphi_j(\beta)\big)$. Si $\varphi_i(\beta)=\varphi_j(\beta)$, esto daría $\varphi_i(\alpha)=\varphi_j(\alpha)$, que no puede ser. Luego $\varphi_i(\beta) \neq \varphi_j(\beta)$ y
>>
>> $$
>> c=-\frac{\varphi_i(\alpha)-\varphi_j(\alpha)}{\varphi_i(\beta)-\varphi_j(\beta)}.
>> $$
>>
>> Hay a lo más un valor malo de $c$ por cada par $i,j$, así que una cantidad finita. Como $K$ contiene a $\mathbb{Q}$, es infinito, y podemos elegir $c \in K$ que no sea ninguno de ellos. Para ese $c$, los $n$ valores $\varphi_i(\gamma)$ son distintos.
>>
>> Ahora, $K(\gamma) \subseteq L$, y las restricciones de los $\varphi_i$ a $K(\gamma)$ son $n$ homomorfismos distintos de $K(\gamma)$ en $\mathbb{C}$, porque difieren en $\gamma$. Por la **cantidad de homomorfismos**, $[K(\gamma):K] \geq n=[L:K]$. Por la [[Ley de la torre]], $[L:K(\gamma)]=1$, y por **grado uno**, $L=K(\gamma)$.
>>
>> En general, $L=K(\alpha_1,\dots,\alpha_r)$ para algunos $\alpha_i$, por ejemplo una base. Aplicando el caso anterior a $K(\alpha_1,\alpha_2)=K(\gamma_2)$, luego a $K(\gamma_2,\alpha_3)=K(\gamma_3)$, y así sucesivamente, se obtiene $L=K(\gamma_r)$.

La demostración deja un criterio práctico: **$\gamma \in L$ es un elemento primitivo de $L/K$ si y solo si sus $n=[L:K]$ imágenes por los $K$-homomorfismos de $L$ en $\mathbb{C}$ son distintas.** Si son distintas, el último párrafo de la demostración da $L=K(\gamma)$. Al revés, si $L=K(\gamma)$, cada homomorfismo queda determinado por la imagen de $\gamma$, y como hay $n$ homomorfismos distintos, hay $n$ imágenes distintas. En palabras: $\gamma$ genera todo el cuerpo justo cuando ninguna simetría "se le escapa", es decir, cuando dos homomorfismos distintos nunca coinciden en $\gamma$.

La hipótesis que se usó es que hay $n$ homomorfismos distintos, que viene de que los polinomios irreducibles no tienen raíces repetidas, y que $K$ es infinito. En característica $p$, con cuerpos infinitos, el teorema puede fallar.

## Ejemplos

**$\mathbb{Q}(\sqrt{2},\sqrt{3})$.** Con $c=1$, $\gamma=\sqrt{2}+\sqrt{3}$. Los cuatro homomorfismos mandan $\gamma$ en $\pm\sqrt{2}\pm\sqrt{3}$, que son cuatro números distintos, así que $\mathbb{Q}(\sqrt{2},\sqrt{3})=\mathbb{Q}(\sqrt{2}+\sqrt{3})$. Esto mismo se verificó a mano en un ejercicio de [[Ley de la torre]].

![[galois-elemento-primitivo-imagenes.svg|Dos rectas numéricas con puntos de cuatro colores, uno por cada homomorfismo; en la de arriba, para gamma igual a raíz de 2, los puntos turquesa y azul coinciden en raíz de 2 y los naranjo y morado coinciden en menos raíz de 2; en la de abajo, para gamma igual a raíz de 2 más raíz de 3, los cuatro puntos caen en cuatro lugares distintos: más o menos raíz de 2 más o menos raíz de 3|640]]

*Las imágenes de $\gamma$ por los cuatro homomorfismos de $\mathbb{Q}(\sqrt{2},\sqrt{3})$ en $\mathbb{C}$, un color por homomorfismo: en turquesa el que deja fijos $\sqrt{2}$ y $\sqrt{3}$, en azul el que cambia el signo de $\sqrt{3}$, en naranjo el que cambia el de $\sqrt{2}$ y en morado el que cambia ambos. Con $\gamma=\sqrt{2}$, que corresponde a $c=0$, los puntos se apilan de a dos, y $\gamma$ no es primitivo; con $\gamma=\sqrt{2}+\sqrt{3}$ son cuatro puntos distintos.*

El criterio también da el polinomio mínimo de $\gamma$: tiene grado $4$ y sus raíces son las imágenes de $\gamma$, así que es
$$
\prod_{\pm,\pm}\big(x-(\pm\sqrt{2}\pm\sqrt{3})\big)=\big(x^2-(\sqrt{2}+\sqrt{3})^2\big)\big(x^2-(\sqrt{2}-\sqrt{3})^2\big)=(x^2-5)^2-24=x^4-10x^2+1.
$$
Y se puede despejar cada generador en función de $\gamma$. Como $\gamma^3=(\sqrt{2}+\sqrt{3})^3=11\sqrt{2}+9\sqrt{3}$, se tiene $\gamma^3-9\gamma=2\sqrt{2}$, así que
$$
\sqrt{2}=\frac{\gamma^3-9\gamma}{2}, \qquad \sqrt{3}=\gamma-\sqrt{2}=\frac{11\gamma-\gamma^3}{2}.
$$
El teorema garantiza que estas fórmulas existen, aunque no diga cuáles son.

**$\mathbb{Q}(\sqrt[3]{2},\omega)$.** Los seis homomorfismos mandan $\sqrt[3]{2}$ en una de las tres raíces $\sqrt[3]{2}\,\omega^k$ de $x^3-2$, y $\omega$ en una de las dos raíces $\omega,\omega^2$ de $x^2+x+1$. Con $c=1$, las imágenes de $\gamma=\sqrt[3]{2}+\omega$ son los seis números $\sqrt[3]{2}\,\omega^k+\omega^l$, con $k \in \{0,1,2\}$ y $l \in \{1,2\}$. Son distintos. Si $\sqrt[3]{2}\,\omega^k+\omega^l=\sqrt[3]{2}\,\omega^{k'}+\omega^{l'}$ con $l=l'$, entonces $\omega^k=\omega^{k'}$ y $k=k'$. Si $l \neq l'$, entonces $\omega^{l'}-\omega^l=\pm(\omega-\omega^2)=\pm i\sqrt{3}$, que tiene módulo $\sqrt{3}$, y debe ser igual a $\sqrt[3]{2}\,(\omega^k-\omega^{k'})$. Si $k=k'$ esto es $0$, y si no, $|\omega^k-\omega^{k'}|=\sqrt{3}$, porque es la distancia entre dos vértices del triángulo equilátero de la figura de [[Cuerpo de descomposición]] con radio $1$, así que el módulo es $\sqrt[3]{2}\,\sqrt{3} \neq \sqrt{3}$. En ambos casos hay una contradicción. Luego $\mathbb{Q}(\sqrt[3]{2},\omega)=\mathbb{Q}(\sqrt[3]{2}+\omega)$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Q}(\sqrt{2},i)=\mathbb{Q}(\sqrt{2}+i)$.
>>[!demostracion]- Solución
>> Los cuatro homomorfismos de $\mathbb{Q}(\sqrt{2},i)$ en $\mathbb{C}$ mandan $\sqrt{2}$ en $\pm\sqrt{2}$ e $i$ en $\pm i$, así que mandan $\sqrt{2}+i$ en $\pm\sqrt{2} \pm i$, que son cuatro números distintos, porque tienen distinta parte real o distinta parte imaginaria. Por el argumento de la demostración, $[\mathbb{Q}(\sqrt{2}+i):\mathbb{Q}] \geq 4=[\mathbb{Q}(\sqrt{2},i):\mathbb{Q}]$, así que los cuerpos son iguales.

>[!ejercicio] Ejercicio
> ¿Por qué no sirve $c=0$ en el teorema para $\mathbb{Q}(\sqrt{2},\sqrt{3})$? ¿Y $c=-1$?
>>[!demostracion]- Solución
>> Con $c=0$, $\gamma=\sqrt{2}$, y $\mathbb{Q}(\sqrt{2}) \neq \mathbb{Q}(\sqrt{2},\sqrt{3})$: los homomorfismos que solo cambian el signo de $\sqrt{3}$ coinciden en $\gamma$. Con $c=-1$, $\gamma=\sqrt{2}-\sqrt{3}$, y sus cuatro imágenes $\pm\sqrt{2}\mp\sqrt{3}$ son distintas, así que $c=-1$ sí sirve.
