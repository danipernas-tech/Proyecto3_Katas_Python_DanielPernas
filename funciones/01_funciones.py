# 6. Escribe una función que calcule el factorial de un número de manera
# recursiva.

def factorial(n):
    # Caso base: el factorial de 0 y de 1 es 1. Aquí se para la recursión;
    # sin esto la función se llamaría a sí misma para siempre
    if n <= 1:
        return 1
    # Caso recursivo: 5! = 5 * 4!, 4! = 4 * 3!... hasta llegar al caso base
    return n * factorial(n - 1)

print(factorial(5))  # 120
print(factorial(0))  # 1


# 27. Crea una función que calcule el promedio de una lista de números.

def promedio(numeros):
    return sum(numeros) / len(numeros)

print(promedio([4, 8, 6, 2]))  # 5.0


# 36. Crea una función llamada procesar_texto.
# Procesa un texto según la opción especificada: contar_palabras,
# reemplazar_palabras o eliminar_palabra.
# Código a seguir:
#   1. Crear una función contar_palabras que cuente el número de veces que
#      aparece cada palabra en el texto y devuelva un diccionario.
#   2. Crear una función reemplazar_palabras para sustituir una
#      palabra_original por una palabra_nueva en el texto y devolver el texto
#      modificado.
#   3. Crear una función eliminar_palabra que elimine una palabra del texto y
#      devuelva el texto sin ella.
#   4. Crear la función procesar_texto que reciba un texto, una opción
#      ("contar", "reemplazar", "eliminar") y un número variable de argumentos
#      según la opción elegida.
# Caso de uso: verificar el funcionamiento completo de procesar_texto.

def contar_palabras(texto):
    conteo = {}
    for palabra in texto.split():
        if palabra in conteo:
            conteo[palabra] += 1
        else:
            conteo[palabra] = 1
    return conteo

def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    # Lo hago palabra a palabra en vez de con texto.replace() porque replace
    # también cambiaría trozos de otras palabras ("el" dentro de "del")
    palabras = texto.split()
    for i in range(len(palabras)):
        if palabras[i] == palabra_original:
            palabras[i] = palabra_nueva
    return " ".join(palabras)

def eliminar_palabra(texto, palabra):
    resultado = []
    for p in texto.split():
        if p != palabra:
            resultado.append(p)
    return " ".join(resultado)

def procesar_texto(texto, opcion, *args):
    # *args recoge en una tupla los argumentos extra que se pasen, porque cada
    # opción necesita un número distinto (contar 0, reemplazar 2, eliminar 1)
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        return eliminar_palabra(texto, args[0])
    else:
        return "Opción no válida"

texto = "el perro y el gato juegan con el perro del vecino"

print(procesar_texto(texto, "contar"))
print(procesar_texto(texto, "reemplazar", "perro", "loro"))
print(procesar_texto(texto, "eliminar", "el"))
print(procesar_texto(texto, "borrar"))
