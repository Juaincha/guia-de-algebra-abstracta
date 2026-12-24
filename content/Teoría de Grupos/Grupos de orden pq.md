---
description: "La clasificación de los grupos de orden pq, con p<q primos: si p no divide a q-1 el único es el cíclico, y si lo divide hay exactamente dos, el cíclico y un producto semidirecto no abeliano. Incluye el criterio para que dos productos semidirectos sean isomorfos."
---
Con los [[Teoremas de Sylow]] y los [[Productos semidirectos]] se pueden describir todos los grupos de ciertos órdenes. El caso más limpio es el de los órdenes $pq$, con $p<q$ primos, como $6=2·3$, $15=3·5$ o $21=3·7$. La respuesta depende de un solo dato aritmético: si $p$ divide o no a $q-1$.

## Cuándo dos productos semidirectos son iguales

Distintos homomorfismos $\varphi: H \to \mathrm{Aut}(N)$ pueden dar grupos isomorfos. El criterio siguiente basta para los casos de este artículo y de [[Grupos de orden 12]].

>[!general] Cambiar la acción por un automorfismo
>>[!teorema] Teorema
>> Sean $\varphi: H \to \mathrm{Aut}(N)$ un homomorfismo y $\alpha \in \mathrm{Aut}(H)$. Entonces $N \rtimes_{\varphi \circ \alpha} H \cong N \rtimes_\varphi H$.
>
>>[!demostracion] Demostración
>> Sea $\Psi(n,h)=(n,\alpha(h))$, que es biyectiva porque $\alpha$ lo es. En $N \rtimes_{\varphi \circ \alpha} H$, $(n_1,h_1)(n_2,h_2)=(n_1\varphi_{\alpha(h_1)}(n_2),h_1h_2)$, cuya imagen es $(n_1\varphi_{\alpha(h_1)}(n_2),\alpha(h_1)\alpha(h_2))$. Eso es exactamente $(n_1,\alpha(h_1))(n_2,\alpha(h_2))$ en $N \rtimes_\varphi H$. Luego $\Psi$ es un isomorfismo.

Es decir, lo que importa no es cuál elemento de $H$ actúa de qué manera, sino la forma de la acción salvo renombrar los elementos de $H$.

Por ejemplo, en el grupo no abeliano $\mathbb{Z}_7 \rtimes_\varphi \mathbb{Z}_3$ de [[Productos semidirectos]], el generador $1$ de $\mathbb{Z}_3$ actúa multiplicando por $2$. También se podría haber elegido que actuara multiplicando por $4$, que tiene orden $3$ módulo $7$, porque $4^3=64=9·7+1$. Llamemos $\varphi'$ a esa acción. Como $\varphi_2$ es multiplicar por $2^2=4$, se tiene $\varphi'=\varphi \circ \alpha$, con $\alpha(k)=2k$, que es un automorfismo de $\mathbb{Z}_3$. Por el teorema, los dos grupos son isomorfos: elegir $4$ en vez de $2$ solo cambia el nombre del generador $b$ por $b^2$.

## La clasificación

>[!general] Grupos de orden pq
>>[!teorema] Teorema
>> Sean $p<q$ primos y sea $G$ un grupo de orden $pq$.
>> 1. Si $p \nmid q-1$, entonces $G \cong \mathbb{Z}_{pq}$.
>> 2. Si $p \mid q-1$, entonces $G$ es isomorfo a $\mathbb{Z}_{pq}$ o a un único grupo no abeliano $\mathbb{Z}_q \rtimes \mathbb{Z}_p$.
>
>>[!demostracion] Demostración
>> **El $q$-subgrupo de Sylow es normal.** Por los teoremas de Sylow, la cantidad $n_q$ de $q$-subgrupos de Sylow divide a $p$ y cumple $n_q \equiv 1 \pmod q$. Los divisores de $p$ son $1$ y $p$, y como $1<p<q$, $p \not\equiv 1 \pmod q$. Luego hay un único $q$-subgrupo de Sylow $Q$, y es normal. Tiene orden $q$, así que $Q \cong \mathbb{Z}_q$.
>>
>> **Hay un complemento.** Sea $P$ un $p$-subgrupo de Sylow, de orden $p$, así que $P \cong \mathbb{Z}_p$. Como $|P \cap Q|$ divide a $p$ y a $q$, $P \cap Q=\{e\}$, y entonces $|PQ|=pq$, así que $PQ=G$. Por el **producto semidirecto interno**, $G \cong \mathbb{Z}_q \rtimes_\varphi \mathbb{Z}_p$ para algún homomorfismo $\varphi: \mathbb{Z}_p \to \mathrm{Aut}(\mathbb{Z}_q)$.
>>
>> **Las acciones posibles.** $\mathrm{Aut}(\mathbb{Z}_q) \cong \mathbb{Z}_q^\times$ es cíclico de orden $q-1$. La imagen de $\varphi$ tiene orden que divide a $p$, así que es $1$ o $p$.
>> 1. Si $p \nmid q-1$, la imagen no puede tener orden $p$, así que $\varphi$ es trivial, y $G \cong \mathbb{Z}_q \times \mathbb{Z}_p \cong \mathbb{Z}_{pq}$, por el [[Teorema chino del resto]].
>> 2. Si $p \mid q-1$, puede ser trivial, que da $\mathbb{Z}_{pq}$, o tener imagen de orden $p$, y en ese caso es inyectivo, porque por el [[Primer teorema de isomorfía]] su núcleo tiene orden $\frac{p}{p}=1$. Un grupo cíclico tiene un único subgrupo de cada orden que divide a su orden, como en [[Grupos cíclicos]], así que todos los $\varphi$ inyectivos tienen la misma imagen $A$, de orden $p$. Si $\varphi$ y $\varphi'$ son dos de ellos, $\alpha=\varphi^{-1} \circ \varphi'$, tomando $\varphi^{-1}: A \to \mathbb{Z}_p$, es un automorfismo de $\mathbb{Z}_p$ con $\varphi'=\varphi \circ \alpha$, y por el teorema anterior los dos productos son isomorfos. Ese producto no es abeliano, porque $\mathbb{Z}_p$ actúa sobre $\mathbb{Z}_q$ de manera no trivial, así que no es isomorfo a $\mathbb{Z}_{pq}$.

## Ejemplos

Concretamente, si $p \mid q-1$, sea $u$ un elemento de orden $p$ en $\mathbb{Z}_q^\times$. El grupo no abeliano está generado por un elemento $a$ de orden $q$ y uno $b$ de orden $p$ que cumplen $bab^{-1}=a^u$, y sus $pq$ elementos son los $a^ib^j$ con $0 \leq i<q$ y $0 \leq j<p$.

| Orden | $p \mid q-1$? | Grupos |
| --- | :---: | --- |
| $6=2·3$ | sí | $\mathbb{Z}_6$ y $S_3 \cong D_3$ |
| $10=2·5$ | sí | $\mathbb{Z}_{10}$ y $D_5$ |
| $15=3·5$ | no | solo $\mathbb{Z}_{15}$ |
| $21=3·7$ | sí | $\mathbb{Z}_{21}$ y $\mathbb{Z}_7 \rtimes \mathbb{Z}_3$ |
| $33=3·11$ | no | solo $\mathbb{Z}_{33}$ |
| $35=5·7$ | no | solo $\mathbb{Z}_{35}$ |

Con $p=2$, siempre $2 \mid q-1$, y el grupo no abeliano es $D_q$: la acción no trivial de $\mathbb{Z}_2$ sobre $\mathbb{Z}_q$ es $k \mapsto -k$, como en el ejemplo del grupo diedral de [[Productos semidirectos]]. Esto recupera lo que vimos en [[Grupos de orden pequeño]] sobre los grupos de orden $2p$.

## Ejercicios

>[!ejercicio] Ejercicio
> Demuestra que todo grupo de orden $15$ es cíclico, y da otro orden de la forma $pq$ con la misma propiedad.
>>[!demostracion]- Solución
>> $15=3·5$ y $3 \nmid 4$, así que por el teorema el grupo es $\mathbb{Z}_{15}$. Otro ejemplo es $35=5·7$, porque $5 \nmid 6$.

>[!ejercicio] Ejercicio
> ¿Cuántos grupos de orden $39$ hay, salvo isomorfismo?
>>[!demostracion]- Solución
>> $39=3·13$ y $3 \mid 12$, así que hay dos: $\mathbb{Z}_{39}$ y un producto semidirecto no abeliano $\mathbb{Z}_{13} \rtimes \mathbb{Z}_3$. Para construirlo hace falta un elemento de orden $3$ en $\mathbb{Z}_{13}^\times$, como $3$, porque $3^3=27 \equiv 1 \pmod{13}$.

>[!ejercicio] Ejercicio
> En el grupo no abeliano de orden $21$, con $a$ de orden $7$, $b$ de orden $3$ y $bab^{-1}=a^2$, calcula $b^2ab^{-2}$ y comprueba que $b^3ab^{-3}=a$.
>>[!demostracion]- Solución
>> Conjugar por $b$ eleva $a$ al cuadrado, así que conjugar dos veces lo eleva a la cuarta: $b^2ab^{-2}=b(a^2)b^{-1}=(bab^{-1})^2=a^4$. Tres veces da $a^8=a$, porque $a^7=e$. Es coherente con $b^3=e$.
