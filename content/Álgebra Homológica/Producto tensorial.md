---
description: "El producto tensorial de dos módulos, construido para convertir funciones bilineales en homomorfismos, con los cálculos R⊗M≅M, Z_m⊗Z_n≅Z_mcd(m,n) y Z_n⊗Q=0, y la demostración de que es exacto a la derecha pero no a la izquierda."
---
Muchas operaciones naturales son **bilineales**: lineales en cada variable por separado. El producto de matrices, el producto escalar o la multiplicación de un anillo son ejemplos. El producto tensorial $M \otimes N$ es el módulo construido para que las funciones bilineales desde $M \times N$ sean lo mismo que los homomorfismos desde $M \otimes N$. Es la otra mitad de la historia de [[Funtores Hom]]: donde $\mathrm{Hom}$ es exacto a la izquierda, el producto tensorial lo es a la derecha.

## Funciones bilineales

>[!definicion] Definición
> Sean $M$, $N$ y $P$ tres $R$-módulos. Una función $\beta: M \times N \to P$ es **bilineal** si, para todo $m,m' \in M$, $n,n' \in N$ y $r \in R$,
> $$
> \beta(m+m',n)=\beta(m,n)+\beta(m',n), \quad \beta(m,n+n')=\beta(m,n)+\beta(m,n'), \quad \beta(rm,n)=r\beta(m,n)=\beta(m,rn).
> $$

Por ejemplo, la multiplicación $R \times M \to M$, $(r,m) \mapsto rm$, es bilineal. Una función bilineal no es un homomorfismo de $M \times N$: por ejemplo, $\beta(2m,2n)=4\beta(m,n)$, no $2\beta(m,n)$.

## La construcción

>[!definicion] Definición
> Sea $F$ el $R$-módulo libre con una base $\{e_{(m,n)}\}$ indexada por los pares $(m,n) \in M \times N$, y sea $K$ el submódulo generado por todos los elementos
> $$
> e_{(m+m',n)}-e_{(m,n)}-e_{(m',n)}, \quad e_{(m,n+n')}-e_{(m,n)}-e_{(m,n')}, \quad e_{(rm,n)}-re_{(m,n)}, \quad e_{(m,rn)}-re_{(m,n)}.
> $$
> El **producto tensorial** es $M \otimes N=F/K$, y la clase de $e_{(m,n)}$ se escribe $m \otimes n$.

La idea es la de [[Generadores y relaciones]], ahora para módulos: los generadores son los símbolos $m \otimes n$, y las relaciones son exactamente las que hacen bilineal a la función $(m,n) \mapsto m \otimes n$:
$$
(m+m') \otimes n=m \otimes n+m' \otimes n, \qquad m \otimes (n+n')=m \otimes n+m \otimes n', \qquad (rm) \otimes n=r(m \otimes n)=m \otimes (rn).
$$
Los elementos de la forma $m \otimes n$ se llaman **tensores puros**. Todo elemento de $M \otimes N$ es una suma de tensores puros, pero no necesariamente uno solo.

>[!general] Propiedad universal del producto tensorial
>>[!teorema] Teorema
>> Para toda función bilineal $\beta: M \times N \to P$ existe un único homomorfismo $\bar{\beta}: M \otimes N \to P$ con $\bar{\beta}(m \otimes n)=\beta(m,n)$.
>
>>[!demostracion] Demostración
>> Como $F$ es libre, hay un único homomorfismo $\tilde{\beta}: F \to P$ con $\tilde{\beta}(e_{(m,n)})=\beta(m,n)$. Como $\beta$ es bilineal, $\tilde{\beta}$ se anula en cada generador de $K$; por ejemplo, $\tilde{\beta}(e_{(m+m',n)}-e_{(m,n)}-e_{(m',n)})=\beta(m+m',n)-\beta(m,n)-\beta(m',n)=0$. Luego se anula en $K$, y $\bar{\beta}(x+K)=\tilde{\beta}(x)$ está bien definido. Es único porque los $m \otimes n$ generan $M \otimes N$.

![[homologica-propiedad-tensorial.svg|Un triángulo con M por N arriba a la izquierda, M tensor N arriba a la derecha y P abajo a la derecha; una flecha rotulada con el símbolo tensor va de M por N a M tensor N, una flecha azul beta va de M por N a P, y una flecha punteada beta barra baja de M tensor N a P|330]]

*La flecha de arriba manda $(m,n)$ en $m \otimes n$. Toda función bilineal $\beta$, en azul, se factoriza de una única forma a través de ella: la flecha punteada $\bar{\beta}$ es un homomorfismo y $\bar{\beta}(m \otimes n)=\beta(m,n)$.*

En la práctica, para definir un homomorfismo desde $M \otimes N$ se da una fórmula en los tensores puros y se comprueba que es bilineal.

## Cálculos

>[!general] Producto con el anillo
>>[!teorema] Teorema
>> $R \otimes M \cong M$, con $r \otimes m \mapsto rm$.
>
>>[!demostracion] Demostración
>> La función $(r,m) \mapsto rm$ es bilineal, así que da un homomorfismo $\mu: R \otimes M \to M$. En el otro sentido, $\nu(m)=1 \otimes m$ es un homomorfismo. Se cumple $\mu(\nu(m))=1·m=m$, y $\nu(\mu(r \otimes m))=1 \otimes rm=r \otimes m$, usando la relación $(r·1) \otimes m=1 \otimes (rm)$. Como los tensores puros generan $R \otimes M$, $\nu \circ \mu$ es la identidad.

>[!general] Producto de grupos cíclicos
>>[!teorema] Teorema
>> Como grupos abelianos, $\mathbb{Z}_m \otimes \mathbb{Z}_n \cong \mathbb{Z}_d$, donde $d=\mathrm{mcd}(m,n)$.
>
>>[!demostracion] Demostración
>> Todo tensor puro es $a \otimes b=ab(1 \otimes 1)$, así que $\mathbb{Z}_m \otimes \mathbb{Z}_n$ está generado por $1 \otimes 1$. Además $m(1 \otimes 1)=m \otimes 1=0 \otimes 1=0$ y del mismo modo $n(1 \otimes 1)=0$. Por la identidad de Bézout, $d=um+vn$ con $u,v \in \mathbb{Z}$, así que $d(1 \otimes 1)=0$, y el grupo tiene a lo más $d$ elementos.
>>
>> Para la otra cota, la función $\mathbb{Z}_m \times \mathbb{Z}_n \to \mathbb{Z}_d$, $(a,b) \mapsto ab \bmod d$, está bien definida porque $d$ divide a $m$ y a $n$, y es bilineal. El homomorfismo que produce manda $1 \otimes 1$ en $1$, que genera $\mathbb{Z}_d$, así que es sobreyectivo. Luego el grupo tiene al menos $d$ elementos, y el homomorfismo es un isomorfismo.

En particular, si $m$ y $n$ son coprimos, $\mathbb{Z}_m \otimes \mathbb{Z}_n=0$. Por ejemplo, $\mathbb{Z}_2 \otimes \mathbb{Z}_3=0$, aunque ninguno de los dos es $0$.

**Un producto que se anula.** $\mathbb{Z}_n \otimes \mathbb{Q}=0$. Para un tensor puro $a \otimes q$, escribimos $q=n·\frac{q}{n}$ y movemos el $n$ al otro lado:
$$
a \otimes q=a \otimes n\frac{q}{n}=(na) \otimes \frac{q}{n}=0 \otimes \frac{q}{n}=0.
$$
Así, el producto tensorial puede destruir mucha información: el $n$ que anula a $\mathbb{Z}_n$ se puede "dividir" en $\mathbb{Q}$.

## Sumas directas

El producto tensorial se distribuye sobre las sumas directas, como la multiplicación de números sobre la suma.

>[!general] Producto de una suma directa
>>[!teorema] Teorema
>> $(M \oplus M') \otimes N \cong (M \otimes N) \oplus (M' \otimes N)$, con $(m,m') \otimes n \mapsto (m \otimes n,\,m' \otimes n)$.
>
>>[!demostracion] Demostración
>> La función $((m,m'),n) \mapsto (m \otimes n,\,m' \otimes n)$ es bilineal, porque cada coordenada lo es, así que da un homomorfismo $\Phi$. En el otro sentido, $(m,n) \mapsto (m,0) \otimes n$ es bilineal y da un homomorfismo $\iota: M \otimes N \to (M \oplus M') \otimes N$, y del mismo modo $(m',n) \mapsto (0,m') \otimes n$ da $\iota'$. Sea $\Psi(x,y)=\iota(x)+\iota'(y)$. En los tensores puros,
>> $$
>> \Psi(\Phi((m,m') \otimes n))=(m,0) \otimes n+(0,m') \otimes n=(m,m') \otimes n,
>> $$
>> y $\Phi(\Psi(m \otimes n,0))=\Phi((m,0) \otimes n)=(m \otimes n,\,0 \otimes n)=(m \otimes n,0)$, porque $0 \otimes n=(0·0) \otimes n=0(0 \otimes n)=0$; lo mismo con $(0,m' \otimes n)$. Como esos elementos generan, $\Psi \circ \Phi$ y $\Phi \circ \Psi$ son la identidad.

La misma demostración funciona con cualquier cantidad de sumandos, incluso infinitos. Junto con **producto con el anillo**, da $R^m \otimes N \cong N^m$, y en particular
$$
R^m \otimes R^n \cong R^{mn}.
$$
Si $e_1,\dots,e_m$ y $e_1',\dots,e_n'$ son las bases usuales, los $mn$ tensores $e_i \otimes e_j'$ forman una base de $R^m \otimes R^n$. Para espacios vectoriales, esto dice que **las dimensiones se multiplican**: $\dim(V \otimes W)=\dim V·\dim W$, mientras que en la suma directa se suman. Por ejemplo, $\mathbb{R}^2 \otimes \mathbb{R}^3$ tiene dimensión $6$, y un elemento cualquiera es una suma $\sum a_{ij}\,e_i \otimes e_j'$, que se puede pensar como una matriz de $2 \times 3$ con entradas $a_{ij}$. Los tensores puros $u \otimes v$ corresponden a las matrices de la forma $uv^T$, que son pocas: el segundo ejercicio muestra que $e_1 \otimes e_1+e_2 \otimes e_2$ no es una de ellas.

![[homologica-base-tensorial.svg|A la izquierda, dos casillas azules e1 y e2 y tres casillas naranjas e1 prima, e2 prima y e3 prima, con la cuenta 2 más 3 igual a 5. A la derecha, una tabla con e1 y e2 en azul en las filas, e1 prima, e2 prima y e3 prima en naranja en las columnas, y en cada una de las seis casillas turquesas el tensor ei tensor ej prima, con la cuenta 2 por 3 igual a 6|600]]

*En azul, la base de $\mathbb{R}^2$; en naranja, la de $\mathbb{R}^3$. Juntas forman una base de la suma directa, con $2+3$ elementos, mientras que la base de $\mathbb{R}^2 \otimes \mathbb{R}^3$, en turquesa, tiene un elemento por cada par, ordenados como las entradas de una matriz de $2 \times 3$.*

## Exactitud a la derecha

Fijado $M$, un homomorfismo $h: N \to N'$ produce $\mathrm{id} \otimes h: M \otimes N \to M \otimes N'$, con $m \otimes n \mapsto m \otimes h(n)$, que está bien definido porque $(m,n) \mapsto m \otimes h(n)$ es bilineal.

>[!general] El producto tensorial es exacto a la derecha
>>[!teorema] Teorema
>> Si $A \xrightarrow{f} B \xrightarrow{g} C \to 0$ es exacta, entonces
>> $$
>> M \otimes A \xrightarrow{\ \mathrm{id} \otimes f\ } M \otimes B \xrightarrow{\ \mathrm{id} \otimes g\ } M \otimes C \to 0
>> $$
>> es exacta.
>
>>[!demostracion] Demostración
>> **Sobreyectividad.** Cada $m \otimes c$ es $m \otimes g(b)$ para algún $b$, porque $g$ es sobreyectivo, y estos tensores generan $M \otimes C$.
>>
>> **$\mathrm{Im} \subseteq \ker$.** $(\mathrm{id} \otimes g)(\mathrm{id} \otimes f)(m \otimes a)=m \otimes g(f(a))=0$.
>>
>> **$\ker \subseteq \mathrm{Im}$.** Sea $I$ la imagen de $\mathrm{id} \otimes f$. Como $\mathrm{id} \otimes g$ se anula en $I$, induce $\gamma: (M \otimes B)/I \to M \otimes C$, y basta ver que $\gamma$ es inyectivo. Construimos un inverso. Para $(m,c)$, elegimos $b$ con $g(b)=c$ y sea $\delta(m,c)=m \otimes b+I$. No depende de la elección: si $g(b)=g(b')$, entonces $b-b' \in \ker g=\mathrm{Im}\,f$, digamos $b-b'=f(a)$, y $m \otimes b-m \otimes b'=m \otimes f(a) \in I$. Es bilineal, así que da un homomorfismo $\bar{\delta}: M \otimes C \to (M \otimes B)/I$ con $\bar{\delta}(\gamma(m \otimes b+I))=\bar{\delta}(m \otimes g(b))=m \otimes b+I$. Luego $\bar{\delta} \circ \gamma$ es la identidad, y $\gamma$ es inyectivo.

No es exacto a la izquierda. Aplicando $\mathbb{Z}_2 \otimes -$ a la sucesión exacta $0 \to \mathbb{Z} \xrightarrow{\cdot 2} \mathbb{Z}$ y usando $\mathbb{Z}_2 \otimes \mathbb{Z} \cong \mathbb{Z}_2$, con $a \otimes k \mapsto ka$, la flecha $\mathrm{id} \otimes (\cdot 2)$ manda $a \otimes 1$ en $a \otimes 2=2a \otimes 1$. Es decir, queda $\mathbb{Z}_2 \xrightarrow{\cdot 2} \mathbb{Z}_2$, que es la función $0$ y no es inyectiva, aunque multiplicar por $2$ en $\mathbb{Z}$ sí lo era. En [[Los funtores Tor]] medimos esta falla.

## Ejercicios

>[!ejercicio] Ejercicio
> Calcula $\mathbb{Z}_{12} \otimes \mathbb{Z}_{18}$ y $\mathbb{Z}_4 \otimes \mathbb{Z}_9$.
>>[!demostracion]- Solución
>> $\mathrm{mcd}(12,18)=6$, así que $\mathbb{Z}_{12} \otimes \mathbb{Z}_{18} \cong \mathbb{Z}_6$. $\mathrm{mcd}(4,9)=1$, así que $\mathbb{Z}_4 \otimes \mathbb{Z}_9=0$.

>[!ejercicio] Ejercicio
> Demuestra que en $\mathbb{Z}^2 \otimes \mathbb{Z}^2$ el elemento $e_1 \otimes e_1+e_2 \otimes e_2$ no es un tensor puro, donde $e_1=(1,0)$ y $e_2=(0,1)$.
>>[!demostracion]- Solución
>> La función $\mathbb{Z}^2 \times \mathbb{Z}^2 \to M_2(\mathbb{Z})$, $(u,v) \mapsto uv^{T}$, la matriz con entradas $u_iv_j$, es bilineal, así que da un homomorfismo $\mathbb{Z}^2 \otimes \mathbb{Z}^2 \to M_2(\mathbb{Z})$. Un tensor puro $u \otimes v$ va a $uv^T$, cuyo determinante es $u_1v_1u_2v_2-u_1v_2u_2v_1=0$. Pero $e_1 \otimes e_1+e_2 \otimes e_2$ va a la identidad, que tiene determinante $1$. Luego no es un tensor puro.

>[!ejercicio] Ejercicio
> Demuestra que $\mathbb{Q} \otimes \mathbb{Q}/\mathbb{Z}=0$, como grupos abelianos.
>>[!demostracion]- Solución
>> Sea $q \otimes x$ un tensor puro, con $x=\frac{a}{n}+\mathbb{Z}$. Entonces $nx=0$ en $\mathbb{Q}/\mathbb{Z}$, y como en el ejemplo de $\mathbb{Z}_n \otimes \mathbb{Q}$, $q \otimes x=n\frac{q}{n} \otimes x=\frac{q}{n} \otimes nx=0$. Como los tensores puros generan, el producto es $0$.
