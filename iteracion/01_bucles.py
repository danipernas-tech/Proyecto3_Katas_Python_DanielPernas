# 1. Escribe una función que reciba una cadena de texto como parámetro y
# devuelva un diccionario con las frecuencias de cada letra en la cadena. Los
# espacios no deben ser considerados.

def frecuencia_letras(texto):
    frecuencias = {}
    for letra in texto:
        if letra != " ":
            # Si la letra ya está en el diccionario le sumo 1; si no, la
            # añado empezando en 1
            if letra in frecuencias:
                frecuencias[letra] += 1
            else:
                frecuencias[letra] = 1
    return frecuencias

print(frecuencia_letras("hola mundo"))


# 28. Crea una función que busque y devuelva el primer elemento duplicado en
# una lista dada.

def primer_duplicado(lista):
    # Uso un set para ir guardando lo que ya he visto
    vistos = set()
    for elemento in lista:
        # El primero que ya estaba en vistos es el primero que se repite
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    # Si recorro toda la lista sin repetidos, no hay duplicado
    return None

print(primer_duplicado([3, 5, 1, 5, 3]))  # 5
print(primer_duplicado([1, 2, 3]))        # None
