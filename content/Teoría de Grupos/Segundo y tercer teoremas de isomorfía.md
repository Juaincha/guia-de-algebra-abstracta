---
description: El segundo teorema de isomorfía, o del diamante, y el tercer teorema de isomorfía, que simplifica un cociente de cocientes, ambos deducidos del primero, con ejemplos en Z, Z_n y D_3.
---
El [[Primer teorema de isomorfía]] es una herramienta para fabricar isomorfismos: basta encontrar un homomorfismo sobreyectivo y calcular su núcleo. En este artículo lo usamos dos veces más, eligiendo bien el homomorfismo, para obtener otros dos teoremas que relacionan cocientes entre sí. En todo el artículo, $(G,·)$ es un grupo con neutro $e$.

Antes de empezar, recordemos un hecho que usaremos varias veces. Si $N \trianglelefteq G$ y $a \in G$, entonces $aN=N$ si y solo si $a \in N$. En efecto, por el teorema de que **las clases laterales son clases de equivalencia** de [[Clases laterales y teorema de Lagrange]], $aN=eN$ si y solo si $e^{-1}·a=a \in N$.

## El producto de un subgrupo y un subgrupo normal

>[!definicion] Definición
> Sean $H,N \leq G$. El **producto** de $H$ y $N$ es el conjunto $HN=\{h·n \mid h \in H,\ n \in N\}$. En notación aditiva se escribe $H+N=\{h+n \mid h \in H,\ n \in N\}$.

En general $HN$ no es un subgrupo. Por ejemplo, en $S_3$, con $H=\{\mathrm{id},(12)\}$ y $N=\{\mathrm{id},(13)\}$, el producto $HN$ tiene $4$ elementos, y por el **teorema de Lagrange** no puede ser un subgrupo de un grupo de orden $6$. Pero si uno de los dos es normal, sí lo es.

>[!general] El producto con un subgrupo normal es un subgrupo
>>[!teorema] Teorema
>> Sean $H \leq G$ y $N \trianglelefteq G$. Luego $HN \leq G$, y $N \trianglelefteq HN$.
>
>>[!demostracion] Demostración
>> Como $e=e·e$, $e \in HN$, así que $HN$ no es vacío. Sean $h_1·n_1, h_2·n_2 \in HN$. Luego:
>>
>> $$
>> (h_1·n_1)·(h_2·n_2)^{-1}=h_1·n_1·n_2^{-1}·h_2^{-1}=(h_1·h_2^{-1})·\big(h_2·(n_1·n_2^{-1})·h_2^{-1}\big).
>> $$
>> Como $H$ es subgrupo, $h_1·h_2^{-1} \in H$. Como $N$ es subgrupo, $n_1·n_2^{-1} \in N$, y por el **criterio de normalidad** de [[Subgrupos normales y grupos cociente]], $h_2·(n_1·n_2^{-1})·h_2^{-1} \in N$. Luego el producto está en $HN$, y por el **criterio en un paso** de [[Subgrupos]], $HN \leq G$.
>>
>> Además, todo $n \in N$ se escribe $n=e·n$ con $e \in H$, así que $N \subseteq HN$, y como $N$ es un grupo, $N \leq HN$. Por último, como $g·n·g^{-1} \in N$ para todo $g \in G$ y $n \in N$, en particular esto vale para todo $g \in HN$. Por lo tanto $N \trianglelefteq HN$.

## El segundo teorema de isomorfía

>[!general] Segundo teorema de isomorfía
>>[!teorema] Teorema
>> Sean $H \leq G$ y $N \trianglelefteq G$. Luego $H \cap N \trianglelefteq H$ y $HN/N \cong H/(H \cap N)$.
>
>>[!demostracion] Demostración
>> Por el teorema anterior, $N \trianglelefteq HN$, así que $HN/N$ es un grupo. Definimos $\varphi: H \to HN/N$ por $\varphi(h)=hN$, que está en $HN/N$ porque $h=h·e \in HN$.
>>
>> 1. Es un **homomorfismo**: por la definición de la operación del cociente, $\varphi(h_1·h_2)=(h_1·h_2)N=h_1N·h_2N=\varphi(h_1)·\varphi(h_2)$.
>> 2. Es **sobreyectivo**: todo elemento de $HN/N$ es de la forma $(h·n)N$ con $h \in H$ y $n \in N$. Como $n \in N$, $nN=N$, así que $(h·n)N=hN·nN=hN·N=hN=\varphi(h)$.
>> 3. Su **núcleo** es $H \cap N$: el neutro de $HN/N$ es $N$, y $\varphi(h)=hN=N$ si y solo si $h \in N$. Luego $\ker \varphi=\{h \in H \mid h \in N\}=H \cap N$.
>>
>> Como el núcleo de un homomorfismo es normal, $H \cap N \trianglelefteq H$. Por el **primer teorema de isomorfía**, $H/\ker \varphi \cong \mathrm{Im}\,\varphi$. Por lo tanto $H/(H \cap N) \cong HN/N$.

Una forma de leer el teorema es pensar en el cociente por $N$ como en "olvidar $N$". El grupo $HN$ se obtiene agregándole a $N$ los elementos de $H$, así que $HN/N$ mide lo que $H$ aporta de nuevo cuando $N$ se olvida. Por otro lado, $H/(H \cap N)$ es lo que queda de $H$ cuando se olvida la parte de $H$ que ya estaba dentro de $N$. El teorema dice que estas dos cosas son la misma, y la demostración lo hace preciso: la función $\varphi(h)=hN$ recorre todo $HN/N$, y lo único que pierde de $H$ es $H \cap N$.

Este teorema también se llama **teorema del diamante**, por la forma del dibujo de los cuatro subgrupos que aparecen en él. Si ordenamos los subgrupos de abajo hacia arriba según la inclusión, como en los retículos de [[Subgrupos]], $H \cap N$ queda abajo, $HN$ arriba, y $H$ y $N$ a los lados. El teorema dice que los dos lados paralelos del diamante marcados en naranjo dan cocientes isomorfos.

![[isomorfia-diamante.svg|Dos diamantes de subgrupos; el primero con HN arriba, H y N a los lados y la intersección abajo, y el segundo con 2Z arriba, 4Z y 6Z a los lados y 12Z abajo; en ambos, el lado de N a HN y el lado de la intersección a H están marcados en naranjo|560]]

*A la izquierda, el diamante del segundo teorema. A la derecha, el caso $G=\mathbb{Z}$, $H=4\mathbb{Z}$ y $N=6\mathbb{Z}$. Los dos cocientes de los lados naranjos son isomorfos, y en este caso ambos tienen $3$ elementos.*

>[!general] Tamaño del producto
>>[!teorema] Teorema
>> Sean $H \leq G$ y $N \trianglelefteq G$, ambos finitos. Luego $|HN|=\frac{|H|·|N|}{|H \cap N|}$.
>
>>[!demostracion] Demostración
>> Por el **segundo teorema de isomorfía**, $|HN/N|=|H/(H \cap N)|$. Por **el cociente es un grupo**, $|HN/N|=\frac{|HN|}{|N|}$ y $|H/(H \cap N)|=\frac{|H|}{|H \cap N|}$. Igualando y despejando, $|HN|=\frac{|H|·|N|}{|H \cap N|}$.

## Ejemplos del segundo teorema

**Múltiplos de 4 y de 6.** Sean $G=\mathbb{Z}$, $H=4\mathbb{Z}$ y $N=6\mathbb{Z}$. Como $\mathbb{Z}$ es abeliano, todo subgrupo es normal. La suma $4\mathbb{Z}+6\mathbb{Z}$ está formada por números pares, y contiene a $6-4=2$, así que contiene a todos los múltiplos de $2$. Luego $H+N=2\mathbb{Z}$. La intersección son los múltiplos de $4$ y de $6$ a la vez, que son los múltiplos de $12$, así que $H \cap N=12\mathbb{Z}$. El teorema dice que $2\mathbb{Z}/6\mathbb{Z} \cong 4\mathbb{Z}/12\mathbb{Z}$. Efectivamente, ambos tienen $3$ elementos: $\{6\mathbb{Z},\ 2+6\mathbb{Z},\ 4+6\mathbb{Z}\}$ y $\{12\mathbb{Z},\ 4+12\mathbb{Z},\ 8+12\mathbb{Z}\}$, y por **grupos de orden primo** de [[Clases laterales y teorema de Lagrange]], ambos son isomorfos a $\mathbb{Z}_3$.

**Rotaciones y una reflexión.** Sean $G=D_3$, $H=\langle s \rangle=\{e,s\}$ y $N=\langle r \rangle=\{e,r,r^2\}$, que es normal por tener índice $2$. Por el **tamaño del producto**, como $H \cap N=\{e\}$, $|HN|=\frac{2·3}{1}=6$, así que $HN=D_3$. El teorema dice que $D_3/\langle r \rangle \cong \langle s \rangle/\{e\} \cong \langle s \rangle$, que tiene $2$ elementos, como ya habíamos visto en [[Primer teorema de isomorfía]].

## El tercer teorema de isomorfía

El tercer teorema dice que un cociente de cocientes se simplifica como una fracción: dividir primero por $N$ y después por $K/N$ es lo mismo que dividir por $K$.

>[!general] Tercer teorema de isomorfía
>>[!teorema] Teorema
>> Sean $N,K \trianglelefteq G$ con $N \subseteq K$. Luego $K/N=\{kN \mid k \in K\}$ es un subgrupo normal de $G/N$, y $(G/N)/(K/N) \cong G/K$.
>
>>[!demostracion] Demostración
>> Definimos $\psi: G/N \to G/K$ por $\psi(aN)=aK$.
>>
>> 1. Está **bien definida**: si $aN=bN$, entonces $a^{-1}·b \in N$, y como $N \subseteq K$, $a^{-1}·b \in K$, así que $aK=bK$. Luego $\psi(aN)$ no depende del representante.
>> 2. Es un **homomorfismo**: $\psi(aN·bN)=\psi((a·b)N)=(a·b)K=aK·bK=\psi(aN)·\psi(bN)$.
>> 3. Es **sobreyectivo**: todo elemento de $G/K$ es de la forma $aK=\psi(aN)$.
>> 4. Su **núcleo** es $K/N$: el neutro de $G/K$ es $K$, y $\psi(aN)=aK=K$ si y solo si $a \in K$. Luego $\ker \psi=\{aN \mid a \in K\}=K/N$.
>>
>> Como el núcleo de un homomorfismo es un subgrupo normal, $K/N \trianglelefteq G/N$. Por el **primer teorema de isomorfía**, $(G/N)/\ker \psi \cong \mathrm{Im}\,\psi$. Por lo tanto $(G/N)/(K/N) \cong G/K$.

Notemos que $K/N$ es también el cociente del grupo $K$ por su subgrupo $N$, que es normal en $K$ porque es normal en todo $G$. Por eso la notación no es ambigua.

**Un ejemplo con $\mathbb{Z}_{12}$.** Sean $G=\mathbb{Z}$, $N=12\mathbb{Z}$ y $K=4\mathbb{Z}$. Como $12$ es múltiplo de $4$, $N \subseteq K$. El cociente $\mathbb{Z}/12\mathbb{Z}$ es $\mathbb{Z}_{12}$, y $4\mathbb{Z}/12\mathbb{Z}$ son las clases de los múltiplos de $4$, es decir, $\{[0],[4],[8]\}=\langle [4] \rangle$. El teorema dice que $\mathbb{Z}_{12}/\langle [4] \rangle \cong \mathbb{Z}/4\mathbb{Z}=\mathbb{Z}_4$. Es el mismo resultado que da el ejercicio de [[Primer teorema de isomorfía]] con la función $\psi([k]_{12})=[k]_4$, que es justamente la función de la demostración.

## Ejercicios

>[!ejercicio] Ejercicio
> En $D_4$, sean $H=\{e,s\}$ y $N=\{e,r^2\}$. Usando que $r^2$ conmuta con todos los elementos de $D_4$, como vimos en un ejercicio de [[Grupo diedral]], demuestra que $N \trianglelefteq D_4$. Luego calcula $HN$ y verifica el segundo teorema de isomorfía.
>>[!demostracion]- Solución
>> Sea $g \in D_4$. Como $g·e·g^{-1}=e$ y $g·r^2·g^{-1}=r^2·g·g^{-1}=r^2$, el **criterio de normalidad** da $N \trianglelefteq D_4$. Como $H \cap N=\{e\}$, por el **tamaño del producto**, $|HN|=\frac{2·2}{1}=4$. Sus elementos son $e·e=e$, $e·r^2=r^2$, $s·e=s$ y $s·r^2=r^2s$, usando que $s$ y $r^2$ conmutan. Luego $HN=\{e,r^2,s,r^2s\}$. El teorema dice que $HN/N \cong H/\{e\} \cong H$. Efectivamente, $HN/N$ tiene $\frac{4}{2}=2$ elementos, $N$ y $sN=\{s,r^2s\}$, igual que $H=\{e,s\}$, y ambos son isomorfos a $\mathbb{Z}_2$.

>[!ejercicio] Ejercicio
> Sean $a,b \in \mathbb{N}$, sea $d$ su máximo común divisor y sea $m$ su mínimo común múltiplo. Usando que $a\mathbb{Z}+b\mathbb{Z}=d\mathbb{Z}$ y que $a\mathbb{Z} \cap b\mathbb{Z}=m\mathbb{Z}$, demuestra con el segundo teorema de isomorfía que $a·b=d·m$.
>>[!demostracion]- Solución
>> Primero, si $k$ divide a $n$, el cociente $k\mathbb{Z}/n\mathbb{Z}$ tiene $\frac{n}{k}$ elementos. En efecto, sus elementos son las clases $kj+n\mathbb{Z}$ con $j \in \mathbb{Z}$, y dos de ellas son iguales si y solo si $kj-kj'$ es múltiplo de $n$, es decir, si $j-j'$ es múltiplo de $\frac{n}{k}$. Luego hay exactamente una clase por cada $j \in \{0,1,\dots,\frac{n}{k}-1\}$.
>>
>> Sean $H=a\mathbb{Z}$ y $N=b\mathbb{Z}$, que es normal porque $\mathbb{Z}$ es abeliano. Por el **segundo teorema de isomorfía**, $d\mathbb{Z}/b\mathbb{Z} \cong a\mathbb{Z}/m\mathbb{Z}$, así que ambos tienen la misma cantidad de elementos. Como $d$ divide a $b$ y $a$ divide a $m$, por lo anterior, $\frac{b}{d}=\frac{m}{a}$. Por lo tanto $a·b=d·m$.

>[!ejercicio] Ejercicio
> Usa el tercer teorema de isomorfía para demostrar que, si $k$ divide a $n$, entonces $\mathbb{Z}_n/\langle [k] \rangle \cong \mathbb{Z}_k$.
>>[!demostracion]- Solución
>> Sean $G=\mathbb{Z}$, $N=n\mathbb{Z}$ y $K=k\mathbb{Z}$. Como $\mathbb{Z}$ es abeliano, ambos son normales, y como $k$ divide a $n$, todo múltiplo de $n$ es múltiplo de $k$, así que $N \subseteq K$. Por el **tercer teorema de isomorfía**, $(\mathbb{Z}/n\mathbb{Z})/(k\mathbb{Z}/n\mathbb{Z}) \cong \mathbb{Z}/k\mathbb{Z}$. Como vimos en [[Subgrupos normales y grupos cociente]], $\mathbb{Z}/n\mathbb{Z} \cong \mathbb{Z}_n$, y bajo ese isomorfismo $k\mathbb{Z}/n\mathbb{Z}$ corresponde a las clases de los múltiplos de $k$, que forman $\langle [k] \rangle$. Del mismo modo, $\mathbb{Z}/k\mathbb{Z} \cong \mathbb{Z}_k$. Por lo tanto $\mathbb{Z}_n/\langle [k] \rangle \cong \mathbb{Z}_k$.
