import math

# 5. Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.

lista_notas = [10, 5, 3, 4, 6, 2, 6]
def media_notas(notas, nota_aprobado=5):
    media = sum(notas) / len(notas)
    if media >= nota_aprobado:
        media_final = ("Aprobado", round(media, 2))
    else:
        media_final = ("Suspenso", round(media, 2))
    return media_final

print(media_notas(lista_notas))


# 37. Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.

hora = int(input("Que hora es? (0-23): "))
if hora < 0 or hora > 23:
    print("Horario incorrecto")
elif hora >= 20:
    print("Es de noche")
elif hora >= 12:
    print("Es de tarde")
elif hora >= 8:
    print("Es de mañana")
else:
    print("Es de noche")

# 38. Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica. Reglas: 0 - 69: insuficiente 70 - 79: bien 80 - 89: muy bien 90 - 100: excelente

nota = int(input("Introduce la nota: "))
if nota < 0 or nota > 100:
    print("Nota incorrecta")
elif nota >= 90:
    print("Excelente")
elif nota >= 80:
    print("Muy bien")
elif nota >= 70:
    print("Bien")
else:
    print("Insuficiente")

# 39. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).

def area_figura(figura, datos):
    area = 0
    if figura == "rectangulo":
        area = datos[0] * datos[1]
    elif figura == "triangulo":
        area = (datos[0] * datos[1]) / 2
    elif figura == "circulo":
        area = math.pi * datos[0] ** 2
    return area

print(area_figura("rectangulo", (4, 5)))
print(area_figura("triangulo", (4, 5)))
print(area_figura("circulo", (3,)))


# 40. Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe:
# a. Solicitar al usuario el precio original de un artículo.
# b. Preguntar si tiene un cupón de descuento (respuesta sí o no).
# c. Si la respuesta es sí, solicitar el valor del cupón de descuento.
# d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero).
# e. Mostrar el precio final de la compra, considerando o no el descuento.
# f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones.

precio = float(input("Precio original del artículo: "))
# strip() quita espacios y lower() pasa a minúsculas, así vale "Si", " sí ", "NO"...
tiene_cupon = input("¿Tienes cupón de descuento? (si/no): ").strip().lower()

if tiene_cupon == "si" or tiene_cupon == "sí":
    cupon = float(input("Valor del cupón: "))
    if cupon > 0:
        # max() evita que el precio salga negativo si el cupón vale más que el artículo
        precio_final = max(precio - cupon, 0)
    else:
        print("Cupón no válido, no se aplica descuento.")
        precio_final = precio
elif tiene_cupon == "no":
    precio_final = precio
else:
    print("Respuesta no reconocida, no se aplica descuento.")
    precio_final = precio

print("Precio final:", round(precio_final, 2), "€")
