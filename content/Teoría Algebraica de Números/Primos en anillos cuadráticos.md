---
description: "Cómo se factoriza un primo p del anillo Z en Z[√d]: el ideal ⟨p⟩ sigue siendo primo si d no es un cuadrado módulo p, se parte en dos ideales si lo es, y es el cuadrado de un ideal si p divide a d. Con los ejemplos de Z[i] y Z[√-5]."
---
Un primo de $\mathbb{Z}$ puede dejar de serlo en un anillo más grande. En [[Enteros de Gauss]] vimos que $5=(2+i)(2-i)$ en $\mathbb{Z}[i]$, mientras que $3$ sigue siendo primo. Y en [[Factorización de ideales]] vimos que en $\mathbb{Z}[\sqrt{-5}]$ el $6$ no se factoriza de forma única, pero el ideal $\langle 6 \rangle$ sí, como producto de ideales primos. En este artículo explicamos qué pasa con cada primo $p$ en $\mathbb{Z}[\sqrt{d}]$, y la respuesta depende de los [[Residuos cuadráticos]]: de si $d$ es un cuadrado módulo $p$.

En todo el artículo, $d \neq 0,1$ es un entero libre de cuadrados y $p$ es un primo impar.

## El anillo módulo p

>[!general] Reducir módulo p
>>[!teorema] Teorema
>> $\mathbb{Z}[\sqrt{d}]/\langle p \rangle \cong \mathbb{Z}_p[x]/\langle x^2-d \rangle$.
>
>>[!demostracion] Demostración
>> Sea $\varphi: \mathbb{Z}[x] \to \mathbb{Z}[\sqrt{d}]/\langle p \rangle$ el homomorfismo que evalúa en $\sqrt{d}$ y después reduce módulo $\langle p \rangle$. Es sobreyectivo, porque $a+b\sqrt{d}$ es la imagen de $a+bx$. Calculamos su núcleo. Al dividir $f \in \mathbb{Z}[x]$ por el polinomio mónico $x^2-d$, el cociente y el resto tienen coeficientes enteros: $f=(x^2-d)g+a+bx$. Entonces $\varphi(f)$ es la clase de $a+b\sqrt{d}$, que es $0$ si y solo si $a+b\sqrt{d}=p(c+e\sqrt{d})$, es decir, si $p \mid a$ y $p \mid b$, porque $1$ y $\sqrt{d}$ son independientes sobre $\mathbb{Q}$. Luego el núcleo es $\langle x^2-d,p \rangle$, y
>> $$
>> \mathbb{Z}[\sqrt{d}]/\langle p \rangle \cong \mathbb{Z}[x]/\langle p,x^2-d \rangle \cong \mathbb{Z}_p[x]/\langle x^2-d \rangle,
>> $$
>> donde el último paso reduce primero los coeficientes módulo $p$, como en el [[Segundo y tercer teoremas de isomorfía|tercer teorema de isomorfía]].

## Los tres comportamientos

>[!general] Factorización de un primo
>>[!teorema] Teorema
>> En $\mathbb{Z}[\sqrt{d}]$, con $p$ primo impar:
>> 1. **Inerte.** Si $\left(\frac{d}{p}\right)=-1$, el ideal $\langle p \rangle$ es maximal, y en particular primo.
>> 2. **Se parte.** Si $\left(\frac{d}{p}\right)=1$ y $a^2 \equiv d \pmod p$, entonces $\langle p \rangle=\langle p,a+\sqrt{d} \rangle\langle p,a-\sqrt{d} \rangle$, con dos ideales distintos, y $p$ no es primo.
>> 3. **Se ramifica.** Si $p \mid d$, entonces $\langle p \rangle=\langle p,\sqrt{d} \rangle^2$.
>
>>[!demostracion] Demostración
>> 1. Si $d$ no es un cuadrado módulo $p$, el polinomio $x^2-d$ no tiene raíces en $\mathbb{Z}_p$, y por ser de grado $2$ es irreducible, como en [[Polinomios sobre un cuerpo]]. Luego $\mathbb{Z}_p[x]/\langle x^2-d \rangle$ es un cuerpo, y por el teorema anterior $\langle p \rangle$ es maximal.
>> 2. El producto de los dos ideales está generado por los productos de sus generadores: $p^2$, $p(a-\sqrt{d})$, $p(a+\sqrt{d})$ y $a^2-d$. Todos son múltiplos de $p$, porque $p \mid a^2-d$, así que el producto está contenido en $\langle p \rangle$. Al revés, contiene a $p(a+\sqrt{d})+p(a-\sqrt{d})=2ap$ y a $p^2$. Como $p \nmid d$, también $p \nmid a$, y $\mathrm{mcd}(2a,p)=1$; por la identidad de Bézout, $1=2au+pv$ con $u,v$ enteros, y $p=u·2ap+v·p^2$ está en el producto. Así el producto es $\langle p \rangle$.
>>
>> Los dos ideales son distintos: si fueran iguales, ese ideal contendría a $(a+\sqrt{d})-(a-\sqrt{d})=2\sqrt{d}$, y entonces a $2\sqrt{d}·\sqrt{d}=2d$ y a $2a$, que no son múltiplos de $p$, así que el ideal contendría a $1$ y sería todo el anillo; pero entonces su producto también lo sería, y no es $\langle p \rangle$. Por último, $p$ divide a $(a+\sqrt{d})(a-\sqrt{d})=a^2-d$ sin dividir a ninguno de los factores, porque el coeficiente de $\sqrt{d}$ en ellos es $\pm 1$. Luego $p$ no es primo.
>> 3. El cuadrado de $\langle p,\sqrt{d} \rangle$ está generado por $p^2$, $p\sqrt{d}$ y $d$, todos múltiplos de $p$. Como $d$ es libre de cuadrados, $d=pd'$ con $p \nmid d'$, así que $\mathrm{mcd}(p^2,d)=p$, y por Bézout $p$ está en el cuadrado. Luego el cuadrado es $\langle p \rangle$.

Los nombres vienen de cómo se ve $p$ dentro del anillo grande. Un primo **inerte** no cambia: sigue siendo primo. Uno que **se parte** se descompone en dos ideales primos distintos, como $5=(2+i)(2-i)$. Uno que **se ramifica** también da dos factores, pero son iguales, como dos ramas que se juntan.

Contar clases confirma el cuadro. En el caso que se parte, cada uno de los dos ideales $\langle p,a \pm \sqrt{d} \rangle$ tiene norma $p$. Por ejemplo, en el cociente por $I=\langle p,a+\sqrt{d} \rangle$ se tiene $\sqrt{d} \equiv -a$, así que todo $x+y\sqrt{d}$ es congruente con el entero $x-ay$, y los enteros solo importan módulo $p$: hay a lo más $p$ clases. Hay exactamente $p$, porque si un entero $n$ no múltiplo de $p$ estuviera en $I$, por Bézout también $1$ lo estaría, y entonces $I$ sería todo el anillo y el producto de los dos ideales sería $\langle p,a-\sqrt{d} \rangle$, que no es $\langle p \rangle$ porque $a-\sqrt{d}$ no es múltiplo de $p$. Así, $\langle p \rangle$, que tiene norma $p^2$, se parte en dos ideales de norma $p$, y en el caso inerte $\langle p \rangle$ mismo es primo, de norma $p^2$.

## Ejemplos

**Los enteros de Gauss.** Con $d=-1$, por la regla de $-1$ de [[Residuos cuadráticos]]: un primo $p \equiv 3 \pmod 4$ es inerte, y uno $p \equiv 1 \pmod 4$ se parte. En $\mathbb{Z}[i]$, que es un dominio de ideales principales, cada ideal $\langle p,a+i \rangle$ es principal, generado por un $\pi=x+yi$, y $p=\pi\bar{\pi}=x^2+y^2$: es el teorema de Fermat sobre las sumas de dos cuadrados. El primo $2$ queda fuera del teorema por ser par, pero $2=-i(1+i)^2$ se ramifica.

**El anillo $\mathbb{Z}[\sqrt{-5}]$.** Con $d=-5$:
- $p=3$: $-5 \equiv 1=1^2 \pmod 3$, así que se parte: $\langle 3 \rangle=\langle 3,1+\sqrt{-5} \rangle\langle 3,1-\sqrt{-5} \rangle$. Estos son los ideales $Q$ y $Q'$ de [[Factorización de ideales]].
- $p=5$: divide a $d$, así que se ramifica: $\langle 5 \rangle=\langle 5,\sqrt{-5} \rangle^2=\langle \sqrt{-5} \rangle^2$.
- $p=7$: $-5 \equiv 2 \equiv 3^2 \pmod 7$, así que se parte con $a=3$.
- $p=11$: $-5 \equiv 6 \pmod{11}$, y $6$ no es un cuadrado módulo $11$, así que $11$ es inerte.

![[numeros-inerte-parte-ramifica.svg|Tres columnas que van de un ideal de Z, en azul arriba, a ideales de Z de raíz de menos 5, en verde abajo; el 11 baja por una línea a un solo ideal, el de 11, de norma 121; el 3 se abre en dos líneas hacia los ideales de 3 y 1 más raíz de menos 5 y de 3 y 1 menos raíz de menos 5, de norma 3 cada uno; el 5 baja por una línea doble al cuadrado del ideal de raíz de menos 5, de norma 5; abajo de cada columna, el símbolo de Legendre de menos 5 sobre 11 igual a menos 1, el de menos 5 sobre 3 igual a 1, y 5 divide a menos 5|680]]

*Los tres comportamientos en $\mathbb{Z}[\sqrt{-5}]$. El $11$ es inerte: $\langle 11 \rangle$ sigue siendo primo, con norma $11^2=121$. El $3$ se parte en dos ideales distintos de norma $3$. El $5$ se ramifica: la línea doble indica que $\langle 5 \rangle$ es el cuadrado de un solo ideal, de norma $5$. En los tres casos, el producto de las normas de abajo es $N(\langle p \rangle)=p^2$.*

Con la [[Reciprocidad cuadrática]], decidir qué hace un primo es un cálculo rápido incluso para primos grandes.

## Cuando d ≡ 1 módulo 4

Si $d \equiv 1 \pmod 4$, el anillo de enteros no es $\mathbb{Z}[\sqrt{d}]$ sino $\mathbb{Z}[\theta]$, con $\theta=\frac{1+\sqrt{d}}{2}$, por el **anillo de enteros de un cuerpo cuadrático**. La regla para los primos impares es la misma. El número $\theta$ es raíz de $f(x)=x^2-x+\frac{1-d}{4}$, que tiene coeficientes enteros, y la demostración de **reducir módulo $p$** funciona igual con $f$ en lugar de $x^2-d$: $\mathbb{Z}[\theta]/\langle p \rangle \cong \mathbb{Z}_p[x]/\langle f \rangle$. Completando el cuadrado,

$$
4f(x)=(2x-1)^2-d,
$$

y como $2$ y $4$ son invertibles módulo $p$, $f$ tiene una raíz en $\mathbb{Z}_p$ si y solo si $d$ es un cuadrado módulo $p$. Por ejemplo, en $\mathbb{Z}[\omega]$, con $d=-3$: el $7$ se parte, porque $-3 \equiv 4=2^2 \pmod 7$, y en efecto $7=(2+\sqrt{-3})(2-\sqrt{-3})$; el $5$ es inerte, porque $-3 \equiv 2 \pmod 5$ no es un cuadrado; y el $3$ se ramifica, porque $3=-\sqrt{-3}^{\,2}$.

## Ejercicios

>[!ejercicio] Ejercicio
> Decide qué pasa con $p=13$ y $p=19$ en $\mathbb{Z}[\sqrt{2}]$.
>>[!demostracion]- Solución
>> Por la regla para el $2$ de [[Reciprocidad cuadrática]]: $13 \equiv 5 \pmod 8$, así que $\left(\frac{2}{13}\right)=-1$ y $13$ es inerte. $19 \equiv 3 \pmod 8$, así que $19$ también es inerte. En cambio, $7 \equiv 7 \pmod 8$ se parte: $3^2=9 \equiv 2 \pmod 7$, y $7=(3+\sqrt{2})(3-\sqrt{2})$.

>[!ejercicio] Ejercicio
> En $\mathbb{Z}[\sqrt{-5}]$, escribe $\langle 7 \rangle$ como producto de dos ideales.
>>[!demostracion]- Solución
>> Como $3^2=9 \equiv -5 \pmod 7$, por el teorema $\langle 7 \rangle=\langle 7,3+\sqrt{-5} \rangle\langle 7,3-\sqrt{-5} \rangle$. Estos ideales no son principales: un generador tendría norma $7$, y $a^2+5b^2=7$ no tiene soluciones enteras.

>[!ejercicio] Ejercicio
> Demuestra que si $p$ es inerte en $\mathbb{Z}[\sqrt{d}]$, el cuerpo $\mathbb{Z}[\sqrt{d}]/\langle p \rangle$ tiene $p^2$ elementos.
>>[!demostracion]- Solución
>> Por el primer teorema, es $\mathbb{Z}_p[x]/\langle x^2-d \rangle$, cuyos elementos son las clases de los polinomios $a+bx$ con $a,b \in \mathbb{Z}_p$, de grado menor que $2$. Hay $p^2$, como en [[Cuerpos finitos]].
