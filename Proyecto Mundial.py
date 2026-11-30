"""
Proyecto simulador de mundial de futbol
El programa simula un torneo de 16 selecciones
El usuario elige al ganador de cada partido y la computadora genera
los goles con numeros aleatorios, al final muestra el historial del torneo, el
campeon y guarda la simulacion en un archivo de texto
"""

# bibliotecas
import random
import os

"""
================== constantes y variables globales  ===========================
"""

SELECCIONES = [
    "Brasil", "Francia", "Argentina", "Alemania",
    "España", "Inglaterra", "Portugal", "Belgica",
    "Paises Bajos", "Italia", "Croacia", "Uruguay",
    "Mexico", "Estados Unidos", "Japon", "Marruecos",
]

# matriz para guardar el historial de todos los partidos
historial = []

# Carpeta donde esta esta el archivo y ruta completa 
CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_HISTORIAL = os.path.join(CARPETA, "historial_mundial.txt")

"""
================== funciones de simulacion  ===================================
"""


def pregunta(fase, numero):
    """
    (uso de funciones, condicionales)
    recibe: fase cadena de texto, numero entero
    pide la duracion del partido, si el valor no es
    valido se asignan 90 minutos por defecto
    devuelve: minutos entero
    """
    mensaje = (f"\nElige los minutos que quieres que dure el partido de "
               f"{fase} {numero} (90 o 120): ")
    minutos = int(input(mensaje))

    # Se asegura que solo se puedan asignar 90 o 120 minutos
    if minutos != 90 and minutos != 120:
        print("Valor no valido, sera de 90 minutos")
        minutos = 90

    return minutos


def jugar_partido(equipos, nombre_fase):
    """
    (uso de funciones, listas, ciclos, condicionales, libreria random)
    recibe: equipos lista de cadenas de texto, nombre_fase cadena de texto
    juega los partidos entre los equipos consecutivos de la lista, el
    usuario elige al ganador y la computadora genera los goles y cada partido
    se agrega al historial
    devuelve: ganadores lista de cadenas de texto
    """
    ganadores = []

    # Selecciona los enfrentamientos
    for i in range(0, len(equipos), 2):
        equipo_1 = equipos[i]
        equipo_2 = equipos[i + 1]
        print(f"\nPartido: {equipo_1} vs {equipo_2}")

        opcion = int(input("Ingresa 1 o 2 para escoger al ganador\n"))

        # Si se ingresa un numero que no sea 1 o 2
        if opcion != 1 and opcion != 2:
            print("Opcion no valida, gana el equipo 1 por defecto")
            opcion = 1

        goles_ganador = random.randint(1, 5)
        goles_perdedor = random.randint(0, goles_ganador - 1)

        # Decide al ganador y asigna sus goles
        if opcion == 1:
            goles_equipo_1 = goles_ganador
            goles_equipo_2 = goles_perdedor
            ganador = equipo_1
        elif opcion == 2:
            goles_equipo_1 = goles_perdedor
            goles_equipo_2 = goles_ganador
            ganador = equipo_2
        print(f"Marcador final: {equipo_1} {goles_equipo_1} - "
              f"{goles_equipo_2} {equipo_2}")
        ganadores.append(ganador)
        input("\nPresiona Enter para continuar...")

        # Agrega los datos del partido al historial
        partido_resumen = [nombre_fase, equipo_1, equipo_2,
                           f"{goles_equipo_1}-{goles_equipo_2}", ganador]
        historial.append(partido_resumen)

    return ganadores


def simulacion_mundial():
    """
    (uso de funciones, listas, ciclos, archivos)
    recibe: nada
    funcion que simula el mundial completo fase por fase y
    muestra el historial, el campeon y guarda
    la simulacion en un archivo de texto.
    devuelve: nada
    """
    # Muestra las selecciones participantes
    print("\nSelecciones Participantes:")
    for i in range(len(SELECCIONES)):
        enumeracion(i, i + 1)

    # Octavos
    total_octavos = 0
    for i in range(1, 9):
        total_octavos += pregunta("octavos", i)

    # Cuartos
    total_cuartos = 0
    for i in range(1, 5):
        total_cuartos += pregunta("cuartos", i)

    # Semifinales
    total_semis = 0
    for i in range(1, 3):
        total_semis += pregunta("semis", i)

    # Final
    total_final = 0
    for i in range(1, 2):
        total_final += pregunta("final", i)

    # Resultados y simulacion
    texto_clasificados = "Equipos clasificados a Cuartos de Final: "
    texto_semis = texto_clasificados.replace("Cuartos de Final", "Semifinales")
    texto_final = texto_clasificados.replace("Cuartos de Final",
                                             "la Gran Final")

    print("\n--- inician los octavos ---".upper())
    octavos = jugar_partido(SELECCIONES, "Octavos")
    print("\n", texto_clasificados, octavos)
    print("\nLa fase de octavos sumando sus partidos dura un total de:",
          total_octavos, "minutos")
    input("\nPresiona Enter para continuar con los Cuartos de Final...")

    print("\n--- inician los cuartos ---".upper())
    cuartos = jugar_partido(octavos, "Cuartos")
    print("\n", texto_semis, cuartos)
    print("\nLa fase de cuartos sumando sus partidos dura un total de:",
          total_cuartos, "minutos")
    input("\nPresiona Enter para continuar con las Semifinales...")

    print("\n--- inician las semifinales ---".upper())
    semis = jugar_partido(cuartos, "Semis")
    print("\n", texto_final, semis)
    print("\nLa fase de semis sumando sus partidos dura un total de:",
          total_semis, "minutos")
    input("\nPresiona Enter para continuar con la Gran Final...")

    print("\n--- inicia la gran final ---".upper())
    final = jugar_partido(semis, "Final")

    # Muestra el historial del torneo
    print("                    historial del torneo"
          "                    ".upper())
    imprime_matriz(historial)

    print(f"\nEl campeon es {final[0]} con un partido de "
          f"{total_final} minutos!")

    guardar_simulacion(historial, final[0])

    # Limpia el historial para la siguiente simulacion
    historial.clear()
    print("\nSimulacion guardada")


"""
================== funciones auxiliares  ======================================
"""


def limpiar_pantalla():
    """
    (uso de funciones)
    recibe: nada
    limpia la consola
    devuelve: nada
    """
    print("\n" * 50)


def enumeracion(indice, numero):
    """
    (uso de funciones, listas)
    recibe: indice entero, numero entero
    imprime las selecciones en forma de lista
    devuelve: nada
    """
    print(f"{numero}. {SELECCIONES[indice]}")


def imprime_matriz(matriz):
    """
    (uso de funciones, listas, ciclos y ciclos anidados)
    recibe: matriz lista dentro de otra lista
    imprime la matriz para mostrar el historial de los partidos, cada fila
    en una linea separada por |
    devuelve: nada
    """
    i = 0
    for linea in matriz:
        j = 0
        fila_texto = ""
        for columna in linea:
            elemento = str(matriz[i][j])
            fila_texto = fila_texto + elemento + " | "
            j = j + 1
        print(fila_texto)
        i = i + 1


def cambiar_selecciones():
    """
    (uso de funciones, listas, ciclos, condicionales)
    recibe: nada
    funcion de integracion, cambia el nombre de las selecciones
    participantes
    devuelve: nada
    """
    continuar = True
    while continuar:
        limpiar_pantalla()
        print("Selecciones Participantes:\n")
        for i in range(len(SELECCIONES)):
            enumeracion(i, i + 1)

        numero = int(input("\nIngresa el numero de la seleccion que deseas "
                           "cambiar (1-16) o 0 para volver: "))
        if numero == 0:
            continuar = False
        elif 1 <= numero <= 16:
            nuevo_equipo = input("Ingresa el nombre de la nueva seleccion: ")
            SELECCIONES[numero - 1] = nuevo_equipo
            print(f"\nEquipo #{numero} cambiado a {nuevo_equipo}")

            otra = input("\nQuieres cambiar otra seleccion? (s/n): ").lower()
            if otra != "s":
                continuar = False
        else:
            print("\nNumero invalido. Intenta de nuevo.")
            input("Presiona Enter para continuar...")


def guardar_simulacion(matriz, campeon):
    """
    (archivos de texto, listas anidadas, ciclos y ciclos anidados)
    recibe: matriz lista dentro de otra lista, campeon cadena de texto
    agrega la simulacion al archivo historial_mundial.txt
    devuelve: nada
    """
    with open(ARCHIVO_HISTORIAL, "a", encoding="utf-8") as archivo:
        archivo.write("----------------------------------------------\n")
        archivo.write(f"SIMULACION DE MUNDIAL | CAMPEON: {campeon}\n")
        archivo.write("----------------------------------------------\n")

        for fila in matriz:
            linea = ""
            for dato in fila:
                linea = linea + str(dato) + " | "
            archivo.write(linea + "\n")

        archivo.write("\n")


def leer_simulaciones():
    """
    (archivos de texto, condicionales)
    recibe: nada
    imprime en consola el archivo con las simulaciones guardadas y si el
    archivo no existe avisa que no hay simulaciones
    devuelve: nada
    """
    if os.path.exists(ARCHIVO_HISTORIAL):
        with open(ARCHIVO_HISTORIAL, "r", encoding="utf-8") as archivo:
            print(archivo.read())
    else:
        print("\nNo hay simulaciones guardadas")


"""
========  parte principal del programa ========================================
"""

# menu principal
continuar = True
while continuar:
    limpiar_pantalla()
    print("--- SIMULADOR DE MUNDIAL ---")
    print("Elige que quieres hacer a continuacion")
    print("1. Cambiar selecciones de la simulacion")
    print("2. Simular mundial")
    print("3. Mostrar simulaciones pasadas")
    print("4. Salir")

    opcion = int(input())
    if opcion == 1:
        limpiar_pantalla()
        cambiar_selecciones()
    elif opcion == 2:
        limpiar_pantalla()
        simulacion_mundial()
        input("\nPresiona Enter para volver al menu...")
    elif opcion == 3:
        limpiar_pantalla()
        leer_simulaciones()
        input("\nPresiona Enter para volver al menu...")
    elif opcion == 4:
        limpiar_pantalla()
        print("---- Gracias por usar el simulador ----".upper())
        continuar = False
    else:
        print("Opcion no valida, intentalo de nuevo")
        input("\nPresiona Enter para volver al menu...")
        
