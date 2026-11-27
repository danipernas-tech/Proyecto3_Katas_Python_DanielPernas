# 12. Genera una función que, al recibir una frase, devuelva una lista con la
# longitud de cada palabra. Usa la función map().

def longitud_palabras(frase):
    palabras = frase.split()
    # map aplica len a cada palabra; devuelve un objeto map, por eso el list()
    return list(map(len, palabras))

print(longitud_palabras("Hola me llamo Dani"))  # [4, 2, 5, 4]


# 16. Escribe una función que tome una cadena de texto y un número entero n
# como parámetros y devuelva una lista de todas las palabras que sean más
# largas que n. Usa la función filter().

def palabras_largas(texto, n):
    palabras = texto.split()
    # filter se queda solo con las palabras en las que la lambda da True
    return list(filter(lambda palabra: len(palabra) > n, palabras))

print(palabras_largas("Python es un lenguaje bastante sencillo", 5))


# 25. Crea una función que cuente el número de caracteres en una cadena de
# texto dada.

def contar_caracteres(texto):
    return len(texto)

print(contar_caracteres("Hola mundo"))  # 10 (el espacio también cuenta)


# 29. Crea una función que convierta una variable en una cadena de texto y
# enmascare todos los caracteres con el carácter '#' excepto los últimos
# cuatro.

def enmascarar(variable):
    texto = str(variable)
    # Cuántos caracteres hay que tapar: todos menos los 4 últimos
    ocultos = len(texto) - 4
    # texto[-4:] coge los 4 últimos. Si el texto tiene menos de 4 caracteres,
    # ocultos sale negativo y "#" * negativo da "", así que no se tapa nada
    return "#" * ocultos + texto[-4:]

print(enmascarar(1234567890123456))  # ############3456
print(enmascarar("contraseña"))      # ######seña
print(enmascarar("abc"))             # abc


# 30. Crea una función que determine si dos palabras son anagramas, es decir,
# si están formadas por las mismas letras pero en diferente orden.

def son_anagramas(palabra1, palabra2):
    # Paso a minúsculas para que "Roma" y "amor" cuenten como anagramas
    palabra1 = palabra1.lower()
    palabra2 = palabra2.lower()
    # sorted() ordena las letras: si salen iguales, tienen las mismas letras.
    # Además compruebo que no sean la misma palabra (pide "diferente orden")
    return sorted(palabra1) == sorted(palabra2) and palabra1 != palabra2

print(son_anagramas("Roma", "amor"))   # True
print(son_anagramas("hola", "adios"))  # False
print(son_anagramas("casa", "casa"))   # False
