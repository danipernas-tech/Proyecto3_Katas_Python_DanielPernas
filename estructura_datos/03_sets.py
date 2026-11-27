# 13. Genera una función que, para un conjunto de caracteres, devuelva una
# lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no
# pueden estar repetidas. Usa la función map().

def mayus_minus(caracteres):
    # Paso todo a minúsculas antes del set() para que "P" y "p" cuenten como
    # la misma letra. El set quita las repetidas y sorted() las ordena para
    # que el resultado salga siempre en el mismo orden
    letras = sorted(set(caracteres.lower()))
    return list(map(lambda letra: (letra.upper(), letra.lower()), letras))

print(mayus_minus("Programar"))
