# Problema 4 - Videoteca Digital

print("Nombre del estudiante: Lauren Tatiana Agredo Borrero")
print("Grupo: 213022A_2202")
print("Programa: Ingeniería de Sistemas")
print("Código fuente: Autoría propia")
print("\n")

# Indicador de variables
i = 1
continuar = 1

# Matriz de títulos
videoteca = [
    ["La huérfana", 2009, 7.0, "Terror"],
    ["El conjuro", 2013, 8.0, "Terror"],
    ["IT", 2017, 7.3, "Terror"],
    ["¡Huye!", 2017, 7.8, "Terror"],
    ["Un lugar en silencio", 2018, 8.1, "Terror"],
    ["El teléfono negro", 2021, 7.5, "Terror"],
    ["Pecadores", 2025, 8.2, "Terror"]
]

# Función para contar los títulos que cumplen los criterios
def contar_titulos(videoteca, año_limite, calificacion_minima):

    contador = 0

    for titulo in videoteca:

        if titulo[1] >= año_limite and titulo[2] >= calificacion_minima:

            contador += 1

    return contador


# Función para mostrar el informe general
def informe_general():

    print("\n" + "-" * 50)
    print("        INFORME GENERAL DE LA VIDEOTECA")
    print("-" * 50)

    print("\nTotal de títulos registrados:", len(videoteca))

    print("\nTítulos de películas disponibles:\n")

    mejor = videoteca[0]

    for titulo in videoteca:

        print(f"{titulo[0]} ({titulo[1]}) - {titulo[3]} - Calificación: {titulo[2]}")

        if titulo[2] > mejor[2]:

            mejor = titulo

    print("\nTítulo mejor calificado:")
    print(mejor[0], "(", mejor[1], ") - Calificación:", mejor[2])


# Función para realizar la consulta personalizada
def consulta_personalizada():

    print("\n" + "-" * 50)
    print("             CONSULTA PERSONALIZADA")
    print("-" * 50)

    print("\nTítulos de películas registrados:\n")

    for titulo in videoteca:

        print("-", titulo[0], "(", titulo[1], ")")

    años_disponibles = []

    for titulo in videoteca:

        if titulo[1] not in años_disponibles:

            años_disponibles.append(titulo[1])

    print("\nAños disponibles:")

    for año in años_disponibles:

        print("-", año)

    # El año límite corresponde al año mínimo de estreno.
    # Solo se tendrán en cuenta las películas estrenadas
    # desde ese año en adelante.

    while True:

        try:

            año_limite = int(input("\nMostrar películas estrenadas desde el año: "))

            if año_limite in años_disponibles:

                break

            else:

                print("Error. Debe seleccionar uno de los años disponibles.")

        except ValueError:

            print("Error. Debe ingresar un número entero.")

    while True:

        try:

            calificacion_minima = float(input("Ingrese la calificación mínima (1.0 a 10.0): "))

            if 1 <= calificacion_minima <= 10:

                break

            else:

                print("Error. La calificación debe estar entre 1 y 10.")

        except ValueError:

            print("Error. Debe ingresar un número.")

    total = contar_titulos(videoteca, año_limite, calificacion_minima)

    print("\n" + "-" * 50)
    print("                   RESULTADO")
    print("-" * 50)

    print("\nTítulos que cumplen los criterios:\n")

    for titulo in videoteca:

        if titulo[1] >= año_limite and titulo[2] >= calificacion_minima:

            print("✔", titulo[0])

    print("\nCantidad de títulos populares y recientes:", total)

while continuar == 1:

    print("\n" + "-" * 50)
    print("               VIDEOTECA DIGITAL")
    print("-" * 50)

    print("\n1. Ver informe general")
    print("2. Consulta personalizada")
    print("0. Salir")

    while True:

        try:

            opcion = int(input("\nSeleccione una opción: "))

            if opcion == 0 or opcion == 1 or opcion == 2:
                break

            else:
                print("Error. Debe seleccionar una opción entre 0, 1 o 2.")

        except ValueError:

            print("Error. Debe ingresar un número entero.")

    if opcion == 1:

        informe_general()

    elif opcion == 2:

        consulta_personalizada()

    else:

        break

    while True:

        try:

            continuar = int(input("\n¿Desea realizar otra consulta? (1 = Sí, 0 = No): "))

            if continuar == 0 or continuar == 1:
                break

            else:
                print("Error. Debe ingresar únicamente 1 o 0.")

        except ValueError:

            print("Error. Debe ingresar únicamente 1 o 0.")

    i += 1

print("\nSistema finalizado.")