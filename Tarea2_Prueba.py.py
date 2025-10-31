# Tarea N°2

#Parte 1

# Khevin Flores Olivares

# Lista de impares del 1 al 7000
impares = [n for n in range(1, 7001, 2)] # Es como decir, el range(a, b) incluye 'a' pero se detiene justo antes de 'b'*
print(impares)

# Lista de tuplas: (n, n^2) para n entre 1 y 100
cuadrados = [(n, n**2) for n in range(1, 101)]  # *Ejemplo: range(1, 101) genera [1, 2, 3, ..., 100], NO incluira el 101.
print(cuadrados)

# Lista de tuplas: (n, "Este numero es n")
tuplas_str = [(n, f"Este numero es {n}") for n in range(1, 101)]
print(tuplas_str)

# Parte 2

# Lista de número de pájaros por sitio observados
n_birds = [28, 32, 1, 0, 10, 22, 30, 19, 145, 27, 36,
25, 9, 38, 21, 12, 122, 87, 36, 3, 0, 5, 55,
62, 98, 32, 900, 33, 14, 39, 56, 81, 29, 38,
1, 0, 143, 37, 98, 77, 92, 83, 34, 98, 40,
45, 51, 17, 22, 37, 48, 38, 91, 73, 54, 46,
102, 273, 600, 10, 11]

# Función usando ciclo for para contar sitios
def contar_sitios(lista):
    contador = 0                      # Empezamos a contar desde 0
    for n in lista:                   # Recorremos cada elemento de la lista
        contador += 1                # Por cada elemento, sumamos 1 al contador
    return contador                  # Return nos devuelve el total de sitios

# Probamos la función
total_sitios = contar_sitios(n_birds)
print("Total de sitios (usando for):", total_sitios)         # Mostramos el resultado

# Validación usando len()
print("Total de sitios (usando len()):", len(n_birds))      # A ver si es cierto, comparación con len()

# Función para obtener la cantidad de pájaros en el último sitio
def ultimo_sitio(lista):
    
    # Accedemos al último elemento usando un ciclo for
    for i, valor in enumerate(lista):           # Recorremos la lista con índice
        if i == len(lista) - 1:                 # Cuando llegamos al último índice
            return valor                       # Devuelve el valor de ese sitio

# Probamos la función
ultimo = ultimo_sitio(n_birds)
print("Pájaros en el último sitio (usando for):", ultimo)

# Validación usando índice -1
print("Pájaros en el último sitio (usando -1):", n_birds[-1])

# Función para obtener el mayor número de pájaros
def mayor_numero(lista):
    mayor = lista[0]               # Asumimos que el primer valor es el mayor
    for n in lista:                # Recorremos otra vez toda la lista
        if n > mayor:              # Si hay un valor mayor
            mayor = n              # Actualizamos la variable mayor
    return mayor                   # Devolvemos el valor máximo

# Probamos la función
max_pajaros = mayor_numero(n_birds)
print("Mayor número de pájaros (usando for):", max_pajaros)

# Validación usando max()
print("Mayor número de pájaros (usando max()):", max(n_birds))

# Función para obtener el índice del sitio con menor número de pájaros
def sitio_minimo(lista):
    menor_valor = lista[0]                     # Asumimos que el primer valor es el menor
    indice_menor = 0                            # Guardamos el índice del menor valor
    for i in range(len(lista)):                # Recorremos los índices de la lista
        if lista[i] < menor_valor:              # Si encontramos un valor más pequeño
            menor_valor = lista[i]             # Actualizamos el menor valor
            indice_menor = i                   # Actualizamos el índice del menor valor
    return indice_menor                      # Devolvemos el índice del sitio con menos pájaros

# Probamos la función
indice_min = sitio_minimo(n_birds)
print("Índice del sitio con menos pájaros (usando for):", indice_min)
print("Cantidad de pájaros en ese sitio:", n_birds[indice_min])

# Validación usando min() e index()
print("Índice usando min() e index():", n_birds.index(min(n_birds)))
print("Cantidad usando min():", min(n_birds))

# Función para calcular el promedio de pájaros
def promedio_pajaros(lista):
    total = 0                                      # Iniciamos la suma en 0
    for n in lista:                               # De nuevo, recorremos cada número en la lista
        total + = n                                # Sumamos cada número a total
    promedio = total / len(lista)                 # Dividimos por la cantidad de elementos
    return promedio                              # Devolvemos el promedio

# Probamos la función
promedio = promedio_pajaros(n_birds)
print("Promedio de pájaros (usando for):", promedio)

# Validación usando sum() y len()
print("Promedio de pájaros (usando sum() y len()):", sum(n_birds)/len(n_birds))

# Filtrar la lista eliminando valores mayores a 400
n_birds_filtrada = [n for n in n_birds if n <= 400]
print("Lista filtrada:", n_birds_filtrada     # Lista filtrada, sin valores mayores a 400

      # Total de sitios
print("Total de sitios (lista filtrada):", contar_sitios(n_birds_filtrada))

# Último sitio
print("Pájaros en el último sitio (lista filtrada):", ultimo_sitio(n_birds_filtrada))

# Mayor número de pájaros
print("Mayor número de pájaros (lista filtrada):", mayor_numero(n_birds_filtrada))

# Sitio con el número mínimo
indice_min_filtrada = sitio_minimo(n_birds_filtrada)
print("Índice del sitio con menos pájaros (lista filtrada):", indice_min_filtrada)
print("Cantidad de pájaros en ese sitio (lista filtrada):", n_birds_filtrada[indice_min_filtrada])

# Promedio
print("Promedio de pájaros (filtrada):", promedio_pajaros(n_birds_filtrada))

# Parte 3

# Lista de aminoácidos en orden
aminoacidos = "ARNDCQEGHILKMFPSTWYV"

# Texto completo de BLOSUM62 
BLOSUM62_TXT = """
A R N D C Q E G H I L K M F P S T W Y V
A 4 -1 -2 -2 0 -1 -1 0 -2 -1 -1 -1 -1 -2 -1 1 0 -3 -2 0
R -1 5 0 -2 -3 1 0 -2 0 -3 -2 2 -1 -3 -2 -1 -1 -3 -2 -3
N -2 0 6 1 -3 0 0 0 1 -3 -3 0 -2 -3 -2 1 0 -4 -2 -3
D -2 -2 1 6 -3 0 2 -1 -1 -3 -4 -1 -3 -3 -1 0 -1 -4 -3 -3
C 0 -3 -3 -3 9 -3 -4 -3 -3 -1 -1 -3 -1 -2 -3 -1 -1 -2 -2 -1
Q -1 1 0 0 -3 5 2 -2 0 -3 -2 1 0 -3 -1 0 -1 -2 -1 -2
E -1 0 0 2 -4 2 5 -2 0 -3 -3 1 -2 -3 -1 0 -1 -3 -2 -2
G 0 -2 0 -1 -3 -2 -2 6 -2 -4 -4 -2 -3 -3 -2 0 -2 -2 -3 -3
H -2 0 1 -1 -3 0 0 -2 8 -3 -3 -1 -2 -1 -2 -1 -2 -2 2 -3
I -1 -3 -3 -3 -1 -3 -3 -4 -3 4 2 -3 1 0 -3 -2 -1 -3 -1 3
L -1 -2 -3 -4 -1 -2 -3 -4 -3 2 4 -2 2 0 -3 -2 -1 -2 -1 1
K -1 2 0 -1 -3 1 1 -2 -1 -3 -2 5 -1 -3 -1 0 -1 -3 -2 -2
M -1 -1 -2 -3 -1 0 -2 -3 -2 1 2 -1 5 0 -2 -1 -1 -1 -1 1
F -2 -3 -3 -3 -2 -3 -3 -3 -1 0 0 -3 0 6 -4 -2 -2 1 3 -1
P -1 -2 -2 -1 -3 -1 -1 -2 -2 -3 -3 -1 -2 -4 7 -1 -1 -4 -3 -2
S 1 -1 1 0 -1 0 0 0 -1 -2 -2 0 -1 -2 -1 4 1 -3 -2 -2
T 0 -1 0 -1 -1 -1 -1 -2 -2 -1 -1 -1 -1 -2 -1 1 5 -2 -2 0
W -3 -3 -4 -4 -2 -2 -3 -2 -2 -3 -2 -3 -1 1 -4 -3 -2 11 2 -3
Y -2 -2 -2 -3 -2 -1 -2 -3 2 -1 -1 -2 -1 3 -3 -2 -2 2 7 -1
V 0 -3 -3 -3 -1 -2 -2 -3 -3 3 1 -2 1 -1 -2 -2 0 -3 -1 4
"""
# Crear diccionario anidado para acceder como blosum62['A']['R']
blosum62 = {}
lineas = BLOSUM62_TXT.strip().split("\n")

# Primera línea es cabecera (letras)
cabecera = lineas[0].split()

for i, fila_linea in enumerate(lineas[1:]):
    partes = fila_linea.split()
    fila = partes[0]
    valores = list(map(int, partes[1:]))
    blosum62[fila] = {cabecera[j]: valores[j] for j in range(len(valores))}

# Probemos el diccionario
print("Puntaje BLOSUM62 A vs R:", blosum62['A']['R'])

# Este código convierte el texto de la matriz BLOSUM62 en un diccionario anidado.
# Ahora podemos obtener el puntaje de cualquier par de aminoácidos usando: blosum62[amino1][amino2]
# Por ejemplo, blosum62['A']['R'] devuelve -1.

gap = -5
n = len(seq1) + 1
m = len(seq2) + 1

# Crear matriz de ceros
matriz = [[0]*m for _ in range(n)]

# Inicializar la primera fila y columna con penalización acumulada por gaps
for i in range(1, n):
    matriz[i][0] = i * gap
for j in range(1, m):
    matriz[0][j] = j * gap

# Probamos solo las primeras 10 filas y columnas para no saturar
for fila in matriz[:10]:
    print(fila[:10])

# Iniciamos la matriz de puntuación con tamaño (len(seq1)+1)x(len(seq2)+1)
# La primera fila y columna representan alineamientos con gaps acumulados.
# Cada celda [i][j] se llenará luego con el puntaje máximo considerando:
#   - Diagonal (match/mismatch según BLOSUM62)
#   - Arriba (gap en seq2)
#   - Izquierda (gap en seq1)

# Suponiendo que ya tenemos:
# seq1, seq2: nuestras secuencias
# gap = -5
# matriz: ya inicializada con la primera fila y columna llenas
# blosum62: diccionario con la matriz de sustitución

# Llenar la matriz con los puntajes
for i in range(1, len(seq1)+1):
    for j in range(1, len(seq2)+1): 
        diag = matriz[i-1][j-1] + blosum62[seq1[i-1]][seq2[j-1]]   # Puntaje si venimos de la diagonal
        arriba = matriz[i-1][j] + gap                            # Puntaje si venimos desde arriba (gap en secuencia horizontal)
        izquierda = matriz[i][j-1] + gap                         # Puntaje si venimos desde la izquierda (gap en secuencia vertical)
        matriz[i][j] = max(diag, arriba, izquierda)             # Elegimos el máximo

        # Iniciamos las secuencias alineadas
alineado1 = ""
alineado2 = ""
i, j = len(seq1), len(seq2)

while i > 0 and j > 0:
    puntaje = matriz[i][j]
    diag = matriz[i-1][j-1] + blosum62[seq1[i-1]][seq2[j-1]]
    up = matriz[i-1][j] + gap
    left = matriz[i][j-1] + gap
    
    if puntaje == diag:
        alineado1 = seq1[i-1] + alineado1
        alineado2 = seq2[j-1] + alineado2
        i -= 1
        j -= 1
    elif puntaje == up:
        alineado1 = seq1[i-1] + alineado1
        alineado2 = "-" + alineado2
        i -= 1
    else:
        alineado1 = "-" + alineado1
        alineado2 = seq2[j-1] + alineado2
        j -= 1

# Si quedan letras al inicio de alguna secuencia
while i > 0:
    alineado1 = seq1[i-1] + alineado1
    alineado2 = "-" + alineado2
    i -= 1

while j > 0:
    alineado1 = "-" + alineado1
    alineado2 = seq2[j-1] + alineado2
    j -= 1

# Imprimir resultado
print("Secuencia alineada 1:", alineado1)
print("Secuencia alineada 2:", alineado2)
print("Puntaje total del alineamiento:", matriz[len(seq1)][len(seq2)])

# Tamaño de línea para que se vea mejor
line_length = 60

print(f"Puntaje total del alineamiento: {puntaje_total}\n")

# Recorremos ambas secuencias alineadas de manera legible
for start in range(0, len(alineado1), line_length):
    end = start + line_length
    print(alineado1[start:end])
    print(alineado2[start:end])
    print()  # Línea en blanco para separar bloques

# Se imprime el alineamiento en bloques legibles de 60 aminoácidos por línea
# Esto permite visualizar mejor las secuencias alineadas y su correspondencia
# Puntaje total del alineamiento ya calculado arriba

# conlusiones:
# El alineamiento muestra qué regiones de la hemoglobina humana y del dominio globina bacteriano
# están conservadas y cuáles difieren. Los segmentos coincidentes indican partes importantes
# para la función de la proteína, mientras que los gaps reflejan variaciones evolutivas.
# Este análisis ayuda a identificar regiones críticas y entender similitudes funcionales entre especies.

