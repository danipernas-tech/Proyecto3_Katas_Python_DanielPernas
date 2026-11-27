# reduce no viene incluida directamente en Python, hay que importarla del
# módulo functools
from functools import reduce


# 17. Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] corresponde al número 572.
# Usa la función reduce().

def digitos_a_numero(digitos):
    # En cada paso multiplico lo acumulado por 10 y le sumo el siguiente:
    # [5, 7, 2] -> 5 -> 5*10 + 7 = 57 -> 57*10 + 2 = 572
    return reduce(lambda acumulado, digito: acumulado * 10 + digito, digitos)

print(digitos_a_numero([5, 7, 2]))  # 572


# 22. Dada una lista numérica, obtén el producto total de los valores.
# Usa la función reduce().

numeros = [2, 3, 4, 5]
producto = reduce(lambda a, b: a * b, numeros)

print(producto)  # 120


# 23. Concatena una lista de palabras. Usa la función reduce().

palabras = ["Hola", "me", "llamo", "Dani"]
frase = reduce(lambda a, b: a + " " + b, palabras)

print(frase)  # Hola me llamo Dani


# 24. Calcula la diferencia total en los valores de una lista.
# Usa la función reduce().

valores = [100, 20, 30, 5]
# Resta de izquierda a derecha: 100 - 20 - 30 - 5
diferencia = reduce(lambda a, b: a - b, valores)

print(diferencia)  # 45
