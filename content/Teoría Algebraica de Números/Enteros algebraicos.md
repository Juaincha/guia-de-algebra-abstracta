---
description: "Los enteros algebraicos, que son las raíces complejas de los polinomios mónicos con coeficientes enteros, por qué los únicos racionales entre ellos son los enteros, y por qué sus sumas y productos también son enteros algebraicos."
---
Los enteros de Gauss $a+bi$ se parecen a los enteros, pero viven en $\mathbb{C}$. La teoría algebraica de números busca, dentro de cada cuerpo de números como $\mathbb{Q}(i)$ o $\mathbb{Q}(\sqrt{-5})$, los elementos que se comportan como enteros, para hacer aritmética con ellos: divisibilidad, primos y factorizaciones. En toda la sección, los números son complejos.

## Repaso

Un número $\alpha \in \mathbb{C}$ es **algebraico** si es raíz de un polinomio no nulo con coeficientes en $\mathbb{Q}$, como en [[Elementos algebraicos y polinomio mínimo]]. Un polinomio es **mónico** si su coeficiente principal es $1$. Por el **criterio de las raíces**, de [[Polinomios irreducibles]], si $\frac{p}{q}$, con $\mathrm{mcd}(p,q)=1$, es raíz de $a_nx^n+\cdots+a_0 \in \mathbb{Z}[x]$, entonces $p \mid a_0$ y $q \mid a_n$.

## La definición

>[!definicion] Definición
> Un número $\alpha \in \mathbb{C}$ es un **entero algebraico** si es raíz de un polinomio mónico con coeficientes enteros.

**Ejemplos.**
- Todo $n \in \mathbb{Z}$, raíz de $x-n$.
- $i$, raíz de $x^2+1$, y $\sqrt{2}$, raíz de $x^2-2$.
- $\sqrt{-5}$, raíz de $x^2+5$, y la raíz cúbica de la unidad $\omega=\frac{-1+\sqrt{-3}}{2}$, raíz de $x^2+x+1$.
- $\varphi=\frac{1+\sqrt{5}}{2}$, la razón áurea, raíz de $x^2-x-1$, aunque tiene un $2$ en el denominador.

**¿Por qué mónico?** Todo número algebraico es raíz de un polinomio con coeficientes enteros, porque basta multiplicar el polinomio por un denominador común. Por ejemplo, $\frac{1}{2}$ es raíz de $2x-1$. Si en la definición pidiéramos solo coeficientes enteros, todo número algebraico sería "entero", incluido $\frac{1}{2}$, y la palabra no diría nada. Pedir coeficiente principal $1$ es lo que impide dividir: en $x^n+a_{n-1}x^{n-1}+\cdots+a_0=0$, la potencia más alta de $\alpha$ se escribe con las más bajas usando solo sumas y productos de enteros, sin divisiones. Esa es la propiedad que usan todas las demostraciones de este artículo.

La diferencia entre los algebraicos y los enteros algebraicos es solo un denominador, como entre $\mathbb{Q}$ y $\mathbb{Z}$:

>[!general] Limpiar denominadores
>>[!teorema] Teorema
>> Si $\alpha$ es raíz de $a_nx^n+a_{n-1}x^{n-1}+\cdots+a_0 \in \mathbb{Z}[x]$ con $a_n \neq 0$, entonces $a_n\alpha$ es un entero algebraico.
>
>>[!demostracion] Demostración
>> Multiplicamos la igualdad $a_n\alpha^n+a_{n-1}\alpha^{n-1}+\cdots+a_1\alpha+a_0=0$ por $a_n^{n-1}$ y escribimos $\beta=a_n\alpha$:
>>
>> $$
>> \beta^n+a_{n-1}\beta^{n-1}+a_{n-2}a_n\,\beta^{n-2}+\cdots+a_1a_n^{n-2}\,\beta+a_0a_n^{n-1}=0.
>> $$
>>
>> Así, $\beta$ es raíz de un polinomio mónico con coeficientes enteros.

Por ejemplo, $\alpha=\frac{1+\sqrt{3}}{2}$ es raíz de $2x^2-2x-1$, y el teorema dice que $2\alpha=1+\sqrt{3}$ es raíz de $x^2-2x-2$. En efecto, $(1+\sqrt{3})^2-2(1+\sqrt{3})-2=4+2\sqrt{3}-2-2\sqrt{3}-2=0$.

>[!general] Los enteros algebraicos racionales son enteros
>>[!teorema] Teorema
>> Si $r \in \mathbb{Q}$ es un entero algebraico, entonces $r \in \mathbb{Z}$.
>
>>[!demostracion] Demostración
>> Sea $r=\frac{p}{q}$ con $\mathrm{mcd}(p,q)=1$ y $q>0$, raíz de un polinomio mónico $x^n+\cdots+a_0 \in \mathbb{Z}[x]$. Por el **criterio de las raíces**, $q$ divide al coeficiente principal, que es $1$, así que $q=1$ y $r=p \in \mathbb{Z}$.

Así, $\frac{1}{2}$ no es un entero algebraico, y la palabra "entero" es justa: dentro de $\mathbb{Q}$, los enteros algebraicos son los enteros de siempre.

## Un criterio con módulos

Para ver que la suma y el producto de enteros algebraicos son enteros algebraicos, conviene un criterio que no pida encontrar el polinomio. Un **$\mathbb{Z}$-submódulo** de $\mathbb{C}$ es un subgrupo de $(\mathbb{C},+)$, como en [[Definición de módulo]]; es **finitamente generado** si es de la forma $\mathbb{Z}m_1+\cdots+\mathbb{Z}m_k$.

La idea se ve con la razón áurea $\varphi$, que cumple $\varphi^2=\varphi+1$. Sea $M=\mathbb{Z}+\mathbb{Z}\varphi$, las combinaciones enteras de $1$ y $\varphi$. Multiplicar por $\varphi$ no se sale de $M$: $\varphi·1=\varphi$ y $\varphi·\varphi=1+\varphi$. Al revés, si uno sabe solo eso, puede recuperar el polinomio: escribiendo $\varphi·(1,\varphi)=(\varphi,1+\varphi)$ con la matriz $A=\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$, el número $\varphi$ es un valor propio de $A$, y $\det(xI-A)=x^2-x-1$. El criterio dice que esto funciona siempre.

>[!general] Criterio del módulo
>>[!teorema] Teorema
>> Un número $\alpha$ es un entero algebraico si y solo si existe un $\mathbb{Z}$-submódulo finitamente generado $M \neq \{0\}$ de $\mathbb{C}$ con $\alpha M \subseteq M$.
>
>>[!demostracion] Demostración
>> _Si $\alpha$ es raíz de $x^n+a_{n-1}x^{n-1}+\cdots+a_0$._ Sea $M=\mathbb{Z}+\mathbb{Z}\alpha+\cdots+\mathbb{Z}\alpha^{n-1}$. Multiplicar por $\alpha$ manda cada $\alpha^j$ con $j<n-1$ en $\alpha^{j+1} \in M$, y $\alpha^{n-1}$ en $\alpha^n=-a_{n-1}\alpha^{n-1}-\cdots-a_0 \in M$.
>>
>> _Si existe $M=\mathbb{Z}m_1+\cdots+\mathbb{Z}m_k$._ Como $\alpha m_i \in M$, se tiene $\alpha m_i=\sum_ja_{ij}m_j$ con $a_{ij} \in \mathbb{Z}$. Sea $A=(a_{ij})$ y sea $v=(m_1,\dots,m_k) \neq 0$. Entonces $(\alpha I-A)v=0$, así que la matriz $\alpha I-A$ no es invertible y $\det(\alpha I-A)=0$. Desarrollando el determinante, $\det(xI-A)$ es un polinomio mónico de grado $k$ con coeficientes enteros, y $\alpha$ es raíz de él.

>[!general] Los enteros algebraicos forman un anillo
>>[!teorema] Teorema
>> Si $\alpha$ y $\beta$ son enteros algebraicos, también lo son $\alpha+\beta$, $\alpha-\beta$ y $\alpha\beta$.
>
>>[!demostracion] Demostración
>> Sean $n$ y $m$ los grados de polinomios mónicos con coeficientes enteros de los que $\alpha$ y $\beta$ son raíces. Sea $M$ el $\mathbb{Z}$-submódulo generado por los $nm$ productos $\alpha^i\beta^j$ con $0 \leq i<n$ y $0 \leq j<m$, que contiene a $1$. Veamos que multiplicar un generador por $\alpha$ no se sale de $M$. Si $i<n-1$, entonces $\alpha·\alpha^i\beta^j=\alpha^{i+1}\beta^j$ es otro generador. Si $i=n-1$, escribiendo el polinomio de $\alpha$ como $x^n+a_{n-1}x^{n-1}+\cdots+a_0$,
>>
>> $$
>> \alpha·\alpha^{n-1}\beta^j=\alpha^n\beta^j=-a_{n-1}\alpha^{n-1}\beta^j-\cdots-a_1\alpha\beta^j-a_0\beta^j,
>> $$
>>
>> que es una combinación entera de generadores. Lo mismo vale con $\beta$, usando su polinomio. Luego $\alpha M \subseteq M$ y $\beta M \subseteq M$, y por lo tanto $(\alpha \pm \beta)M \subseteq M$ y $\alpha\beta M \subseteq M$. Por el **criterio del módulo**, los tres son enteros algebraicos.

La demostración da un método para encontrar el polinomio, aunque no lo conozcamos. Por ejemplo, para $\gamma=i+\sqrt{2}$, el módulo es $M=\mathbb{Z}+\mathbb{Z}i+\mathbb{Z}\sqrt{2}+\mathbb{Z}i\sqrt{2}$, y multiplicando cada generador por $\gamma$:

$$
\gamma·1=i+\sqrt{2},\qquad \gamma·i=-1+i\sqrt{2},\qquad \gamma·\sqrt{2}=2+i\sqrt{2},\qquad \gamma·i\sqrt{2}=2i-\sqrt{2}.
$$

Escribiendo los coeficientes en filas, en el orden $1,i,\sqrt{2},i\sqrt{2}$, se obtiene la matriz $A$ de la segunda parte del **criterio del módulo**, y

$$
A=\begin{pmatrix} 0 & 1 & 1 & 0 \\ -1 & 0 & 0 & 1 \\ 2 & 0 & 0 & 1 \\ 0 & 2 & -1 & 0 \end{pmatrix}, \qquad \det(xI-A)=x^4-2x^2+9.
$$

Se puede comprobar directamente: $\gamma^2=1+2\sqrt{2}\,i$, así que $(\gamma^2-1)^2=-8$, es decir, $\gamma^4-2\gamma^2+9=0$.

Así, para cada cuerpo $K$ que es una extensión finita de $\mathbb{Q}$, el conjunto $\mathcal{O}_K$ de los enteros algebraicos que están en $K$ es un subanillo de $K$. Se llama el **anillo de enteros** de $K$, y es el protagonista de la sección. Por el primer teorema, $\mathcal{O}_{\mathbb{Q}}=\mathbb{Z}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Encuentra un polinomio mónico con coeficientes enteros que tenga a $\sqrt{2}+\sqrt{3}$ como raíz.
>>[!demostracion]- Solución
>> Sea $\alpha=\sqrt{2}+\sqrt{3}$. Entonces $\alpha^2=5+2\sqrt{6}$, así que $(\alpha^2-5)^2=24$, es decir, $\alpha^4-10\alpha^2+1=0$. El polinomio es $x^4-10x^2+1$.

>[!ejercicio] Ejercicio
> Demuestra que $\frac{1+\sqrt{3}}{2}$ no es un entero algebraico.
>>[!demostracion]- Solución
>> Sea $\alpha=\frac{1+\sqrt{3}}{2}$. Si fuera entero algebraico, también lo sería su conjugado $\alpha'=\frac{1-\sqrt{3}}{2}$, que es raíz del mismo polinomio, porque el automorfismo $\sqrt{3} \mapsto -\sqrt{3}$ de $\mathbb{Q}(\sqrt{3})$ fija los coeficientes enteros. Entonces $\alpha\alpha'=\frac{1-3}{4}=-\frac{1}{2}$ sería un entero algebraico racional, lo que contradice que **los enteros algebraicos racionales son enteros**.

>[!ejercicio] Ejercicio
> Demuestra que si $\alpha$ es un entero algebraico, también lo es $\sqrt{\alpha}$ (cualquiera de las dos raíces cuadradas).
>>[!demostracion]- Solución
>> Si $\alpha$ es raíz de un polinomio mónico $f(x) \in \mathbb{Z}[x]$, entonces $\sqrt{\alpha}$ es raíz de $f(x^2)$, que también es mónico con coeficientes enteros.
