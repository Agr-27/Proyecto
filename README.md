# Proyecto Clasificación Mundial de Futbol

Simula un torneo de eliminación directa de 16 selecciones, donde tu eliges al ganador de cada partido y se generan los marcadores y se guarda el historial de los torneos en un archivo de texto.

Muestra las 16 selecciones y permite cambiar sus nombres desde el menu. Pide la duracion de cada partido y juega fase por fase, pidiendo elegir entre el equipo 1 o 2 y generando goles aleatorios. Al terminar cada fase muestra los clasificados y el total de minutos, al final muestra el historial, al campeon y lo guarda en un archivo de texto donde puedes ver las simulaciones guardadas.

Para usarlo, abre el programa y córrelo desde tu editor o consola. En el menú principal elige 1 para cambiar selecciones, 2 para simular el mundial, 3 para ver simulaciones guardadas o 4 para salir. Durante la simulación se ingresa los minutos, 1 o 2 para el ganador, presionando Enter para avanzar. Ingresa solo números enteros cuando se pidan, el archivo donde se guardan los datos se crea solo al guardar la primera simulación y las siguientes se van agregando.

Usa random (random.randint()) para generar los goles del ganador y del perdedor en cada partido, y os (os.path.exists()) para comprobar si ya existe el archivo de simulaciones antes de leerlo y evitar errores si aun no hay nada guardado.

## Algoritmo
Entrada: Solicitar que se ingresen 16 países (cualquiera)

El programa acomodara aleatoriamente los enfrentamientos entre estos países
Se solicitará al usuario escoger un ganador (el sistema asignará el resultado automáticamente con un rango máximo de 5 goles por selección)
Dependiendo los resultdos seran las estadísticas proyectadas al final de la simulacion (PG, PE, P, GF, GC, DG, PT y F)

Salida: Se desplegará en la consola los resultados
