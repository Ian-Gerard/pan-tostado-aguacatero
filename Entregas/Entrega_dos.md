# Entrega 2

## 1. Algoritmo

1. Identificar nuestro dataset.

2. Hacer preguntas que se puedan resolver usando un programa de Python y nuestros conocimientos.

3. Abrir el archivo del dataset y convertirlo a una matriz (crear una función para convertir los datos a matriz).

4. Asignar el nombre a las columnas.

5. Definir la función `main()`, donde realizaremos un menú para que el usuario nos indique qué es lo que quiere realizar y cuál de las funciones va a ejecutar el programa.

6. Realizar el menú donde habrá cinco opciones de ejecución, incluyendo la de Exit Program.

7. Realización de las funciones:

   - **`peak_hour()`:** Responderemos la pregunta: ¿Cuánto tráfico hay en una determinada hora? El usuario selecciona la opción de a) Saber qué tráfico hay según la hora. Entrará a la función y dará la hora que quiere saber. El programa buscará en la matriz la columna de la hora y la del tráfico que hay en ese horario y mostrará una gráfica o respuesta al respecto.

   - **`daily_traffic_volume()`:** Responderemos la pregunta: ¿Qué día presenta mayor tráfico? El usuario podrá seleccionar un día de la semana (lunes a domingo). Después, el programa calcula el promedio de la cantidad de vehículos acorde al día seleccionado y lo presenta al usuario.

   - **`accident_weather()`:** Responderá a la pregunta: ¿Cuántos accidentes hay en cada condición climática? El usuario selecciona la opción c) Saber qué tan propenso es un accidente en relación con las condiciones climáticas proporcionadas por el usuario. Una vez ingresado el dato, el programa buscará la columna de condiciones climáticas y sacará el promedio de cada clima para comparar con el clima que dio el usuario y mostrarle un output de qué tan probable es tener un accidente en el clima que nos dio, comparado con los otros.

   - **`ride_demand()`:** Responderá a la pregunta: ¿Cuándo hay mayor demanda de transporte compartido? Después de que el usuario seleccione esta opción, el programa buscará en la matriz la columna con los datos acerca de la demanda de transporte compartido para sacar el promedio por día y enseñárselo al usuario.

8. Para poder llevar a cabo las funciones se necesitan librerías como: `csv`, que lee los archivos y los convierte en una estructura de listas; `statistics`, para calcular promedios; la librería `math` para cualquier ecuación matemática y `collections`, que ayuda a organizar los grupos por secciones.

9. Antes de activar las funciones sería indispensable revisar que los CSV introducidos por el usuario contengan todos los campos para completar las listas que se necesitan.

10. Para poder encontrar la información que solicite el usuario, usaríamos cosas como:

    - `index()`: para encontrar la posición de la columna.
    - `append()`: para almacenar valores.
    - `len()`: para contar los valores.
    - `max()`: para identificar el mayor valor.

11. El usuario elegirá una de esas opciones y obtendrá el output deseado dependiendo de la función.

12. Si el usuario ingresa alguna opción no válida, se volverá a preguntar.

13. Si el usuario elige la opción de e) EXIT, el programa terminará y se mostrará un mensaje de "Vuelva Pronto".

## 2. Casos de prueba

| Función | Input | Expected Output |
|---|---|---|
| `peak_hour()` | Hora: 8:00 | Muestra el promedio de vehículos registrados a las 8:00 y una gráfica. |
| `peak_hour()` | Hora: 25:00 | "Hora Inválida". |
| `peak_hour()` | Hora: 12:00 (sin registros) | "No hay datos para esta hora". |
| `daily_traffic_volume()` | "Lunes" | Muestra el promedio de vehículos registrados el lunes. |
| `daily_traffic_volume()` | "lwnes" | "Día inválido". |
| `accident_weather()` | "Lluvia" | Muestra los accidentes reportados con lluvia. |
| `accident_weather()` | "Arcoiris" | "Clima inválido". |
| `ride_demand()` | "Martes" | Muestra la hora con mayor demanda promedio de los martes. |
| `ride_demand()` | "nose" | "Día inválido". |
| `main()` | Opción: "z" | Muestra un mensaje de "Opción inválida" y vuelve a mostrar el menú. |
| `main()` | Opción: "e" (EXIT) | Muestra el mensaje "Vuelva Pronto" y termina el programa. |
| Validación del CSV | Archivo sin una columna requerida | Muestra un mensaje indicando qué columna falta y evita ejecutar las funciones. |

## 3. Reflexión sobre lo aprendido

A través de este proyecto aprendimos cómo utilizar un conjunto de datos para identificar patrones y obtener información útil mediante la programación. Comprendimos la importancia de organizar y analizar los datos antes de realizar cualquier operación, así como la manera en que Python nos permite trabajar con archivos CSV, matrices y funciones para procesar información.

También identificamos la importancia de utilizar estructuras de control, ciclos y validaciones para que el programa pueda responder correctamente a las diferentes entradas del usuario. Además, aprendimos que las gráficas facilitan la interpretación de los resultados y permiten presentar la información de una manera más comprensible.

Finalmente, este proyecto nos permitió relacionar los conocimientos de programación con una situación real, como el análisis del tráfico y los accidentes, y comprender cómo los datos pueden utilizarse para identificar comportamientos y facilitar la toma de decisiones.
