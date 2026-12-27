---
description: "Cuándo una sucesión exacta corta 0→A→B→C→0 cumple B≅A⊕C: el lema de partición, con sus tres condiciones equivalentes, por qué Z_4 no se parte, y por qué toda sucesión que termina en un módulo libre sí se parte."
---
En [[Sucesiones exactas]] vimos que $\mathbb{Z}_4$ y $\mathbb{Z}_2 \times \mathbb{Z}_2$ están armados con las mismas piezas: un $\mathbb{Z}_2$ adentro y un $\mathbb{Z}_2$ como cociente. La diferencia es que en $\mathbb{Z}_2 \times \mathbb{Z}_2$ las piezas están "una al lado de la otra", y en $\mathbb{Z}_4$ están pegadas: el cociente no se puede volver a meter dentro del grupo. Esta diferencia se puede detectar con un homomorfismo de vuelta.

## El lema de partición

>[!general] Lema de partición
>>[!teorema] Teorema
>> Sea $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ una sucesión exacta corta. Las siguientes condiciones son equivalentes:
>> 1. Existe un homomorfismo $r: B \to A$ con $r \circ f=\mathrm{id}_A$, una **retracción**.
>> 2. Existe un homomorfismo $s: C \to B$ con $g \circ s=\mathrm{id}_C$, una **sección**.
>> 3. Existe un isomorfismo $\varphi: B \to A \oplus C$ que manda cada $f(a)$ en $(a,0)$ y tal que la segunda coordenada de $\varphi(b)$ es $g(b)$.
>
>>[!demostracion] Demostración
>> **$1 \Rightarrow 3$.** Sea $\varphi(b)=(r(b),g(b))$, que es un homomorfismo. Cumple $\varphi(f(a))=(r(f(a)),g(f(a)))=(a,0)$, porque $g \circ f=0$. Es inyectivo: si $r(b)=0$ y $g(b)=0$, por la exactitud $b=f(a)$ para algún $a$, y $a=r(f(a))=r(b)=0$, así que $b=0$. Es sobreyectivo: dado $(a,c)$, como $g$ es sobreyectivo hay un $b_0$ con $g(b_0)=c$, y $b=b_0+f(a-r(b_0))$ cumple $r(b)=r(b_0)+a-r(b_0)=a$ y $g(b)=g(b_0)=c$.
>>
>> **$2 \Rightarrow 3$.** Sea $\psi: A \oplus C \to B$, $\psi(a,c)=f(a)+s(c)$. Es inyectivo: si $f(a)+s(c)=0$, aplicando $g$ queda $c=0$, y entonces $f(a)=0$, así que $a=0$. Es sobreyectivo: dado $b$, el elemento $b-s(g(b))$ cumple $g(b-s(g(b)))=g(b)-g(b)=0$, así que es $f(a)$ para algún $a$, y $b=\psi(a,g(b))$. Sea $\varphi=\psi^{-1}$. Como $\psi(a,0)=f(a)$, $\varphi(f(a))=(a,0)$. Y si $\varphi(b)=(a,c)$, entonces $b=f(a)+s(c)$ y $g(b)=c$.
>>
>> **$3 \Rightarrow 1$ y $3 \Rightarrow 2$.** Sea $r(b)$ la primera coordenada de $\varphi(b)$, y sea $s(c)=\varphi^{-1}(0,c)$. Entonces $r(f(a))=a$, porque $\varphi(f(a))=(a,0)$, y $g(s(c))$ es la segunda coordenada de $\varphi(s(c))=(0,c)$, que es $c$.

>[!definicion] Definición
> Una sucesión exacta corta **se parte** si cumple las condiciones del lema de partición.

La sección $s$ es la forma de "volver a meter" el cociente dentro de $B$: elige, para cada $c \in C$, un elemento de $B$ que se proyecta en $c$, y lo hace de manera compatible con la suma. Siempre se puede elegir **algún** $b$ con $g(b)=c$, porque $g$ es sobreyectivo; lo difícil es que esa elección sea un homomorfismo.

La retracción $r$ hace lo mismo desde el otro lado: es una forma de "proyectar" $B$ sobre la copia de $A$ que vive adentro, sin mover los elementos de esa copia. Y la condición 3 dice que, con cualquiera de las dos, $B$ es la suma directa de la copia de $A$ y una copia de $C$, de modo que $f$ es "meter $A$ como primera coordenada" y $g$ es "quedarse con la segunda coordenada".

![[homologica-seccion-y-retraccion.svg|La sucesión 0, A, B, C, 0 en una fila, con una flecha azul f de A a B y una naranja g de B a C; por debajo, una flecha morada punteada r vuelve de B a A y una flecha verde punteada s vuelve de C a B|560]]

*Las flechas $f$ y $g$, en azul y naranja, forman la sucesión exacta corta; las punteadas son una retracción $r$, en morado, con $r \circ f=\mathrm{id}_A$, y una sección $s$, en verde, con $g \circ s=\mathrm{id}_C$. El lema de partición dice que basta una de las dos para tener la otra.*

La condición 3 pide más que $B \cong A \oplus C$: pide un isomorfismo que respete $f$ y $g$. La diferencia importa. Hay sucesiones que no se parten aunque $B$ sea isomorfo a $A \oplus C$ por algún otro isomorfismo, como en el último ejercicio; lo que no puede pasar es que $B$ **no** sea isomorfo a $A \oplus C$ y la sucesión se parta.

## Ejemplos

**$\mathbb{Z}_2 \times \mathbb{Z}_2$ se parte.** En $0 \to \mathbb{Z}_2 \to \mathbb{Z}_2 \times \mathbb{Z}_2 \to \mathbb{Z}_2 \to 0$, la función $s(b)=(0,b)$ es una sección. No es la única: $s'(b)=(b,b)$ también lo es, porque $(1,1)$ tiene segunda coordenada $1$ y $2·(1,1)=(0,0)$. Cada sección da un complemento distinto de la copia $\{(0,0),(1,0)\}$ de $\mathbb{Z}_2$: la primera da $\{(0,0),(0,1)\}$ y la segunda $\{(0,0),(1,1)\}$. Para que la sucesión se parta basta que haya una.

**$\mathbb{Z}_4$ no se parte.** En $0 \to \mathbb{Z}_2 \to \mathbb{Z}_4 \to \mathbb{Z}_2 \to 0$, una sección tendría que mandar $1$ en un elemento impar de $\mathbb{Z}_4$, para que al reducir módulo $2$ dé $1$. Pero un homomorfismo $s: \mathbb{Z}_2 \to \mathbb{Z}_4$ cumple $2s(1)=s(1+1)=s(0)=0$, y los únicos elementos de $\mathbb{Z}_4$ con $2x=0$ son $0$ y $2$, que son pares. Luego no hay sección. Es lo que esperábamos: si se partiera, $\mathbb{Z}_4$ sería isomorfo a $\mathbb{Z}_2 \oplus \mathbb{Z}_2$.

**Los múltiplos de $n$ no se parten.** En $0 \to \mathbb{Z} \xrightarrow{\cdot n} \mathbb{Z} \to \mathbb{Z}_n \to 0$ con $n \geq 2$, una sección sería un homomorfismo $s: \mathbb{Z}_n \to \mathbb{Z}$, y $n·s(1)=s(0)=0$ obliga a $s(1)=0$, así que $s=0$, que no es una sección.

## Cuando el cociente es libre

Hay una situación en la que siempre hay sección: cuando el cociente es un módulo libre, como en [[Sumas directas y módulos libres]]. La razón es que, en un módulo libre, basta elegir a dónde van los elementos de una base, y cualquier elección sirve.

>[!general] Las sucesiones que terminan en un libre se parten
>>[!teorema] Teorema
>> Si $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ es exacta corta y $C$ es libre, entonces se parte, y $B \cong A \oplus C$.
>
>>[!demostracion] Demostración
>> Sea $\{c_i\}$ una base de $C$. Como $g$ es sobreyectivo, para cada $i$ elegimos $b_i \in B$ con $g(b_i)=c_i$. Todo elemento de $C$ se escribe de forma única como $\sum r_ic_i$, con una cantidad finita de $r_i$ distintos de $0$, así que podemos definir $s\left(\sum r_ic_i\right)=\sum r_ib_i$. Por la unicidad de las coordenadas, $s$ es un homomorfismo, y $g\left(s\left(\sum r_ic_i\right)\right)=\sum r_ig(b_i)=\sum r_ic_i$. Luego $s$ es una sección.

En particular, como todo espacio vectorial tiene una base, **toda sucesión exacta corta de espacios vectoriales se parte**. Por eso en álgebra lineal nunca aparece el fenómeno de $\mathbb{Z}_4$: todo subespacio tiene un complemento, y un espacio queda determinado por la dimensión de un subespacio y la de su cociente.

## Ejercicios

>[!ejercicio] Ejercicio
> Sea $g: \mathbb{Z}^2 \to \mathbb{Z}$, $g(x,y)=x+y$. Encuentra una sección de la sucesión $0 \to \ker g \to \mathbb{Z}^2 \xrightarrow{g} \mathbb{Z} \to 0$, y escribe $\mathbb{Z}^2$ como suma directa de $\ker g$ y una copia de $\mathbb{Z}$.
>>[!demostracion]- Solución
>> $g$ es sobreyectivo, porque $g(n,0)=n$. Como $\mathbb{Z}$ es libre con base $\{1\}$, basta elegir un elemento con $g=1$, como $(1,0)$, y $s(n)=(n,0)$ es una sección. El núcleo es $\ker g=\{(x,-x)\}$, generado por $(1,-1)$, y todo $(x,y)$ se escribe como $(x+y,0)+(-y,y)$, con el primer sumando en la imagen de $s$ y el segundo en $\ker g$. Luego $\mathbb{Z}^2=\langle(1,0)\rangle \oplus \langle(1,-1)\rangle$.

>[!ejercicio] Ejercicio
> Demuestra que la sucesión $0 \to \mathbb{Z}_3 \xrightarrow{1 \mapsto 2} \mathbb{Z}_6 \xrightarrow{\text{mód } 2} \mathbb{Z}_2 \to 0$ es exacta y se parte. ¿Por qué esto no contradice lo que pasa con $\mathbb{Z}_4$?
>>[!demostracion]- Solución
>> La función $1 \mapsto 2$ es inyectiva, porque $2,4,0$ son distintos, y su imagen $\{0,2,4\}$ son los pares, que es el núcleo de reducir módulo $2$. La función $s: \mathbb{Z}_2 \to \mathbb{Z}_6$ con $s(1)=3$ es un homomorfismo, porque $2·3=6=0$, y $3$ es impar, así que es una sección. Luego $\mathbb{Z}_6 \cong \mathbb{Z}_3 \oplus \mathbb{Z}_2$, como dice el [[Teorema chino del resto]]. Con $\mathbb{Z}_4$ falla porque no hay un elemento impar de orden $2$; en $\mathbb{Z}_6$ sí lo hay, el $3$.

>[!ejercicio] Ejercicio
> Demuestra que si una sucesión exacta corta $0 \to A \to B \to C \to 0$ de grupos abelianos se parte y $A$ y $C$ no tienen torsión, entonces $B$ tampoco.
>>[!demostracion]- Solución
>> Si se parte, $B \cong A \oplus C$. Si $n(a,c)=0$ con $n \geq 1$, entonces $na=0$ y $nc=0$, y como $A$ y $C$ no tienen torsión, $a=0$ y $c=0$. Luego $A \oplus C$ no tiene torsión, y $B$ tampoco.

>[!ejercicio] Ejercicio
> Sea $B=\mathbb{Z}_4 \oplus \mathbb{Z}_4 \oplus \cdots \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_2 \oplus \cdots$, la suma directa de infinitas copias de $\mathbb{Z}_4$ y de infinitas copias de $\mathbb{Z}_2$, y sea $f: \mathbb{Z}_2 \to B$ el homomorfismo que manda $1$ en $2$ en la primera copia de $\mathbb{Z}_4$, y $0$ en las demás. Sea $C=B/f(\mathbb{Z}_2)$. Demuestra que $B \cong \mathbb{Z}_2 \oplus C$, pero que la sucesión $0 \to \mathbb{Z}_2 \xrightarrow{f} B \to C \to 0$ no se parte.
>>[!demostracion]- Solución
>> Al cocientar por $\{0,2\}$ en la primera copia de $\mathbb{Z}_4$, esa copia se convierte en $\mathbb{Z}_4/\{0,2\} \cong \mathbb{Z}_2$ y las demás quedan igual, así que $C$ es una suma de infinitas copias de $\mathbb{Z}_4$ y de infinitas copias de $\mathbb{Z}_2$, es decir, $C \cong B$. Agregar una copia más de $\mathbb{Z}_2$ a infinitas no cambia nada, así que $\mathbb{Z}_2 \oplus C \cong B$.
>>
>> Si la sucesión se partiera, habría un isomorfismo $\varphi: B \to \mathbb{Z}_2 \oplus C$ con $\varphi(f(1))=(1,0)$. Pero $f(1)$ es el doble de un elemento de $B$, el $1$ de la primera copia de $\mathbb{Z}_4$, así que $\varphi(f(1))$ también es el doble de algo. Y $(1,0)$ no lo es: el doble de $(x,c)$ es $(2x,2c)=(0,2c)$. Luego no se parte. La razón es que la copia de $\mathbb{Z}_2$ que mete $f$ está "pegada" a un $\mathbb{Z}_4$, como en el ejemplo de $\mathbb{Z}_4$, aunque en otro lugar de $B$ sobren copias sueltas de $\mathbb{Z}_2$.
