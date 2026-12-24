---
description: "Las cinco representaciones irreducibles de S_4, construidas con el signo, la representación de permutación, un homomorfismo de S_4 en S_3 y el producto por el signo, y su tabla de caracteres."
---
El grupo $S_4$ tiene $24$ elementos y, por [[Clases de conjugación del grupo simétrico]], cinco clases de conjugación. Por el teorema **irreducibles y clases de conjugación** de [[Tablas de caracteres]], tiene entonces exactamente cinco representaciones irreducibles, y por la **descomposición de la representación regular**, de [[La representación regular]], la suma de los cuadrados de sus grados es $24$. La única forma de escribir $24$ como suma de cinco cuadrados positivos es $1+1+4+9+9$: los grados son $1$, $1$, $2$, $3$ y $3$. Este artículo construye las cinco.

Para ver que no hay otra forma, notemos que ningún grado es $4$ o más: si uno lo fuera, quedaría $24-16=8$ para los otros cuatro cuadrados, y cuatro cuadrados positivos que suman $8$ tendrían que ser todos menores que $8$, es decir, $1$ o $4$, pero $1+1+1+1=4$, $4+1+1+1=7$ y con dos $4$ ya se pasa de $8$. Así, hay $a$ grados iguales a $1$, $b$ iguales a $2$ y $c$ iguales a $3$, con
$$
a+b+c=5, \qquad a+4b+9c=24.
$$
Restando, $3b+8c=19$. Con $c=0$ o $c=1$, $3b$ sería $19$ u $11$, que no son múltiplos de $3$, así que $c=2$, $b=1$ y $a=2$.

Las columnas de la tabla son las cinco clases, con los tamaños de [[Clases de conjugación del grupo simétrico]]:

| Clase | $e$ | $(1\,2)$ | $(1\,2)(3\,4)$ | $(1\,2\,3)$ | $(1\,2\,3\,4)$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| Tamaño | $1$ | $6$ | $3$ | $8$ | $6$ |

## Las dos de grado uno

La **trivial** manda todo en $1$, y el **signo** manda cada permutación en su signo, de [[Signo de una permutación y grupo alternante]]. El signo de un ciclo de largo $k$ es $(-1)^{k-1}$, así que su carácter vale $1,-1,1,1,-1$ en las cinco clases. Las dos son irreducibles por tener grado $1$.

## La estándar

La **representación de permutación** de $S_4$ en $\mathbb{C}^4$ manda cada $\sigma$ en la matriz que permuta los vectores de la base: $\sigma(e_i)=e_{\sigma(i)}$. En la diagonal de esa matriz hay un $1$ por cada $i$ con $\sigma(i)=i$, así que su carácter es la cantidad de **puntos fijos**: $4,2,0,1,0$ en las cinco clases.

El vector $e_1+e_2+e_3+e_4$ queda fijo por todas las permutaciones, así que genera una copia de la trivial, y el carácter de lo que queda es $\chi_{\text{est}}=\chi_{\text{perm}}-1$, que vale $3,1,-1,0,-1$. Con el criterio de irreducibilidad de [[Relaciones de ortogonalidad]], ponderando cada columna por el tamaño de su clase,
$$
\langle \chi_{\text{est}},\chi_{\text{est}} \rangle=\frac{1}{24}\left(1·9+6·1+3·1+8·0+6·1\right)=\frac{24}{24}=1,
$$
así que es irreducible. Se llama la representación **estándar**.

## Producto por el signo

Por el tercer ejercicio de [[Relaciones de ortogonalidad]], multiplicar un carácter irreducible por un carácter de grado $1$ da otro irreducible. Así, $\chi_{\text{est}}·\mathrm{sgn}$ es irreducible, con valores $3,-1,-1,0,1$. Es distinta de la estándar, porque los caracteres difieren en las transposiciones.

## La de grado dos, desde S_3

Falta la de grado $2$, y viene de un hecho especial de $S_4$: tiene un homomorfismo sobreyectivo hacia $S_3$.

Hay exactamente tres maneras de partir $\{1,2,3,4\}$ en dos pares:
$$
P_1=\{12 \mid 34\}, \qquad P_2=\{13 \mid 24\}, \qquad P_3=\{14 \mid 23\}.
$$
Una permutación de $\{1,2,3,4\}$ manda cada partición en pares en otra, así que permuta $P_1$, $P_2$ y $P_3$. Esto es una acción de $S_4$ sobre un conjunto de tres elementos, y da un homomorfismo $\pi: S_4 \to S_3$, como en [[Acciones de grupo y teorema órbita-estabilizador]]. Por ejemplo:
- $(1\,2)$ deja fijo $P_1$ e intercambia $P_2$ con $P_3$, porque $\{13 \mid 24\} \mapsto \{23 \mid 14\}$.
- $(1\,2\,3)$ manda $P_1 \mapsto P_3$, $P_3 \mapsto P_2$ y $P_2 \mapsto P_1$: es un $3$-ciclo.
- $(1\,2)(3\,4)$ deja fijas las tres.

Como la imagen contiene una transposición y un $3$-ciclo, que generan $S_3$, $\pi$ es sobreyectivo. Su núcleo tiene $24/6=4$ elementos: la identidad y las tres permutaciones del tipo $(1\,2)(3\,4)$.

Ahora sea $\rho$ la representación del triángulo de $S_3$, de grado $2$, de [[Tablas de caracteres]]. La composición $\rho \circ \pi$ es una representación de $S_4$. Es irreducible: como $\pi$ es sobreyectivo, las matrices $\rho(\pi(g))$ son todas las matrices $\rho(h)$ con $h \in S_3$, y un subespacio invariante por ellas lo sería para $\rho$, que es irreducible. Su carácter es el del triángulo evaluado en $\pi(g)$:
- En $e$ y en $(1\,2)(3\,4)$, $\pi(g)=e$, y vale $2$.
- En $(1\,2)$, $\pi(g)$ es una transposición, y vale $0$.
- En $(1\,2\,3)$, $\pi(g)$ es un $3$-ciclo, y vale $-1$.
- En $(1\,2\,3\,4)$, que manda $P_1 \mapsto P_3$, $P_3 \mapsto P_1$ y deja fijo $P_2$, $\pi(g)$ es una transposición, y vale $0$.

## La tabla

![[representaciones-tabla-s4.svg|La tabla de caracteres de S_4 con colores: cinco filas, de chi 1 a chi 5, y cinco columnas, la identidad, las transposiciones, los pares de transposiciones, los 3-ciclos y los 4-ciclos, con los tamaños de las clases debajo|600]]

*La tabla de caracteres de $S_4$. Las filas son los caracteres de la trivial ($\chi_1$), del signo ($\chi_2$), del triángulo ($\chi_3$), de la estándar ($\chi_4$) y de la estándar por el signo ($\chi_5$). Debajo de cada columna, en la fila $|C|$, el tamaño de su clase.*

Las cinco filas son distintas e irreducibles, y son tantas como las clases, así que son todas. Se puede comprobar la ortogonalidad: por ejemplo, la fila del triángulo con la estándar da $\frac{1}{24}(2·3+0+3·2·(-1)+8·(-1)·0+0)=\frac{1}{24}(6-6)=0$.

## Ejercicios

>[!ejercicio] Ejercicio
> Comprueba que la fila del triángulo es ortogonal a la del signo, y que tiene norma $1$.
>>[!demostracion]- Solución
>> Con el signo: $\frac{1}{24}(1·2·1+6·0·(-1)+3·2·1+8·(-1)·1+6·0·(-1))=\frac{1}{24}(2+6-8)=0$. Su norma: $\frac{1}{24}(4+0+3·4+8·1+0)=\frac{24}{24}=1$.

>[!ejercicio] Ejercicio
> Descompón la representación de permutación de $S_4$ en $\mathbb{C}^4$, y la representación de $S_4$ que permuta las tres particiones en pares.
>>[!demostracion]- Solución
>> La primera es trivial más estándar, por construcción. La segunda tiene carácter igual a la cantidad de particiones fijas: $3,1,3,0,1$. Su producto con la trivial es $\frac{1}{24}(3+6+9+0+6)=1$ y con el triángulo es $\frac{1}{24}(6+0+18+0+0)=1$, y $1+2=3$ es el grado. Luego es trivial más triángulo, igual que la representación de permutación de $S_3$.

>[!ejercicio] Ejercicio
> El grupo de rotaciones del cubo es isomorfo a $S_4$. Usando la tabla, ¿qué representación de grado $3$ de $S_4$ es la de las rotaciones del cubo, sabiendo que una rotación de $180°$ alrededor de un eje por los centros de dos caras opuestas tiene traza $-1$ y corresponde a un par de transposiciones, y una rotación de $90°$ tiene traza $1$ y corresponde a un $4$-ciclo?
>>[!demostracion]- Solución
>> Las dos de grado $3$ valen $-1$ en los pares de transposiciones, pero en los $4$-ciclos la estándar vale $-1$ y la estándar por el signo vale $1$. Como la rotación de $90°$ tiene traza $1$, la representación del cubo es la estándar por el signo.
