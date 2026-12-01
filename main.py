import data_base as db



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
                pass
            case "2":
                pass
            case "3":
                pass
            case "4":
                pass
            case "5":
                pass
            case "6":
                pass
            case "0":
                print("Goodbye :)") #Rompe el while loop
                break
                
            case _:
                print("Opción invalida, intentalo de nuevo!\n")
                
                
        
main()
