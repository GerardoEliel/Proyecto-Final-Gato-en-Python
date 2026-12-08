# Limpia el texto quitando espacios al inicio y final, lo pasa a mayusculas y quita acentos
def limpiar_texto(texto):
    texto = texto.strip()
    texto = texto.upper()
    texto = texto.replace("Á", "A")
    texto = texto.replace("É", "E")
    texto = texto.replace("Í", "I")
    texto = texto.replace("Ó", "O")
    texto = texto.replace("Ú", "U")
    texto = texto.replace("Ü", "U")
    return texto

# Revisa que el nombre mida entre 2 y 15 caracteres y solo tenga letras o espacios
def nombre_valido(texto):
    if len(texto) < 2 or len(texto) > 15:
        return False
    for letra in texto:
        if not letra.isalpha() and letra != " ":
            return False
    return True

# Busqueda lineal para encontrar un jugador por nombre y regresar su posicion o -1 si no existe
def buscar_jugador(jugadores, nombre):
    buscado = limpiar_texto(nombre)

    for i in range(len(jugadores)):
        if jugadores[i].get_nombre() == buscado:
            return i

    return -1

# Crea una copia de la lista para poder ordenarla sin modificar la lista original
def copiar_lista(jugadores):
    copia = []
    for i in range(len(jugadores)):
        copia.append(jugadores[i])
    return copia

# Ordenamiento burbuja que acomoda a los jugadores de mayor a menor segun sus puntos
def ordenar_burbuja(jugadores):
    lista = copiar_lista(jugadores)
    n = len(lista)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            # Si el de la izquierda tiene menos puntos los intercambia usando aux
            if lista[j].get_puntos() < lista[j + 1].get_puntos():
                aux = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = aux
    return lista

# Ordenamiento por seleccion directa de mayor a menor puntaje
def ordenar_seleccion(jugadores):
    lista = copiar_lista(jugadores)
    n = len(lista)

    for i in range(n - 1):
        # Busca cual jugador tiene mas puntos en lo que falta de la lista
        mayor = i
        for j in range(i + 1, n):
            if lista[j].get_puntos() > lista[mayor].get_puntos():
                mayor = j

        # Pone al jugador con mas puntos en la posicion i
        aux = lista[i]
        lista[i] = lista[mayor]
        lista[mayor] = aux

    return lista

# Ordenamiento por insercion directa de mayor a menor puntaje
def ordenar_insercion(jugadores):
    lista = copiar_lista(jugadores)
    n = len(lista)
    for i in range(1, n):
        actual = lista[i]
        pos = i
        # Recorre a la derecha los jugadores con menos puntos para hacer espacio
        while pos > 0 and lista[pos - 1].get_puntos() < actual.get_puntos():
            lista[pos] = lista[pos - 1]
            pos = pos - 1
        # Coloca al jugador en el lugar que le toca
        lista[pos] = actual
    return lista