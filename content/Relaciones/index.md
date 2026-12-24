---
title: Relaciones
description: Qué es una relación, cómo se representa en diagramas y qué tipos existen.
---
Una relación es una propiedad que puede ser cierta o falsa respecto a dos objetos. Por ejemplo, "2 es menor que 4" es verdadera, y la relación es "es menor que". Otro ejemplo es "Mario es hermano de Luigi", que también es verdadera, y la relación es "es hermano de". Formalmente, una relación se define así:

>[!definicion] Definición
> Una **relación binaria** $\sim$ en un conjunto $A$ es un subconjunto de $A \times A$. Si el par $(a,b)$ pertenece a ese subconjunto, escribimos $a \sim b$ y decimos que $a$ está relacionado con $b$.

Las relaciones se pueden representar en diagramas:

![[relaciones-una-relacion-en-a.svg|Las letras a, b, c y d dentro de una elipse, unidas por flechas azules, con un lazo en a y otro en d|420]]

*Una relación $\sim$ en el conjunto $A=\{a,b,c,d\}$.*

Si la relación es $\sim$, la flecha de $a$ hacia $b$ indica $a \sim b$. En este caso, la relación es el conjunto de pares $\{(a,a),(a,b),(a,c),(b,a),(b,d),(c,b),(d,c),(d,d)\}$, es decir, $a \sim a$, $a \sim b$, $a \sim c$, $b \sim a$, $b \sim d$, $c \sim b$, $d \sim c$ y $d \sim d$. Notemos que una relación no tiene por qué ir en ambos sentidos: en el diagrama, $b \sim d$ pero no $d \sim b$. Existen distintos tipos de relaciones, como las relaciones de equivalencia, relaciones de orden y relaciones de tolerancia.

- [[Conjuntos]]
- [[Relaciones de equivalencia]]
- [[Particiones]]
- [[Relaciones de orden]]
- [[Elementos maximales y cadenas]]
- [[Lema de Zorn]] *Recomendación: volver después de [[Teoría de Anillos/index|Teoría de Anillos]] y [[Teoría de Cuerpos/index|Teoría de Cuerpos]]*
- [[Relaciones de tolerancia]]
- [[Funciones]]
- [[Conjuntos numerables]]