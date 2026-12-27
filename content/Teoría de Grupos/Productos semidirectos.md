---
description: "El producto semidirecto de dos grupos, que generaliza el producto directo permitiendo que un factor actúe sobre el otro por automorfismos: la versión interna con un subgrupo normal y un complemento, la construcción externa, los automorfismos de Z_n, y los ejemplos del grupo diedral y de un grupo no abeliano de orden 21."
---
En el [[Producto directo de grupos]], $N \times H$, los dos factores no se tocan: $(n,e)$ y $(e,h)$ conmutan. El grupo diedral muestra otra posibilidad. En $D_n$, las rotaciones forman un subgrupo normal $N=\langle r \rangle$, el subgrupo $H=\{e,s\}$ lo complementa, y todo elemento se escribe de forma única como $r^is^j$. Pero $D_n$ no es $\mathbb{Z}_n \times \mathbb{Z}_2$, porque $s$ no conmuta con $r$: conjugar por $s$ invierte las rotaciones, $srs^{-1}=r^{-1}$. El producto semidirecto es la construcción que registra cómo un factor actúa sobre el otro.

## Automorfismos

>[!definicion] Definición
> Un **automorfismo** de un grupo $N$ es un isomorfismo $N \to N$. Los automorfismos de $N$ forman un grupo con la composición, que se escribe $\mathrm{Aut}(N)$.

Si $N$ es un subgrupo normal de $G$, cada $g \in G$ da un automorfismo de $N$, la conjugación $n \mapsto gng^{-1}$, que manda $N$ en $N$ por ser normal. Es la forma en que el resto del grupo "mueve" a $N$.

>[!general] Los automorfismos de Z_n
>>[!teorema] Teorema
>> $\mathrm{Aut}(\mathbb{Z}_n) \cong \mathbb{Z}_n^\times$, el grupo de las unidades módulo $n$. El automorfismo que corresponde a la unidad $u$ es multiplicar por $u$.
>
>>[!demostracion] Demostración
>> Un homomorfismo $\alpha: \mathbb{Z}_n \to \mathbb{Z}_n$ queda determinado por $u=\alpha(1)$, porque $\alpha(k)=ku$. Es biyectivo si y solo si su imagen, que es el subgrupo generado por $u$, es todo $\mathbb{Z}_n$, es decir, si $u$ genera $\mathbb{Z}_n$, lo que pasa exactamente cuando $\mathrm{mcd}(u,n)=1$, como en [[Grupos cíclicos]]. Y componer multiplicar por $u$ con multiplicar por $v$ es multiplicar por $uv$, así que $u \mapsto (\text{multiplicar por } u)$ es un isomorfismo $\mathbb{Z}_n^\times \to \mathrm{Aut}(\mathbb{Z}_n)$.

Por ejemplo, $\mathrm{Aut}(\mathbb{Z}_3) \cong \mathbb{Z}_3^\times=\{1,2\}$, de orden $2$: la identidad y $k \mapsto -k$. Si $p$ es primo, $\mathrm{Aut}(\mathbb{Z}_p) \cong \mathbb{Z}_p^\times$ tiene orden $p-1$, y es cíclico, porque es el grupo multiplicativo del cuerpo $\mathbb{Z}_p$, como en [[Cuerpos finitos]].

## La versión interna

>[!general] Producto semidirecto interno
>>[!teorema] Teorema
>> Sean $N \trianglelefteq G$ y $H \leq G$ con $N \cap H=\{e\}$ y $NH=G$. Entonces todo elemento de $G$ se escribe de forma única como $nh$, con $n \in N$ y $h \in H$, y el producto es
>> $$
>> (n_1h_1)(n_2h_2)=\big(n_1·h_1n_2h_1^{-1}\big)(h_1h_2).
>> $$
>
>>[!demostracion] Demostración
>> Como $NH=G$, todo elemento es $nh$. Si $nh=n'h'$, entonces $n'^{-1}n=h'h^{-1} \in N \cap H=\{e\}$, así que $n=n'$ y $h=h'$. Para el producto, insertamos $h_1^{-1}h_1$: $n_1h_1n_2h_2=n_1(h_1n_2h_1^{-1})h_1h_2$, y $h_1n_2h_1^{-1} \in N$ porque $N$ es normal.

La fórmula dice que $G$ queda determinado por $N$, $H$ y la forma en que $H$ actúa sobre $N$ por conjugación. Cuando esa acción es trivial, es decir, cuando $N$ y $H$ conmutan, se recupera el producto directo. En ese caso se dice que $H$ es un **complemento** de $N$ y que $G$ es el **producto semidirecto interno** de $N$ y $H$.

## La versión externa

Ahora al revés: partimos de dos grupos $N$ y $H$ y de una forma de hacer actuar $H$ sobre $N$, y construimos $G$.

La idea es copiar la fórmula del producto semidirecto interno. Allí, al multiplicar $n_1h_1$ por $n_2h_2$, el $h_1$ "pasa por encima" de $n_2$ y lo transforma en $h_1n_2h_1^{-1}$. Ahora no hay un grupo ambiente donde conjugar, así que esa transformación se da como dato: para cada $h \in H$, un automorfismo $\varphi_h$ de $N$ que dice qué le hace $h$ a los elementos de $N$. Para que la fórmula sea asociativa, hacer actuar $h_1$ y después $h_2$ tiene que ser lo mismo que hacer actuar $h_1h_2$, y eso es pedir que $h \mapsto \varphi_h$ sea un homomorfismo.

>[!definicion] Definición
> Sean $N$ y $H$ grupos y sea $\varphi: H \to \mathrm{Aut}(N)$ un homomorfismo, con $\varphi_h$ el automorfismo que corresponde a $h$. El **producto semidirecto** $N \rtimes_\varphi H$ es el conjunto $N \times H$ con el producto
> $$
> (n_1,h_1)(n_2,h_2)=\big(n_1\varphi_{h_1}(n_2),\ h_1h_2\big).
> $$

>[!general] El producto semidirecto es un grupo
>>[!teorema] Teorema
>> $N \rtimes_\varphi H$ es un grupo. Las copias $N'=\{(n,e)\}$ y $H'=\{(e,h)\}$ son subgrupos isomorfos a $N$ y a $H$, $N'$ es normal, y $G$ es el producto semidirecto interno de $N'$ y $H'$.
>
>>[!demostracion] Demostración
>> **Asociatividad.** Calculando los dos lados, la segunda coordenada es $h_1h_2h_3$ en ambos. La primera es
>> $$
>> \big(n_1\varphi_{h_1}(n_2)\big)\varphi_{h_1h_2}(n_3) \quad \text{y} \quad n_1\varphi_{h_1}\big(n_2\varphi_{h_2}(n_3)\big)=n_1\varphi_{h_1}(n_2)\varphi_{h_1}(\varphi_{h_2}(n_3)),
>> $$
>> que coinciden porque $\varphi$ es un homomorfismo, así que $\varphi_{h_1h_2}=\varphi_{h_1} \circ \varphi_{h_2}$.
>>
>> **Neutro e inversos.** $(e,e)$ es el neutro, porque $\varphi_e$ es la identidad y $\varphi_h(e)=e$. El inverso de $(n,h)$ es $(\varphi_{h^{-1}}(n^{-1}),h^{-1})$: $(n,h)(\varphi_{h^{-1}}(n^{-1}),h^{-1})=(n\varphi_h(\varphi_{h^{-1}}(n^{-1})),e)=(nn^{-1},e)=(e,e)$.
>>
>> **Las copias.** En $N'$ el producto es $(n_1,e)(n_2,e)=(n_1n_2,e)$, y en $H'$ es $(e,h_1)(e,h_2)=(e,h_1h_2)$, así que son subgrupos isomorfos a $N$ y $H$. La función $(n,h) \mapsto h$ es un homomorfismo sobre $H$ con núcleo $N'$, así que $N'$ es normal. Claramente $N' \cap H'=\{(e,e)\}$, y $(n,h)=(n,e)(e,h)$, así que $N'H'=G$. Por último, $(e,h)(n,e)(e,h)^{-1}=(\varphi_h(n),e)$: la conjugación por $H'$ es la acción $\varphi$.

Si $\varphi$ es trivial, $N \rtimes_\varphi H=N \times H$. El caso interesante es cuando no lo es.

## Ejemplos

**El grupo diedral.** Sea $\varphi: \mathbb{Z}_2 \to \mathrm{Aut}(\mathbb{Z}_n)$ el homomorfismo que manda $1$ en $k \mapsto -k$. Entonces $\mathbb{Z}_n \rtimes_\varphi \mathbb{Z}_2 \cong D_n$: con $r=(1,0)$ y $s=(0,1)$, se cumple $r^n=e$, $s^2=e$ y $srs^{-1}=(\varphi_1(1),0)=(-1,0)=r^{-1}$. El grupo tiene $2n$ elementos, $r$ tiene orden $n$ y $s \notin \langle r \rangle$, así que, por **grupos con las mismas reglas** de [[Grupos de orden pequeño]], con $u=-1$ y $t=0$, es isomorfo a $D_n$.

Concretamente, como $\varphi_j$ es multiplicar por $(-1)^j$, el producto es

$$
(i,j)(k,l)=\big(i+(-1)^jk,\ j+l\big).
$$

El par $(i,j)$ es $r^is^j$, y la fórmula dice que pasar $s$ por encima de $r^k$ cambia $k$ por $-k$. Por ejemplo, en $D_3$, $(1,1)(1,0)=(1-1,\ 1)=(0,1)$, que es la cuenta $(rs)·r=r·(sr)=r·r^{-1}s=s$.

**Un grupo no abeliano de orden 21.** El grupo $\mathrm{Aut}(\mathbb{Z}_7) \cong \mathbb{Z}_7^\times$ tiene orden $6$, y el elemento $2$ tiene orden $3$, porque $2^3=8 \equiv 1 \pmod 7$. Sea $\varphi: \mathbb{Z}_3 \to \mathrm{Aut}(\mathbb{Z}_7)$ con $\varphi_1$ = multiplicar por $2$. Entonces $\mathbb{Z}_7 \rtimes_\varphi \mathbb{Z}_3$ es un grupo de orden $21$ que no es abeliano: con $a=(1,0)$ y $b=(0,1)$, se tiene $bab^{-1}=(2,0)=a^2 \neq a$. Un producto cualquiera se calcula igual: por ejemplo, $(3,1)(2,2)=(3+2·2,\ 1+2)=(7,3)=(0,0)$, así que $(3,1)$ y $(2,2)$ son inversos. En [[Grupos de orden pq]] vemos que, salvo isomorfismo, es el único grupo no abeliano de orden $21$.

![[grupos-semidirecto-z7-z3.svg|El 0 en turquesa con una flecha que vuelve a sí mismo, un triángulo azul de flechas 1 a 2, 2 a 4 y 4 a 1, y un triángulo naranja de flechas 3 a 6, 6 a 5 y 5 a 3|440]]

*La acción de $b$ sobre $\mathbb{Z}_7$: multiplicar por $2$. El $0$, en turquesa, queda fijo, y los demás elementos se mueven en dos ciclos de largo $3$, el azul y el naranjo. Por eso aplicar la acción tres veces es la identidad, lo que corresponde a $b^3=e$.*

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $S_3$ es el producto semidirecto interno de $A_3=\langle(1\,2\,3)\rangle$ y $\langle(1\,2)\rangle$.
>>[!demostracion]- Solución
>> $A_3$ tiene índice $2$, así que es normal. La intersección con $\langle(1\,2)\rangle$ es $\{e\}$, porque $(1\,2)$ es impar y $A_3$ solo tiene permutaciones pares. Por último, $|A_3\langle(1\,2)\rangle|=\frac{3·2}{1}=6$, así que el producto es todo $S_3$.

>[!ejercicio] Ejercicio
> Calcula $\mathrm{Aut}(\mathbb{Z}_8)$ y decide si es cíclico.
>>[!demostracion]- Solución
>> Por el teorema, $\mathrm{Aut}(\mathbb{Z}_8) \cong \mathbb{Z}_8^\times=\{1,3,5,7\}$. Cada elemento distinto de $1$ cumple $u^2 \equiv 1 \pmod 8$: $9$, $25$ y $49$ son $\equiv 1$. Luego no hay elementos de orden $4$, y el grupo es $\mathbb{Z}_2 \times \mathbb{Z}_2$, que no es cíclico.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Z}_4$ no es un producto semidirecto de dos subgrupos propios.
>>[!demostracion]- Solución
>> Los subgrupos propios distintos de $\{0\}$ de $\mathbb{Z}_4$ son solo $\{0,2\}$. Un producto semidirecto interno $NH=\mathbb{Z}_4$ con $N \cap H=\{0\}$ y los dos propios no triviales tendría $N=H=\{0,2\}$, y entonces $N \cap H \neq \{0\}$. Es el mismo fenómeno de [[Sucesiones exactas que se parten]]: la sucesión $0 \to \mathbb{Z}_2 \to \mathbb{Z}_4 \to \mathbb{Z}_2 \to 0$ no se parte.
