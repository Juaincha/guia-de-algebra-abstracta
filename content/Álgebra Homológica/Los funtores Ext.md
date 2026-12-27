---
description: "Los funtores Ext, que miden cuánta exactitud pierde Hom: su definición con una resolución proyectiva, el cálculo de Ext¹(Z_n,B)=B/nB, y la demostración de que si Ext¹(C,A)=0, toda sucesión exacta 0→A→B→C→0 se parte."
---
En [[Funtores Hom]] vimos que $\mathrm{Hom}(-,B)$ es exacto a la izquierda pero no a la derecha. Los funtores $\mathrm{Ext}^n(A,B)$ miden esa falla: son la homología del complejo que se obtiene al aplicar $\mathrm{Hom}(-,B)$ a una resolución proyectiva de $A$. El primero, $\mathrm{Ext}^0$, es el mismo $\mathrm{Hom}$, y el siguiente, $\mathrm{Ext}^1$, responde a la pregunta de [[Sucesiones exactas]]: de cuántas formas se puede armar un módulo con dos piezas dadas.

## Definición

Sea $\cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} A \to 0$ una resolución proyectiva, como en [[Resoluciones proyectivas]]. Borramos $A$, como en [[Resoluciones proyectivas#Por qué se borra el módulo]], y aplicamos $\mathrm{Hom}(-,B)$, que da vuelta las flechas:
$$
0 \to \mathrm{Hom}(P_0,B) \xrightarrow{\ d_1^*\ } \mathrm{Hom}(P_1,B) \xrightarrow{\ d_2^*\ } \mathrm{Hom}(P_2,B) \to \cdots
$$
donde $d_n^*(\varphi)=\varphi \circ d_n$. Es un complejo, porque $d_{n+1}^*(d_n^*(\varphi))=\varphi \circ d_n \circ d_{n+1}=0$.

>[!definicion] Definición
> El módulo $\mathrm{Ext}^n(A,B)$ es la homología de ese complejo en $\mathrm{Hom}(P_n,B)$:
> $$
> \mathrm{Ext}^n(A,B)=\frac{\ker d_{n+1}^*}{\mathrm{Im}\,d_n^*},
> $$
> con $d_0^*=0$, de modo que $\mathrm{Ext}^0(A,B)=\ker d_1^*$.

Un teorema que no demostramos aquí asegura que, si se usa otra resolución proyectiva de $A$, se obtienen módulos isomorfos. Por eso se puede calcular $\mathrm{Ext}$ con la resolución que resulte más cómoda.

>[!general] Ext⁰ es Hom
>>[!teorema] Teorema
>> $\mathrm{Ext}^0(A,B) \cong \mathrm{Hom}(A,B)$.
>
>>[!demostracion] Demostración
>> La sucesión $P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} A \to 0$ es exacta. Por el teorema **Hom(-,N) es exacto a la izquierda**,
>> $$
>> 0 \to \mathrm{Hom}(A,B) \xrightarrow{\ \varepsilon^*\ } \mathrm{Hom}(P_0,B) \xrightarrow{\ d_1^*\ } \mathrm{Hom}(P_1,B)
>> $$
>> es exacta. Luego $\varepsilon^*$ es un isomorfismo de $\mathrm{Hom}(A,B)$ en su imagen, que es $\ker d_1^*=\mathrm{Ext}^0(A,B)$.

Si $A$ es proyectivo, la resolución $0 \to A \xrightarrow{\mathrm{id}} A \to 0$ tiene $P_n=0$ para $n \geq 1$, así que $\mathrm{Ext}^n(A,B)=0$ para todo $n \geq 1$. Los funtores $\mathrm{Ext}^n$ con $n \geq 1$ solo ven lo que tiene $A$ de no proyectivo.

## El cálculo sobre los enteros

>[!general] Ext de un grupo cíclico
>>[!teorema] Teorema
>> Sea $B$ un grupo abeliano y sea $n \geq 1$. Entonces $\mathrm{Ext}^1(\mathbb{Z}_n,B) \cong B/nB$, donde $nB=\{nb \mid b \in B\}$, y $\mathrm{Ext}^k(\mathbb{Z}_n,B)=0$ para $k \geq 2$.
>
>>[!demostracion] Demostración
>> Usamos la resolución $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z} \to \mathbb{Z}_n \to 0$. Al aplicar $\mathrm{Hom}(-,B)$ queda
>> $$
>> 0 \to \mathrm{Hom}(\mathbb{Z},B) \xrightarrow{\ d_1^*\ } \mathrm{Hom}(\mathbb{Z},B) \to 0 \to 0 \to \cdots
>> $$
>> Como en [[Funtores Hom]], $\mathrm{Hom}(\mathbb{Z},B) \cong B$ mandando $\varphi$ en $\varphi(1)$. Con esa identificación, $d_1^*(\varphi)=\varphi \circ (\cdot n)$ vale $\varphi(n)=n\varphi(1)$ en $1$, así que $d_1^*$ es multiplicar por $n$ en $B$. La homología en el segundo lugar es $B/\mathrm{Im}(\cdot n)=B/nB$, y desde el tercero en adelante todo es $0$.

Algunos casos:
- $\mathrm{Ext}^1(\mathbb{Z}_n,\mathbb{Z}) \cong \mathbb{Z}/n\mathbb{Z}=\mathbb{Z}_n$. Así, aunque $\mathrm{Hom}(\mathbb{Z}_n,\mathbb{Z})=0$, el grupo $\mathrm{Ext}^1$ detecta a $\mathbb{Z}_n$.
- $\mathrm{Ext}^1(\mathbb{Z}_n,\mathbb{Q})=\mathbb{Q}/n\mathbb{Q}=0$, porque todo racional es $n$ veces otro racional.
- $\mathrm{Ext}^1(\mathbb{Z}_2,\mathbb{Z}_2) \cong \mathbb{Z}_2/2\mathbb{Z}_2=\mathbb{Z}_2$, que tiene dos elementos.

## Ext¹ y las extensiones

El nombre $\mathrm{Ext}$ viene de **extensión**. El teorema siguiente es la conexión más directa con [[Sucesiones exactas que se parten]].

>[!general] Si Ext¹ es cero, todo se parte
>>[!teorema] Teorema
>> Si $\mathrm{Ext}^1(C,A)=0$, entonces toda sucesión exacta corta $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ se parte.
>
>>[!demostracion] Demostración
>> Sea $\cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} C \to 0$ una resolución proyectiva de $C$.
>>
>> **Un levantamiento.** Como $P_0$ es proyectivo y $g$ es sobreyectivo, existe $\alpha: P_0 \to B$ con $g \circ \alpha=\varepsilon$. Entonces $g \circ \alpha \circ d_1=\varepsilon \circ d_1=0$, así que la imagen de $\alpha \circ d_1$ está en $\ker g=\mathrm{Im}\,f$. Como $f$ es inyectivo, hay un único $\beta: P_1 \to A$ con $f \circ \beta=\alpha \circ d_1$.
>>
>> **Un elemento de Ext¹.** $f \circ \beta \circ d_2=\alpha \circ d_1 \circ d_2=0$, y como $f$ es inyectivo, $\beta \circ d_2=0$. Es decir, $\beta \in \ker d_2^*$. Como $\mathrm{Ext}^1(C,A)=0$, $\beta$ está en la imagen de $d_1^*$: existe $h: P_0 \to A$ con $\beta=h \circ d_1$.
>>
>> **La sección.** Sea $\alpha'=\alpha-f \circ h: P_0 \to B$. Entonces $\alpha' \circ d_1=\alpha \circ d_1-f \circ \beta=0$, así que $\alpha'$ se anula en $\mathrm{Im}\,d_1=\ker \varepsilon$. Como $\varepsilon$ es sobreyectivo, podemos definir $s: C \to B$ con $s(\varepsilon(p))=\alpha'(p)$: está bien definido, porque si $\varepsilon(p)=\varepsilon(p')$, entonces $p-p' \in \ker \varepsilon$ y $\alpha'(p)=\alpha'(p')$. Por último,
>> $$
>> g(s(\varepsilon(p)))=g(\alpha(p))-g(f(h(p)))=\varepsilon(p)-0,
>> $$
>> así que $g \circ s=\mathrm{id}_C$, y $s$ es una sección.

![[homologica-ext-escalera.svg|Un diagrama de dos filas. Arriba, P2, P1, P0, C y 0 unidos por d2, d1 y épsilon; abajo, 0, A, B, C y 0 unidos por f y g. Una flecha azul beta baja de P1 a A, una naranja alfa baja de P0 a B, y las dos C están unidas por una doble raya. Una flecha morada punteada h va en diagonal de P0 a A, y una flecha verde punteada s vuelve de C a B por debajo|640]]

*Arriba, la resolución proyectiva de $C$; abajo, la sucesión dada. La flecha naranja $\alpha$ levanta $\varepsilon$, la azul $\beta$ es lo que $\alpha$ induce en $P_1$, y los cuadrados conmutan. Si la clase de $\beta$ en $\mathrm{Ext}^1(C,A)$ es $0$, existe la flecha morada $h$ con $\beta=h \circ d_1$, y corrigiendo $\alpha$ por $f \circ h$ se obtiene la sección verde $s$.*

La demostración muestra algo más: a cada sucesión exacta corta le corresponde un elemento de $\mathrm{Ext}^1(C,A)$, la clase de $\beta$, y la sucesión se parte si y solo si esa clase es $0$. Si es $0$, el argumento de arriba construye una sección. Al revés, si hay una sección $s$, se puede elegir $\alpha=s \circ \varepsilon$, y entonces $\alpha \circ d_1=s \circ \varepsilon \circ d_1=0$, así que $\beta=0$.

La clase de $\beta$ no depende del levantamiento $\alpha$ elegido. Si $\alpha'$ es otro, $g \circ (\alpha-\alpha')=\varepsilon-\varepsilon=0$, así que $\alpha-\alpha'$ cae en $\ker g=\mathrm{Im}\,f$, y como $f$ es inyectivo, $\alpha-\alpha'=f \circ h$ para un homomorfismo $h: P_0 \to A$. Entonces $f \circ (\beta-\beta')=(\alpha-\alpha') \circ d_1=f \circ h \circ d_1$, y como $f$ es inyectivo, $\beta-\beta'=h \circ d_1=d_1^*(h)$, que está en la imagen de $d_1^*$. Es decir, $\beta$ y $\beta'$ dan la misma clase en $\mathrm{Ext}^1(C,A)$.

**Las dos extensiones de $\mathbb{Z}_2$ por $\mathbb{Z}_2$.** Hagamos la cuenta con $C=A=\mathbb{Z}_2$ y la resolución $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z} \xrightarrow{\varepsilon} \mathbb{Z}_2 \to 0$, con $\varepsilon$ la reducción módulo $2$. Como en el cálculo de la sección anterior, $\mathrm{Hom}(P_1,\mathbb{Z}_2)=\mathrm{Hom}(\mathbb{Z},\mathbb{Z}_2) \cong \mathbb{Z}_2$, identificando cada $\beta$ con $\beta(1)$, y $\mathrm{Ext}^1(\mathbb{Z}_2,\mathbb{Z}_2) \cong \mathbb{Z}_2/2\mathbb{Z}_2=\mathbb{Z}_2$, así que la clase de $\beta$ es simplemente $\beta(1)$.
- Para $0 \to \mathbb{Z}_2 \xrightarrow{1 \mapsto 2} \mathbb{Z}_4 \xrightarrow{g} \mathbb{Z}_2 \to 0$, con $g$ la reducción módulo $2$: el levantamiento $\alpha: \mathbb{Z} \to \mathbb{Z}_4$ tiene que cumplir $g(\alpha(1))=1$, y sirve $\alpha(1)=1$. Entonces $\alpha(d_1(1))=\alpha(2)=2$, que es $f(1)$. Luego $\beta(1)=1$, y la clase es $1 \neq 0$.
- Para $0 \to \mathbb{Z}_2 \xrightarrow{1 \mapsto (1,0)} \mathbb{Z}_2 \times \mathbb{Z}_2 \xrightarrow{(a,b) \mapsto b} \mathbb{Z}_2 \to 0$: sirve $\alpha(1)=(0,1)$, y $\alpha(2)=(0,0)=f(0)$. Luego $\beta(1)=0$, y la clase es $0$.

Con $\alpha(1)=3$ en el primer caso, o $\alpha(1)=(1,1)$ en el segundo, se obtiene lo mismo, como debe ser. El número $\beta(1)$ responde a la pregunta "¿el doble de un elemento que se proyecta en $1$ cae en la copia de $A$ como $0$ o como $1$?": en $\mathbb{Z}_4$, el doble de $1$ es $2$, que es el elemento no nulo de la copia de $\mathbb{Z}_2$, y por eso las piezas quedan pegadas.

Con más trabajo se demuestra que esta correspondencia es una biyección entre $\mathrm{Ext}^1(C,A)$ y las formas de armar un módulo con $A$ adentro y $C$ como cociente, contadas de una manera adecuada. Así, los dos elementos de $\mathrm{Ext}^1(\mathbb{Z}_2,\mathbb{Z}_2)$ corresponden a las dos extensiones de [[Sucesiones exactas]], como acabamos de calcular: $\mathbb{Z}_2 \times \mathbb{Z}_2$, que es el $0$, y $\mathbb{Z}_4$.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $\mathrm{Ext}^1(\mathbb{Z}_4,\mathbb{Z}_6)$.
>>[!demostracion]- Solución
>> Por el teorema, es $\mathbb{Z}_6/4\mathbb{Z}_6$. Los múltiplos de $4$ en $\mathbb{Z}_6$ son $0,4,8=2,12=0,\dots$, es decir, $\{0,2,4\}$. Luego $\mathrm{Ext}^1(\mathbb{Z}_4,\mathbb{Z}_6) \cong \mathbb{Z}_6/\{0,2,4\} \cong \mathbb{Z}_2$. En general, $\mathrm{Ext}^1(\mathbb{Z}_m,\mathbb{Z}_n) \cong \mathbb{Z}_{\mathrm{mcd}(m,n)}$.

>[!ejercicio] Ejercicio
> Usa el teorema **si Ext¹ es cero, todo se parte** para demostrar que toda sucesión exacta corta $0 \to \mathbb{Z}_3 \to B \to \mathbb{Z}_2 \to 0$ se parte.
>>[!demostracion]- Solución
>> $\mathrm{Ext}^1(\mathbb{Z}_2,\mathbb{Z}_3) \cong \mathbb{Z}_3/2\mathbb{Z}_3$. Como $2$ es invertible módulo $3$, $2\mathbb{Z}_3=\mathbb{Z}_3$, y el cociente es $0$. Luego toda sucesión de esa forma se parte, y $B \cong \mathbb{Z}_3 \oplus \mathbb{Z}_2 \cong \mathbb{Z}_6$.

>[!ejercicio] Ejercicio
> Demuestra que $\mathrm{Ext}^1(\mathbb{Z}_n,B)=0$ para todo $n \geq 1$ si y solo si $B$ es **divisible**, es decir, si para todo $b \in B$ y todo $n \geq 1$ existe $c \in B$ con $nc=b$.
>>[!demostracion]- Solución
>> Por el teorema, $\mathrm{Ext}^1(\mathbb{Z}_n,B) \cong B/nB$, que es $0$ si y solo si $nB=B$, es decir, si todo $b$ es $nc$ para algún $c$. Pedirlo para todo $n$ es la definición de divisible. Por ejemplo, $\mathbb{Q}$ es divisible y $\mathbb{Z}$ no.
