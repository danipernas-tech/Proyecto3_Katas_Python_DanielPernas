# 2. Dada una lista de números, obtén una nueva lista con el doble de cada
# valor. Usa la función map().

numeros = [1, 2, 3, 4, 5]
dobles = list(map(lambda numero: numero * 2, numeros))

print(dobles)  # [2, 4, 6, 8, 10]


# 3. Escribe una función que tome una lista de palabras y una palabra objetivo
# como parámetros. La función debe devolver una lista con todas las palabras
# de la lista original que contengan la palabra objetivo.

def palabras_con_objetivo(palabras, objetivo):
    resultado = []
    for palabra in palabras:
        # "in" con strings comprueba si un texto está dentro de otro
        if objetivo in palabra:
            resultado.append(palabra)
    return resultado

print(palabras_con_objetivo(["casa", "casamiento", "perro", "caserío"], "cas"))


# 4. Genera una función que calcule la diferencia entre los valores de dos
# listas. Usa la función map().

def diferencia_listas(lista1, lista2):
    # Si le paso dos listas a map, recorre las dos a la vez y le da a la
    # lambda un elemento de cada una (a de lista1, b de lista2)
    return list(map(lambda a, b: a - b, lista1, lista2))

print(diferencia_listas([10, 20, 30], [1, 2, 3]))  # [9, 18, 27]


# 7. Genera una función que convierta una lista de tuplas a una lista de
# strings. Usa la función map().

def tupla_a_texto(tupla):
    textos = []
    for elemento in tupla:
        textos.append(str(elemento))
    # join une todos los textos de la lista separándolos con un espacio
    return " ".join(textos)

def tuplas_a_strings(lista_tuplas):
    return list(map(tupla_a_texto, lista_tuplas))

print(tuplas_a_strings([("Hola", "mundo"), ("Python", 3), (1, 2, 3)]))


# 9. Escribe una función que tome una lista de nombres de mascotas como
# parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas
# en España. La lista de mascotas a excluir es
# ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"].
# Usa la función filter().

def mascotas_permitidas(mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda mascota: mascota not in prohibidas, mascotas))

print(mascotas_permitidas(["Perro", "Tigre", "Gato", "Oso", "Loro"]))


# 14. Crea una función que retorne las palabras de una lista que comiencen con
# una letra en específico. Usa la función filter().

def empiezan_por(palabras, letra):
    # Comparo todo en minúsculas para que "Manzana" cuente al buscar "m"
    return list(filter(lambda palabra: palabra.lower().startswith(letra.lower()), palabras))

print(empiezan_por(["Manzana", "pera", "melón", "Plátano"], "m"))


# 15. Crea una función lambda que sume 3 a cada número de una lista dada.

sumar_tres = lambda numero: numero + 3

lista = [1, 5, 10]
print(list(map(sumar_tres, lista)))  # [4, 8, 13]


# 19. Crea una función lambda que filtre los números impares de una lista
# dada.

es_impar = lambda numero: numero % 2 != 0

lista = [1, 2, 3, 4, 5, 6, 7]
print(list(filter(es_impar, lista)))  # [1, 3, 5, 7]


# 20. Para una lista con elementos de tipo integer y string, obtén una nueva
# lista solo con los valores int. Usa la función filter().

mezcla = [1, "dos", 3, "cuatro", 5, "6"]
# isinstance comprueba de qué tipo es cada elemento. "6" es un string, no int
solo_enteros = list(filter(lambda elemento: isinstance(elemento, int), mezcla))

print(solo_enteros)  # [1, 3, 5]


# 31. Crea una función que solicite al usuario ingresar una lista de nombres y
# luego un nombre para buscar en esa lista. Si el nombre está en la lista,
# imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una
# excepción.

def buscar_nombre():
    texto = input("Introduce nombres separados por comas: ")
    nombres = []
    # split(",") corta el texto por las comas y strip() quita los espacios
    # que se quedan delante o detrás de cada nombre
    for nombre in texto.split(","):
        nombres.append(nombre.strip())

    buscado = input("¿Qué nombre quieres buscar? ").strip()
    if buscado in nombres:
        print(buscado, "está en la lista.")
    else:
        raise ValueError(f"{buscado} no está en la lista.")

# La función lanza la excepción y aquí la recojo para que el programa no pete
try:
    buscar_nombre()
except ValueError as error:
    print("Error:", error)


# 33. Crea una función lambda que sume elementos correspondientes de dos
# listas dadas.

sumar = lambda a, b: a + b

lista1 = [1, 2, 3]
lista2 = [10, 20, 30]
# map va cogiendo un elemento de cada lista en la misma posición
print(list(map(sumar, lista1, lista2)))  # [11, 22, 33]
