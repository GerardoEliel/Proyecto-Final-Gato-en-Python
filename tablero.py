# Clase que maneja el tablero del gato y revisa si alguien gano
class Tablero:
    # Constructor que crea la matriz, la lista de ocupadas y deja el tablero listo
    def __init__(self):
        self.__matriz = []
        self.__ocupadas = [] 
        self.reiniciar()

    # Reinicia el tablero con los numeros del 1 al 9 y vacia la lista de ocupadas
    def reiniciar(self):
        self.__matriz = [
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"]
        ]
        self.__ocupadas = []

    # Imprime el tablero en la consola con las lineas para que se vea como gato
    def mostrar(self):
        print("")
        for fila in range(3):
            print(" ", self.__matriz[fila][0], "|", self.__matriz[fila][1], "|", self.__matriz[fila][2])
            if fila < 2:
                print(" ---+---+---")
        print("")

    # Busqueda lineal para revisar si el numero de casilla ya se uso
    def esta_ocupada(self, numero):
        for i in range(len(self.__ocupadas)):
            if self.__ocupadas[i] == numero:
                return True
        return False

    # Si la casilla esta libre busca su posicion en la matriz y coloca la X o la O
    def colocar_ficha(self, numero, simbolo):
        if self.esta_ocupada(numero):
            return False

        for fila in range(3):
            for col in range(3):
                if self.__matriz[fila][col] == numero:
                    self.__matriz[fila][col] = simbolo
                    self.__ocupadas.append(numero)
                    return True
        return False

    # Revisa si el jugador junto tres fichas iguales en linea
    def hay_ganador(self, simbolo):
        m = self.__matriz

        # Revisa las 3 filas
        for f in range(3):
            if m[f][0] == simbolo and m[f][1] == simbolo and m[f][2] == simbolo:
                return True

        # Revisa las 3 columnas
        for c in range(3):
            if m[0][c] == simbolo and m[1][c] == simbolo and m[2][c] == simbolo:
                return True

        # Revisa las 2 diagonales
        if m[0][0] == simbolo and m[1][1] == simbolo and m[2][2] == simbolo:
            return True
        if m[0][2] == simbolo and m[1][1] == simbolo and m[2][0] == simbolo:
            return True
        return False

    # Si ya se ocuparon las 9 casillas regresa True para marcar empate
    def esta_lleno(self):
        if len(self.__ocupadas) == 9:
            return True
        return False