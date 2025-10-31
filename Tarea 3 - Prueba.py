#Tarea N°3

#Khevin Flores Olivares

#Primera Parte

def inicializarTablero(d):
    """
    Devuelve un tablero d x d representado como lista de listas,
    inicializado con el símbolo '·' en todas las casillas.
    """
    if not isinstance(d, int) or d <= 0:
        raise ValueError("d debe ser un entero positivo")
    return [['·' for _ in range(d)] for _ in range(d)]

    tab = inicializarTablero(2)   # tab -> [['·', '·'], ['·', '·']]
    
def imprimirTablero(tablero):
    """
    Imprime el tablero en pantalla con separadores.
    Por ejemplo para un 2x2 muestra:
    O | X
    -----
    X | O
    """
    if not tablero:
        print("(tablero vacío)")
        return

    # Construir las líneas de texto de cada fila
    filas_texto = []
    for fila in tablero:
        filas_texto.append(' | '.join(fila))

    separador = '-' * len(filas_texto[0])
    for i, linea in enumerate(filas_texto):
        print(linea)
        if i != len(filas_texto) - 1:
            print(separador)

            gato_2p2 = [['O', 'X'],
           ['X', 'O']]
imprimirTablero(gato_2p2)
# Salida debe ser masomenos:
# O | X
# -----
# X | O

def agregarJugada(tablero, val, fila, col):
    """
    Coloca la jugada val ('O' o 'X') en tablero[fila][col].
    Retorna True si colocó correctamente; False si la casilla ya tenía
    una jugada (no permite sobreescribir).
    Lanza IndexError si fila/col fuera de rango, ValueError si val inválido.
    """
    n = len(tablero)
    if val not in ('O', 'X'):
        raise ValueError("val debe ser 'O' o 'X'")
    if not (0 <= fila < n and 0 <= col < n):
        raise IndexError("fila o columna fuera de rango")
    if tablero[fila][col] != '·':
        return False
    tablero[fila][col] = val
    return True

    t = inicializarTablero(3)
ok = agregarJugada(t, 'X', 1, 1)  # True
ok2 = agregarJugada(t, 'O', 1, 1) # False (ya ocupada)

def encontrarGanador(tablero):
    """
    Devuelve 'O' o 'X' si alguno de los jugadores tiene una fila,
    columna o diagonal completa. Devuelve None si no hay ganador.
    """
    n = len(tablero)
    if n == 0:
        return None

    # Revisar filas
    for i in range(n):
        primero = tablero[i][0]
        if primero != '·' and all(tablero[i][j] == primero for j in range(n)):
            return primero

    # Revisar columnas
    for j in range(n):
        primero = tablero[0][j]
        if primero != '·' and all(tablero[i][j] == primero for i in range(n)):
            return primero

    # Diagonal principal
    primero = tablero[0][0]
    if primero != '·' and all(tablero[i][i] == primero for i in range(n)):
        return primero

    # Diagonal secundaria
    primero = tablero[0][n-1]
    if primero != '·' and all(tablero[i][n-1-i] == primero for i in range(n)):
        return primero

    return None

    gato_2p2 = [['O', 'X'],
           ['X', 'O']]
encontrarGanador(gato_2p2)  # Devuelve 'O' (diagonal principal)


def sigueJuego(tablero):
    """
    Retorna True si el juego debe continuar:
      - No hay ganador, y
      - Existe al menos una casilla '·'
    Retorna False si terminó (hay ganador o no quedan casillas).
    """
    if encontrarGanador(tablero) is not None:
        return False

    # Si hay al menos una casilla vacía, el juego sigue
    for fila in tablero:
        if '·' in fila:
            return True

    # No hay vacías y no hay ganador => empate -> juego terminado
    return False

    gato_2p2 = [['O', 'X'],
           ['X', 'O']]
sigueJuego(gato_2p2)  # False (porque hay ganador: 'O')

#Todo junto

def inicializarTablero(d):
    if not isinstance(d, int) or d <= 0:
        raise ValueError("d debe ser un entero positivo")
    return [['·' for _ in range(d)] for _ in range(d)]

def imprimirTablero(tablero):
    if not tablero:
        print("(tablero vacío)")
        return
    filas_texto = [' | '.join(f) for f in tablero]
    separador = '-' * len(filas_texto[0])
    for i, linea in enumerate(filas_texto):
        print(linea)
        if i != len(filas_texto) - 1:
            print(separador)

def agregarJugada(tablero, val, fila, col):
    n = len(tablero)
    if val not in ('O', 'X'):
        raise ValueError("val debe ser 'O' o 'X'")
    if not (0 <= fila < n and 0 <= col < n):
        raise IndexError("fila o columna fuera de rango")
    if tablero[fila][col] != '·':
        return False
    tablero[fila][col] = val
    return True

def encontrarGanador(tablero):
    n = len(tablero)
    if n == 0:
        return None
    for i in range(n):
        primero = tablero[i][0]
        if primero != '·' and all(tablero[i][j] == primero for j in range(n)):
            return primero
    for j in range(n):
        primero = tablero[0][j]
        if primero != '·' and all(tablero[i][j] == primero for i in range(n)):
            return primero
    primero = tablero[0][0]
    if primero != '·' and all(tablero[i][i] == primero for i in range(n)):
        return primero
    primero = tablero[0][n-1]
    if primero != '·' and all(tablero[i][n-1-i] == primero for i in range(n)):
        return primero
    return None

def sigueJuego(tablero):
    if encontrarGanador(tablero) is not None:
        return False
    for fila in tablero:
        if '·' in fila:
            return True
    return False

    #Ejemplo interactivo

def inicializarTablero(d):
    return [['·' for _ in range(d)] for _ in range(d)]

def imprimirTablero(tablero):
    filas_texto = [' | '.join(f) for f in tablero]
    separador = '-' * len(filas_texto[0])
    for i, linea in enumerate(filas_texto):
        print(linea)
        if i != len(filas_texto) - 1:
            print(separador)

def agregarJugada(tablero, val, fila, col):
    n = len(tablero)
    if val not in ('O', 'X'):
        raise ValueError("val debe ser 'O' o 'X'")
    if not (0 <= fila < n and 0 <= col < n):
        raise IndexError("fila o columna fuera de rango")
    if tablero[fila][col] != '·':
        return False
    tablero[fila][col] = val
    return True

def encontrarGanador(tablero):
    n = len(tablero)
    # Filas
    for i in range(n):
        primero = tablero[i][0]
        if primero != '·' and all(tablero[i][j] == primero for j in range(n)):
            return primero
    # Columnas
    for j in range(n):
        primero = tablero[0][j]
        if primero != '·' and all(tablero[i][j] == primero for i in range(n)):
            return primero
    # Diagonal principal
    primero = tablero[0][0]
    if primero != '·' and all(tablero[i][i] == primero for i in range(n)):
        return primero
    # Diagonal secundaria
    primero = tablero[0][n-1]
    if primero != '·' and all(tablero[i][n-1-i] == primero for i in range(n)):
        return primero
    return None

def sigueJuego(tablero):
    if encontrarGanador(tablero) is not None:
        return False
    for fila in tablero:
        if '·' in fila:
            return True
    return False


# ------------------------------
# PROGRAMA PRINCIPAL
# ------------------------------
def jugarGato():
    d = int(input("Ingrese el tamaño del tablero (ej: 3 para 3x3): "))
    tablero = inicializarTablero(d)
    jugador = 'X'

    while sigueJuego(tablero):
        imprimirTablero(tablero)
        print(f"\nTurno del jugador {jugador}")

        try:
            fila = int(input(f"Ingrese la fila (0 a {d-1}): "))
            col = int(input(f"Ingrese la columna (0 a {d-1}): "))
        except ValueError:
            print("❌ Entrada inválida. Debes ingresar números.")
            continue

        if not (0 <= fila < d and 0 <= col < d):
            print("❌ Posición fuera del rango.")
            continue

        if not agregarJugada(tablero, jugador, fila, col):
            print("❌ Esa casilla ya está ocupada. Intenta otra.")
            continue

        # Cambiar de jugador
        jugador = 'O' if jugador == 'X' else 'X'

        # Si hay ganador, salir
        ganador = encontrarGanador(tablero)
        if ganador:
            imprimirTablero(tablero)
            print(f"\n🎉 ¡El jugador {ganador} ganó!")
            return

 # Si se llena el tablero

import random

def jugarGatoLoop():
    # Elegir tamaño del tablero
    d = int(input("Ingrese el tamaño del tablero (ej: 3 para 3x3): "))
    tablero = inicializarTablero(d)

    # Elegir jugador inicial al azar
    jugador = random.choice(['X', 'O'])
    print(f"\n🎲 El jugador que inicia es: {jugador}\n")

    # Loop de jugadas
    while sigueJuego(tablero):
        # Imprimir tablero actual
        imprimirTablero(tablero)
        print(f"\nTurno del jugador {jugador}")

        # Pedir coordenadas de jugada
        try:
            fila = int(input(f"Ingrese la fila (0 a {d-1}): "))
            col = int(input(f"Ingrese la columna (0 a {d-1}): "))
        except ValueError:
            print("❌ Entrada inválida, solo se permiten números.")
            continue

        # Validar coordenadas dentro del tablero
        if not (0 <= fila < d and 0 <= col < d):
            print("❌ Posición fuera del rango.")
            continue

        # Intentar agregar jugada
        if not agregarJugada(tablero, jugador, fila, col):
            print("❌ Esa casilla ya está ocupada. Intenta otra.")
            continue

        # Revisar si hay ganador
        ganador = encontrarGanador(tablero)
        if ganador:
            imprimirTablero(tablero)
            print(f"\n🎉 ¡El jugador {ganador} ganó!")
            return

        # Cambiar de jugador
        jugador = 'O' if jugador == 'X' else 'X'

    # Si se llena el tablero sin ganador
    imprimirTablero(tablero)
    print("\n🤝 ¡Empate!")

jugarGatoLoop()

#Segunda Parte

import sys
sys.argv = ['calculadora.py', '3', '2', '-']  # simula la entrada desde terminal

# Luego el resto del código funciona igual
x = float(sys.argv[1])
y = float(sys.argv[2])
op = sys.argv[3]

if op == '+':
    resultado = x + y
elif op == '-':
    resultado = x - y
elif op == '*':
    resultado = x * y
elif op == '%':
    resultado = x % y

print(f"El resultado es {x} {op} {y} = {resultado}")

# calculadoraArgparse.py

import argparse
import sys

# Simular ejecución 
sys.argv = ['calculadoraArgparse.py', '--op', '*', '-x', '3', '-y', '1.5']

parser = argparse.ArgumentParser(description="Calculadora simple")
parser.add_argument('-x', type=float, required=True, help="Primer número")
parser.add_argument('-y', type=float, required=True, help="Segundo número")
parser.add_argument('--op', type=str, required=True, choices=['+', '-', '*', '%'], help="Operación")

args = parser.parse_args()
x = args.x
y = args.y
op = args.op

if op == '+':
    resultado = x + y
elif op == '-':
    resultado = x - y
elif op == '*':
    resultado = x * y
elif op == '%':
    resultado = x % y

print(f"El resultado es {x} {op} {y} = {resultado}")

import argparse
import sys

# Simular ejecución 
sys.argv = ['convertirUnidades.py', '--in', '10', '-u', 'Pa', '--out', 'mmHg']

parser = argparse.ArgumentParser(description="Conversión de unidades")
parser.add_argument('--in', dest='valor', type=float, required=True, help="Valor a convertir")
parser.add_argument('-u', dest='unidad_in', type=str, required=True, help="Unidad de entrada")
parser.add_argument('--out', dest='unidad_out', type=str, required=True, help="Unidad de salida")

args = parser.parse_args()

# Ejemplo de conversión Pa → mmHg
if args.unidad_in == 'Pa' and args.unidad_out == 'mmHg':
    resultado = args.valor / 133.322
elif args.unidad_in == 'mmHg' and args.unidad_out == 'Pa':
    resultado = args.valor * 133.322
else:
    print("Conversión no implementada")
    exit(1)

print(f"{args.valor} {args.unidad_in} = {resultado:.2f} {args.unidad_out}")

#Probando la calculadora

import argparse
import sys

# Simular los argumentos
sys.argv = ['calculadoraArgparse.py', '--op', '+', '-x', '7', '-y', '5']

parser = argparse.ArgumentParser(description="Calculadora simple")
parser.add_argument('-x', type=float, required=True, help="Primer número")
parser.add_argument('-y', type=float, required=True, help="Segundo número")
parser.add_argument('--op', type=str, required=True, choices=['+', '-', '*', '%'], help="Operación")

args = parser.parse_args()
x = args.x
y = args.y
op = args.op

if op == '+':
    resultado = x + y
elif op == '-':
    resultado = x - y
elif op == '*':
    resultado = x * y
elif op == '%':
    resultado = x % y

print(f"El resultado es {x} {op} {y} = {resultado}")

import argparse
import sys

# Otro ejemplo

# Simular argumentos para ahora, convertir mmHg a Pa
sys.argv = ['convertirUnidades.py', '--in', '1', '-u', 'mmHg', '--out', 'Pa']

parser = argparse.ArgumentParser(description="Conversión de unidades")
parser.add_argument('--in', dest='valor', type=float, required=True, help="Valor a convertir")
parser.add_argument('-u', dest='unidad_in', type=str, required=True, help="Unidad de entrada")
parser.add_argument('--out', dest='unidad_out', type=str, required=True, help="Unidad de salida")

args = parser.parse_args()

# Conversión mmHg → Pa
if args.unidad_in == 'Pa' and args.unidad_out == 'mmHg':
    resultado = args.valor / 133.322
elif args.unidad_in == 'mmHg' and args.unidad_out == 'Pa':
    resultado = args.valor * 133.322
else:
    print("Conversión no implementada")
    exit(1)

print(f"{args.valor} {args.unidad_in} = {resultado:.2f} {args.unidad_out}")

import argparse, sys

# Simular argumentos
sys.argv = ['convertirUnidades.py', '--in', '10', '-u', 'Pa', '--out', 'mmHg']

parser = argparse.ArgumentParser(description="Conversión de unidades")
parser.add_argument('--in', dest='valor', type=float, required=True)
parser.add_argument('-u', dest='unidad_in', type=str, required=True)
parser.add_argument('--out', dest='unidad_out', type=str, required=True)

args = parser.parse_args()

# Conversión mas directa usando un diccionario
factores = {('Pa','mmHg'): 1/133.322, ('mmHg','Pa'): 133.322}

try:
    resultado = args.valor * factores[(args.unidad_in, args.unidad_out)]
    print(f"{args.valor} {args.unidad_in} = {resultado:.2f} {args.unidad_out}")
except KeyError:
    print("Conversión no implementada")
