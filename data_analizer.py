import matplotlib.pyplot as plt

# Calcula el promedio de una columna para cada grupo.
def promedios(m, columna_grupo, grupos, columna_valor):
    resultados = []
    for grupo in grupos:
        suma = 0
        cantidad = 0
        for fila in m:
            if fila[columna_grupo] == grupo:
                suma += fila[columna_valor]
                cantidad += 1
        if cantidad > 0:
            resultados.append(suma / cantidad)
        else:
            resultados.append(-1)
    return resultados

# Consulta el promedio de vehiculos de una hora.
def peak_hour(m):
    hora = int(input('Hora (0 a 23): '))
    while hora < 0 or hora > 23:
        print('Hora invalida')
        hora = int(input('Hora (0 a 23): '))
    valores = promedios(m, 15, [hora], 3)
    if valores[0] == -1:
        print('No hay datos para esta hora')
    else:
        print(f'A las {hora}:00 hay {valores[0]:.2f} vehiculos por registro en promedio.')
        
# Muestra el promedio diario y el dia con mayor trafico.
def daily_traffic_volume(m):
    DIAS = ['Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado', 'Domingo']
    print("Lunes, Martes, Miercoles, Jueves, Viernes, Sabado, Domingo")
    dia = input('Dia de la semana: ').strip().capitalize()
    while dia not in DIAS:
        print('Dia invalido')
        dia = input('Dia de la semana: ').strip().capitalize()
    valores = promedios(m, 16, DIAS, 3)
    i = DIAS.index(dia)
    if valores[i] == -1:
        print('No hay datos para ese dia')
    else:
        print(f'{dia}: {valores[i]:.2f} vehiculos por registro.')
    mayor = max(valores)
    if mayor >= 0:
        print(f'Dia con mayor trafico: {DIAS[valores.index(mayor)]}, {mayor:.2f}')
        
# Cuenta registros con accidente y calcula su porcentaje por clima.
def datos_accidentes(m):
    CLIMAS = ['Clear', 'Rain', 'Snow', 'Fog']
    resultados = []
    for clima in CLIMAS:
        total = 0
        accidentes = 0
        for fila in m:
            if fila[7] == clima:
                total += 1
                accidentes += fila[8]
        porcentaje = 0
        if total > 0:
            porcentaje = accidentes / total * 100
        resultados.append([clima, accidentes, total, porcentaje])
    return resultados

# Compara los accidentes de todas las condiciones climaticas.
def accident_weather(m):
    CLIMAS = ['Clear', 'Rain', 'Snow', 'Fog']
    clima = input('Clima (Clear, Rain, Snow, Fog): ').strip().capitalize()
    if clima not in CLIMAS:
        print('Clima invalido')
    else:
        for fila in datos_accidentes(m):
            if fila[0] == clima:
                print('Clima seleccionado:')
            print(f'{fila[0]}: {fila[1]} de {fila[2]} registros ({fila[3]:.2f}%)')

#muestra la demanda de transporte por dia y hora.
def ride_demand(m):
    DIAS = ['Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado', 'Domingo']
    print("Lunes, Martes, Miercoles, Jueves, Viernes, Sabado, Domingo")
    
    dia = input('Dia de la semana: ').strip().capitalize()
    if dia not in DIAS:
        print('Dia invalido')
    else:
        datos = []
        for fila in m:
            if fila[16] == dia:
                datos.append(fila)
        valores = promedios(datos, 15, range(24), 10)
        mayor = max(valores)
        if mayor == -1:
            print('No hay datos para ese dia')
        else:
            print(f'{dia}: Mayor demanda a las {valores.index(mayor)}:00, promedio {mayor:.2f}')


# Genera dos graficas de los promedios de trafico.
def graficas(m):
    DIAS = ['Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado', 'Domingo']
    horas = list(range(24))
    valores = promedios(m, 15, horas, 3)
    plt.figure()
    plt.bar(horas, valores)
    plt.xticks(horas)
    plt.xlabel('Hora')
    plt.ylabel('Vehiculos por registro')
    plt.title('Trafico promedio por hora')
    plt.figure()
    plt.bar(DIAS, promedios(m, 16, DIAS, 3))
    plt.xticks(rotation=30)
    plt.ylabel('Vehiculos por registro')
    plt.title('Trafico promedio por dia')
    plt.tight_layout()
    plt.show()

# Guarda un resumen de las cuatro preguntas.
def guarda_archivo(m):
    DIAS = ['Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado', 'Domingo']
    lineas = [f'Registros analizados: {len(m)}', 'Trafico por hora:']
    valores = promedios(m, 15, range(24), 3)
    for i in range(24):
        lineas.append(f'{i}:00: {valores[i]:.2f}')
    lineas.append('Trafico por dia:')
    valores = promedios(m, 16, DIAS, 3)
    for i in range(7):
        lineas.append(f'{DIAS[i]}: {valores[i]:.2f}')
    lineas.append(f'Dia con mayor trafico: {DIAS[valores.index(max(valores))]}')
    lineas.append('Accidentes por clima:')
    for fila in datos_accidentes(m):
        lineas.append(f'{fila[0]}: {fila[1]} de {fila[2]} ({fila[3]:.2f}%)')
    lineas.append('Demanda maxima por dia:')
    for dia in DIAS:
        datos = []
        for fila in m:
            if fila[16] == dia:
                datos.append(fila)
        valores = promedios(datos, 15, range(24), 10)
        mayor = max(valores)
        if mayor >= 0:
            lineas.append(f'{dia}: {valores.index(mayor)}:00, promedio {mayor:.2f}')
        else:
            lineas.append(f'{dia}: sin datos')
    with open('reporte.txt', 'w', encoding='utf-8') as archivo:
        archivo.write('\n'.join(lineas))
    print('Reporte guardado')