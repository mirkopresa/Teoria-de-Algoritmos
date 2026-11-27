# Implementar un algoritmo greedy que, dado un número natural valor de n digitos y otro natural k (menor a n), elimine exactamente k digitos
# de valor, sin cambiar el orden realtivo de los digitos restantes, de manera que el número final obtenido sea lo más pequeño posible.

# Regla greedy: Comparar el digito actual (que seria el siguiente) con el tope de la lista, en el caso de ser mayor el tope, se considera eliminado
# Si llegamos al ultimo digito y nos quedan numeros por borrar, eliminamos k restantes numeros de nuestro resultado

# Optimo local: Eliminar los topes de la lista mayores a nuestro digito actual

# Optimo global: minimizar el numero final

# Por que es optimo?
# Siempre que haya un numero mayor en el tope de la lista, comparado al digito actual, nos encargamos de borrarlo
# Nunca insertamos el digito actual al resultado hasta que el digito actual sea menor al tope de la lista
# Para casos en donde no se llega a borrar ningun numero (12345), significa que ningun digito fue mayor al siguiente,
# por lo que los digitos que maximizan al numero se encuentran al final y se borran k restantes del final
# Tambien podria ser un caso como (13245) con k = 2 donde se borraria inicialmente el 3, quedaria 1245, y el while exterior
# se encarga de borrar el ultimo digito que maximiza el numero

# Complejidad del algoritmo: O(n), siendo n la cantidad de digitos del numero valor
# Por que?
# Siempre vamos a recorrer O(n) numeros, y todos entran a la lista 1 sola vez, y salen 1 vez, por lo que en total, podrian entrar y salir O(n)
# veces. En el peor de los casos, donde k == n y tenemos un numero como 12345, el while exterior al for borrara O(n) veces tambien
# El resto de operaciones son O(1)
def eliminar_digitos(valor: int, k: int) -> int:
    numero = str(valor)
    resultado = []
    for digito in numero:
        while k > 0 and len(resultado) > 0 and resultado[-1] > digito:
            resultado.pop()
            k -= 1
        resultado.append(digito)
    while k > 0:
        resultado.pop()
        k -= 1
    return int("".join(resultado))
