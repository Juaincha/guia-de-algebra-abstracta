---
description: "Las presentaciones de grupos: un grupo descrito con letras y reglas como el cociente de un grupo libre por las relaciones, el teorema de von Dyck, y las presentaciones de Z_n, Z^2 y el grupo diedral."
---
En el grupo libre $F(\{r,s\})$ no se cumple ninguna regla. Si queremos que se cumplan $r^n=e$, $s^2=e$ y $srs=r^{-1}$, como en el [[Grupo diedral]], tenemos que "forzarlas": declarar que esas palabras valen $e$. En un grupo, declarar que ciertos elementos valen $e$ es tomar un cociente, como en [[Subgrupos normales y grupos cociente]]. El único cuidado es elegir bien el subgrupo por el que se divide.

## El subgrupo normal generado

Si declaramos que una palabra $\rho$ vale $e$, entonces también tienen que valer $e$ su inverso $\rho^{-1}$, cualquier conjugado $g\rho g^{-1}$ (porque $g\,e\,g^{-1}=e$), y cualquier producto de estas palabras. No basta con el subgrupo generado por $\rho$: para poder tomar el cociente necesitamos un subgrupo normal.

Por ejemplo, en $F(\{a,b\})$ el subgrupo generado por $a$ está formado por las potencias $a^k$, y no es normal: $bab^{-1}$ es una palabra reducida que no es una potencia de $a$. Si declaramos que $a$ vale $e$, entonces $bab^{-1}$ también tiene que valer $e$, y por eso hay que agregar todos los conjugados.

>[!definicion] Definición
> Sea $G$ un grupo y sea $R \subseteq G$. El **subgrupo normal generado** por $R$, que escribimos $\langle\langle R \rangle\rangle$, es el conjunto de todos los productos finitos
> $$
> g_1\rho_1^{\pm 1}g_1^{-1}·g_2\rho_2^{\pm 1}g_2^{-1} \cdots g_k\rho_k^{\pm 1}g_k^{-1}, \qquad g_i \in G,\ \rho_i \in R,
> $$
> incluido el producto vacío, que es $e$.

>[!general] El menor subgrupo normal que contiene a R
>>[!teorema] Teorema
>> $\langle\langle R \rangle\rangle$ es un subgrupo normal de $G$ que contiene a $R$, y está contenido en todo subgrupo normal de $G$ que contenga a $R$.
>
>>[!demostracion] Demostración
>> El producto de dos de estos productos es otro producto del mismo tipo. El inverso de $g\rho^{\pm1}g^{-1}$ es $g\rho^{\mp1}g^{-1}$, así que el inverso de un producto (los factores invertidos y en el orden contrario) también es de este tipo. Luego es un subgrupo, y contiene a cada $\rho=e\rho e^{-1}$. Es normal porque, para $h \in G$,
>> $$
>> h(g\rho^{\pm1}g^{-1})h^{-1}=(hg)\rho^{\pm1}(hg)^{-1},
>> $$
>> y conjugar un producto es conjugar cada factor, porque $h(xy)h^{-1}=(hxh^{-1})(hyh^{-1})$.
>>
>> Por último, si $N$ es normal y contiene a $R$, contiene a todos los conjugados $g\rho^{\pm1}g^{-1}$, y por ser subgrupo contiene a sus productos.

## Presentaciones

>[!definicion] Definición
> Sea $S$ un conjunto de letras y sea $R$ un conjunto de palabras en esas letras. El grupo **presentado** por los **generadores** $S$ y las **relaciones** $R$ es
> $$
> \langle S \mid R \rangle=F(S)/\langle\langle R \rangle\rangle.
> $$
> Una **presentación** de un grupo $G$ es un isomorfismo $G \cong \langle S \mid R \rangle$. Escribir una relación como una ecuación $u=v$ significa la palabra $uv^{-1}$.

Así, en $\langle S \mid R \rangle$ dos palabras son iguales exactamente cuando se puede pasar de una a la otra usando las reglas de $R$ y los axiomas de grupo, y nada más. Por ejemplo, en $\langle r,s \mid r^3, s^2, srs=r^{-1} \rangle$ podemos calcular
$$
sr^2=(sr)r=(r^{-1}s)r=r^{-1}(sr)=r^{-1}r^{-1}s=r^{-2}s=rs,
$$
usando primero $sr=r^{-1}s$, que sale de multiplicar $srs=r^{-1}$ por $s$ a la derecha, y al final $r^{-2}=r$, que sale de $r^3=e$.

## El teorema de von Dyck

La herramienta para reconocer un grupo dado por una presentación es la siguiente. Dice que, para definir un homomorfismo desde $\langle S \mid R \rangle$, basta elegir a dónde van las letras, como en el grupo libre, con la única condición de que se cumplan las relaciones.

>[!general] Teorema de von Dyck
>>[!teorema] Teorema
>> Sea $G$ un grupo y sea $f: S \to G$ una función tal que cada relación de $R$ vale $e$ en $G$ al reemplazar cada letra $x$ por $f(x)$. Entonces existe un único homomorfismo $\langle S \mid R \rangle \to G$ que manda la clase de cada letra $x$ en $f(x)$. Si además los $f(x)$ generan $G$, ese homomorfismo es sobreyectivo.
>
>>[!demostracion] Demostración
>> Por la propiedad universal de [[Grupos libres]], hay un único homomorfismo $\bar{f}: F(S) \to G$ que extiende a $f$. La hipótesis dice que $R \subseteq \ker \bar{f}$, y el núcleo es un subgrupo normal, así que $\langle\langle R \rangle\rangle \subseteq \ker \bar{f}$ por el teorema anterior. Luego la función $w\langle\langle R \rangle\rangle \mapsto \bar{f}(w)$ está bien definida: si $w\langle\langle R \rangle\rangle=w'\langle\langle R \rangle\rangle$, entonces $w^{-1}w' \in \ker \bar{f}$ y $\bar{f}(w)=\bar{f}(w')$. Es un homomorfismo porque $\bar{f}$ lo es, y es el único porque las clases de las letras generan el cociente. Su imagen es la de $\bar{f}$, que es el subgrupo generado por los $f(x)$.

![[presentaciones-von-dyck.svg|Un diagrama con S, F de S y el grupo presentado en la fila de arriba y G abajo, con flechas azules f desde S y f barra desde F de S hacia G, una flecha verde pi de F de S al grupo presentado, y una flecha naranja punteada del grupo presentado hacia G|500]]

*El teorema de von Dyck. La función $f$, en azul, se extiende al homomorfismo $\bar{f}$ que sale del grupo libre, y la proyección $\pi$, en verde, es el paso al cociente. Como las relaciones van a dar a $e$, $\bar{f}$ pasa al cociente: existe un único homomorfismo, la flecha naranja punteada, con el que recorrer el triángulo por cualquiera de los dos caminos da lo mismo.*

El teorema de von Dyck da una cota por arriba: $G$ es un cociente de $\langle S \mid R \rangle$, así que $|G| \leq |\langle S \mid R \rangle|$. Para demostrar que una presentación describe exactamente a $G$, casi siempre se combina con una cota por abajo, como en los ejemplos siguientes.

## Ejemplos

>[!general] Grupos cíclicos
>>[!teorema] Teorema
>> $\langle a \mid a^n \rangle \cong \mathbb{Z}_n$.
>
>>[!demostracion] Demostración
>> En $\mathbb{Z}_n$, el elemento $1$ cumple $n·1=0$ y genera todo el grupo, así que por el teorema de von Dyck hay un homomorfismo sobreyectivo $\langle a \mid a^n \rangle \to \mathbb{Z}_n$ con $a \mapsto 1$. Por otro lado, todo elemento de $\langle a \mid a^n \rangle$ es una potencia $a^k$, y como $a^n=e$ podemos reducir $k$ módulo $n$: el grupo tiene a lo más los $n$ elementos $e,a,\dots,a^{n-1}$. Una función sobreyectiva de un conjunto con a lo más $n$ elementos a uno con $n$ elementos es biyectiva, así que es un isomorfismo.

>[!general] El grupo abeliano libre de rango dos
>>[!teorema] Teorema
>> $\langle a,b \mid ab=ba \rangle \cong \mathbb{Z}^2$.
>
>>[!demostracion] Demostración
>> En $\mathbb{Z}^2$, con la suma, los elementos $(1,0)$ y $(0,1)$ conmutan y generan el grupo, así que hay un homomorfismo sobreyectivo $\varphi$ con $a \mapsto (1,0)$ y $b \mapsto (0,1)$. En el grupo presentado, $a$ y $b$ conmutan, y entonces también $a^{\pm1}$ y $b^{\pm1}$: por ejemplo, de $ab=ba$ sale $b=a^{-1}ba$, y de ahí $ba^{-1}=a^{-1}b$. Luego toda palabra se puede reordenar como $a^ib^j$, con $i,j \in \mathbb{Z}$. Como $\varphi(a^ib^j)=(i,j)$, dos de estos elementos con imágenes iguales tienen los mismos $i$ y $j$, así que $\varphi$ es inyectivo.

Ahora el ejemplo del comienzo. En [[Grupo diedral]] vimos que las tres reglas alcanzan para multiplicar en $D_n$, y el teorema siguiente dice que, además, no hace falta ninguna otra.

>[!general] Presentación del grupo diedral
>>[!teorema] Teorema
>> $D_n \cong \langle r,s \mid r^n, s^2, srs=r^{-1} \rangle$, con $n \geq 3$.
>
>>[!demostracion] Demostración
>> Sea $P$ el grupo presentado. La rotación $r$ y la reflexión $s$ de $D_n$ cumplen las tres relaciones y generan $D_n$, así que por el teorema de von Dyck hay un homomorfismo sobreyectivo $P \to D_n$. Como $|D_n|=2n$, basta ver que $P$ tiene a lo más $2n$ elementos.
>>
>> En $P$, de $srs=r^{-1}$ y $s^2=e$ sale $sr=r^{-1}s$, y entonces $sr^k=r^{-k}s$ para todo $k \in \mathbb{Z}$, por inducción. Con esta regla, en cualquier palabra podemos mover cada $s$ hacia la derecha pasando por encima de las potencias de $r$. Además $s^{-1}=s$, porque $s^2=e$. Así, toda palabra es igual a una de la forma $r^is^j$, y usando $r^n=e$ y $s^2=e$ podemos pedir $0 \leq i<n$ y $j \in \{0,1\}$. Hay $2n$ de estas expresiones, así que $|P| \leq 2n$, y el homomorfismo sobreyectivo $P \to D_n$ es biyectivo.

La demostración tiene la misma forma que las anteriores, y es la forma típica: el teorema de von Dyck da un homomorfismo sobreyectivo hacia el grupo conocido, y las relaciones permiten escribir todo elemento del grupo presentado en una **forma normal**, como $r^is^j$, de la que hay pocas.

Un mismo grupo puede tener muchas presentaciones. Por ejemplo, $D_n$ también es $\langle s,t \mid s^2, t^2, (st)^n \rangle$, con dos reflexiones $s$ y $t=sr$ como generadores, como se ve en el ejercicio de abajo. Para grupos que no son finitos o cuyas reglas no llevan a una forma normal, reconocer el grupo puede ser muy difícil, y en [[Trabajar con presentaciones]] vemos algunas técnicas.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\langle a,b \mid a \rangle \cong \mathbb{Z}$: declarar que una letra vale $e$ es lo mismo que borrarla.
>>[!demostracion]- Solución
>> En $\mathbb{Z}$, los elementos $0$ y $1$ cumplen la relación, porque la palabra $a$ se reemplaza por $0$, y generan $\mathbb{Z}$. Por el teorema de von Dyck hay un homomorfismo sobreyectivo $\varphi$ desde el grupo presentado hacia $\mathbb{Z}$, con $a \mapsto 0$ y $b \mapsto 1$. En el grupo presentado, $a=e$, así que toda palabra es igual a la que se obtiene borrando las letras $a^{\pm 1}$, que es una potencia $b^k$. Como $\varphi(b^k)=k$, dos potencias distintas de $b$ tienen imágenes distintas, y $\varphi$ es inyectivo. Luego es un isomorfismo.

>[!ejercicio] Ejercicio
> Demuestra que $\langle a,b \mid a^2, b^2, ab=ba \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2$.
>>[!demostracion]- Solución
>> Los elementos $(1,0)$ y $(0,1)$ de $\mathbb{Z}_2 \times \mathbb{Z}_2$ tienen orden $2$, conmutan y generan el grupo, así que por el teorema de von Dyck hay un homomorfismo sobreyectivo desde el grupo presentado. En el grupo presentado, como $a$ y $b$ conmutan y $a^{-1}=a$, $b^{-1}=b$, toda palabra es igual a $a^ib^j$ con $i,j \in \{0,1\}$, así que tiene a lo más $4$ elementos. Luego el homomorfismo es biyectivo.

>[!ejercicio] Ejercicio
> Demuestra que $\langle s,t \mid s^2, t^2, (st)^n \rangle \cong D_n$, con $n \geq 3$.
>>[!demostracion]- Solución
>> Sea $P$ el grupo presentado. En $D_n$, las reflexiones $s$ y $t=sr$ tienen orden $2$, y $st=s^2r=r$ tiene orden $n$. Además generan $D_n$, porque $r=st$, así que el teorema de von Dyck da un homomorfismo sobreyectivo $P \to D_n$.
>>
>> Para la cota, sea $u=st$ en $P$. Entonces $u^n=e$, y $sus=s(st)s=ts=t^{-1}s^{-1}=(st)^{-1}=u^{-1}$, porque $s$ y $t$ son sus propios inversos. Como $t=s^{-1}u=su$, el grupo $P$ está generado por $u$ y $s$, que cumplen las tres relaciones de la presentación anterior de $D_n$. Por el mismo argumento de la forma normal, todo elemento de $P$ es $u^is^j$ con $0 \leq i<n$ y $j \in \{0,1\}$, así que $|P| \leq 2n$.

>[!ejercicio] Ejercicio
> ¿Cuántos elementos tiene $\langle a,b \mid a^3, b^2, ab=ba \rangle$? ¿A qué grupo conocido es isomorfo?
>>[!demostracion]- Solución
>> Como en el primer ejercicio, toda palabra es igual a $a^ib^j$ con $0 \leq i<3$ y $j \in \{0,1\}$, así que hay a lo más $6$ elementos. En $\mathbb{Z}_6$, los elementos $2$ y $3$ cumplen $3·2=0$, $2·3=0$ y conmutan, y generan $\mathbb{Z}_6$ porque $3-2=1$. Luego hay un homomorfismo sobreyectivo hacia $\mathbb{Z}_6$, y el grupo tiene exactamente $6$ elementos y es isomorfo a $\mathbb{Z}_6$.
