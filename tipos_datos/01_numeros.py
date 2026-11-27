# 8. Escribe un programa que pida al usuario dos números e intente dividirlos.
# Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja
# esas excepciones de manera adecuada y muestra un mensaje indicando si la
# división fue exitosa o no.

try:
    numero1 = float(input("Introduce el primer número: "))
    numero2 = float(input("Introduce el segundo número: "))
    resultado = numero1 / numero2
except ValueError:
    # Salta cuando float() no puede convertir lo escrito (por ejemplo "hola")
    print("División fallida: tienes que introducir números.")
except ZeroDivisionError:
    print("División fallida: no se puede dividir entre cero.")
else:
    # El else solo se ejecuta si dentro del try no ha habido ningún error
    print("División exitosa. Resultado:", round(resultado, 2))


# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el
# usuario ingresa un valor no numérico o un valor fuera del rango esperado
# (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones
# adecuadamente.

try:
    edad = int(input("Introduce tu edad: "))
    if edad < 0 or edad > 120:
        # Lanzo yo el error a mano para que lo recoja el mismo except
        # que cuando el usuario escribe letras
        raise ValueError
except ValueError:
    print("Edad no válida: tiene que ser un número entero entre 0 y 120.")
else:
    print("Tu edad es", edad)


# 21. Crea una función que calcule el cubo de un número dado mediante una
# función lambda.

cubo = lambda numero: numero ** 3

print(cubo(3))   # 27
print(cubo(-2))  # -8


# 26. Crea una función lambda que calcule el resto de la división entre dos
# números dados.

resto = lambda dividendo, divisor: dividendo % divisor

print(resto(10, 3))  # 1
print(resto(20, 5))  # 0
