# 1 Crear una función que permita leer el archivo línea por línea y convertir cada línea en
# una matriz de 3 filas por 3 columnas, respetando el orden de los caracteres.
# La función deberá devolver la matriz correspondiente a la línea leída.
def string_a_matriz(linea):
    """
    Convierte una cadena de 9 caracteres en una matriz de 3x3.
    args:
        linea(str): La línea de texto a convertir.
    returns:
        list: Una matriz de 3 filas y 3 columnas con los caracteres de la línea.
    """
    linea = linea.strip()
    matriz = []
    fila_actual = []
    contador = 0
    
    for caracter in linea:
        fila_actual.append(caracter)
        contador += 1
        
        if contador == 3:
            matriz.append(fila_actual)
            fila_actual = [] 
            contador = 0     
            
    return matriz

def convertir_archivo_en_matrices():
    """
    Lee el archivo datos.txt línea por línea y convierte cada línea en una matriz de 3x3.
    args:
        No recibe parámetros.
    returns:
        list: Una lista de matrices de 3x3.
    """
    lista_de_matrices = []
    
    with open("datos.txt", "r") as archivo:
        for linea in archivo:
            if linea.strip() != "":
                nueva_matriz = string_a_matriz(linea)
                lista_de_matrices.append(nueva_matriz)
                
    return lista_de_matrices

# 2 Crear una función que reciba una matriz por parámetro y la muestre por pantalla con formato matricial.
def mostrar_matriz(matriz):
    """
    Muestra una matriz por pantalla con formato matricial.
    args:
        matriz(list): La matriz a mostrar.
    returns:
        None: No devuelve ningún valor.
    """
    cantidad_filas = len(matriz)
    
    for i in range(cantidad_filas):
        cantidad_columnas = len(matriz[i])
        
        for j in range(cantidad_columnas):
            print(matriz[i][j], end=" ")
            
        print()

# 3 Crear una función que reciba una matriz de 3x3 y genere una nueva matriz de 3x3
#  que contenga únicamente las vocales encontradas en la matriz original
def convertir_a_mayuscula(caracter):
    """
    Convierte un carácter minúsculo a mayúscula usando código ASCII.
    args:
        caracter(str): El carácter a convertir.
    returns:
        str: El carácter en mayúscula, o el mismo carácter si ya lo era.
    """
    nuevo_caracter = caracter
    if ord(caracter) >= 97 and ord(caracter) <= 122:
        codigo_mayuscula = ord(caracter) - 32
        nuevo_caracter = chr(codigo_mayuscula)
        
    return nuevo_caracter

def verificar_vocal(letra):
    """
    Verifica si un carácter es una vocal.
    args:
        letra(str): El carácter a verificar.
    returns:
        bool: True si es vocal, False si no lo es.
    """
    bandera = False
    letra_may = convertir_a_mayuscula(letra)
    lista_vocales = ['A', 'E', 'I', 'O', 'U']

    for i in range(len(lista_vocales)):
        if lista_vocales[i] == letra_may:
            bandera = True 
            break 

    return bandera 

def extraer_vocales(matriz):
    """
    Recorre una matriz y extrae las vocales encontradas.
    args:
        matriz(list): La matriz de 3x3 a recorrer.
    returns:
        list: Una lista con las vocales encontradas en orden de aparición.
    """
    vocales = []
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if verificar_vocal(matriz[i][j]):
                vocales.append(convertir_a_mayuscula(matriz[i][j]))

    return vocales

def construir_matriz_vocales(vocales):
    """
    Construye una matriz de 3x3 con las vocales recibidas, rellenando con * si faltan.
    args:
        vocales(list): La lista de vocales a insertar en la matriz.
    returns:
        list: Una nueva matriz de 3x3 con las vocales y * en las posiciones restantes.
    """
    nueva_matriz = []
    indice = 0

    for i in range(3):
        fila = []
        for j in range(3):
            if indice < len(vocales):
                fila.append(vocales[indice])
                indice += 1
            else:
                fila.append("*")
        nueva_matriz.append(fila)

    return nueva_matriz

def filtrar_vocales_matriz(matriz):
    """
    Coordina la extracción y construcción de la matriz de vocales.
    args:
        matriz(list): La matriz original de 3x3.
    returns:
        list: Una nueva matriz de 3x3 con las vocales encontradas y * en las posiciones restantes.
    """
    vocales = extraer_vocales(matriz)
    matriz_filtrada = construir_matriz_vocales(vocales)
    return matriz_filtrada
# 4 

def actualizar_estadisticas(matriz_vocales, diccionario_stats):
    """
    Recorre la matriz de vocales y actualiza el contador de cada vocal en el diccionario.
    args:
        matriz_vocales(list): La matriz de 3x3 con vocales y *.
        diccionario_stats(dict): El diccionario con los contadores de cada vocal.
    returns:
        None: No devuelve ningún valor, modifica el diccionario recibido.
    """
    cantidad_filas = len(matriz_vocales)
    
    for i in range(cantidad_filas):
        cantidad_columnas = len(matriz_vocales[i])
        for j in range(cantidad_columnas):
            vocal_may = convertir_a_mayuscula(matriz_vocales[i][j])

            if verificar_vocal(vocal_may):
                diccionario_stats[vocal_may] = diccionario_stats[vocal_may] + 1
