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

## Ejemplos

**Los enteros de Gauss.** Con $d=-1$, por la regla de $-1$ de [[Residuos cuadráticos]]: un primo $p \equiv 3 \pmod 4$ es inerte, y uno $p \equiv 1 \pmod 4$ se parte. En $\mathbb{Z}[i]$, que es un dominio de ideales principales, cada ideal $\langle p,a+i \rangle$ es principal, generado por un $\pi=x+yi$, y $p=\pi\bar{\pi}=x^2+y^2$: es el teorema de Fermat sobre las sumas de dos cuadrados. El primo $2$ queda fuera del teorema por ser par, pero $2=-i(1+i)^2$ se ramifica.

**El anillo $\mathbb{Z}[\sqrt{-5}]$.** Con $d=-5$:
- $p=3$: $-5 \equiv 1=1^2 \pmod 3$, así que se parte: $\langle 3 \rangle=\langle 3,1+\sqrt{-5} \rangle\langle 3,1-\sqrt{-5} \rangle$. Estos son los ideales $Q$ y $Q'$ de [[Factorización de ideales]].
- $p=5$: divide a $d$, así que se ramifica: $\langle 5 \rangle=\langle 5,\sqrt{-5} \rangle^2=\langle \sqrt{-5} \rangle^2$.
- $p=7$: $-5 \equiv 2 \equiv 3^2 \pmod 7$, así que se parte con $a=3$.
- $p=11$: $-5 \equiv 6 \pmod{11}$, y $6$ no es un cuadrado módulo $11$, así que $11$ es inerte.

Con la [[Reciprocidad cuadrática]], decidir qué hace un primo es un cálculo rápido incluso para primos grandes.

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
