# Calcula la prioridad de varias colonias para recibir recursos publicos.


def pedir_nombre():
    """Pide el nombre de la colonia hasta que tenga solo letras y espacios."""
    while True:
        nombre = input("Nombre de la colonia: ").strip()

        if nombre.replace(" ", "").isalpha():
            return nombre.title()
        print("  Usa solo letras y espacios.")


def pedir_numero(mensaje, minimo, maximo, tipo=float):
    """Pide un numero dentro de un rango y lo regresa del tipo indicado."""
    while True:
        try:
            valor = tipo(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"  Debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("  Escribe un numero valido.")


def calcular_puntuacion(gravedades, iluminacion, areas_verdes, habitantes):
    """Calcula la puntuacion de prioridad de una colonia (0 a 100)."""
    puntos_infra = sum(gravedades)
    if puntos_infra > 100:
        puntos_infra = 100

    puntos_habitantes = habitantes / 50000 * 100
    if puntos_habitantes > 100:
        puntos_habitantes = 100

    return (puntos_infra * 0.4
            + (100 - iluminacion) * 0.3
            + (100 - areas_verdes) * 0.2
            + puntos_habitantes * 0.1)


def obtener_prioridad(puntuacion):
    """Regresa la prioridad (Alta, Media o Baja) segun la puntuacion."""
    if puntuacion >= 70:
        return "Alta"
    elif puntuacion >= 40:
        return "Media"
    else:
        return "Baja"


def cargar_colonias():
    """Lee las colonias de colonias.txt y las regresa en una matriz."""
    matriz = []
    try:
        archivo = open("colonias.txt", "r")
        for linea in archivo:
            datos = linea.strip().split(",")
            matriz.append([datos[0], float(datos[1]), datos[2]])
        archivo.close()
    except FileNotFoundError:
        print("No hay colonias guardadas todavia.")
    return matriz


def guardar_colonias(matriz):
    """Guarda la matriz de colonias en el archivo colonias.txt."""
    archivo = open("colonias.txt", "w")
    for fila in matriz:
        archivo.write(fila[0] + "," + str(round(fila[1], 2)) + ","
                      + fila[2] + "\n")
    archivo.close()


def main():
    """Registra colonias, muestra sus resultados y genera el reporte."""
    matriz = cargar_colonias()
    otra = "s"

    while otra == "s":
        nombre = pedir_nombre()
        habitantes = pedir_numero("Numero de habitantes: ", 1, 10_000_000, int)
        problemas = pedir_numero(
            "Numero de problemas de infraestructura: ", 0, 100, int)

        gravedades = []
        for i in range(problemas):
            gravedades.append(pedir_numero(
                f"Gravedad del problema {i + 1} (1 a 10): ", 1, 10, int))

        iluminacion = pedir_numero("Porcentaje de iluminacion (0 a 100): ",
                                   0, 100)
        areas_verdes = pedir_numero("Porcentaje de areas verdes (0 a 100): ",
                                    0, 100)

        total = calcular_puntuacion(gravedades, iluminacion, areas_verdes,
                                    habitantes)
        prioridad = obtener_prioridad(total)

        matriz.append([nombre, total, prioridad])
        otra = input("Registrar otra colonia? (s/n): ").lower()

    guardar_colonias(matriz)

    print("\n--- Resultados ---")
    for fila in matriz:
        print(f"Puntuacion de {fila[0]}: {fila[1]:.2f}")
        print(f"Prioridad: {fila[2]}")

    mayor = matriz[0]
    for fila in matriz:
        if fila[1] > mayor[1]:
            mayor = fila

    print(f"\nColonia con mayor prioridad: {mayor[0]} ({mayor[1]:.2f})")

    reporte = open("reporte.txt", "w")
    reporte.write("--- Resultados ---\n")
    for fila in matriz:
        reporte.write(f"Puntuacion de {fila[0]}: {fila[1]:.2f}\n")
        reporte.write(f"Prioridad: {fila[2]}\n")
    reporte.write(f"\nColonia con mayor prioridad: {mayor[0]} "
                  f"({mayor[1]:.2f})\n")
    reporte.close()

    print("Se guardaron los datos en colonias.txt y reporte.txt")


if __name__ == "__main__":
    main()
