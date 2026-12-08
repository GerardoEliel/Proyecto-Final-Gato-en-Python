# Importamos os para limpiar la pantalla y los demás archivos del proyecto
import os
from jugador import Jugador
from tablero import Tablero
import algoritmos

# Clase principal que controla el menu, las partidas y la lista de jugadores
class Juego:
    # El Constructor crea el tablero y la lista vacía donde se guardan los jugadores
    def __init__(self):
        self.__tablero = Tablero()
        self.__jugadores = []  

    # Limpia la consola se usa cls en Windows y clear en Mac o Linux
    def limpiar_pantalla(self):
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")

    # Pide el nombre y repite hasta que sea válido
    def pedir_nombre(self, numero):
        while True:
            entrada = input("Nombre del Jugador " + str(numero) + ": ")
            nombre = algoritmos.limpiar_texto(entrada)
            if algoritmos.nombre_valido(nombre):
                break
            print("Error: usa solo letras y espacios (2 a 15 caracteres).")
        return nombre

    # Busca si el jugador ya esta registrado si es asi reutiliza sus datos y si no lo crea
    def obtener_jugador(self, nombre, simbolo):
        indice = algoritmos.buscar_jugador(self.__jugadores, nombre)
        if indice != -1:
            self.__jugadores[indice].set_simbolo(simbolo)
            return self.__jugadores[indice]
        nuevo = Jugador(nombre, simbolo)
        self.__jugadores.append(nuevo)
        return nuevo

    # Controla todo el flujo de una partida 1 vs 1
    def jugar_partida(self):
        self.limpiar_pantalla()
        print("=== NUEVA PARTIDA (1 VS 1) ===")

        nombre_1 = self.pedir_nombre(1)
        # Valida que el jugador 2 no ponga el mismo nombre que el 1
        while True:
            nombre_2 = self.pedir_nombre(2)
            if nombre_2 != nombre_1:
                break
            print("Error: los jugadores no pueden tener el mismo nombre.")

        # Se asigna X al jugador 1 y O al jugador 2
        j1 = self.obtener_jugador(nombre_1, "X")
        j2 = self.obtener_jugador(nombre_2, "O")

        # Reinicia el tablero para tener el tablero limpio y define quién tira primero
        self.__tablero.reiniciar()
        actual = j1
        rival = j2
        terminado = False

        while not terminado:
            self.limpiar_pantalla()
            print("===", j1.get_nombre(), "(X) vs", j2.get_nombre(), "(O) ===")
            self.__tablero.mostrar()
            print("Turno de:", actual.get_nombre(), "-", actual.get_simbolo())

            # Simulación de do-while para pedir una casilla válida y que esté libre
            while True:
                casilla = input("Elige una casilla (1-9): ").strip()
                if casilla in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                    if self.__tablero.colocar_ficha(casilla, actual.get_simbolo()):
                        break
                    else:
                        print("Error: esa casilla ya está ocupada.")
                else:
                    print("Error: escribe un número del 1 al 9.")

            # Revisa si alguien ganó, si hubo empate o si sigue el otro turno
            if self.__tablero.hay_ganador(actual.get_simbolo()):
                self.limpiar_pantalla()
                self.__tablero.mostrar()
                print("Ganador:", actual.get_nombre(), "(+3 puntos)")
                print("Perdedor:", rival.get_nombre(), "(+0 puntos)")
                actual.sumar_victoria()
                rival.sumar_derrota()
                terminado = True

            elif self.__tablero.esta_lleno():
                self.limpiar_pantalla()
                self.__tablero.mostrar()
                print("Empate entre", j1.get_nombre(), "y", j2.get_nombre(), "(+1 punto c/u)")
                j1.sumar_empate()
                j2.sumar_empate()
                terminado = True

            else:
                # Cambia de turno usando una variable auxiliar
                aux = actual
                actual = rival
                rival = aux

        input("\nPresiona Enter para volver al menú...")

    # Muestra la tabla de posiciones ordenada con el algoritmo que elija el usuario
    def ver_posiciones(self):
        self.limpiar_pantalla()
        print("=== TABLA DE POSICIONES ===")

        if len(self.__jugadores) == 0:
            print("Aún no hay jugadores registrados.")
            input("\nPresiona Enter para volver...")
            return

        print("1. Ordenar con Burbuja (Intercambio directo)")
        print("2. Ordenar con Selección directa")
        print("3. Ordenar con Inserción directa")

        # Simulación de do-while para elegir el algoritmo
        while True:
            opcion = input("Elige una opción (1-3): ").strip()
            if opcion == "1" or opcion == "2" or opcion == "3":
                break
            print("Error: elige 1, 2 o 3.")

        # Manda llamar al ordenamiento elegido
        if opcion == "1":
            ordenada = algoritmos.ordenar_burbuja(self.__jugadores)
        elif opcion == "2":
            ordenada = algoritmos.ordenar_seleccion(self.__jugadores)
        else:
            ordenada = algoritmos.ordenar_insercion(self.__jugadores)

        # Imprime los datos de cada jugador en orden de mayor a menor puntaje
        print("\nPOS | JUGADOR | GAN | EMP | PER | PUNTOS")
        print("----------------------------------------")
        for i in range(len(ordenada)):
            j = ordenada[i]
            print(
                i + 1, "|",
                j.get_nombre(), "|",
                j.get_ganadas(), "|",
                j.get_empatadas(), "|",
                j.get_perdidas(), "|",
                j.get_puntos()
            )

        input("\nPresiona Enter para volver al menú...")

    # Busca un jugador en la lista usando búsqueda lineal
    def buscar_por_nombre(self):
        self.limpiar_pantalla()
        print("=== BUSCAR JUGADOR ===")
        if len(self.__jugadores) == 0:
            print("No hay jugadores registrados.")
            input("\nPresiona Enter para volver...")
            return

        nombre = input("Nombre a buscar: ")
        indice = algoritmos.buscar_jugador(self.__jugadores, nombre)

        # Si regresa -1 es porque el nombre no existe en la lista
        if indice == -1:
            print("\nJugador no encontrado.")
        else:
            j = self.__jugadores[indice]
            print("\nNombre:", j.get_nombre())
            print("Ganadas:", j.get_ganadas())
            print("Empatadas:", j.get_empatadas())
            print("Perdidas:", j.get_perdidas())
            print("Puntos:", j.get_puntos())

        input("\nPresiona Enter para volver al menú...")

    # Menú principal del programa, se mantiene activo hasta que el usuario elija Salir
    def iniciar(self):
        activo = True

        while activo:
            self.limpiar_pantalla()
            print("==========================")
            print("      JUEGO DEL GATO      ")
            print("==========================")
            print("1. Jugar partida (1 vs 1)")
            print("2. Ver tabla de posiciones")
            print("3. Buscar jugador")
            print("4. Salir")
            print("==========================")

            opcion = input("Elige una opción (1-4): ").strip()

            if opcion == "1":
                self.jugar_partida()
            elif opcion == "2":
                self.ver_posiciones()
            elif opcion == "3":
                self.buscar_por_nombre()
            elif opcion == "4":
                print("\n¡Gracias por jugar!")
                activo = False
            else:
                print("\nOpción no válida.")
                input("Presiona Enter para intentar de nuevo...")