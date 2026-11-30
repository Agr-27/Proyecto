# Proyecto Clasificación Mundial de Futbol

Simula un torneo de eliminación directa de 16 selecciones, donde tu eliges al ganador de cada partido y se generan los marcadores y se guarda el historial de los torneos en un archivo de texto.

Muestra las 16 selecciones y permite cambiar sus nombres desde el menu. Pide la duracion de cada partido y juega fase por fase, pidiendo elegir entre el equipo 1 o 2 y generando goles aleatorios. Al terminar cada fase muestra los clasificados y el total de minutos, al final muestra el historial, al campeon y lo guarda en un archivo de texto donde puedes ver las simulaciones guardadas.

Para usarlo, abre el programa y córrelo desde tu editor o consola. En el menú principal elige 1 para cambiar selecciones, 2 para simular el mundial, 3 para ver simulaciones guardadas o 4 para salir. Durante la simulación se ingresa los minutos, 1 o 2 para el ganador, presionando Enter para avanzar. Ingresa solo números enteros cuando se pidan, el archivo donde se guardan los datos se crea solo al guardar la primera simulación y las siguientes se van agregando.

Usa random (random.randint()) para generar los goles del ganador y del perdedor en cada partido, y os (os.path.exists()) para comprobar si ya existe el archivo de simulaciones antes de leerlo y evitar errores si aun no hay nada guardado al igual que (os.path.abspath() que convierte la ruta del programa, (_file_) obtiene la ruta de donde esta el programa, (os.path.dirname() que quita el nombre del .py de la ruta para que busque en la carpeta donde se encuentra todo y el (os.path.join)() que une la ruta y el nombre del archivo para que quede completa

## Algoritmo
Estado Inicial: 16 selecciones e historial vacio

  repetir mientras opcion != 4:
  
    mostrar menu y leer opcion
    
    si opcion == 1:
      mostrar selecciones y permitir cambiar nombres
      
    si opcion == 2:
      pedir duracion de los partidos por fase
      jugar octavos, cuartos, semifinales y final eligiendo ganador y generando goles
      mostrar historial, campeon y guardar simulacion
      
    si opcion == 3:
      mostrar simulaciones guardadas si existen
      
    si opcion == 4:
      despedirse y salir
Estado Final: simulacion terminada
