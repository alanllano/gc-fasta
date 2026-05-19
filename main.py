def leer_fasta(ruta_archivo):
    """
    Lee un archivo FASTA y devuelve las secuencias de ADN.

    Args:
        ruta_archivo (str): Ruta del archivo FASTA que se desea leer.

    Returns:
        dict: Diccionario donde las claves son los identificadores de las
        secuencias y los valores son las secuencias de ADN.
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
    """
    ruta_archivo = "secuencia.fasta"
    secuencias = leer_fasta(ruta_archivo)

    for identificador, secuencia in secuencias.items():
        contenido_gc = calcular_gc(secuencia)

        print(f"{identificador}: {contenido_gc:.2f}% GC")


if __name__ == "__main__":
    main()
