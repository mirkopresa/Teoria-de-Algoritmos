# Tenemos tareas con una duración y un deadline (fecha límite), pero pueden hacerse en cualquier momento, intentando que se hagan antes del deadline.
# Una tarea puede completarse luego de su deadline, pero ello tendra una penalización de latencia. Para este problema, buscamos minimizar la latencia
# máxima en el que las tareas se ejecuten. Es decir, dados los arreglos de: T tiempo de duraciones de las tareas y L representando al deadline de cada
# tarea, si definimos que una tarea i empieza en S_i, entonces termina en F_i = S_i + T_i, y su latencia es L_i = F_i - D_i (si F_i > D_i, sino 0).
# Nuestra latencia máxima será aquella i que maximice el valor L_i.
# Implementar un algoritmo que defina en qué orden deben realizarse las tareas, sabiendo que al terminar una tarea se puede empezar la siguiente.
# Indicar y justificar la complejidad del algoritmo implementado.

# Devolver un arreglo de tuplas, una tupla por tarea, en el orden en que deben ser realizadas, y que cada tupla indique: (el tiempo de la tarea i T_
# tareas[i] y la latencia resultante L_i de esa tarea).

# ¿El algoritmo implementado encuentra siempre la solución óptima? Justificar. ¿Por qué se trata de un algoritmo Greedy? Justificar

# Regla greedy: Ordenar de menor a mayor un arreglo con tuplas (deadline, tiempo) por deadline llamado R e iremos insertando cada tarea R[i] en orden.
# Optimo local: la tarea con el deadline mas cercano, mas propenso a acumular latencia si no se resuelve lo antes posible
# Optimo global: minimizar la latencia resultante
# Es optimo? Si, asi como con el Interval Scheduling ordenar de menor a mayor por fin nos dejaba la mayor cantidad del dia restante posible,
# en este caso ordenar de menor a mayor por deadline estaría minimizando la posible latencia que podría tener una tarea.
# Resolver una tarea con mayor deadline que otra podría tener como por consecuencia hacer que la tarea no resuelta acumule
# aun mas latencia de lo que habría costado resolver primero la segunda, luego la primera.
# Por que es greedy? Por que en base a nuestro estado actual (el tiempo que llevamos recorrido, y la tarea que estamos viendo) calculamos
# el tiempo de finalizacion y su latencia y la guardamos en el arreglo resultado. Tambien actualizamos el estado actual en cada iteracion,
# es decir, el tiempo que llevamos invertido en tareas

# Complejidad: O(n*log n), siendo n la cantidad de tareas
# Por que? Obtener el arreglo de tareas ordenadas por deadline nos cuesta O(n log n), debido a que inicialmente recorremos todas las n tareas,
# las guardamos en otro arreglo y devolvemos ese arreglo pero ordenado por deadline, lo cual tiene un costo de O(n*log n). O(n*log n) > O(n)
# Luego recorremos todas las tareas ordenadas n veces y hacemos operaciones O(1) como comparaciones, append y operaciones aritmeticas.
# O(n*log n) > O(n) -> O(n*log n) complejidad final.
def minimizar_latencia(L_deadline, T_tareas) -> list[tuple[int, int]]:
    ordenadas = obtener_tareas_ordenadas_por_deadline(L_deadline, T_tareas)
    t_inicio = 0
    resultado = []
    for tarea in ordenadas:
        deadline, tiempo = tarea
        finalizacion = t_inicio + tiempo
        latencia = max(0, finalizacion - deadline)
        t_inicio += tiempo
        resultado.append((tiempo, latencia))
    return resultado


def obtener_tareas_ordenadas_por_deadline(L_deadline, T_tareas) -> list[tuple[int, int]]:
    resultado = []
    for i in range(len(T_tareas)):
        resultado.append((L_deadline[i], T_tareas[i]))
    return sorted(resultado)
