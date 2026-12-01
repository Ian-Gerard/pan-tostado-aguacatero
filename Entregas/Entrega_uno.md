# Entrega 1

## 1. Dataset seleccionado

**Smart Mobility Traffic Dataset**

### Descripción del dataset

Nuestro dataset incluye información acerca de accidentes de tráfico de los años 2013 al 2015. Presenta varias variables, como las condiciones climáticas, la iluminación, el horario, entre otras, lo que nos permite analizar las características de cada accidente y encontrar patrones en ellos.

### Columnas del dataset

| # | Columna | ¿Qué significa? |
|---|---|---|
| 1 | Timestamp | Fecha y hora del registro. |
| 2 | Latitude | Latitud de la ubicación. |
| 3 | Longitude | Longitud de la ubicación. |
| 4 | Vehicle_Count | Cantidad de vehículos registrados. |
| 5 | Traffic_Speed_kmh | Velocidad del tráfico en km/h. |
| 6 | Road_Occupancy_% | Porcentaje de ocupación de la carretera. |
| 7 | Traffic_Light_State | Estado del semáforo (rojo, amarillo o verde). |
| 8 | Weather_Condition | Condiciones climáticas. |
| 9 | Accident_Report | Indicador de accidentes reportados. |
| 10 | Sentiment_Score | Puntuación de percepción o sentimiento. |
| 11 | Ride_Sharing_Demand | Demanda de servicios de transporte compartido. |
| 12 | Parking_Availability | Disponibilidad de estacionamiento. |
| 13 | Emission_Levels_g_km | Niveles de emisiones en gramos por kilómetro. |
| 14 | Energy_Consumption_L_h | Consumo de combustible en litros por hora. |
| 15 | Traffic Condition | Clasificación de las condiciones del tráfico. |

## 2. Posibles preguntas

A partir de nuestro dataset, identificamos las siguientes preguntas que podemos resolver mediante funciones de Python:

| # | Pregunta | Función de Python |
|---|---|---|
| 1 | ¿Cuál es la hora con mayor tráfico? | `peak_hour()` |
| 2 | ¿Qué día presenta mayor tráfico? | `busiest_day()` |
| 3 | ¿Cuál es la velocidad promedio del tráfico? | `average_speed()` |
| 4 | ¿Cuántos vehículos se registraron? | `total_vehicles()` |
| 5 | ¿Qué porcentaje de registros tiene tráfico alto, medio o bajo? | `traffic_levels()` |
| 6 | ¿Cómo afecta el clima a las condiciones de tráfico? | `weather_analysis()` |
| 7 | ¿En qué condiciones climáticas se reportan más accidentes? | `accident_weather()` |
| 8 | ¿Cuál es la relación entre la velocidad y la congestión? | `speed_congestion()` |
| 9 | ¿Qué horarios presentan mayores emisiones contaminantes? | `emission_hours()` |
| 10 | ¿Cuál es el consumo promedio de combustible? | `average_fuel()` |
| 11 | ¿Cómo cambia el tráfico según el estado del semáforo? | `traffic_lights()` |
| 12 | ¿Cuándo hay mayor demanda de transporte compartido? | `ride_demand()` |
| 13 | ¿Qué relación existe entre el tráfico y la disponibilidad de estacionamiento? | `parking_analysis()` |
| 14 | ¿Qué día tiene la mayor velocidad promedio? | `fastest_day()` |
| 15 | ¿Qué condiciones de tráfico presentan mayores emisiones? | `emissions_by_traffic()` |

## 3. Requisitos del programa

### Algoritmos y desarrollo

1. Write the computer algorithms for the Python programs that implement each of the sections that will be included in the program.
   - The program must be developed entirely in Python.

2. Create the test plan for the program.

### Requisitos técnicos

The complete computer program must meet the following technical requirements:

- Programming standards.
- Use of functions.
- Use of conditional statements.
- Loops with `for` and `while`.
- Reading from and writing to text files.
- Lists/dictionaries/matrices (lists of lists).
- Graphs.

### Entrega del proyecto

Create a `.zip` file that includes your program files, as well as the document describing the program, the algorithms, and the test plan.

- Test cases for all the options in the program.
- A reflection on what you learned from the problem situation.
