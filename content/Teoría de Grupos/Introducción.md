---
description: Qué estudia la teoría de grupos, a partir de las simetrías de un triángulo equilátero y las cuatro propiedades que tienen en común.
---
La teoría de grupos es un área de las matemáticas que estudia estructuras llamadas **grupos**, que son interesantes porque pueden representar conjuntos de simetrías y sus composiciones.

## Las simetrías del triángulo

Al estudiar las simetrías de un triángulo equilátero notamos que podemos rotarlo 120° en sentido antihorario, rotarlo 840° en sentido horario, reflejarlo respecto al eje vertical, etc. Todas estas transformaciones son simetrías porque, después de aplicarlas, el triángulo vuelve a ocupar exactamente el mismo lugar. Aun así, podemos distinguir una transformación de otra si numeramos los vértices. Lo único que importa de una simetría es dónde quedan los vértices al final, no el camino que hicieron para llegar ahí. Por ejemplo, rotar 840° en sentido horario es dar dos vueltas completas y luego rotar 120° más, así que deja los vértices igual que rotar 120° en sentido horario, y para nosotros son la misma simetría.

En general, nos gusta ponerle nombre a las transformaciones válidas. En este caso, llamamos $r$ a la rotación de 120° en sentido antihorario y $s$ a la reflexión respecto al eje vertical. Escribimos $r^2$ para hacer $r$ dos veces, y $rs$ para hacer primero $s$ y después $r$: igual que al componer funciones, se lee de derecha a izquierda.

¿Cuántas simetrías tiene el triángulo? Como una simetría queda determinada por dónde deja los vértices, basta contar las posiciones posibles. El vértice $1$ puede terminar en cualquiera de las tres esquinas. Una vez ubicado, los vértices $2$ y $3$ ocupan las dos esquinas que quedan, y solo hay dos formas de hacerlo: manteniendo el sentido en que se leían $1$, $2$, $3$ alrededor del triángulo, o invirtiéndolo. Luego hay a lo más $3·2=6$ simetrías. Por otro lado, no hacer nada, $r$, $r^2$, $s$, $rs$ y $r^2s$ dejan los vértices en seis posiciones distintas, como muestra la imagen. Por lo tanto el triángulo tiene exactamente seis simetrías, y todas se escriben como una combinación de $s$ y $r$. En [[Grupo diedral]] profundizaremos en este tipo de grupos.

![[introduccion-simetrias-del-triangulo.svg|Seis triángulos equiláteros con los vértices 1, 2 y 3 en distintas posiciones, dos con una flecha de giro y tres con un eje punteado|560]]

*Las seis simetrías del triángulo equilátero. La acción de no hacer nada se conoce como $e$.*

## Las cuatro propiedades

Lo central en los grupos es que tienen cuatro propiedades:
1. Hacer dos simetrías seguidas equivale a hacer una sola simetría, que también está en el grupo. Por ejemplo, en el triángulo rotar 120° en sentido antihorario y nuevamente rotar 120° en sentido antihorario equivale a rotar 240° en sentido antihorario. Esta propiedad se conoce como **clausura**.
2. La composición de transformaciones es asociativa. Por ejemplo, en el triángulo, rotar 120° en sentido antihorario y después hacer "reflejar verticalmente y luego rotar 120° en sentido horario" es lo mismo que primero hacer "rotar 120° en sentido antihorario y luego reflejar verticalmente" y después rotar 120° en sentido horario. Esto se simplifica mucho con la notación $a\circ (b\circ c) = (a\circ b) \circ c$. Esta propiedad se conoce como **asociatividad**.
3. Tienen un elemento que deja todo como estaba. Por ejemplo, en el triángulo es la simetría de no hacer nada. A este elemento se le conoce como **elemento neutro**.
4. Cada elemento tiene un inverso que deshace la transformación. Por ejemplo, en el triángulo el inverso de una rotación de 120° en sentido antihorario es una rotación de 120° en sentido horario. A este elemento se le conoce como **inverso**.

Cualquier conjunto que tenga una operación y cumpla estas cuatro propiedades es un grupo, aunque no sea tan evidente que tenga que ver con simetrías. Por ejemplo, los números enteros con la suma: sumar dos enteros da un entero, $(a+b)+c=a+(b+c)$, sumar $0$ deja todo como estaba, y sumar $a$ se deshace sumando $-a$.

La ventaja de quedarse solo con las cuatro propiedades es que todo lo que demostremos a partir de ellas valdrá al mismo tiempo para las simetrías del triángulo, para los movimientos del cubo de Rubik, para los enteros y para cualquier otro grupo. En vez de repetir el mismo argumento en cada caso, lo hacemos una sola vez.

## El cubo de Rubik

Otro grupo es el de los movimientos posibles en el cubo de Rubik. Según la notación del cubo de Rubik, podemos girar cualquiera de las seis caras en sentido horario aplicando $L$, $R$, $U$, $D$, $F$ y $B$. Además, podemos girar cualquiera de las seis caras en sentido antihorario aplicando $L'$, $R'$, $U'$, $D'$, $F'$ y $B'$. Naturalmente, $R$ y $R'$ se cancelan, ya que hacer uno y luego el otro equivale a no hacer nada. De este modo, $R'$ es el inverso de $R$. Componer giros de las caras siempre da otra transformación del cubo. Con todo esto, y como la composición de transformaciones siempre es asociativa, el conjunto de todas las transformaciones del cubo de Rubik forma un grupo.

![[introduccion-cubo-giro-y-su-inverso.svg|Tres cubos de tres por tres en fila, unidos por flechas, en los que el del medio tiene la capa derecha girada|570]]

*Al girar la cara derecha con $R$, cambia una columna de la cara de arriba y otra de la cara frontal. Al girarla con $R'$, el cubo vuelve a como estaba.*

¡Ya es hora de entender los grupos desde una perspectiva algebraica! Más adelante la volveremos a conectar con esta noción de simetría.

## Ejercicios

>[!ejercicio] Ejercicio
> En las simetrías del triángulo, ¿qué simetría es $r^3$? Encuentra el inverso de $r$, de $r^2$ y de $s$.
>>[!demostracion]- Solución
>> $r^3$ es rotar tres veces 120° en sentido antihorario, es decir, 360°: el triángulo da una vuelta completa y cada vértice vuelve a su lugar, así que $r^3=e$. Como $r^2r=r^3=e$ y $rr^2=r^3=e$, el inverso de $r$ es $r^2$ y el inverso de $r^2$ es $r$: deshacer una rotación de 120° en sentido antihorario es rotar 240° más en el mismo sentido, que equivale a rotar 120° en sentido horario. Por último, reflejar dos veces respecto al mismo eje deja todo como estaba, así que $ss=e$ y el inverso de $s$ es el mismo $s$.

>[!ejercicio] Ejercicio
> Escribe cada simetría del triángulo como una de $e$, $r$, $r^2$, $s$, $rs$ o $r^2s$:
> 1. Rotar 600° en sentido antihorario.
> 2. Rotar 240° en sentido horario.
> 3. $r^4$.
>>[!demostracion]- Solución
>> 1. Rotar 600° es dar una vuelta completa de 360° y luego rotar 240° más. La vuelta completa no cambia dónde quedan los vértices, así que es lo mismo que rotar 240° en sentido antihorario, es decir, $r^2$.
>> 2. Rotar 240° en sentido horario deja los vértices donde los deja rotar 120° en sentido antihorario, ya que 360° − 240° = 120°, porque las dos rotaciones juntas suman una vuelta completa. Luego es $r$.
>> 3. $r^4=r^3r=er=r$, usando el ejercicio anterior.

>[!ejercicio] Ejercicio
> Explica por qué los números $\{0,1,2,3,\dots\}$ con la suma no forman un grupo, y por qué los enteros con la resta tampoco.
>>[!demostracion]- Solución
>> Con la suma, los números $0,1,2,\dots$ cumplen la clausura y la asociatividad, y el $0$ deja todo como estaba. Lo que falla son los inversos: para deshacer "sumar $1$" habría que sumar un número $x$ con $1+x=0$, y ningún número de $\{0,1,2,\dots\}$ cumple eso, porque $1+x \geq 1$.
>>
>> Con la resta, falla la asociatividad: $(1-1)-1=-1$, mientras que $1-(1-1)=1-0=1$. Como el resultado depende de dónde van los paréntesis, la resta no es asociativa, y los enteros con la resta no forman un grupo, aunque con la suma sí lo forman.
