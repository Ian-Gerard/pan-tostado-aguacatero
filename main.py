import data_base as db
import data_analizer as dr


def main():
    encabezado, m = db.leer_archivo_csv()
    m = db.convertir_matriz(m)
    print(f'Registros cargados: {len(m)}\n') 
    
    print("Hola!") 
    while True:
    # Menu interactivo para acceder a todas las funciones del programa.
        user_input= input("""Eliga una opción: 
 _____________________________________________
|
|1): Trafico por hora
|
|2): Trafico por dia
|
|3): Accidentes por clima
|
|4): Demanda de transporte
|
|5): Graficas
|
|6): Guardar reporte
|
|0): Salir
|_____________________________________________: """)
        
    #Es importante que las funciones sean llamadas desde su propio archivo.
    #Acción ocurrida dependiendo del input:
        match user_input:
            case "1":
                dr.peak_hour(m)
            case "2":
                dr.daily_traffic_volume(m)
            case "3":
                dr.accident_weather(m)
            case "4":
                dr.ride_demand(m)
            case "5":
                dr.graficas(m)
            case "6":
                dr.guarda_archivo(m)
            case "0":
                print("Goodbye :)") #Rompe el while loop
                break
                
            case _:
                print("Opción invalida, intentalo de nuevo!\n")
                
                
        
main()
