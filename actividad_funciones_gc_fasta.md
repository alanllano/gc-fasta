# Actividad: Modelar un problema bioinformático usando funciones en Python

## Propósito de la actividad

En esta actividad construiremos un programa pequeño, pero realista, para resolver un problema bioinformático básico: leer una secuencia de ADN desde un archivo FASTA y calcular su contenido de GC.

La actividad está diseñada para aprender funciones en Python desde una perspectiva de construcción de software:

-   definir un problema;
-   dividirlo en responsabilidades;
-   modelar entradas y salidas;
-   pensar en casos de prueba antes de programar;
-   crear un proyecto con `uv`;
-   implementar funciones paso a paso;
-   integrar el flujo del programa con `main()`;
-   documentar funciones usando docstrings;
-   usar IA como apoyo para mejorar la documentación;
-   versionar el programa con Git y publicarlo en GitHub desde VS Code.

------------------------------------------------------------------------

# 1. Planteamiento del problema

En bioinformática es común trabajar con archivos FASTA. Un archivo FASTA contiene una o más secuencias biológicas, como ADN, ARN o proteínas.

Un ejemplo simple de archivo FASTA es:

``` text
>secuencia_1
ATGCGCGTAAATCCG
```

La primera línea inicia con el símbolo `>` y contiene el identificador o descripción de la secuencia. Las siguientes líneas contienen la secuencia biológica.

## Problema

Queremos crear un programa en Python que:

1.  lea un archivo FASTA;
2.  ignore la línea del encabezado;
3.  recupere la secuencia de ADN;
4.  calcule el contenido de GC;
5.  muestre el resultado en pantalla.

El contenido de GC se calcula como:

``` text
contenido_gc = (número de G + número de C) / longitud total de la secuencia * 100
```

------------------------------------------------------------------------

# 2. Antes de programar: modelar el problema

Antes de escribir código, necesitamos pensar el problema como un flujo de datos.

Tenemos una entrada inicial:

``` text
archivo FASTA
```

A partir de esa entrada, queremos obtener:

``` text
porcentaje de GC
```

Pero para llegar ahí necesitamos varias tareas intermedias.

## Flujo general del programa

``` text
nombre del archivo FASTA
    ↓
leer el archivo
    ↓
obtener la secuencia
    ↓
calcular contenido de GC
    ↓
mostrar resultado
```

Este flujo nos ayuda a identificar qué funciones necesitamos.

------------------------------------------------------------------------

# 3. Diseño del programa: responsabilidad, entrada y salida

Una buena función debe tener una responsabilidad clara. Esto significa que debe hacer una cosa principal y hacerla bien.

Para diseñar cada función podemos preguntarnos:

-   ¿Cuál es su responsabilidad?
-   ¿Qué necesita recibir?
-   ¿Qué debe devolver?

En esta versión evitaremos escribir el nombre del archivo directamente dentro de la función `leer_fasta()`. En su lugar, el nombre del archivo se definirá en `main()` y se pasará como argumento.

Esto es importante porque más adelante el nombre del archivo podrá venir desde:

-   una variable;
-   un `input()`;
-   argumentos de línea de comandos;
-   un archivo de configuración;
-   otro programa de Python.

## Función 1: `leer_fasta(ruta_archivo)`

| Elemento | Descripción |
|----|----|
| Responsabilidad | Leer un archivo FASTA y extraer la secuencia de ADN. |
| Entrada | `ruta_archivo`, una cadena de texto con el nombre o ruta del archivo FASTA. |
| Salida | Una cadena de texto con la secuencia de ADN. |

Flujo de esta función:

``` text
ruta del archivo FASTA
    ↓
abrir archivo
    ↓
leer líneas del archivo
    ↓
ignorar encabezados que empiezan con >
    ↓
concatenar líneas de secuencia
    ↓
devolver secuencia
```

## Función 2: `calcular_gc(secuencia)`

| Elemento        | Descripción                                           |
|-----------------|-------------------------------------------------------|
| Responsabilidad | Calcular el porcentaje de GC de una secuencia de ADN. |
| Entrada         | Una secuencia de ADN como cadena de texto.            |
| Salida          | Un número decimal con el porcentaje de GC.            |

Flujo de esta función:

``` text
secuencia de ADN
    ↓
contar G
    ↓
contar C
    ↓
calcular porcentaje
    ↓
devolver contenido de GC
```

## Función 3: `main()`

| Elemento        | Descripción                                             |
|-----------------|---------------------------------------------------------|
| Responsabilidad | Coordinar el flujo completo del programa.               |
| Entrada         | Ninguna directamente en esta versión.                   |
| Salida          | No devuelve un valor; muestra el resultado en pantalla. |

Flujo de `main()`:

``` text
definir ruta del archivo
    ↓
llamar leer_fasta(ruta_archivo)
    ↓
recibir secuencia
    ↓
llamar calcular_gc(secuencia)
    ↓
recibir porcentaje de GC
    ↓
imprimir resultado
```

`main()` no debe encargarse de todos los detalles. Su papel es integrar las piezas del programa.

------------------------------------------------------------------------

# 4. Casos de prueba antes de programar

Antes de implementar el código, conviene pensar en ejemplos pequeños que nos permitan saber si el programa funciona.

Los casos de prueba ayudan a razonar sobre el comportamiento esperado del programa antes de escribirlo completamente.

## Caso 1: secuencia con 50% GC

Archivo FASTA:

``` text
>secuencia_1
ATGC
```

Análisis esperado:

``` text
G + C = 2
longitud = 4
GC = 2 / 4 * 100 = 50.0
```

Resultado esperado:

``` text
La secuencia tiene 50.00% de GC
```

## Caso 2: secuencia con 100% GC

``` text
>secuencia_2
GGCC
```

Resultado esperado:

``` text
La secuencia tiene 100.00% de GC
```

## Caso 3: secuencia con 0% GC

``` text
>secuencia_3
AATT
```

Resultado esperado:

``` text
La secuencia tiene 0.00% de GC
```

## Caso 4: secuencia en varias líneas

``` text
>secuencia_4
ATGC
GGCC
```

La función debe unir las líneas de secuencia.

Secuencia esperada:

``` text
ATGCGGCC
```

Este caso es importante porque muchos archivos FASTA reales distribuyen una misma secuencia en varias líneas.

------------------------------------------------------------------------

# 5. Crear el proyecto con `uv`

Antes de escribir el código, crearemos un proyecto de Python usando `uv`.

Desde la terminal:

``` bash
uv init gc-fasta
cd gc-fasta
```

Esto crea una estructura inicial de proyecto.

Una estructura posible será:

``` text
gc-fasta/
├── README.md
├── pyproject.toml
├── main.py
└── secuencia.fasta
```

Para esta actividad podemos usar el archivo `main.py` creado por `uv`.

Después, creamos el archivo de prueba:

``` bash
touch secuencia.fasta
```

Contenido sugerido para `secuencia.fasta`:

``` text
>secuencia_1
ATGCGCGTAAATCCG
```

Para ejecutar el programa con `uv`:

``` bash
uv run python main.py
```

------------------------------------------------------------------------

# 6. Implementación paso a paso

En lugar de escribir todo el código desde el inicio, iremos construyendo una función a la vez.

------------------------------------------------------------------------

## Paso 1: crear la función `leer_fasta(ruta_archivo)`

Primero necesitamos leer el archivo y recuperar solo la secuencia.

``` python
def leer_fasta(ruta_archivo):
    secuencia = ""

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()

            if not linea.startswith(">"):
                secuencia += linea

    return secuencia
```

### ¿Qué hace esta función?

``` python
def leer_fasta(ruta_archivo):
```

Esta línea define una función llamada `leer_fasta`.

La función recibe un parámetro llamado `ruta_archivo`.

Eso significa que la función no decide por sí misma qué archivo leer. Alguien más debe indicarle el archivo cuando la llame.

Por ejemplo:

``` python
secuencia = leer_fasta("secuencia.fasta")
```

Esto hace que la función sea más flexible y reutilizable.

## ¿Qué significa `secuencia += linea`?

La variable `secuencia` es un string, es decir, una cadena de texto.

Cuando escribimos:

``` python
secuencia += linea
```

estamos concatenando strings.

Es una forma abreviada de escribir:

``` python
secuencia = secuencia + linea
```

Por ejemplo, si tenemos:

``` python
secuencia = "ATGC"
linea = "GGCC"
secuencia += linea
```

el nuevo valor de `secuencia` será:

``` text
ATGCGGCC
```

En este programa usamos esa operación porque una secuencia FASTA puede estar dividida en varias líneas. Entonces necesitamos unir todas las líneas de secuencia en un solo string.

------------------------------------------------------------------------

## Paso 2: probar `leer_fasta()` de forma temporal

Antes de seguir, conviene probar que la función funciona.

Podemos escribir temporalmente:

``` python
secuencia = leer_fasta("secuencia.fasta")
print(secuencia)
```

La salida esperada sería:

``` text
ATGCGCGTAAATCCG
```

Esta prueba nos permite verificar una parte del programa antes de continuar.

También podemos probar el caso de una secuencia en varias líneas:

``` text
>secuencia_4
ATGC
GGCC
```

La salida esperada sería:

``` text
ATGCGGCC
```

------------------------------------------------------------------------

## Paso 3: crear la función `calcular_gc(secuencia)`

Ahora necesitamos una función que reciba una secuencia y calcule su contenido de GC.

``` python
def calcular_gc(secuencia):
    cantidad_g = secuencia.count("G")
    cantidad_c = secuencia.count("C")

    gc = cantidad_g + cantidad_c
    longitud = len(secuencia)

    porcentaje_gc = (gc / longitud) * 100

    return porcentaje_gc
```

### ¿Qué significa que reciba un argumento?

La función se define así:

``` python
def calcular_gc(secuencia):
```

El nombre `secuencia` dentro de los paréntesis es un parámetro.

Un parámetro es un valor que la función necesita recibir para trabajar.

Cuando llamamos la función, le pasamos un argumento:

``` python
contenido_gc = calcular_gc("ATGCGCGTAAATCCG")
```

Aquí la cadena `"ATGCGCGTAAATCCG"` es el argumento.

También podemos pasar una variable:

``` python
secuencia = leer_fasta("secuencia.fasta")
contenido_gc = calcular_gc(secuencia)
```

El flujo es:

``` text
variable secuencia
    ↓
se pasa como argumento
    ↓
la función la recibe como parámetro
    ↓
la usa para calcular GC
```

------------------------------------------------------------------------

## Paso 4: probar `calcular_gc()` de forma temporal

Podemos hacer una prueba directa:

``` python
resultado = calcular_gc("ATGC")
print(resultado)
```

La salida esperada es:

``` text
50.0
```

¿Por qué?

La secuencia `ATGC` tiene cuatro bases. Dos de ellas son `G` o `C`.

``` text
2 / 4 * 100 = 50
```

Podemos probar también:

``` python
print(calcular_gc("GGCC"))  # esperado: 100.0
print(calcular_gc("AATT"))  # esperado: 0.0
```

------------------------------------------------------------------------

# 7. Integrar el programa con `main()`

Una vez que las funciones individuales funcionan, necesitamos integrarlas.

Para eso usamos una función principal llamada `main()`.

``` python
def main():
    ruta_archivo = "secuencia.fasta"
    secuencia = leer_fasta(ruta_archivo)
    contenido_gc = calcular_gc(secuencia)

    print(f"La secuencia tiene {contenido_gc:.2f}% de GC")
```

## ¿Qué representa `main()`?

`main()` representa el flujo principal del programa.

En esta versión, `main()` define la ruta del archivo:

``` python
ruta_archivo = "secuencia.fasta"
```

Después pasa esa ruta como argumento a `leer_fasta()`:

``` python
secuencia = leer_fasta(ruta_archivo)
```

Esto es mejor que poner el nombre del archivo dentro de `leer_fasta()`, porque más adelante podremos cambiar esta línea para leer el nombre desde la terminal o desde argumentos de línea de comandos.

`main()` no se encarga de leer internamente cada línea del archivo ni de hacer el cálculo matemático directamente. En lugar de eso, coordina funciones especializadas.

Su flujo es:

``` text
main()
    ↓
define ruta_archivo
    ↓
leer_fasta(ruta_archivo)
    ↓
calcular_gc(secuencia)
    ↓
print(resultado)
```

Esto hace que el programa sea más claro, más fácil de probar y más fácil de modificar.

------------------------------------------------------------------------

# 8. Ejecutar el programa desde `main()`

Al final del archivo agregamos:

``` python
if __name__ == "__main__":
    main()
```

Esta estructura significa:

> Si este archivo se está ejecutando directamente como programa principal, entonces llama a `main()`.

Es una buena práctica porque permite que el archivo también pueda ser importado desde otro programa sin ejecutar automáticamente todo el flujo principal.

------------------------------------------------------------------------

# 9. Código completo final

``` python
def leer_fasta(ruta_archivo):
    """
    Lee un archivo FASTA y devuelve la secuencia.
    """
    secuencia = ""

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()

            if not linea.startswith(">"):
                secuencia += linea

    return secuencia


def calcular_gc(secuencia):
    """
    Calcula el porcentaje de GC de una secuencia de ADN.
    """
    cantidad_g = secuencia.count("G")
    cantidad_c = secuencia.count("C")

    gc = cantidad_g + cantidad_c
    longitud = len(secuencia)

    porcentaje_gc = (gc / longitud) * 100

    return porcentaje_gc


def main():
    """
    Coordina el flujo principal del programa.
    """
    ruta_archivo = "secuencia.fasta"
    secuencia = leer_fasta(ruta_archivo)
    contenido_gc = calcular_gc(secuencia)

    print(f"La secuencia tiene {contenido_gc:.2f}% de GC")


if __name__ == "__main__":
    main()
```

------------------------------------------------------------------------

# 10. Importancia de los docstrings

Un docstring es una cadena de texto que se coloca al inicio de una función, clase o módulo para explicar qué hace.

Ejemplo:

``` python
def calcular_gc(secuencia):
    """
    Calcula el porcentaje de GC de una secuencia de ADN.
    """
```

Los docstrings son importantes porque:

-   explican la intención del código;
-   ayudan a otras personas a entender cómo usar una función;
-   sirven como documentación interna del programa;
-   pueden ser leídos por herramientas automáticas de documentación;
-   hacen que el código sea más mantenible.

Un comentario explica una parte específica del código. Un docstring explica el propósito general de una función.

------------------------------------------------------------------------

# 11. Formatos comunes de docstrings

Existen varios estilos para escribir docstrings en Python. Los más comunes son:

## Google style

Es claro, legible y muy usado en proyectos educativos y profesionales.

``` python
def calcular_gc(secuencia):
    """
    Calcula el porcentaje de GC de una secuencia de ADN.

    Args:
        secuencia (str): Secuencia de ADN.

    Returns:
        float: Porcentaje de GC de la secuencia.
    """
```

## NumPy style

Es frecuente en proyectos científicos del ecosistema NumPy/SciPy.

``` python
def calcular_gc(secuencia):
    """
    Calcula el porcentaje de GC de una secuencia de ADN.

    Parameters
    ----------
    secuencia : str
        Secuencia de ADN.

    Returns
    -------
    float
        Porcentaje de GC de la secuencia.
    """
```

## reStructuredText style

Es común en documentación generada con Sphinx.

``` python
def calcular_gc(secuencia):
    """
    Calcula el porcentaje de GC de una secuencia de ADN.

    :param secuencia: Secuencia de ADN.
    :type secuencia: str
    :return: Porcentaje de GC.
    :rtype: float
    """
```

## ¿Cuál usar?

Para esta actividad usaremos Google style porque es fácil de leer, explícito y adecuado para estudiantes que están aprendiendo a documentar funciones.

En proyectos científicos más grandes, NumPy style también es una excelente opción, especialmente cuando el equipo ya trabaja con herramientas del ecosistema científico de Python.

Lo más importante es elegir un estilo y mantenerlo de forma consistente en todo el proyecto.

------------------------------------------------------------------------

# 12. Actividad con IA: mejorar los docstrings usando GitHub Copilot o ChatGPT

Después de escribir y probar las funciones, usaremos IA como apoyo para mejorar la documentación.

La IA no debe reemplazar nuestro razonamiento. Primero debemos entender qué hace cada función, cuáles son sus entradas y cuáles son sus salidas. Después podemos pedirle ayuda para redactar mejores docstrings.

## Instrucción para estudiantes

1.  Abre el archivo `main.py` en VS Code.
2.  Revisa que el programa funcione con `uv run python main.py`.
3.  Abre GitHub Copilot Chat o ChatGPT.
4.  Usa el siguiente prompt.

## Prompt sugerido

``` text
Actúa como un desarrollador experto en Python para bioinformática.

Revisa el archivo actual y agrega docstrings en formato Google style para todas las funciones.

Los docstrings deben incluir:
- una descripción breve de la responsabilidad de cada función;
- la sección Args cuando la función reciba argumentos;
- la sección Returns cuando la función devuelva un valor;
- una redacción clara para estudiantes que están aprendiendo funciones.

No cambies la lógica del programa. Solo agrega o mejora los docstrings.
```

## Ejemplo esperado para `calcular_gc()`

``` python
def calcular_gc(secuencia):
    """
    Calcula el porcentaje de GC de una secuencia de ADN.

    Args:
        secuencia (str): Secuencia de ADN formada por las bases A, T, G y C.

    Returns:
        float: Porcentaje de bases G y C en la secuencia.
    """
    cantidad_g = secuencia.count("G")
    cantidad_c = secuencia.count("C")

    gc = cantidad_g + cantidad_c
    longitud = len(secuencia)

    porcentaje_gc = (gc / longitud) * 100

    return porcentaje_gc
```

------------------------------------------------------------------------

# 13. Revisión crítica de la respuesta de la IA

Después de usar la IA, no aceptes la respuesta automáticamente.

Revisa:

-   ¿La descripción corresponde realmente a lo que hace la función?
-   ¿Los argumentos tienen el tipo correcto?
-   ¿El valor de retorno está bien explicado?
-   ¿La IA inventó algo que la función no hace?
-   ¿El estilo es consistente con el resto del archivo?
-   ¿La lógica del programa quedó intacta?

Esta revisión es parte del trabajo profesional de programación.

------------------------------------------------------------------------

# 14. Actividad final: usar Git y GitHub desde VS Code

El objetivo final es publicar el programa en un repositorio de GitHub siguiendo buenas prácticas básicas de control de versiones.

## Recomendación general

En esta actividad los commits pueden manejarse desde la interfaz de Source Control de VS Code.

Aun así, es importante entender qué ocurre conceptualmente:

``` text
modificar archivos
    ↓
revisar cambios
    ↓
preparar archivos para commit
    ↓
escribir mensaje de commit
    ↓
crear commit
    ↓
sincronizar con GitHub
```

## Flujo sugerido en VS Code

1.  Abrir la carpeta `gc-fasta` en VS Code.
2.  Ir a la sección Source Control.
3.  Revisar los archivos modificados.
4.  Escribir un mensaje de commit claro.
5.  Hacer commit.
6.  Publicar o sincronizar el repositorio con GitHub.

## Buenas prácticas de commits

Un buen commit debe:

-   representar un cambio pequeño y coherente;
-   tener un mensaje claro;
-   explicar qué se hizo, no solo decir “cambios”;
-   separar implementación, documentación y correcciones cuando sea posible.

Ejemplos de buenos commits:

``` text
Crear proyecto inicial con uv
Agregar archivo FASTA de prueba
Crear función para leer archivos FASTA
Agregar cálculo de contenido GC
Integrar flujo principal con main
Documentar funciones con Google style docstrings
Agregar README con instrucciones de uso
```

Ejemplos poco claros:

``` text
cambios
avance
update
cosas del fasta
final final ahora si
```

------------------------------------------------------------------------

# 15. README mínimo sugerido

```` markdown
# GC FASTA

Programa simple en Python para leer una secuencia de ADN desde un archivo FASTA y calcular su contenido de GC.

## Requisitos

Este proyecto usa `uv`.

## Archivos

- `main.py`: programa principal.
- `secuencia.fasta`: archivo de entrada con una secuencia de ADN.
- `pyproject.toml`: configuración del proyecto.

## Uso

```bash
uv run python main.py
```

## Ejemplo de salida

```text
La secuencia tiene 60.00% de GC
```

````

------------------------------------------------------------------------

# 16. Extensión del programa: FASTA con múltiples secuencias

Una extensión natural es permitir que el archivo FASTA contenga varias secuencias.

Ejemplo:

``` text
>secuencia_1
ATGC
>secuencia_2
GGCC
>secuencia_3
AATT
```

------------------------------------------------------------------------

# ¿Conviene crear otra función o modificar `leer_fasta()`?

Cuando el problema cambia y ahora el archivo FASTA contiene múltiples secuencias, existen dos posibilidades de diseño:

1.  crear una nueva función como `leer_fasta_multiple()`;
2.  modificar `leer_fasta()` para que soporte múltiples secuencias.

Para esta actividad es más conveniente modificar `leer_fasta()`.

¿Por qué?

Porque conceptualmente la responsabilidad sigue siendo la misma:

``` text
leer un archivo FASTA
```

Lo que cambia no es la responsabilidad, sino el tipo de dato que devuelve.

------------------------------------------------------------------------

# Evolución del modelo de datos

## Primera versión

En la versión inicial, `leer_fasta()` devolvía:

``` python
"ATGCGCGTAAATCCG"
```

Es decir, un string.

## Nueva versión

Cuando el FASTA contiene múltiples secuencias, `leer_fasta()` puede devolver:

``` python
{
    "secuencia_1": "ATGC",
    "secuencia_2": "GGCC",
    "secuencia_3": "AATT"
}
```

Es decir, un diccionario. Donde la clave es el ID de la secuencia y el valor la secuencia de DNA.

Esto muestra una idea importante de diseño de software:

> Cuando cambia el problema, también puede cambiar el modelo de datos.

------------------------------------------------------------------------

# ¿Qué funciones deben modificarse?

## `calcular_gc(secuencia)`

No necesita modificarse.

La función sigue recibiendo una sola secuencia como string:

``` python
contenido_gc = calcular_gc("ATGC")
```

Por lo tanto, su responsabilidad sigue siendo válida.

Esto es una ventaja importante de modularizar el programa:

-   una parte cambia;
-   otras partes pueden reutilizarse sin modificaciones.

------------------------------------------------------------------------

## `main()`

Sí necesita modificarse.

Antes, `main()` trabajaba con una sola secuencia:

``` python
secuencia = leer_fasta(ruta_archivo)
contenido_gc = calcular_gc(secuencia)
```

Ahora `leer_fasta()` devuelve varias secuencias.

Por eso `main()` debe recorrer el diccionario usando un `for`.

## Nuevo flujo de `main()`

``` text
leer FASTA
    ↓
obtener diccionario de secuencias
    ↓
recorrer cada secuencia
    ↓
calcular GC
    ↓
imprimir resultados
```

## Ejemplo de `main()` actualizado

``` python
def main():
    ruta_archivo = "secuencia.fasta"
    secuencias = leer_fasta(ruta_archivo)

    for identificador, secuencia in secuencias.items():
        contenido_gc = calcular_gc(secuencia)

        print(f"{identificador}: {contenido_gc:.2f}% GC")
```

------------------------------------------------------------------------

# Algoritmo actualizado para `leer_fasta()`

``` text
crear un diccionario vacío llamado secuencias
crear una variable id_actual con valor None

abrir el archivo FASTA

para cada línea del archivo:
    quitar espacios y saltos de línea

    si la línea empieza con >:
        extraer el identificador sin el símbolo >
        guardar ese identificador en id_actual
        crear una entrada vacía en el diccionario: secuencias[id_actual] = ""

    si la línea no empieza con >:
        concatenar la línea a la secuencia asociada con id_actual

al terminar:
    devolver el diccionario completo
```

------------------------------------------------------------------------

# Posible implementación de `leer_fasta()`

Con ayuda de los comentarios, agrega la instrucción que hace falta.

``` python
def leer_fasta(ruta_archivo):
    secuencias = {}
    id_actual = None

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()

            if linea.startswith(">"):
                id_actual = linea[1:]
                ## crear entrada vacia al diccionario

            else:
                ## concateniación

    return secuencias
```

------------------------------------------------------------------------

# 17. Rúbrica de evaluación

La evaluación se centrará en cuatro aspectos principales del trabajo.

| Aspecto | Puntaje |
|----|----|
| Parte 1: programa funcional para leer un FASTA y calcular GC usando funciones, argumentos y `main()` | 4 puntos |
| Extensión: adaptación del programa para FASTA con múltiples secuencias | 2 puntos |
| Uso de Git y GitHub: commits claros y repositorio organizado | 2 puntos |
| Uso correcto de IA: generación y revisión crítica de docstrings y documentación | 2 puntos |

------------------------------------------------------------------------

# 18. Entregables

Cada estudiante debe entregar:

1.  enlace al repositorio de GitHub;
2.  archivo `main.py` funcional;
3.  archivo `secuencia.fasta` de prueba;
4.  archivo `README.md`;
5.  historial de commits con mensajes claros;
6.  evidencia de ejecución del programa; Por ejemplo puedes mandar la salida a un archivo.
7.  breve reflexión sobre cómo usó la IA y qué revisó antes de aceptar sus sugerencias.
