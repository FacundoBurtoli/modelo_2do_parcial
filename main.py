from funciones import * 

def main():

    estadisticas = {
        "A": 0,
        "E": 0,
        "I": 0,
        "O": 0,
        "U": 0
    }

    # 5
    lista_matrices = convertir_archivo_en_matrices()
    contador_matrices = 0
    contador_vocales = 0
    for matriz in lista_matrices:
        mostrar_matriz(matriz)
        matriz_vocales_generada = filtrar_vocales_matriz(matriz)
        mostrar_matriz(matriz_vocales_generada)
        actualizar_estadisticas(matriz_vocales_generada, estadisticas)
        contador_matrices += 1

    for vocal in estadisticas:
        contador_vocales += estadisticas[vocal]
    
    print("Matrices procesadas:", contador_matrices)
    print("Total de vocales encontradas:", contador_vocales)

    for vocal in estadisticas:
        print(vocal, ":", estadisticas[vocal])

if __name__ == "__main__":
    main()