---
description: "La cantidad de representaciones irreducibles de un grupo finito es la cantidad de clases de conjugación; la tabla de caracteres, con las tablas de Z_3, S_3, D_4 y Q_8, y la observación de que dos grupos distintos pueden tener la misma tabla."
---
Ya sabemos que los caracteres irreducibles son ortonormales y que la suma de los cuadrados de sus grados es $|G|$. Falta saber cuántos son. La respuesta es la cantidad de clases de conjugación del grupo, y con ella los caracteres se ordenan en una tabla cuadrada que resume buena parte de la estructura del grupo. En todo el artículo, $G$ es un grupo finito con clases de conjugación $C_1,\dots,C_k$, y las representaciones son sobre $\mathbb{C}$.

## Repaso

Una **función de clase** es una función $G \to \mathbb{C}$ constante en cada clase de conjugación, y los caracteres lo son, por [[Caracteres]]. Las funciones de clase forman un espacio vectorial de dimensión $k$: las funciones $f_j$ que valen $1$ en $C_j$ y $0$ fuera son una base, porque toda función de clase es $\sum_j f(C_j)f_j$, de una única manera. Por la **ortogonalidad de los caracteres**, de [[Relaciones de ortogonalidad]], los caracteres irreducibles distintos $\chi_1,\dots,\chi_r$ cumplen $\langle \chi_i,\chi_j \rangle=0$ si $i \neq j$ y $\langle \chi_i,\chi_i \rangle=1$.

## Cuántas irreducibles hay

Como los caracteres irreducibles son ortonormales, son linealmente independientes, y no puede haber más que la dimensión $k$. Lo difícil es ver que no faltan: que una función de clase perpendicular a todos ellos tiene que ser $0$. Para eso, se usan sus valores como pesos para sumar las matrices $\rho(g)$. Por el lema de Schur, esa suma es $0$ en cada irreducible, y por lo tanto en toda representación. En la representación regular, las matrices $\rho(g)$ son linealmente independientes, porque mandan $e_e$ en los vectores $e_g$, que son distintos elementos de la base, y eso obliga a que todos los pesos sean $0$.

>[!general] Irreducibles y clases de conjugación
>>[!teorema] Teorema
>> La cantidad de representaciones irreducibles de $G$, salvo equivalencia, es igual a la cantidad $k$ de clases de conjugación de $G$, y sus caracteres son una base del espacio de funciones de clase.
>
>>[!demostracion] Demostración
>> _Son independientes._ Si $\sum a_i\chi_i=0$, tomando el producto con $\chi_j$ queda $a_j=0$. Luego $r \leq k$.
>>
>> _Generan._ Sea $f$ una función de clase con $\langle f,\chi_i \rangle=0$ para todo $i$; veremos que $f=0$. Para cada representación $\rho: G \to GL(V)$, sea $T_\rho=\sum_{g \in G}\overline{f(g)}\,\rho(g)$. Para $h \in G$,
>>
>> $$
>> \rho(h)\,T_\rho\,\rho(h)^{-1}=\sum_{g}\overline{f(g)}\,\rho(hgh^{-1})=\sum_{g'}\overline{f(h^{-1}g'h)}\,\rho(g')=T_\rho,
>> $$
>>
>> donde $g'=hgh^{-1}$ recorre $G$ y $f(h^{-1}g'h)=f(g')$ porque $f$ es de clase. Así, $T_\rho$ es un homomorfismo de representaciones de $V$ en sí misma. Si $\rho$ es irreducible de grado $d$ y carácter $\chi_i$, por el **lema de Schur** de [[Lema de Schur]], $T_\rho=\lambda I$ con
>>
>> $$
>> \lambda=\frac{\mathrm{tr}\,T_\rho}{d}=\frac{1}{d}\sum_g\overline{f(g)}\chi_i(g)=\frac{|G|}{d}\,\overline{\langle f,\chi_i \rangle}=0.
>> $$
>>
>> Por el **teorema de Maschke**, de [[Subrepresentaciones y teorema de Maschke]], toda representación es suma directa de irreducibles, y $T_\rho$ actúa en cada sumando como $0$, así que $T_\rho=0$ para toda $\rho$. En la representación regular, $0=T_{\mathrm{reg}}(e_e)=\sum_g\overline{f(g)}\,e_g$, y como los $e_g$ son una base, $f(g)=0$ para todo $g$.
>>
>> _Conclusión._ Si los $\chi_i$ no generaran todas las funciones de clase, habría una función de clase $f \neq 0$ ortogonal a todos ellos: la diferencia entre una función de clase cualquiera $\varphi$ y $\sum_i\langle \varphi,\chi_i \rangle\chi_i$ es ortogonal a cada $\chi_j$. Luego los $\chi_i$ generan, son una base y $r=k$.

## La tabla de caracteres

>[!definicion] Definición
> La **tabla de caracteres** de $G$ es la tabla de $k \times k$ cuyas filas son los caracteres irreducibles y cuyas columnas son las clases de conjugación, con el valor $\chi_i(C_j)$ en cada casilla.

Por costumbre, la primera fila es el carácter trivial y la primera columna es la clase $\{e\}$, que da los grados. Arriba de cada columna se anota el tamaño de la clase, que se necesita para calcular productos internos.

**$\mathbb{Z}_3$.** Tres clases de un elemento cada una, y con $\omega=e^{2\pi i/3}$, por [[Lema de Schur]]:

| | $0$ | $1$ | $2$ |
|---|---|---|---|
| $\chi_1$ | $1$ | $1$ | $1$ |
| $\chi_2$ | $1$ | $\omega$ | $\omega^2$ |
| $\chi_3$ | $1$ | $\omega^2$ | $\omega$ |

**$S_3$.** Tres clases, de tamaños $1$, $3$ y $2$, y tres irreducibles, que ya conocemos:

| tamaño | $1$ | $3$ | $2$ |
|---|---|---|---|
| | $e$ | $(1\,2)$ | $(1\,2\,3)$ |
| trivial | $1$ | $1$ | $1$ |
| signo | $1$ | $-1$ | $1$ |
| triángulo | $2$ | $0$ | $-1$ |

![[representaciones-tabla-s3.svg|La tabla de caracteres de S_3 dibujada con colores: tres filas, chi 1, chi 2 y chi 3, y tres columnas, la identidad, las transposiciones y los 3-ciclos; las casillas positivas en tonos verdes, las negativas en tonos rojos y los ceros en gris|420]]

*La tabla de caracteres de $S_3$. Las filas $\chi_1$, $\chi_2$ y $\chi_3$ son los caracteres de la representación trivial, del signo y del triángulo. Dos filas distintas son ortogonales al ponderar cada columna por el tamaño de su clase.*

## D_4 y Q_8

$D_4$, el grupo de simetrías del cuadrado de [[Grupo diedral]], tiene cinco clases: $\{e\}$, $\{r^2\}$, $\{r,r^3\}$, $\{s,sr^2\}$ y $\{sr,sr^3\}$. Por [[La representación regular]], tiene cuatro irreducibles de grado $1$ y una de grado $2$.

- **Las de grado 1.** Un homomorfismo $\lambda: D_4 \to \mathbb{C}^{\times}$ cumple $\lambda(s)^2=1$ y, de $srs=r^{-1}$, $\lambda(r)=\lambda(r)^{-1}$, así que $\lambda(r)=\pm 1$ y $\lambda(s)=\pm 1$. Las cuatro elecciones de signos dan homomorfismos, porque respetan las relaciones $r^4=s^2=e$ y $srs=r^{-1}$. Todas valen $1$ en $r^2$.
- **La de grado 2.** Su carácter $\chi_5$ sale de la representación regular: $\chi_{\mathrm{reg}}=\chi_1+\chi_2+\chi_3+\chi_4+2\chi_5$. En $e$, $8=4+2\chi_5(e)$, así que $\chi_5(e)=2$. En $r^2$, $0=4+2\chi_5(r^2)$, así que $\chi_5(r^2)=-2$. En las otras tres clases, la suma de los cuatro caracteres de grado $1$ es $0$, así que $\chi_5=0$.

| tamaño | $1$ | $1$ | $2$ | $2$ | $2$ |
|---|---|---|---|---|---|
| | $e$ | $r^2$ | $r$ | $s$ | $sr$ |
| $\chi_1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_2$ | $1$ | $1$ | $1$ | $-1$ | $-1$ |
| $\chi_3$ | $1$ | $1$ | $-1$ | $1$ | $-1$ |
| $\chi_4$ | $1$ | $1$ | $-1$ | $-1$ | $1$ |
| $\chi_5$ | $2$ | $-2$ | $0$ | $0$ | $0$ |

El grupo de los cuaterniones $Q_8$ de [[Grupos de orden pequeño]] tiene las cinco clases $\{1\}$, $\{-1\}$, $\{\pm I\}$, $\{\pm J\}$ y $\{\pm K\}$, y un razonamiento parecido da **exactamente la misma tabla**, con $-1$ en el lugar de $r^2$ e $I,J,K$ en el de $r,s,sr$. Para un homomorfismo $\lambda: Q_8 \to \mathbb{C}^{\times}$, de $JI=-IJ$ sale $\lambda(-1)=1$, y de $I^2=J^2=-1$, $\lambda(I)=\pm 1$ y $\lambda(J)=\pm 1$, lo que da cuatro caracteres de grado $1$; el de grado $2$ sale de la representación regular igual que antes. Pero $D_4$ y $Q_8$ no son isomorfos: $D_4$ tiene cinco elementos de orden $2$ y $Q_8$ tiene uno solo. La tabla de caracteres dice mucho de un grupo, pero no todo.

## Cómo se llena una tabla

Las tablas de caracteres se arman casi siempre con las mismas herramientas:
1. Se cuentan las clases de conjugación y sus tamaños. Esa es la cantidad de filas.
2. Se buscan las representaciones de grado $1$, que son los homomorfismos $G \to \mathbb{C}^{\times}$. Se encuentran con generadores y relaciones, como en $D_4$: cada generador va a un número, y esos números tienen que cumplir las relaciones.
3. Se agregan representaciones conocidas, como las de permutación o las que vienen de la geometría, se les resta lo que ya se conoce, y se comprueba la irreducibilidad con $\langle \chi,\chi \rangle=1$.
4. Se multiplican las filas que ya se tienen por las de grado $1$, lo que da irreducibles por el último ejercicio de [[Relaciones de ortogonalidad]].
5. Lo que falta se completa con $\sum d_i^2=|G|$ y con las relaciones de las columnas: la del segundo ejercicio de abajo, y la siguiente.

>[!general] Norma de una columna
>>[!teorema] Teorema
>> Sean $\chi_1,\dots,\chi_k$ los caracteres irreducibles de $G$, y sea $g \in G$ con clase de conjugación $C$. Entonces
>> $$
>> \sum_{i=1}^k|\chi_i(g)|^2=\frac{|G|}{|C|}.
>> $$
>
>>[!demostracion] Demostración
>> Sea $f$ la función de clase que vale $1$ en $C$ y $0$ fuera. Por el teorema de **irreducibles y clases de conjugación**, $f=\sum_i\langle f,\chi_i \rangle\chi_i$, y en la suma que define $\langle f,\chi_i \rangle$ solo aportan los $|C|$ elementos de $C$, así que $\langle f,\chi_i \rangle=\frac{|C|}{|G|}\overline{\chi_i(g)}$. Evaluando en $g$, $1=f(g)=\frac{|C|}{|G|}\sum_i\overline{\chi_i(g)}\chi_i(g)$, que es la fórmula.

En la tabla de $D_4$, la columna de $r$ da $1+1+1+1+0=4=\frac{8}{2}$, y la de $r^2$ da $1+1+1+1+4=8=\frac{8}{1}$.

**Ejemplo: la tabla de $S_3$ sin el triángulo.** Supongamos que solo conocemos la trivial y el signo. Como hay tres clases, falta una fila, con valores $d$, $x$ e $y$. La norma de cada columna da
$$
1+1+d^2=\frac{6}{1}, \qquad 1+1+|x|^2=\frac{6}{3}, \qquad 1+1+|y|^2=\frac{6}{2},
$$
así que $d=2$, $x=0$ y $|y|=1$. Para saber cuál número de módulo $1$ es $y$, usamos que la columna de $e$ es ortogonal a la de los $3$-ciclos, por el segundo ejercicio de abajo: $1·1+1·1+2·\bar{y}=0$, así que $y=-1$. Sale la fila $(2,0,-1)$ del triángulo, sin haber construido la representación.

## Ejercicios

>[!ejercicio] Ejercicio
> Verifica que las filas $\chi_2$ y $\chi_5$ de la tabla de $D_4$ son ortogonales y que $\chi_5$ tiene norma $1$.
>>[!demostracion]- Solución
>> $\langle \chi_2,\chi_5 \rangle=\frac{1}{8}(1·1·2+1·1·(-2)+2·1·0+2·(-1)·0+2·(-1)·0)=0$. Y $\langle \chi_5,\chi_5 \rangle=\frac{1}{8}(4+4+0+0+0)=1$.

>[!ejercicio] Ejercicio
> Demuestra que las columnas de una tabla de caracteres también son ortogonales: si $g$ y $h$ no son conjugados, $\sum_i\chi_i(g)\overline{\chi_i(h)}=0$.
>>[!demostracion]- Solución
>> Sea $f$ la función de clase que vale $1$ en la clase $C$ de $h$ y $0$ fuera. Por el teorema, $f=\sum_i\langle f,\chi_i \rangle\chi_i$, y $\langle f,\chi_i \rangle=\frac{|C|}{|G|}\overline{\chi_i(h)}$. Evaluando en $g$, que no está en $C$, se obtiene $0=\frac{|C|}{|G|}\sum_i\overline{\chi_i(h)}\chi_i(g)$.

>[!ejercicio] Ejercicio
> Demuestra que $G$ es abeliano si y solo si todas sus representaciones irreducibles tienen grado $1$.
>>[!demostracion]- Solución
>> Si $G$ es abeliano, lo dice el [[Lema de Schur]]. Si todas tienen grado $1$, hay $\sum d_i^2=|G|$ de ellas, así que hay $|G|$ clases de conjugación, y cada clase tiene un solo elemento. Por **el centro son las clases de un elemento**, de [[Ecuación de clases y centro de un grupo]], todo elemento está en el centro, y $G$ es abeliano.
