def leer_fasta(ruta_archivo):
    """
    Lee un archivo FASTA y devuelve un diccionario con las secuencias de ADN.

    Args:
        ruta_archivo (str): Nombre o ruta del archivo FASTA a leer.

    Returns:
        dict: Diccionario donde cada clave es el identificador de una secuencia
        y cada valor es la secuencia de ADN como cadena de texto.
    """
    secuencias = {}
    id_actual = None

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()

            if linea.startswith(">"):
                id_actual = linea[1:]
                secuencias[id_actual] = ""

            else:
                secuencias[id_actual] += linea

    return secuencias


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


def main():
    """
    Coordina el flujo principal del programa.

    Lee un archivo FASTA con una o más secuencias, calcula el contenido
    de GC de cada una e imprime los resultados en pantalla.
    """
    ruta_archivo = "secuencia.fasta"
    secuencias = leer_fasta(ruta_archivo)

    for identificador, secuencia in secuencias.items():
        contenido_gc = calcular_gc(secuencia)

        print(f"{identificador}: {contenido_gc:.2f}% GC")


if __name__ == "__main__":
    main()
