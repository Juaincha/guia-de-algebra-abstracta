---
description: "Técnicas para trabajar con presentaciones de grupos: la presentación del grupo de los cuaterniones, cómo reglas inocentes pueden colapsar un grupo, cómo distinguir grupos contando homomorfismos y el límite que pone el problema de la palabra."
---
Una presentación es una descripción muy compacta, pero no muestra directamente los elementos del grupo. Para saber cuántos elementos tiene $\langle S \mid R \rangle$, o si es isomorfo a otro grupo, hay que deducirlo de las relaciones. Este artículo reúne tres técnicas que sirven en la práctica y muestra un ejemplo de lo engañosas que pueden ser las relaciones.

## Contar con una forma normal

La técnica de [[Generadores y relaciones]] funciona para muchos grupos finitos: el teorema de von Dyck da un homomorfismo sobreyectivo hacia un grupo conocido, y las relaciones permiten escribir cada elemento de una forma estándar, de la que hay pocas. Veamos el caso del grupo de los cuaterniones $Q_8$ de [[Grupos de orden pequeño]], formado por las matrices $\pm\mathbf{1}$, $\pm I$, $\pm J$ y $\pm K$.

>[!general] Presentación de los cuaterniones
>>[!teorema] Teorema
>> $Q_8 \cong \langle i,j \mid i^4, i^2=j^2, jij^{-1}=i^{-1} \rangle$.
>
>>[!demostracion] Demostración
>> En $Q_8$, $I^2=J^2=-\mathbf{1}$, así que $I^4=\mathbf{1}$ y $I^2=J^2$. Además $J^{-1}=-J$, $JI=-K$ y $KJ=-I$, de modo que
>> $$
>> JIJ^{-1}=(JI)(-J)=(-K)(-J)=KJ=-I=I^{-1}.
>> $$
>> Las matrices $I$ y $J$ generan $Q_8$, porque $IJ=K$ y las potencias de $I$ dan $\pm\mathbf{1}$ y $\pm I$. Por el teorema de von Dyck, hay un homomorfismo sobreyectivo desde el grupo presentado $P$ hacia $Q_8$ con $i \mapsto I$ y $j \mapsto J$.
>>
>> En $P$, de $jij^{-1}=i^{-1}$ sale $ji=i^{-1}j$, que permite mover cada $j$ a la derecha de las potencias de $i$. Además $j^2=i^2$, así que una potencia de $j$ se escribe como una potencia de $i$ por $j^0$ o $j^1$, y $j^{-1}=j^{-2}j=i^{-2}j$. Luego todo elemento de $P$ es $i^aj^b$ con $0 \leq a<4$ y $b \in \{0,1\}$, así que $|P| \leq 8=|Q_8|$, y el homomorfismo es biyectivo.

Comparando con la presentación $\langle r,s \mid r^4, s^2, srs^{-1}=r^{-1} \rangle$ de $D_4$, la única diferencia es que $s^2=e$ cambió por $j^2=i^2$. Ese cambio en una sola regla es lo que separa a los dos grupos no abelianos de orden $8$.

## Reglas que colapsan el grupo

Las relaciones pueden tener consecuencias que no se ven a simple vista. Un ejemplo sorprendente son las dos reglas $xyx^{-1}=y^2$ y $yxy^{-1}=x^2$, que parecen describir un grupo interesante con dos generadores.

>[!general] Un grupo que parece grande y es trivial
>>[!teorema] Teorema
>> $\langle x,y \mid xyx^{-1}=y^2, yxy^{-1}=x^2 \rangle$ es el grupo trivial.
>
>>[!demostracion] Demostración
>> Las relaciones dicen que $xy=y^2x$ y que $yx=x^2y$. Usando la primera y después la segunda,
>> $$
>> xy=y^2x=y(yx)=y(x^2y)=yx^2y.
>> $$
>> Cancelando $y$ a la derecha, $x=yx^2$, y cancelando $x$ a la derecha, $e=yx$. Luego $y=x^{-1}$. Reemplazando en la primera relación, $xx^{-1}x^{-1}=x^{-2}$, es decir, $x^{-1}=x^{-2}$, y multiplicando por $x^2$ obtenemos $x=e$. Entonces también $y=x^{-1}=e$, y como $x$ e $y$ generan el grupo, el grupo es $\{e\}$.

La lección es que una presentación no garantiza nada sobre el tamaño del grupo: las relaciones pueden forzar que casi todo sea igual a $e$. Por eso, para demostrar que un grupo presentado no es trivial, o que dos elementos son distintos, hace falta encontrar un grupo concreto donde se cumplan las relaciones y esos elementos sean distintos, y usar el teorema de von Dyck.

Por ejemplo, si se quita la segunda regla, el grupo $\langle x,y \mid xyx^{-1}=y^2 \rangle$ ya no es trivial. En $\mathbb{Z}$, escrito con suma, los elementos $1$ y $0$ cumplen la relación, porque $1+0-1=0=2·0$, y generan $\mathbb{Z}$. Por el teorema de von Dyck hay un homomorfismo sobreyectivo hacia $\mathbb{Z}$ con $x \mapsto 1$ e $y \mapsto 0$, así que el grupo es infinito y $x$ tiene orden infinito, porque su imagen lo tiene. Esa elección manda $y$ al neutro, así que no dice nada sobre $y$. Para ver que $y \neq e$ se usa otro grupo: en $S_3$, $x=(1\,2)$ e $y=(1\,2\,3)$ cumplen $xyx^{-1}=(2\,1\,3)=(1\,3\,2)=y^2$, así que hay un homomorfismo con $y \mapsto (1\,2\,3) \neq \mathrm{id}$, y entonces $y \neq e$ en el grupo presentado.

## Distinguir grupos contando homomorfismos

¿Cómo se demuestra que dos grupos presentados **no** son isomorfos? Un método general es contar los homomorfismos hacia un grupo pequeño. Si $G \cong G'$, componer con el isomorfismo da una biyección entre los homomorfismos $G \to H$ y los homomorfismos $G' \to H$, así que hay la misma cantidad. Y, por el teorema de von Dyck, contar los homomorfismos que salen de $\langle S \mid R \rangle$ es contar las formas de asignar elementos de $H$ a las letras de manera que se cumplan las relaciones.

Por ejemplo, comparemos $\langle a \mid a^6 \rangle \cong \mathbb{Z}_6$ y $\langle r,s \mid r^3, s^2, srs^{-1}=r^{-1} \rangle \cong D_3$, contando los homomorfismos hacia $\mathbb{Z}_3$, escrito con suma:
- Para $\mathbb{Z}_6$, hay que elegir $a \in \mathbb{Z}_3$ con $6a=0$, y todos los $3$ elementos sirven. Hay $3$ homomorfismos.
- Para $D_3$, hay que elegir $r,s \in \mathbb{Z}_3$ con $3r=0$, $2s=0$ y $s+r-s=-r$. La segunda da $s=0$, porque $2$ es invertible módulo $3$, y la tercera dice $r=-r$, es decir, $2r=0$, así que $r=0$. Hay $1$ homomorfismo.

Como $3 \neq 1$, los grupos no son isomorfos. En este caso ya lo sabíamos porque uno es abeliano y el otro no, pero el método funciona igual con grupos infinitos o con presentaciones en las que no se ve a simple vista qué grupo describen.

## El problema de la palabra

Las tres técnicas anteriores funcionan en muchos ejemplos, pero no siempre. El **problema de la palabra** pregunta si existe un procedimiento que, dada una presentación finita $\langle S \mid R \rangle$ y una palabra $w$, decida si $w=e$ en el grupo. Para los grupos libres la respuesta es fácil, reducir $w$ y ver si queda vacía, y también para los grupos finitos, abelianos o con una forma normal como las de arriba.

En 1955 y 1958, Novikov y Boone demostraron por separado que, en general, ese procedimiento **no existe**: hay presentaciones finitas, con un número finito de generadores y de relaciones, para las que ningún algoritmo puede decidir qué palabras valen $e$. No demostramos este teorema, porque usa la teoría de la computación, pero explica por qué trabajar con presentaciones requiere ingenio: las presentaciones son la forma más compacta de describir un grupo, y por lo mismo esconden mucha información.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que $\langle a,b \mid a^2, b^3, ab=ba \rangle$ y $\langle a,b \mid a^2, b^3, aba^{-1}=b^{-1} \rangle$ no son isomorfos, contando los homomorfismos hacia $\mathbb{Z}_3$.
>>[!demostracion]- Solución
>> En ambos casos, $2a=0$ en $\mathbb{Z}_3$ obliga a $a=0$, y $3b=0$ se cumple para todo $b$. En el primero, $a+b=b+a$ siempre se cumple, así que hay $3$ homomorfismos. En el segundo, la relación $aba^{-1}=b^{-1}$ queda $a+b-a=-b$, es decir, $2b=0$, y entonces $b=0$: hay $1$ homomorfismo. Luego no son isomorfos. El primero es $\mathbb{Z}_6$ y el segundo es $D_3$.

>[!ejercicio] Ejercicio
> Demuestra que $\langle a,b \mid a^2, b^2, (ab)^2 \rangle$ es abeliano y tiene $4$ elementos.
>>[!demostracion]- Solución
>> Como $a^2=b^2=e$, se tiene $a^{-1}=a$ y $b^{-1}=b$. De $(ab)^2=e$ sale $ab=(ab)^{-1}=b^{-1}a^{-1}=ba$, así que los generadores conmutan y el grupo es abeliano. Esta es la presentación del primer ejercicio de [[Generadores y relaciones]], así que es $\mathbb{Z}_2 \times \mathbb{Z}_2$, con $4$ elementos.

>[!ejercicio] Ejercicio
> Demuestra que en $\langle x,y \mid x^2=y^3 \rangle$ el elemento $x^2$ conmuta con $x$ y con $y$.
>>[!demostracion]- Solución
>> Es claro que $x^2$ conmuta con $x$, porque $x^2·x=x^3=x·x^2$. Para $y$, usamos que $x^2=y^3$: $x^2·y=y^3·y=y^4=y·y^3=y·x^2$. Como $x^2$ conmuta con los dos generadores, conmuta con todo el grupo.
