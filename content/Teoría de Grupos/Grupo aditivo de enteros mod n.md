---
description: El grupo de los enteros módulo n con la suma de clases, por qué esa suma está bien definida, por qué es un grupo abeliano y cómo se parece a las rotaciones de un polígono.
---
Si son las 9 y pasan 5 horas, el reloj marca las 2, no las 14. En un reloj, sumar horas funciona como la suma de siempre, salvo que al llegar a 12 se vuelve a empezar. Algo muy parecido ocurre con las rotaciones de un polígono: en [[Grupo diedral]] vimos que $r^n=e$, así que al componer rotaciones los exponentes se suman y, al llegar a $n$, vuelven a $0$. El grupo aditivo de enteros módulo $n$ captura exactamente esta idea, pero con números. Para construirlo usaremos las clases de equivalencia de [[Relaciones de equivalencia]] y [[Particiones]].

## Los enteros módulo n

Recordemos que, para $n \in \mathbb{N}$, definimos $a \equiv b \pmod{n} \iff$ existe un $k \in \mathbb{Z}$ tal que $b-a=kn$, y que esta relación es una relación de equivalencia en $\mathbb{Z}$. Las reglas para calcular con congruencias están en [[Congruencias]]. La clase de equivalencia de $a$ es $[a]=\{y\in \mathbb{Z} \mid a \equiv y \pmod{n}\}$.

>[!definicion] Definición
> Para $n \in \mathbb{N}$, el conjunto de los **enteros módulo $n$** es el conjunto cociente $\mathbb{Z}_n \coloneqq \mathbb{Z}/\equiv_n\ =\{[a] \mid a \in \mathbb{Z}\}$.

En [[Particiones]] vimos que $\mathbb{Z}/\equiv_5\ =\{[0],[1],[2],[3],[4]\}$. Antes de generalizar esto a cualquier $n$, necesitamos saber exactamente cuándo dos clases son iguales.

>[!general] Igualdad de clases
>>[!teorema] Teorema
>> Para todo $a,b \in \mathbb{Z}$, $[a]=[b] \iff a \equiv b \pmod{n}$.
>
>>[!demostracion] Demostración
>> - _Sentido $\Rightarrow$_: Supongamos que $[a]=[b]$. Por **reflexividad**, $b \equiv b \pmod{n}$, así que $b \in [b]$. Como $[b]=[a]$, $b \in [a]$, y por definición de $[a]$, $a \equiv b \pmod{n}$.
>> - _Sentido $\Leftarrow$_: Supongamos que $a \equiv b \pmod{n}$. Sea $y \in [b]$, es decir, $b \equiv y \pmod{n}$. Por **transitividad**, $a \equiv y \pmod{n}$, así que $y \in [a]$. Luego $[b] \subseteq [a]$. Por **simetría**, $b \equiv a \pmod{n}$, y el mismo argumento intercambiando los papeles de $a$ y $b$ da $[a] \subseteq [b]$. Por ambas inclusiones, $[a]=[b]$.
>>
>> Habiendo verificado las dos direcciones, $[a]=[b] \iff a \equiv b \pmod{n}$.

Para describir $\mathbb{Z}_n$ usaremos el **algoritmo de la división**, que se demuestra en [[Divisibilidad y división con resto]]: para todo $a \in \mathbb{Z}$ y $n \in \mathbb{N}$ existen únicos $q,r \in \mathbb{Z}$ tales que $a=qn+r$ y $0 \leq r \leq n-1$. A $r$ se le llama el **resto** de dividir $a$ por $n$.

>[!general] Los elementos de $\mathbb{Z}_n$
>>[!teorema] Teorema
>> $\mathbb{Z}_n=\{[0],[1],\dots,[n-1]\}$, y estas $n$ clases son distintas entre sí. En particular, $\mathbb{Z}_n$ tiene exactamente $n$ elementos.
>
>>[!demostracion] Demostración
>> Sea $[a] \in \mathbb{Z}_n$. Por el algoritmo de la división, existen $q,r \in \mathbb{Z}$ tales que $a=qn+r$, con $0 \leq r \leq n-1$. Luego $r-a=-qn$, con $-q \in \mathbb{Z}$, así que $a \equiv r \pmod{n}$. Por la **igualdad de clases**, $[a]=[r]$, con $r \in \{0,1,\dots,n-1\}$. Por lo tanto $\mathbb{Z}_n \subseteq \{[0],[1],\dots,[n-1]\}$. Como cada $[r]$ es la clase de un entero, también $\{[0],[1],\dots,[n-1]\} \subseteq \mathbb{Z}_n$. Por ambas inclusiones, $\mathbb{Z}_n=\{[0],[1],\dots,[n-1]\}$.
>>
>> Ahora, sean $r,s \in \{0,1,\dots,n-1\}$ tales que $[r]=[s]$. Por la **igualdad de clases**, $r \equiv s \pmod{n}$, es decir, existe un $k \in \mathbb{Z}$ tal que $s-r=kn$. Como $0 \leq r,s \leq n-1$, tenemos $-(n-1) \leq s-r \leq n-1$, es decir, $-(n-1) \leq kn \leq n-1$. Dividiendo por $n>0$, obtenemos $-1 < -\frac{n-1}{n} \leq k \leq \frac{n-1}{n} < 1$. Como $k$ es entero, $k=0$, y por lo tanto $s-r=0$, es decir, $r=s$. Luego dos clases $[r]$ y $[s]$ con $r \neq s$ son distintas, y $\mathbb{Z}_n$ tiene exactamente $n$ elementos.

A $r$ se le suele llamar el **representante canónico** de la clase $[a]$. Por ejemplo, en $\mathbb{Z}_5$, $[13]=[3]$ porque $13=2·5+3$, y $[-4]=[1]$ porque $-4=(-1)·5+1$.

## La suma de clases

Ahora queremos sumar clases. La definición natural es sumar representantes:

>[!definicion] Definición
> Para todo $[a],[b] \in \mathbb{Z}_n$, definimos $[a]+[b] \coloneqq [a+b]$.

Pero hay un problema. Una misma clase tiene infinitos nombres: en $\mathbb{Z}_5$, $[2]=[7]=[-3]$. La definición usa los números $a$ y $b$, así que, si calculamos la misma suma con otros nombres, podríamos obtener una clase distinta, y entonces la definición no tendría sentido. Por ejemplo, $[2]+[4]=[6]=[1]$, y usando otros nombres para las mismas clases, $[7]+[9]=[16]=[1]$. Coinciden, pero eso hay que demostrarlo para todos los casos. Cuando una definición no depende del nombre que elegimos, decimos que está **bien definida**.

>[!general] La suma está bien definida
>>[!teorema] Teorema
>> Para todo $a,a',b,b' \in \mathbb{Z}$, si $[a]=[a']$ y $[b]=[b']$, entonces $[a+b]=[a'+b']$.
>
>>[!demostracion] Demostración
>> Sean $a,a',b,b' \in \mathbb{Z}$ con $[a]=[a']$ y $[b]=[b']$. Por la **igualdad de clases**, $a \equiv a' \pmod{n}$ y $b \equiv b' \pmod{n}$. Por definición, existen $p,q \in \mathbb{Z}$ tales que $a'-a=pn$ y $b'-b=qn$. Sumando ambas ecuaciones, obtenemos $(a'+b')-(a+b)=pn+qn=(p+q)n$. Sea $k=p+q$. Como $p,q \in \mathbb{Z}$, $k \in \mathbb{Z}$. Luego $(a'+b')-(a+b)=kn$, y por definición, $a+b \equiv a'+b' \pmod{n}$. Por la **igualdad de clases**, $[a+b]=[a'+b']$.

En la práctica, para sumar en $\mathbb{Z}_n$ se suman los representantes y se toma el resto de dividir por $n$, igual que en el reloj.

![[grupo-aditivo-reloj-z5.svg|Las clases de cero a cuatro en un círculo, cada una de un color, con cuatro flechas naranjas numeradas que avanzan desde la clase tres hasta la clase dos|420]]

*En $\mathbb{Z}_5$, sumar $[4]$ a $[3]$ es avanzar cuatro pasos por el círculo desde $[3]$: se pasa por $[4]$, $[0]$ y $[1]$, y se llega a $[2]$. Así, $[3]+[4]=[2]$.*

## Notación aditiva

Cuando la operación de un grupo es una suma, se acostumbra cambiar la notación que usamos en [[Propiedades básicas]]. La operación se escribe $+$ en vez de $·$, el neutro se escribe $0$ en vez de $e$ y el inverso de $a$ se escribe $-a$ en vez de $a^{-1}$. Las potencias también cambian: en vez de $a^n=a·a···a$, escribimos $na=a+a+\dots+a$, con $n$ sumandos. Con esto, la definición de potencias queda $1a=a$ y $(n+1)a=a+na$. Las propiedades que ya demostramos siguen valiendo, solo que escritas de otra forma. Por ejemplo, la suma de exponentes $a^m·a^n=a^{m+n}$ se convierte en $ma+na=(m+n)a$, y el producto de exponentes $(a^m)^n=a^{mn}$, en $n(ma)=(nm)a$. Por costumbre, la notación aditiva se reserva para grupos abelianos.

## Por qué es un grupo

>[!teorema] Teorema
> $(\mathbb{Z}_n,+)$ es un grupo abeliano.

>[!demostracion] Demostración
> Sean $[a],[b],[c] \in \mathbb{Z}_n$. Gracias a que la suma está bien definida, $+$ es efectivamente una operación binaria en $\mathbb{Z}_n$. Luego:
>
> 1. Como $a+b \in \mathbb{Z}$, $[a]+[b]=[a+b] \in \mathbb{Z}_n$. Por lo tanto hay **clausura**.
>
> 2. Por definición de la suma y por la asociatividad de la suma en $\mathbb{Z}$: $([a]+[b])+[c]=[a+b]+[c]=[(a+b)+c]=[a+(b+c)]=[a]+[b+c]=[a]+([b]+[c])$. Por lo tanto hay **asociatividad**.
>
> 3. $[0]+[a]=[0+a]=[a]$. Como $[a]$ es arbitrario, $[0]$ es el **neutro**.
>
> 4. Como $-a \in \mathbb{Z}$, $[-a] \in \mathbb{Z}_n$, y $[-a]+[a]=[-a+a]=[0]$. Por lo tanto todo elemento tiene **inverso**, con $-[a]=[-a]$.
>
> 5. Por la conmutatividad de la suma en $\mathbb{Z}$, $[a]+[b]=[a+b]=[b+a]=[b]+[a]$. Por lo tanto hay **conmutatividad**.
>
> Reunidos los cuatro axiomas y la conmutatividad, $(\mathbb{Z}_n,+)$ es un grupo abeliano.

Notemos que cada axioma se hereda de $(\mathbb{Z},+)$, que ya sabemos que es un grupo por [[Definiciones de grupo]]. Lo único que hubo que trabajar fue demostrar que la suma está bien definida.

Esto explica por qué construimos $\mathbb{Z}_n$ con clases de equivalencia, en vez de tomar simplemente el conjunto $\{0,1,\dots,n-1\}$ con la regla "sumar y quedarse con el resto". Las dos ideas dan los mismos resultados, pero con la segunda la asociatividad no es evidente: habría que demostrar que el resto de dividir por $n$ el número "resto de $a+b$, más $c$" es igual al resto de dividir por $n$ el número "$a$, más el resto de $b+c$", lo que es cierto pero requiere trabajo. Con las clases, en cambio, las cuentas se hacen en $\mathbb{Z}$, donde ya sabemos que todo funciona, y la clase se toma al final.

Además, como $(n-a)-(-a)=n=1·n$, tenemos $[-a]=[n-a]$, así que el inverso de $[a]$ también se puede escribir con su representante canónico como $[n-a]$. Por ejemplo, en $\mathbb{Z}_5$, $-[3]=[2]$, ya que $[3]+[2]=[5]=[0]$.

Como $\mathbb{Z}_n$ es finito, podemos escribir todas las sumas en una tabla, poniendo en la fila de $[a]$ y la columna de $[b]$ el resultado de $[a]+[b]$:

![[grupo-aditivo-tabla-z5.svg|Una tabla de cinco por cinco con las clases de cero a cuatro, en la que cada fila repite la anterior corrida un lugar a la izquierda|400]]

*La tabla de $(\mathbb{Z}_5,+)$. Cada fila es la anterior corrida un lugar, y cada clase aparece exactamente una vez en cada fila y en cada columna.*

La tabla es simétrica respecto a la diagonal, porque el grupo es abeliano. Que cada elemento aparezca una sola vez en cada fila y columna no es casualidad: lo demostraremos para todo grupo en [[Biyectividad del producto y orden]] y [[Tablas de Cayley]].

## Conexión con las rotaciones

En [[Grupo diedral]] demostramos que, para $p,q \in [0,n-1]$, $r^p \circ r^q=r^c$, donde $c$ es el resto de dividir $p+q$ por $n$. En $\mathbb{Z}_n$ ocurre exactamente lo mismo: $[p]+[q]=[c]$. Es decir, si cambiamos el nombre de cada rotación $r^k$ por $[k]$, la composición de rotaciones se convierte en la suma de $\mathbb{Z}_n$. Las rotaciones $\{e,r,\dots,r^{n-1}\}$ y $\mathbb{Z}_n$ son, en el fondo, el mismo grupo con elementos distintos. En [[Homomorfismos e isomorfismos]] formalizaremos esta idea con el concepto de **isomorfismo**.

Otra similitud es que todas las rotaciones son potencias de $r$, y todos los elementos de $\mathbb{Z}_n$ se obtienen sumando $[1]$ consigo mismo:

>[!general] Múltiplos de $[1]$
>>[!teorema] Teorema
>> Para todo $k \in \mathbb{N}$, $k[1]=[k]$.
>
>>[!demostracion] Demostración
>> Sea $P(k): k[1]=[k]$. Por definición, $1[1]=[1]$, así que $P(1)$ es verdadera. Sea $P(k)$ verdadera, con $k \in \mathbb{N}$. Luego, por definición de potencias en notación aditiva, $(k+1)[1]=[1]+k[1]$. Como $P(k)$ es verdadera, $[1]+k[1]=[1]+[k]=[1+k]=[k+1]$. Luego $(k+1)[1]=[k+1]$, por lo que $P(k+1)$ es verdadera. Como $P(1)$ es verdadera y $P(k) \implies P(k+1)$, por inducción, para todo $k \in \mathbb{N}$, $k[1]=[k]$.

De este modo, $\mathbb{Z}_n=\{[0],1[1],2[1],\dots,(n-1)[1]\}$, igual que las rotaciones son $\{e,r,r^2,\dots,r^{n-1}\}$. Los grupos en que todos los elementos son potencias de un mismo elemento se llaman **cíclicos**, y los estudiamos en [[Grupos cíclicos]].

Las clases también se pueden multiplicar, con $[a]·[b]=[a·b]$. Con la suma y la multiplicación a la vez, $\mathbb{Z}_n$ es un anillo, y lo estudiamos en [[Dominios de integridad y cuerpos]].

## Ejercicios

>[!ejercicio] Ejercicio
> En $\mathbb{Z}_8$, encuentra el inverso de $[3]$, de $[5]$ y de $[4]$.
>>[!demostracion]- Solución
>> Como $-[a]=[n-a]$, con $n=8$: $-[3]=[5]$, ya que $[3]+[5]=[8]=[0]$. Del mismo modo, $-[5]=[3]$, ya que $[5]+[3]=[0]$. Por último, $-[4]=[4]$, ya que $[4]+[4]=[8]=[0]$. Es decir, $[4]$ es su propio inverso.

>[!ejercicio] Ejercicio
> Demuestra que para todo $[a] \in \mathbb{Z}_n$, $n[a]=[0]$.
>>[!demostracion]- Solución
>> Primero demostramos que para todo $k \in \mathbb{N}$, $k[a]=[ka]$. Sea $P(k): k[a]=[ka]$. Por definición, $1[a]=[a]=[1a]$, así que $P(1)$ es verdadera. Sea $P(k)$ verdadera. Luego $(k+1)[a]=[a]+k[a]=[a]+[ka]=[a+ka]=[(k+1)a]$, así que $P(k+1)$ es verdadera. Por inducción, para todo $k \in \mathbb{N}$, $k[a]=[ka]$.
>>
>> Con $k=n$, obtenemos $n[a]=[na]$. Como $na-0=a·n$, con $a \in \mathbb{Z}$, tenemos $0 \equiv na \pmod{n}$, y por la **igualdad de clases**, $[na]=[0]$. Por lo tanto $n[a]=[0]$.

>[!ejercicio] Ejercicio
> Definamos el producto de clases como $[a]·[b] \coloneqq [ab]$.
> 1. Demuestra que este producto está bien definido.
> 2. Demuestra que $(\mathbb{Z}_6 \setminus \{[0]\},·)$ no es un grupo.
>>[!demostracion]- Solución
>> 1. Sean $a,a',b,b' \in \mathbb{Z}$ con $[a]=[a']$ y $[b]=[b']$. Por la **igualdad de clases**, existen $p,q \in \mathbb{Z}$ tales que $a'=a+pn$ y $b'=b+qn$. Multiplicando, $a'b'=(a+pn)(b+qn)=ab+aqn+bpn+pqn^2=ab+(aq+bp+pqn)n$. Sea $k=aq+bp+pqn$, que es entero. Luego $a'b'-ab=kn$, así que $ab \equiv a'b' \pmod{n}$, y por la **igualdad de clases**, $[ab]=[a'b']$. Por lo tanto el producto está bien definido.
>>
>> 2. $[2]$ y $[3]$ están en $\mathbb{Z}_6 \setminus \{[0]\}$, pero $[2]·[3]=[6]=[0]$, que no está en $\mathbb{Z}_6 \setminus \{[0]\}$. Como falla la clausura, $(\mathbb{Z}_6 \setminus \{[0]\},·)$ no es un grupo. Esto es parecido a lo que ocurría con $(\mathbb{Q},·)$ en [[Definiciones de grupo]], salvo que acá el problema aparece aunque hayamos quitado el $[0]$.
