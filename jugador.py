# Clase que guarda los datos y puntos de cada jugador
class Jugador:
    # Constructor con los atributos privados del jugador
    def __init__(self, nombre, simbolo):
        self.__nombre = nombre
        self.__simbolo = simbolo
        self.__ganadas = 0
        self.__empatadas = 0
        self.__perdidas = 0
        self.__puntos = 0

    # Metodos get para consultar el nombre y el simbolo
    def get_nombre(self):
        return self.__nombre

    def get_simbolo(self):
        return self.__simbolo

    # Cambia el simbolo del jugador cuando vuelve a jugar otra partida
    def set_simbolo(self, nuevo_simbolo):
        self.__simbolo = nuevo_simbolo

    # Metodos get para consultar las estadisticas y puntos
    def get_ganadas(self):
        return self.__ganadas

    def get_empatadas(self):
        return self.__empatadas

    def get_perdidas(self):
        return self.__perdidas

    def get_puntos(self):
        return self.__puntos

    # Suma una partida ganada y 3 puntos
    def sumar_victoria(self):
        self.__ganadas = self.__ganadas + 1
        self.__puntos = self.__puntos + 3

    # Suma un empate y 1 punto
    def sumar_empate(self):
        self.__empatadas = self.__empatadas + 1
        self.__puntos = self.__puntos + 1

    # Suma una derrota sin agregar puntos
    def sumar_derrota(self):
        self.__perdidas = self.__perdidas + 1