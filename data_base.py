import csv


# Lee hasta 2000 registros y separa el encabezado.
def leer_archivo_csv():
    matriz = []
    with open('smart_mobility_dataset.csv', 'r', encoding='utf-8-sig') as archivo:  #REVISAR QUE ES ENCODING
        lector = csv.reader(archivo)
        encabezado = next(lector)   #Revisar (next)
        for fila in lector:
            if len(matriz) < 2000:
                matriz.append(fila)
    return encabezado, matriz #Se entregan los datos en formato string

# Transforma los datos numericos a integer
def convertir_matriz(m):
    DIAS = ['Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado', 'Domingo']
    for fila in m:
        fila[3] = int(fila[3])
        fila[8] = int(fila[8])
        fila[10] = int(fila[10])
        hora = int(fila[0][11:13])
        fecha = int(fila[0][8:10])
        # El 1 de marzo de 2024 fue viernes (indice 4).
        dia = DIAS[(fecha - 1 + 4) % 7]
        fila.append(hora)
        fila.append(dia)
    return m


    

    
    






