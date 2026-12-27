---
title: Símbolos y notación
description: "Tabla de los símbolos y la notación que usa la guía, con su significado y el artículo donde se definen."
---
Esta página reúne los símbolos que aparecen a lo largo de la guía. Si al leer un artículo te encuentras con una notación que no reconoces, búscala aquí: cada fila dice cómo se lee, qué significa en pocas palabras y enlaza al artículo donde se introduce, que es donde conviene volver para ver la definición completa y sus primeros ejemplos. Las letras concretas son las habituales: $G$ es un grupo, $R$ un anillo, $K$ y $L$ cuerpos, $M$ y $N$ módulos, y $p$ un número primo.

## Lógica y conjuntos

| Símbolo | Se lee | Significado | Dónde se define |
|---|---|---|---|
| $\neg A$, $A \land B$, $A \lor B$ | no $A$; $A$ y $B$; $A$ o $B$ | Negación, conjunción y disyunción de proposiciones. | [[Introducción a la lógica proposicional]] |
| $A \Rightarrow B$, $A \Leftrightarrow B$ | $A$ implica $B$; $A$ si y solo si $B$ | Implicación, definida como $\neg A \lor B$, y la doble implicación. | [[Introducción a la lógica proposicional]] |
| $P \equiv Q$ | $P$ es equivalente a $Q$ | Las dos proposiciones tienen la misma tabla de verdad. | [[Introducción a la lógica proposicional]] |
| $\coloneqq$ | se define como | El lado izquierdo es un nombre nuevo para el lado derecho. | [[Introducción a la lógica proposicional]] |
| $A \uparrow B$, $A \downarrow B$ | $A$ nand $B$; $A$ nor $B$ | Las negaciones $\neg(A \land B)$ y $\neg(A \lor B)$. | [[Los dieciséis conectivos]] |
| $\forall x \in X$ | para todo $x$ en $X$ | Cuantificador universal. | [[Cuantificadores]] |
| $\exists x \in X$, $\exists!\, x \in X$ | existe un $x$ en $X$; existe un único | Cuantificador existencial, y su versión con unicidad. | [[Cuantificadores]] |
| $(\mathcal{B},\lor,\land,\neg)$ | álgebra de Boole | Conjunto con dos operaciones y un complemento que cumplen las leyes de la lógica. | [[Álgebra de Boole]] |
| $A \subseteq B$ | $A$ es subconjunto de $B$ | Todo elemento de $A$ está en $B$. | [[Conjuntos]] |
| $A \subset B$ | $A$ es subconjunto propio de $B$ | $A \subseteq B$ y $A \neq B$. | [[Relaciones de orden]] |
| $A \cup B$, $A \cap B$, $A \setminus B$, $A^c$ | unión, intersección, diferencia, complemento | Operaciones entre subconjuntos de un conjunto $X$. | [[Conjuntos]] |
| $A \times B$ | $A$ cruz $B$ | Producto cartesiano: los pares ordenados $(a,b)$. | [[Conjuntos]] |
| $\mathcal{P}(X)$ | partes de $X$ | El conjunto de todos los subconjuntos de $X$. | [[Conjuntos]] |
| $\mathbb{N}$ | los naturales | Los enteros $1,2,3,\dots$, con los que se hace inducción. | [[Métodos de demostración]] |
| $\mathbb{N}_0$ | los naturales con el cero | Los enteros $0,1,2,\dots$ | [[Subgrupos]] |

## Relaciones y funciones

| Símbolo | Se lee | Significado | Dónde se define |
|---|---|---|---|
| $a \sim b$ | $a$ está relacionado con $b$ | El par $(a,b)$ está en la relación $\sim$. | [[Relaciones de equivalencia]] |
| $[x]$ | clase de $x$ | Clase de equivalencia de $x$: los elementos relacionados con $x$. | [[Particiones]] |
| $A/\sim$ | $A$ módulo $\sim$ | Conjunto cociente: el conjunto de las clases de equivalencia. | [[Particiones]] |
| $a \preceq b$, $a \prec b$ | $a$ es menor o igual que $b$; estrictamente menor | Un orden parcial cualquiera, y su versión estricta. | [[Relaciones de orden]] |
| $a \approx b$ | $a$ está conectado con $b$ | Hay una cadena de elementos relacionados de $a$ a $b$. | [[Relaciones de tolerancia]] |
| $f: A \to B$ | $f$ de $A$ en $B$ | Función con dominio $A$ y codominio $B$. | [[Funciones]] |
| $\mathrm{Im}\,f$ | imagen de $f$ | Los valores que toma $f$. | [[Funciones]] |
| $g \circ f$ | $g$ compuesta con $f$ | Aplicar primero $f$ y después $g$. | [[Funciones]] |
| $\mathrm{id}_A$ | identidad de $A$ | La función que deja cada elemento de $A$ en su lugar. | [[Funciones]] |
| $f^{-1}$ | inversa de $f$ | La función que deshace $f$; existe si y solo si $f$ es biyectiva. | [[Funciones]] |

## Aritmética

| Símbolo | Se lee | Significado | Dónde se define |
|---|---|---|---|
| $a \mid b$ | $a$ divide a $b$ | $b=ak$ para algún entero $k$. | [[Divisibilidad y división con resto]] |
| $a \nmid b$ | $a$ no divide a $b$ | Negación de lo anterior. | [[Divisibilidad y división con resto]] |
| $\mathrm{mcd}(a,b)$ | máximo común divisor | El mayor divisor común de $a$ y $b$. | [[Máximo común divisor]] |
| $\mathrm{mcm}(a,b)$ | mínimo común múltiplo | El menor múltiplo positivo común de $a$ y $b$. | [[Máximo común divisor]] |
| $a \equiv b \pmod n$ | $a$ es congruente con $b$ módulo $n$ | $n$ divide a $a-b$. | [[Congruencias]] |

## Grupos

| Símbolo | Se lee | Significado | Dónde se define |
|---|---|---|---|
| $(G,·)$, $e$, $a^{-1}$ | grupo $G$, neutro, inverso de $a$ | Un conjunto con una operación asociativa, neutro e inversos. | [[Definiciones de grupo]] |
| $a^n$ | $a$ a la $n$ | Producto de $n$ copias de $a$; con $n$ negativo, de su inverso. | [[Propiedades básicas]] |
| $+$, $0$, $-a$, $na$ | notación aditiva | La misma teoría cuando la operación se escribe como suma. | [[Grupo aditivo de enteros mod n]] |
| $\mathbb{Z}_n$ | zeta $n$ | Los enteros módulo $n$, con clases $[a]$ y la suma $[a]+[b]=[a+b]$. | [[Grupo aditivo de enteros mod n]] |
| $\vert G \vert$ | orden de $G$ | La cantidad de elementos del grupo. | [[Biyectividad del producto y orden]] |
| $\mathrm{ord}(a)$ | orden de $a$ | El menor $n \geq 1$ con $a^n=e$. | [[Biyectividad del producto y orden]] |
| $H \leq G$ | $H$ es subgrupo de $G$ | $H$ es un grupo con la operación de $G$. | [[Subgrupos]] |
| $\langle a \rangle$ | subgrupo generado por $a$ | Las potencias de $a$. | [[Subgrupos]] |
| $Z(G)$ | centro de $G$ | Los elementos que conmutan con todos. | [[Subgrupos]] |
| $V$ | grupo de Klein | El grupo de orden $4$ en que cada elemento es su propio inverso. | [[Tablas de Cayley]] |
| $S_n$ | grupo simétrico | Las $n!$ permutaciones de $n$ elementos, con la composición. | [[Grupo simétrico]] |
| $(a_1\,a_2\,\cdots\,a_k)$ | ciclo | La permutación que manda cada $a_i$ al siguiente y $a_k$ a $a_1$. | [[Grupo simétrico]] |
| $D_n$ | grupo diedral | Las $2n$ simetrías de un polígono regular de $n$ lados, generadas por $r$ y $s$. | [[Grupo diedral]] |
| $Q_8$ | grupo de los cuaterniones | El grupo $\{\pm 1,\pm i,\pm j,\pm k\}$, escrito con matrices. | [[Grupos de orden pequeño]] |
| $aH$, $Ha$ | clase lateral | Los productos $ah$, o $ha$, con $h \in H$. | [[Clases laterales y teorema de Lagrange]] |
| $[G:H]$ | índice de $H$ en $G$ | La cantidad de clases laterales de $H$. | [[Clases laterales y teorema de Lagrange]] |
| $\mathbb{Z}_n^\times$ | unidades módulo $n$ | Las clases $[a]$ con $\mathrm{mcd}(a,n)=1$, con la multiplicación. | [[Teoremas de Fermat y Euler]] |
| $\varphi(n)$ | fi de $n$ | Función de Euler: los enteros entre $1$ y $n$ coprimos con $n$. | [[Teoremas de Fermat y Euler]] |
| $G \cong G'$ | $G$ es isomorfo a $G'$ | Hay un homomorfismo biyectivo entre ellos. | [[Homomorfismos e isomorfismos]] |
| $\ker \varphi$, $\mathrm{Im}\,\varphi$ | núcleo e imagen de $\varphi$ | Los elementos que van al neutro, y los valores que toma el homomorfismo. | [[Homomorfismos e isomorfismos]] |
| $N \trianglelefteq G$ | $N$ es normal en $G$ | $gN=Ng$ para todo $g$. | [[Subgrupos normales y grupos cociente]] |
| $G/N$ | $G$ módulo $N$ | Grupo cociente: las clases $aN$ con $aN·bN=(ab)N$. | [[Subgrupos normales y grupos cociente]] |
| $G \times H$ | producto directo | Los pares $(g,h)$, operados coordenada a coordenada. | [[Producto directo de grupos]] |
| $\mathrm{sgn}(\sigma)$ | signo de $\sigma$ | $1$ si la permutación es par, $-1$ si es impar. | [[Signo de una permutación y grupo alternante]] |
| $A_n$ | grupo alternante | Las permutaciones pares de $S_n$. | [[Signo de una permutación y grupo alternante]] |
| $g \star x$ | $g$ actúa sobre $x$ | Una acción de $G$ sobre un conjunto $X$. | [[Acciones de grupo y teorema órbita-estabilizador]] |
| $G \star x$, $G_x$ | órbita y estabilizador de $x$ | Los lugares a los que $G$ puede mover $x$, y los elementos que lo dejan fijo. | [[Acciones de grupo y teorema órbita-estabilizador]] |
| $\mathrm{Fix}(g)$ | puntos fijos de $g$ | Los $x$ con $g \star x=x$. | [[Lema de Burnside]] |
| $\mathrm{cl}(x)$ | clase de conjugación de $x$ | Los conjugados $axa^{-1}$. | [[Ecuación de clases y centro de un grupo]] |
| $C_G(x)$ | centralizador de $x$ | Los elementos que conmutan con $x$. | [[Ecuación de clases y centro de un grupo]] |
| $\mathrm{Aut}(G)$ | automorfismos de $G$ | Los isomorfismos $G \to G$, con la composición. | [[Automorfismos internos]] |
| $\mathrm{Inn}(G)$, $\mathrm{Out}(G)$ | automorfismos internos, externos | Las conjugaciones $c_a(x)=axa^{-1}$, y el cociente $\mathrm{Aut}(G)/\mathrm{Inn}(G)$. | [[Automorfismos internos]] |
| $N \rtimes_\varphi H$ | producto semidirecto | Pares $(n,h)$ en que $h$ actúa sobre $N$ a través de $\varphi$. | [[Productos semidirectos]] |
| $\mathrm{Syl}_p(G)$, $n_p$ | Sylow $p$ de $G$ | Los $p$-subgrupos de Sylow de $G$, y su cantidad. | [[Teoremas de Sylow]] |
| $N_G(H)$ | normalizador de $H$ | Los $g$ con $gHg^{-1}=H$. | [[Teoremas de Sylow]] |
| $F(S)$, $F_n$ | grupo libre | Las palabras reducidas en las letras de $S$; $F_n$ si hay $n$ letras. | [[Grupos libres]] |
| $\langle\langle R \rangle\rangle$ | subgrupo normal generado por $R$ | El menor subgrupo normal que contiene a $R$. | [[Generadores y relaciones]] |
| $\langle S \mid R \rangle$ | grupo presentado | El grupo con generadores $S$ y relaciones $R$. | [[Generadores y relaciones]] |
| $[G,G]$ | subgrupo conmutador | El subgrupo generado por los conmutadores $aba^{-1}b^{-1}$. | [[Funtores]] |

## Anillos

| Símbolo | Se lee | Significado | Dónde se define |
|---|---|---|---|
| $R^{\times}$ | unidades de $R$ | Los elementos con inverso multiplicativo. | [[Definición de anillo]] |
| $\mathbb{Z}[i]$ | enteros de Gauss | Los complejos $a+bi$ con $a,b$ enteros. | [[Subanillos e ideales]] |
| $I \trianglelefteq R$ | $I$ es ideal de $R$ | Subgrupo aditivo que absorbe productos. | [[Subanillos e ideales]] |
| $\langle a \rangle$, $\langle a_1,\dots,a_n \rangle$ | ideal generado | Los múltiplos $ra$, o las combinaciones $r_1a_1+\cdots+r_na_n$. | [[Subanillos e ideales]], [[Dominios de ideales principales]] |
| $R/I$ | $R$ módulo $I$ | Anillo cociente: las clases $a+I$. | [[Anillos cociente]] |
| $M_n(R)$ | matrices sobre $R$ | Las matrices de $n \times n$ con entradas en $R$. | [[Anillos de matrices]] |
| $GL_n(K)$ | grupo lineal general | Las matrices invertibles de $n \times n$. | [[Anillos de matrices]] |
| $\mathbb{H}$ | cuaterniones | Los $a+bi+cj+dk$ con coeficientes reales; un anillo con división. | [[Anillos con división y cuaterniones]] |
| $a \approx b$ | $a$ y $b$ son asociados | $a=ub$ con $u$ una unidad. | [[Divisibilidad en un dominio]] |
| $\mathrm{DIP}$, $\mathrm{DFU}$ | dominio de ideales principales, de factorización única | Siglas de los dos tipos de dominio. | [[Dominios de ideales principales]], [[Factorización única]] |
| $\mathrm{Frac}(D)$ | cuerpo de fracciones de $D$ | Las fracciones $\frac{a}{b}$ con $a,b \in D$ y $b \neq 0$. | [[Cuerpo de fracciones]] |
| $R[x]$ | polinomios sobre $R$ | Las expresiones $a_0+a_1x+\cdots+a_nx^n$ con $a_i \in R$. | [[Anillos de polinomios]] |
| $\deg f$ | grado de $f$ | El mayor exponente con coeficiente distinto de $0$. | [[Anillos de polinomios]] |
| $R[x_1,\dots,x_n]$ | polinomios en $n$ variables | Polinomios en $x_n$ con coeficientes en $R[x_1,\dots,x_{n-1}]$. | [[Teorema de la base de Hilbert]] |
| $e_1,\dots,e_n$ | polinomios simétricos elementales | $e_k$ es la suma de los productos de $k$ variables distintas. | [[Polinomios simétricos]] |
| $R[\![x]\!]$ | series formales sobre $R$ | Las sumas infinitas $\sum a_nx^n$, sin preocuparse de la convergencia; $\mathrm{ord}(f)$ es el primer exponente con coeficiente no nulo. | [[Series de potencias formales]] |
| $\Phi_m(x)$ | polinomio ciclotómico | El producto de los $x-\zeta$ con $\zeta$ raíz $m$-ésima primitiva de la unidad. | [[Teorema de Wedderburn]] |
| $\mathfrak{m}$ | ideal maximal | El único ideal maximal de un anillo local; $R/\mathfrak{m}$ es el cuerpo residual. | [[Anillos locales y lema de Nakayama]] |
| $S^{-1}D$ | localización de $D$ en $S$ | Las fracciones $\frac{a}{s}$ con denominador en $S$. | [[Localización]] |
| $V(S)$ | ceros de $S$ | Los puntos de $\mathbb{C}^n$ donde se anulan los polinomios de $S$. | [[Conjuntos algebraicos]] |
| $I(X)$ | ideal de $X$ | Los polinomios que se anulan en todos los puntos de $X$. | [[Conjuntos algebraicos]] |
| $\sqrt{J}$ | radical de $J$ | Los $f$ con alguna potencia $f^k$ en $J$. | [[Conjuntos algebraicos]] |

## Cuerpos y Galois

| Símbolo | Se lee | Significado | Dónde se define |
|---|---|---|---|
| $\mathrm{car}(K)$ | característica de $K$ | El menor $n$ con $n·1=0$, o $0$ si no existe. | [[Característica y cuerpo primo]] |
| $F(a)=a^p$ | Frobenius | En característica $p$, elevar a $p$ respeta sumas y productos. | [[Característica y cuerpo primo]] |
| $L/K$ | $L$ sobre $K$ | Una extensión: $L$ es un cuerpo que contiene a $K$. No es un cociente. | [[Extensiones y grado]] |
| $[L:K]$ | grado de $L$ sobre $K$ | La dimensión de $L$ como espacio vectorial sobre $K$. | [[Extensiones y grado]] |
| $K(\alpha)$ | $K$ adjuntado $\alpha$ | El menor subcuerpo que contiene a $K$ y a $\alpha$. | [[Extensiones y grado]] |
| $\overline{\mathbb{Q}}$ | números algebraicos | Los complejos que son raíz de un polinomio no nulo con coeficientes racionales. | [[Los números algebraicos]] |
| $\mathbb{F}_q$ | el cuerpo de $q$ elementos | El único cuerpo finito con $q=p^n$ elementos, salvo isomorfismo. | [[Existencia y unicidad de los cuerpos finitos]] |
| $\mathrm{Aut}(L/K)$ | automorfismos de $L$ sobre $K$ | Los automorfismos de $L$ que dejan fijo cada elemento de $K$. | [[Automorfismos de cuerpos]] |
| $f'$ | derivada de $f$ | La derivada formal $c_1+2c_2x+\cdots+nc_nx^{n-1}$. | [[Cuerpo de descomposición]] |
| $\mathrm{Gal}(L/K)$ | grupo de Galois | $\mathrm{Aut}(L/K)$ cuando $L/K$ es de Galois. | [[Extensiones de Galois]] |
| $L^H$ | cuerpo fijo de $H$ | Los elementos de $L$ que no mueve ningún automorfismo de $H$. | [[Extensiones de Galois]] |
| $\zeta_n$ | zeta $n$ | La raíz $n$-ésima de la unidad $e^{2\pi i/n}$. | [[Resolubilidad por radicales]] |
| $\Delta$ | discriminante | El producto de los cuadrados de las diferencias de las raíces. | [[El discriminante]] |

## Módulos y álgebra lineal

| Símbolo | Se lee | Significado | Dónde se define |
|---|---|---|---|
| $R^n$ | $R$ a la $n$ | Las listas de $n$ elementos de $R$, como $R$-módulo. | [[Definición de módulo]] |
| $\langle m_1,\dots,m_k \rangle$ | submódulo generado | Las combinaciones $r_1m_1+\cdots+r_km_k$. | [[Submódulos y cocientes de módulos]] |
| $M/N$ | $M$ módulo $N$ | Módulo cociente: las clases $m+N$. | [[Submódulos y cocientes de módulos]] |
| $M_1 \oplus \cdots \oplus M_k$ | suma directa | Las listas $(m_1,\dots,m_k)$, operadas componente a componente. | [[Sumas directas y módulos libres]] |
| $\mathbb{Z}(p^\infty)$ | grupo de Prüfer | Las fracciones con denominador potencia de $p$, módulo $\mathbb{Z}$. | [[Módulos noetherianos]] |
| $V_T$ | $V$ como $K[x]$-módulo | El espacio $V$ en el que $x$ actúa como el operador $T$. | [[Matrices y formas canónicas]] |
| $J_e(\lambda)$ | bloque de Jordan | Matriz de $e \times e$ con $\lambda$ en la diagonal y $1$ justo encima. | [[Matrices y formas canónicas]] |
| $\chi_A(x)$ | polinomio característico | $\det(xI-A)$. | [[Factores invariantes de una matriz]] |

## Representaciones

| Símbolo | Se lee | Significado | Dónde se define |
|---|---|---|---|
| $GL(V)$ | grupo lineal de $V$ | Las funciones lineales biyectivas $V \to V$; con $V=\mathbb{C}^n$, $GL_n(\mathbb{C})$. | [[Definición de representación]] |
| $\rho: G \to GL(V)$ | representación | Un homomorfismo que hace actuar $G$ por funciones lineales. | [[Definición de representación]] |
| $\mathrm{tr}(A)$ | traza de $A$ | La suma de la diagonal. | [[Caracteres]] |
| $\chi_\rho$ | carácter de $\rho$ | La función $g \mapsto \mathrm{tr}\,\rho(g)$. | [[Caracteres]] |
| $\rho_{\mathrm{reg}}$ | representación regular | $G$ actuando sobre sí mismo por la izquierda. | [[La representación regular]] |
| $\langle \varphi,\psi \rangle$ | producto interno | El promedio de $\varphi(g)\overline{\psi(g)}$ sobre $G$. | [[Relaciones de ortogonalidad]] |
| $\rho \otimes \sigma$ | producto tensorial | La representación $g \mapsto \rho(g) \otimes \sigma(g)$, con $\otimes$ el producto de Kronecker de matrices. | [[Producto tensorial de representaciones]] |
| $\mathrm{Ind}_H^G W$ | inducida de $H$ a $G$ | La representación de $G$ construida con copias de una de $H$. | [[Representaciones inducidas]] |
| $\widehat{G}$ | grupo dual | Los homomorfismos $G \to \mathbb{C}^\times$. | [[El grupo dual]] |
| $\hat{f}$ | transformada de Fourier de $f$ | $\hat{f}(j)=\sum_k f(k)\,\omega^{-jk}$. | [[La transformada de Fourier finita]] |
| $f*g$ | convolución | $(f*g)(k)=\sum_m f(m)\,g(k-m)$. | [[La transformada de Fourier finita]] |
| $V_\lambda$ | irreducible asociada a $\lambda$ | La representación irreducible de $S_n$ de la partición $\lambda$. | [[Diagramas de Young]] |

## Categorías y álgebra homológica

| Símbolo | Se lee | Significado | Dónde se define |
|---|---|---|---|
| $\mathcal{C}$ | categoría | Objetos, flechas entre ellos y una composición asociativa con identidades. | [[Definición de categoría]] |
| $\mathrm{Hom}(A,B)$ | flechas de $A$ en $B$ | El conjunto de los morfismos $A \to B$. | [[Definición de categoría]] |
| $\mathbf{Set}$, $\mathbf{Grp}$, $\mathbf{Ab}$, $\mathbf{Ring}$ | conjuntos, grupos, grupos abelianos, anillos | Categorías concretas, con sus funciones u homomorfismos como flechas. | [[Definición de categoría]] |
| $F: \mathcal{C} \to \mathcal{D}$ | funtor | Asigna objetos a objetos y flechas a flechas, respetando la composición. | [[Funtores]] |
| $\eta: F \Rightarrow G$ | transformación natural | Una flecha $\eta_A$ por objeto, compatible con todas las flechas. | [[Transformaciones naturales]] |
| $\mathrm{Hom}(A,-)$, $\mathrm{Nat}(F,G)$ | funtor Hom; transformaciones naturales | El funtor $X \mapsto \mathrm{Hom}(A,X)$, y el conjunto de las transformaciones naturales $F \Rightarrow G$. | [[Lema de Yoneda]] |
| $A \times B$ | producto | El objeto con proyecciones a $A$ y $B$ por el que pasa todo par de flechas. | [[Productos y coproductos]] |
| $A \sqcup B$ | unión disjunta | El coproducto en $\mathbf{Set}$. | [[Productos y coproductos]] |
| $0 \to A \to B \to C \to 0$ | sucesión exacta corta | $A \to B$ inyectivo, $B \to C$ sobreyectivo, e imagen igual a núcleo. | [[Sucesiones exactas]] |
| $\mathrm{coker}\,\alpha$ | conúcleo de $\alpha$ | El cociente del codominio por la imagen. | [[El lema de la serpiente]] |
| $\delta$ | homomorfismo de conexión | La flecha $\ker \gamma \to \mathrm{coker}\,\alpha$ del lema de la serpiente. | [[El lema de la serpiente]] |
| $\mathrm{Hom}_R(M,N)$ | Hom de $M$ en $N$ | Los homomorfismos de $R$-módulos $M \to N$, como módulo. | [[Funtores Hom]] |
| $M \otimes N$ | $M$ tensor $N$ | Producto tensorial, generado por los $m \otimes n$. | [[Producto tensorial]] |
| $d_n$, $H_n$ | diferencial, homología en grado $n$ | Las flechas de un complejo, con $d_n \circ d_{n+1}=0$, y el cociente $\ker d_n/\mathrm{Im}\,d_{n+1}$. | [[Resoluciones proyectivas]] |
| $\mathrm{Ext}^n(A,B)$ | ext $n$ | Homología de $\mathrm{Hom}$ aplicado a una resolución proyectiva de $A$. | [[Los funtores Ext]] |
| $\mathrm{Tor}_n(A,B)$ | tor $n$ | Homología de $\otimes B$ aplicado a una resolución proyectiva de $A$. | [[Los funtores Tor]] |

## Teoría de números

| Símbolo | Se lee | Significado | Dónde se define |
|---|---|---|---|
| $N(a+bi)$ | norma en $\mathbb{Z}[i]$ | El número $a^2+b^2$. | [[Dominios euclidianos]] |
| $\mathrm{ind}_g(a)$ | índice de $a$ en base $g$ | El exponente $k$ con $g^k \equiv a$; el logaritmo discreto. | [[Raíces primitivas]] |
| $\left(\frac{a}{p}\right)$ | símbolo de Legendre | $1$ si $a$ es residuo cuadrático módulo $p$, $-1$ si no lo es, $0$ si $p \mid a$. | [[Residuos cuadráticos]] |
| $\mathbb{Q}(\sqrt{d})$ | cuerpo cuadrático | Los números $a+b\sqrt{d}$ con $a,b$ racionales y $d$ libre de cuadrados. | [[Cuerpos cuadráticos]] |
| $\bar{\alpha}$ | conjugado de $\alpha$ | $a-b\sqrt{d}$ para $\alpha=a+b\sqrt{d}$. | [[Cuerpos cuadráticos]] |
| $N(\alpha)$, $T(\alpha)$ | norma y traza | $\alpha\bar{\alpha}$ y $\alpha+\bar{\alpha}$. | [[Cuerpos cuadráticos]] |
| $\mathcal{O}_K$, $\mathcal{O}$ | anillo de enteros | Los enteros algebraicos que están en $K$; $\mathcal{O}$ cuando $K$ es un cuerpo cuadrático fijo. | [[Enteros algebraicos]] |
| $N(I)$ | norma de un ideal | La cantidad de elementos de $\mathcal{O}/I$. | [[Ideales y norma]] |
| $IJ$ | producto de ideales | El ideal generado por los productos $ab$ con $a \in I$ y $b \in J$. | [[Factorización de ideales]] |
| $h_K$ | número de clases | El orden del grupo de clases de ideales. | [[Factorización de ideales]] |
