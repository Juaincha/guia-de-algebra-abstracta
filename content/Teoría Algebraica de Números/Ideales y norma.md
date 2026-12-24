---
description: "Los ideales del anillo de enteros de un cuerpo cuadrático: son módulos libres de rango 2, tienen índice finito, su norma es el tamaño del cociente, la norma de un ideal principal es la norma de su generador, y los ideales primos distintos de cero son maximales."
---
Para recuperar la factorización única, Dedekind propuso factorizar ideales en vez de elementos. Antes de hacerlo hay que entender cómo son los ideales de un anillo de enteros, y la herramienta principal es contar: cada ideal distinto de cero deja un cociente finito, y el tamaño de ese cociente, la norma del ideal, hace el papel que la norma de los elementos hacía en [[Unidades y factorización]]. En todo el artículo, $\mathcal{O}$ es el anillo de enteros de un cuerpo cuadrático $\mathbb{Q}(\sqrt{d})$, como en [[Cuerpos cuadráticos]].

## Repaso

- $\mathcal{O}=\mathbb{Z}+\mathbb{Z}\theta$, con $\theta=\sqrt{d}$ o $\theta=\frac{1+\sqrt{d}}{2}$ según $d$ módulo $4$, por el **anillo de enteros de un cuerpo cuadrático**. Así, $1,\theta$ es una base, y $\mathcal{O} \cong \mathbb{Z}^2$ como grupo abeliano.
- Por el ejercicio sobre submódulos de [[Teorema de estructura de módulos]], todo subgrupo de $\mathbb{Z}^2$ es un $\mathbb{Z}$-módulo libre de rango a lo más $2$.
- Por la [[Forma normal de Smith]], si $A$ es una matriz entera de $2 \times 2$ con $\det A \neq 0$, el cociente $\mathbb{Z}^2/A\mathbb{Z}^2$ tiene $|\det A|$ elementos: su forma normal de Smith es $\mathrm{diag}(d_1,d_2)$, el cociente es $\mathbb{Z}_{d_1} \oplus \mathbb{Z}_{d_2}$, y $d_1d_2=\pm\det A$, porque las operaciones elementales cambian el determinante a lo más por un signo.

## Los ideales tienen índice finito

>[!general] Ideales de un anillo de enteros
>>[!teorema] Teorema
>> Sea $I \neq \{0\}$ un ideal de $\mathcal{O}$. Luego:
>> 1. $I$ contiene un entero $m \geq 1$, y el cociente $\mathcal{O}/I$ es finito.
>> 2. Como grupo abeliano, $I$ es libre de rango $2$: $I=\mathbb{Z}\beta_1+\mathbb{Z}\beta_2$ para algunos $\beta_1,\beta_2$.
>> 3. $\mathcal{O}$ es noetheriano.
>
>>[!demostracion] Demostración
>> 1. Sea $\alpha \in I$ distinto de $0$. Como $\bar{\alpha} \in \mathcal{O}$, se tiene $N(\alpha)=\alpha\bar{\alpha} \in I$, que es un entero distinto de $0$; sea $m=|N(\alpha)|$. Entonces $I \supseteq m\mathcal{O}=m\mathbb{Z}+m\mathbb{Z}\theta$, y $\mathcal{O}/m\mathcal{O} \cong \mathbb{Z}_m \oplus \mathbb{Z}_m$ tiene $m^2$ elementos. Como $\mathcal{O}/I$ es un cociente de $\mathcal{O}/m\mathcal{O}$, tiene a lo más $m^2$ elementos.
>> 2. Como subgrupo de $\mathcal{O} \cong \mathbb{Z}^2$, $I$ es libre de rango a lo más $2$, y contiene a $m$ y a $m\theta$, que son independientes, así que su rango es $2$.
>> 3. Por la parte 2, todo ideal está generado, incluso como grupo, por dos elementos.

>[!definicion] Definición
> La **norma** de un ideal $I \neq \{0\}$ de $\mathcal{O}$ es $N(I)=|\mathcal{O}/I|$, la cantidad de clases del cociente.

>[!general] Norma de un ideal principal
>>[!teorema] Teorema
>> Si $\alpha \in \mathcal{O}$ no es $0$, entonces $N(\langle \alpha \rangle)=|N(\alpha)|$.
>
>>[!demostracion] Demostración
>> El ideal $\langle \alpha \rangle=\alpha\mathcal{O}$ es la imagen de $\mathcal{O}$ por la función $\mathbb{Z}$-lineal $\mu(x)=\alpha x$. Sea $A$ la matriz de $\mu$ en la base $1,\theta$; entonces $\mathcal{O}/\alpha\mathcal{O} \cong \mathbb{Z}^2/A\mathbb{Z}^2$ tiene $|\det A|$ elementos. El determinante de $\mu$ no depende de la base de $\mathbb{Q}(\sqrt{d})$ en que se calcule, porque cambiar de base es conjugar por una matriz invertible. En la base $1,\sqrt{d}$, con $\alpha=a+b\sqrt{d}$, se tiene $\mu(1)=a+b\sqrt{d}$ y $\mu(\sqrt{d})=db+a\sqrt{d}$, así que
>>
>> $$
>> \det A=\det\begin{pmatrix} a & db \\ b & a \end{pmatrix}=a^2-db^2=N(\alpha).
>> $$

Por ejemplo, en $\mathbb{Z}[i]$, el cociente por $\langle 1+i \rangle$ tiene $N(1+i)=2$ elementos, y en $\mathbb{Z}[\sqrt{-5}]$, el cociente por $\langle 2 \rangle$ tiene $N(2)=4$. Este último se puede ver a mano: $a+b\sqrt{-5}$ y $a'+b'\sqrt{-5}$ están en la misma clase cuando su diferencia es múltiplo de $2$, es decir, cuando $a \equiv a'$ y $b \equiv b' \pmod 2$. Las cuatro clases son las de $0$, $1$, $\sqrt{-5}$ y $1+\sqrt{-5}$, según la paridad de $a$ y de $b$. La figura de [[Teorema de estructura de módulos]] muestra un caso más: identificando $a+bi$ con el punto $(a,b)$, los múltiplos de $2-i$ en $\mathbb{Z}[i]$ son las combinaciones enteras de $2-i$ y $i(2-i)=1+2i$, es decir, de $(2,-1)$ y $(1,2)$. Esos son los puntos naranjos de la figura, y el cociente tiene $5=N(2-i)$ clases, una por color.

## Cómo calcular la norma de un ideal

Si un ideal no es principal, su norma se calcula con la misma idea de contar puntos de una red. Supongamos que $I=\langle \alpha_1,\dots,\alpha_k \rangle$ como ideal. Sus elementos son las sumas $\sum r_j\alpha_j$ con $r_j=a_j+b_j\theta \in \mathcal{O}$, así que, **como grupo**, $I$ está generado por los $2k$ elementos $\alpha_j$ y $\theta\alpha_j$. Escribiendo cada uno en coordenadas en la base $1,\theta$, el problema es calcular el tamaño de un cociente de $\mathbb{Z}^2$, y para eso basta encontrar dos generadores del grupo y tomar el valor absoluto de su determinante, como en el repaso.

**Ejemplo.** Sea $P=\langle 2,1+\sqrt{-5} \rangle$ en $\mathbb{Z}[\sqrt{-5}]$, con $\theta=\sqrt{-5}$. Los cuatro generadores como grupo son

$$
2,\qquad 2\sqrt{-5},\qquad 1+\sqrt{-5},\qquad \sqrt{-5}(1+\sqrt{-5})=-5+\sqrt{-5},
$$

con coordenadas $(2,0)$, $(0,2)$, $(1,1)$ y $(-5,1)$. Los generadores $(0,2)$ y $(-5,1)$ sobran: $(0,2)=2(1,1)-(2,0)$ y $(-5,1)=(1,1)-3(2,0)$. Luego $P=\mathbb{Z}·2+\mathbb{Z}(1+\sqrt{-5})$, y

$$
N(P)=\left|\det\begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}\right|=2.
$$

Así, $P$ deja solo dos clases: la mitad de los puntos de $\mathbb{Z}[\sqrt{-5}]$ están en $P$, como se ve en la figura de [[El número de clases es finito]]. El primer ejercicio describe exactamente cuáles.

## Ideales primos

>[!general] Los primos son maximales
>>[!teorema] Teorema
>> Todo ideal primo $P \neq \{0\}$ de $\mathcal{O}$ es maximal, y contiene a exactamente un primo $p$ de $\mathbb{Z}$. Además, $N(P)$ es $p$ o $p^2$.
>
>>[!demostracion] Demostración
>> Por [[Ideales primos y maximales]], $\mathcal{O}/P$ es un dominio, y es finito por los **ideales de un anillo de enteros**. Un dominio finito $D$ es un cuerpo: para $x \neq 0$, la función $y \mapsto xy$ es inyectiva, porque $xy=xy'$ implica $y=y'$, y como $D$ es finito, es sobreyectiva, así que $xy=1$ para algún $y$. Luego $P$ es maximal.
>>
>> $P \cap \mathbb{Z}$ es un ideal primo de $\mathbb{Z}$, no nulo porque contiene a $|N(\alpha)|$ para cualquier $\alpha \in P$ distinto de $0$. Luego $P \cap \mathbb{Z}=p\mathbb{Z}$ para un primo $p$. Como $p\mathcal{O} \subseteq P$, $\mathcal{O}/P$ es un cociente de $\mathcal{O}/p\mathcal{O}$, que tiene $p^2$ elementos, así que $N(P) \leq p^2$. Además, las clases de los enteros forman dentro de $\mathcal{O}/P$ una copia de $\mathbb{Z}/(P \cap \mathbb{Z})=\mathbb{Z}_p$, y el cuerpo $\mathcal{O}/P$ es un espacio vectorial sobre $\mathbb{Z}_p$. Si tiene dimensión $k$, tiene $p^k$ elementos, como en [[Cuerpos finitos]]. Con $1 \leq p^k \leq p^2$ y $k \geq 1$, queda $N(P)=p$ o $N(P)=p^2$.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $P=\langle 2,1+\sqrt{-5} \rangle$ en $\mathbb{Z}[\sqrt{-5}]$. Demuestra que $P=\{a+b\sqrt{-5} \mid a \equiv b \pmod 2\}$ y que $N(P)=2$.
>>[!demostracion]- Solución
>> Sea $Q=\{a+b\sqrt{-5} \mid a \equiv b \pmod 2\}$. Contiene a $2$ y a $1+\sqrt{-5}$, y es un ideal: es un subgrupo, y multiplicar por $\sqrt{-5}$ manda $a+b\sqrt{-5}$ en $-5b+a\sqrt{-5}$, con $-5b \equiv b \equiv a \pmod 2$. Luego $P \subseteq Q$. Al revés, si $a \equiv b \pmod 2$, entonces $a+b\sqrt{-5}=b(1+\sqrt{-5})+(a-b)$, con $a-b$ par, así que está en $P$. El cociente tiene dos clases, la de $0$ y la de $1$, porque todo elemento con $a \not\equiv b$ difiere de $1$ en un elemento de $Q$.

>[!ejercicio] Ejercicio
> Demuestra que el ideal $P$ del ejercicio anterior no es principal.
>>[!demostracion]- Solución
>> Si $P=\langle \alpha \rangle$, por la **norma de un ideal principal**, $|N(\alpha)|=N(P)=2$, pero ningún elemento de $\mathbb{Z}[\sqrt{-5}]$ tiene norma $2$, porque $a^2+5b^2=2$ no tiene soluciones enteras.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Z}[i]/\langle 3 \rangle$ es un cuerpo con $9$ elementos.
>>[!demostracion]- Solución
>> Tiene $N(3)=9$ elementos. Por [[Enteros de Gauss]], $3$ es primo en $\mathbb{Z}[i]$, porque $3 \equiv 3 \pmod 4$, así que $\langle 3 \rangle$ es un ideal primo, distinto de cero, y por **los primos son maximales**, el cociente es un cuerpo.
