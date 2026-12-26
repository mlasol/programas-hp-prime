# Programas para HP Prime

Programas gratuitos para resolver y comprobar problemas de ingeniería y finanzas en la calculadora HP Prime. Muestran el planteamiento y los pasos, no solo el resultado.

*Free engineering and finance programs for the HP Prime calculator: robot kinematics (HP PPL), power system economics and corporate finance (both Python). They show the working, not just the answer. The programs and this guide are in Spanish.*

| Programa | Para qué sirve | Lenguaje |
|---|---|---|
| [ROBOT](robot/ROBOT.txt) | Cinemática de robots | HP PPL |
| [ESE](ese/ese.py) | Optimización económica de sistemas eléctricos | Python |
| [FACA](faca/faca.py) | Finanzas de empresa y análisis de costes | Python |

## ROBOT

- **Robot DH:** define el robot con su tabla de Denavit-Hartenberg, desde una plantilla (antropomórfico, SCARA, cilíndrico, esférico, cartesiano, PUMA) o a partir de los ejes.
- **Dibujo 3D y planos** del robot, con los triángulos que se usan en la inversa.
- **Directo:** matrices simbólicas o punto final con números.
- **Velocidades** y aceleraciones, paso a paso o en la base que elijas.
- **Inversa:** fórmulas analíticas, soluciones numéricas y resolución paso a paso con dibujos.
- **IRB120:** directo e inverso de 6 ejes, con las 8 configuraciones.
- **BDJP:** puntos intermedios de una trayectoria.
- **Orientación:** ángulos de Euler ZYX, matriz de rotación y cuaternión.

Los ángulos van en grados. El menú «Ajustes y ayuda» incluye la ayuda completa y «Diagnóstico» comprueba el programa en la propia calculadora.

## ESE

- **Despacho económico** con grupos térmicos y renovables, uno o varios periodos, red, embalses, turbinas, bombeo, baterías y restricciones extra.
- **Paso a paso:** planteamiento, condiciones de optimalidad, hipótesis, sistema, solución y multiplicadores.
- **Resultados económicos:** coste marginal en cada nudo, valor del agua, ingresos y beneficios.
- **Matrices de red** y **análisis paramétrico**.
- **Expansión:** mezcla óptima de tecnologías a partir de la monótona de demanda.

### Ejemplo

Un periodo de 8 h, un nudo y 500 MW de demanda, con dos grupos:

| Grupo | a, b, c de F = c + bP + aP² | Pmin, Pmax |
|---|---|---|
| 1 | `0.02 20 1500` | `100 1000` |
| 2 | `0.01 25 1000` | `50 300` |

Resultado: P1 = 250 MW, P2 = 250 MW, coste marginal 30 EUR/MWh y coste total 125000 EUR.

Al introducir datos: Enter deja el valor, `b` vuelve atrás, `v` edita, `x` borra todo, `s` sale al menú y `n` significa «sin límite».

## FACA

- **Valor del dinero en el tiempo:** TVM, rentas, perpetuidades, tipos APR y EAR, préstamos y planes de ahorro.
- **Inversiones:** VAN, TIR, payback, índice de rentabilidad, flujos de caja de un proyecto y punto muerto.
- **Empresa:** flujos de caja, balance, impuestos por tramos y ratios que se reconstruyen a partir de los datos que tengas.
- **Mercados:** bonos, acciones, CAPM, WACC, betas y carteras.

Ejemplo: en «Bonos», un nominal de 1000 con cupón anual del 8 %, 10 años y YTM del 10 % da un precio de 877.11.

Los tipos se escriben en porcentaje (`8` es 8 %). Puedes escribir operaciones como `47-35` y listas como `-70 10.75x10`. `e` vuelve atrás y `s` sale al menú. Al terminar un cálculo puedes cambiar un solo dato y repetirlo.

## Instalación

Necesitas el programa HP Connectivity Kit en el ordenador y la calculadora conectada por USB.

**ROBOT**
1. En el Connectivity Kit, haz clic derecho en «Programs» y crea un programa nuevo llamado `ROBOT`.
2. Borra lo que aparezca, pega todo el contenido de `robot/ROBOT.txt` y guarda.
3. En la calculadora, abre el catálogo de programas y ejecuta `ROBOT`.

**ESE** (la calculadora debe tener la aplicación Python)
1. En la calculadora, pulsa Apps, selecciona Python y guarda una copia con el nombre `ESE`.
2. En el Connectivity Kit, busca esa aplicación, haz clic derecho y añade el archivo `ese/ese.py`.
3. Abre la aplicación en la calculadora y ejecuta `import ese`.

**FACA:** igual que ESE, pero con el nombre `FACA` y añadiendo los dos archivos de la carpeta `faca`: `main.py` y `faca.py`. Para abrirlo, ejecuta `import faca`.

También puedes probar ESE y FACA en un ordenador: `python ese/ese.py` o `python faca/main.py`.

## Limitaciones conocidas

- **ESE:** si los datos no tienen solución, a veces aparece «Error» en lugar de «NO FACTIBLE».
- **ESE, expansión:** cuando sale «AVISO: empate», el coste total es correcto, pero el CMS por tramo puede no serlo.
- **FACA, rentas:** da «Error» si el crecimiento es igual al tipo de interés, o si el tipo es 0.

Comprueba siempre los resultados importantes.

## Pruebas

ESE y FACA tienen pruebas automáticas con casos de resultado conocido:

    python -m unittest discover tests

## Errores y mejoras

Abre un *issue* con los datos que has introducido, lo que esperabas y lo que ha salido.

## Autor

Programas de Mateo ([@mlasol](https://github.com/mlasol)), desarrollados con ayuda de Claude.

## Licencia

[MIT](LICENSE)
