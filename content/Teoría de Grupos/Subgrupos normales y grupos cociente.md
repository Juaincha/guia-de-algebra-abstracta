---
description: Los subgrupos normales, en los que las clases laterales izquierdas y derechas coinciden, y cómo con ellos las clases laterales forman un nuevo grupo, el grupo cociente, con Z_n como primer ejemplo.
---
En [[Clases laterales y teorema de Lagrange]] vimos que, en $D_3$, las clases laterales izquierdas y derechas de $\langle s \rangle$ son distintas. Con el subgrupo de rotaciones $\langle r \rangle$ pasa otra cosa: sus clases izquierdas son $\langle r \rangle=\{e,r,r^2\}$ y $s\langle r \rangle=\{s,sr,sr^2\}$, las rotaciones y las reflexiones, y sus clases derechas son exactamente las mismas. Los subgrupos con esta propiedad se llaman normales, y son los que permiten construir grupos nuevos a partir de las clases laterales. De hecho, ya construimos uno así sin decirlo: $\mathbb{Z}_n$. En todo el artículo, $(G,·)$ es un grupo con neutro $e$.

## Subgrupos normales

>[!definicion] Definición
> Sea $N \leq G$. Decimos que $N$ es un **subgrupo normal** de $G$, y escribimos $N \trianglelefteq G$, si para todo $g \in G$, $gN=Ng$.

Ojo: $gN=Ng$ es una igualdad de conjuntos. No dice que $g·n=n·g$ para cada $n \in N$, sino que para cada $n \in N$ existe algún $n' \in N$ tal que $g·n=n'·g$. Para verificar que un subgrupo es normal, suele ser más cómodo el siguiente criterio:

>[!general] Criterio de normalidad
>>[!teorema] Teorema
>> Sea $N \leq G$. Luego $N \trianglelefteq G$ si y solo si, para todo $g \in G$ y $n \in N$, $g·n·g^{-1} \in N$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Sean $g \in G$ y $n \in N$. Como $g·n \in gN=Ng$, existe un $n' \in N$ tal que $g·n=n'·g$. Multiplicando por $g^{-1}$ por la derecha, $g·n·g^{-1}=n' \in N$.
>> - _Sentido $\Leftarrow$_: Sea $g \in G$. Para todo $n \in N$, $g·n=(g·n·g^{-1})·g$, y como $g·n·g^{-1} \in N$, $g·n \in Ng$. Luego $gN \subseteq Ng$. Por otro lado, $n·g=g·(g^{-1}·n·g)$, y aplicando la hipótesis a $g^{-1}$, por **inverso del inverso**, $g^{-1}·n·(g^{-1})^{-1}=g^{-1}·n·g \in N$. Luego $n·g \in gN$, y $Ng \subseteq gN$. Por ambas inclusiones, $gN=Ng$.

El elemento $g·n·g^{-1}$ se llama el **conjugado** de $n$ por $g$. El criterio dice que un subgrupo es normal si es cerrado bajo conjugación.

## Ejemplos

- En un grupo abeliano, todo subgrupo es normal, porque $g·n·g^{-1}=n·g·g^{-1}=n \in N$.
- En cualquier grupo, $\{e\}$ y $G$ son normales.
- El centro $Z(G)$ de [[Subgrupos]] es normal: si $z \in Z(G)$, entonces $g·z·g^{-1}=z·g·g^{-1}=z \in Z(G)$.
- El núcleo de un homomorfismo $\varphi: G \to G'$ es normal: si $k \in \ker \varphi$, entonces $\varphi(g·k·g^{-1})=\varphi(g)*e'*\varphi(g)^{-1}=e'$, así que $g·k·g^{-1} \in \ker \varphi$.
- En $D_n$, las rotaciones $\langle r \rangle$ forman un subgrupo normal. Si $g=r^j$, entonces $r^j·r^k·r^{-j}=r^k$. Si $g=sr^j$, que es su propio inverso, entonces $(sr^j)·r^k·(sr^j)=sr^{j+k}sr^j=r^{-(j+k)}r^j=r^{-k}$, usando que $sr^ms=r^{-m}$, como vimos en [[Grupo diedral]]. En ambos casos el conjugado es una rotación.
- En $D_3$, $\langle s \rangle$ **no** es normal: $r·s·r^{-1}=r·s·r^2=r·(rs)=r^2s \notin \{e,s\}$, usando que $sr^2=r^{-2}s=rs$.

Lo que ocurre con las rotaciones es un caso particular de un hecho general:

>[!general] Los subgrupos de índice 2 son normales
>>[!teorema] Teorema
>> Sea $N \leq G$ con $[G:N]=2$. Luego $N \trianglelefteq G$.
>
>>[!demostracion] Demostración
>> Como $[G:N]=2$, hay exactamente dos clases laterales izquierdas. Una es $eN=N$, y como las clases forman una partición de $G$, la otra es $G \setminus N$. Por el mismo argumento con las clases derechas, que también forman una partición, las clases derechas son $N$ y $G \setminus N$. Sea $g \in G$. Si $g \in N$, como $N$ es subgrupo, $gN=N=Ng$. Si $g \notin N$, entonces $gN$ es la clase izquierda que contiene a $g$, que no es $N$, así que $gN=G \setminus N$, y del mismo modo $Ng=G \setminus N$. En ambos casos, $gN=Ng$.

## El grupo cociente

Si $N$ es normal, podemos operar clases laterales multiplicando sus representantes, de la misma forma en que sumamos clases en [[Grupo aditivo de enteros mod n]].

>[!definicion] Definición
> Sea $N \trianglelefteq G$. El **grupo cociente** $G/N$ es el conjunto de clases laterales $\{aN \mid a \in G\}$ con la operación $aN·bN \coloneqq (a·b)N$.

Como en $\mathbb{Z}_n$, una clase tiene muchos nombres, así que hay que verificar que el resultado no depende del representante. Es justo aquí donde se usa que $N$ es normal. Para ver que sin esa hipótesis la idea falla, tomemos $H=\langle s \rangle=\{e,s\}$ en $D_3$, que no es normal. Los elementos $r$ y $rs$ nombran la misma clase, $rH=\{r,rs\}$. Si multiplicamos esa clase por $rH$ usando el nombre $r$, obtenemos $(r·r)H=r^2H=\{r^2,r^2s\}$. Usando el nombre $rs$, obtenemos $(rs·r)H$, y como $sr=r^{-1}s$, se tiene $rs·r=r·r^{-1}s=s$, así que el resultado es $sH=\{e,s\}$. Dos nombres de la misma clase dan resultados distintos, así que esta "multiplicación de clases" no tiene sentido. El teorema que sigue muestra que con un subgrupo normal esto nunca pasa.

>[!general] La operación del cociente está bien definida
>>[!teorema] Teorema
>> Sea $N \trianglelefteq G$ y sean $a,a',b,b' \in G$ con $aN=a'N$ y $bN=b'N$. Luego $(a·b)N=(a'·b')N$.
>
>>[!demostracion] Demostración
>> Como $a' \in a'N=aN$, existe un $n_1 \in N$ tal que $a'=a·n_1$. Del mismo modo, $b'=b·n_2$ con $n_2 \in N$. Luego $a'·b'=a·n_1·b·n_2=a·b·(b^{-1}·n_1·b)·n_2$. Por el **criterio de normalidad**, aplicado a $g=b^{-1}$, $b^{-1}·n_1·b \in N$, y por clausura, $(b^{-1}·n_1·b)·n_2 \in N$. Luego $a'·b' \in (a·b)N$. Como las clases laterales forman una partición y $(a'·b')N$ es la clase que contiene a $a'·b'$, $(a'·b')N=(a·b)N$.

>[!general] El cociente es un grupo
>>[!teorema] Teorema
>> Sea $N \trianglelefteq G$. Luego $G/N$ es un grupo, con neutro $eN=N$ y con $(aN)^{-1}=a^{-1}N$. Si $G$ es finito, $|G/N|=[G:N]=\frac{|G|}{|N|}$.
>
>>[!demostracion] Demostración
>> Sean $aN,bN,cN \in G/N$. Por el teorema anterior, la operación está bien definida, y $aN·bN=(a·b)N \in G/N$, así que hay **clausura**. Por la asociatividad en $G$, $(aN·bN)·cN=((a·b)·c)N=(a·(b·c))N=aN·(bN·cN)$, así que hay **asociatividad**. Como $eN·aN=(e·a)N=aN$, $eN$ es el **neutro**. Como $a^{-1}N·aN=(a^{-1}·a)N=eN$, $a^{-1}N$ es el **inverso** de $aN$. Por último, $G/N$ tiene un elemento por cada clase lateral distinta, así que $|G/N|=[G:N]$, y por el **teorema de Lagrange**, $[G:N]=\frac{|G|}{|N|}$.

## La proyección al cociente

En $G/N$, los elementos $a$ y $a·n$, con $n \in N$, nombran la misma clase. Es decir, calcular en $G/N$ es calcular en $G$ haciendo como si los elementos de $N$ fueran el neutro. Esta idea se formaliza con la función que manda cada elemento a su clase, que aparece una y otra vez al trabajar con cocientes.

>[!general] La proyección al cociente
>>[!teorema] Teorema
>> Sea $N \trianglelefteq G$. La función $\pi: G \to G/N$ definida por $\pi(a)=aN$, llamada **proyección**, es un homomorfismo sobreyectivo con $\ker \pi=N$. En particular, los subgrupos normales de $G$ son exactamente los núcleos de los homomorfismos que salen de $G$.
>
>>[!demostracion] Demostración
>> Por la definición de la operación del cociente, $\pi(a·b)=(a·b)N=aN·bN=\pi(a)·\pi(b)$, así que $\pi$ es un homomorfismo. Todo elemento de $G/N$ es de la forma $aN=\pi(a)$, así que es sobreyectivo. El neutro de $G/N$ es $eN=N$, y por el teorema de que **las clases laterales son clases de equivalencia** de [[Clases laterales y teorema de Lagrange]], $aN=eN$ si y solo si $e^{-1}·a=a \in N$. Luego $\ker \pi=N$.
>>
>> Así, todo subgrupo normal es el núcleo de un homomorfismo, que es $\pi$. Recíprocamente, en los ejemplos vimos que el núcleo de cualquier homomorfismo es normal.

## Ejemplos de cocientes

**$\mathbb{Z}/n\mathbb{Z}$.** En $(\mathbb{Z},+)$, que es abeliano, $n\mathbb{Z}$ es normal. Sus clases laterales $a+n\mathbb{Z}$ son exactamente las clases $[a]$ de la congruencia módulo $n$, y la operación del cociente, $(a+n\mathbb{Z})+(b+n\mathbb{Z})=(a+b)+n\mathbb{Z}$, es la suma $[a]+[b]=[a+b]$. Es decir, el grupo $\mathbb{Z}_n$ que construimos en [[Grupo aditivo de enteros mod n]] es el cociente $\mathbb{Z}/n\mathbb{Z}$, y la demostración de que la suma está bien definida era un caso particular del teorema de arriba.

**$D_3/\langle r \rangle$.** Como $\langle r \rangle$ tiene índice $2$, es normal, y el cociente tiene dos elementos: $\langle r \rangle$, las rotaciones, y $s\langle r \rangle$, las reflexiones. La tabla de $D_3$, ordenada como en la portada, se divide en bloques que muestran cómo se operan:

![[cociente-tabla-d3-por-bloques.svg|La tabla de Cayley de D3 dividida en cuatro bloques de tres por tres: los bloques de las esquinas superior izquierda e inferior derecha en azul, con rotaciones, y los otros dos en naranjo, con reflexiones|430]]

*En la tabla de $D_3$, las rotaciones están en azul y las reflexiones en naranjo. Rotación por rotación da rotación, rotación por reflexión da reflexión y reflexión por reflexión da rotación, igual que la suma en $\mathbb{Z}_2$.*

El grupo cociente olvida qué rotación o qué reflexión es cada elemento, y solo recuerda si es rotación o reflexión. Como tiene $2$ elementos, que es primo, por los **grupos de orden primo** de [[Clases laterales y teorema de Lagrange]] es cíclico, y por la **clasificación de los grupos cíclicos**, $D_3/\langle r \rangle \cong \mathbb{Z}_2$.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $H=\langle [4] \rangle$ en $\mathbb{Z}_{12}$. Demuestra que $\mathbb{Z}_{12}/H \cong \mathbb{Z}_4$.
>>[!demostracion]- Solución
>> Como $\mathbb{Z}_{12}$ es abeliano, $H$ es normal, y como $|H|=3$, el cociente tiene $\frac{12}{3}=4$ elementos, que son las cuatro clases del ejercicio de [[Clases laterales y teorema de Lagrange]]. Veamos el orden de $[1]+H$. Sumándolo consigo mismo, $k([1]+H)=[k]+H$, que es igual a $H$ si y solo si $[k] \in H$, es decir, si $4 \mid k$. El menor $k$ natural que cumple esto es $4$, así que $\mathrm{ord}([1]+H)=4=|\mathbb{Z}_{12}/H|$. Por los **grupos cíclicos finitos**, el cociente es cíclico, y por la **clasificación de los grupos cíclicos**, $\mathbb{Z}_{12}/H \cong \mathbb{Z}_4$.

>[!ejercicio] Ejercicio
> Sea $N \trianglelefteq G$. Demuestra que si $G$ es abeliano, entonces $G/N$ es abeliano.
>>[!demostracion]- Solución
>> Sean $aN,bN \in G/N$. Como $G$ es abeliano, $aN·bN=(a·b)N=(b·a)N=bN·aN$. Por lo tanto $G/N$ es abeliano.

>[!ejercicio] Ejercicio
> Demuestra que el criterio de normalidad no se puede debilitar a "para todo $n \in N$, $n$ conmuta con todo $g \in G$". Es decir, encuentra un subgrupo normal con elementos que no conmutan con todo el grupo.
>>[!demostracion]- Solución
>> En $D_3$, $\langle r \rangle$ es normal, como vimos. Pero $r·s=rs$, mientras que $s·r=r^2s \neq rs$, así que $r \in \langle r \rangle$ no conmuta con $s$. Lo que sí ocurre es que $r·s=s·r^2$, es decir, $r$ "pasa" al otro lado de $s$ convertido en otro elemento de $\langle r \rangle$. Eso es exactamente lo que pide $s\langle r \rangle=\langle r \rangle s$.
