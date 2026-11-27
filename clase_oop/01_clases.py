# 10. Escribe una función que reciba una lista de números y calcule su
# promedio. Si la lista está vacía, lanza una excepción personalizada y maneja
# el error adecuadamente.

# Una excepción personalizada es una clase que hereda de Exception
class ListaVaciaError(Exception):
    pass

def promedio_lista(numeros):
    if len(numeros) == 0:
        raise ListaVaciaError("La lista está vacía, no se puede calcular el promedio.")
    return sum(numeros) / len(numeros)

try:
    print(promedio_lista([7, 8, 9]))  # 8.0
    print(promedio_lista([]))
except ListaVaciaError as error:
    print("Error:", error)


# 34. Crea la clase Arbol.
# Define un árbol genérico con un tronco y ramas como atributos.
# Métodos disponibles: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama,
# info_arbol.
# Código a seguir:
#   1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de
#      ramas.
#   2. Implementar el método crecer_tronco para aumentar la longitud del
#      tronco en una unidad.
#   3. Implementar el método nueva_rama para agregar una nueva rama de
#      longitud 1 a la lista de ramas.
#   4. Implementar el método crecer_ramas para aumentar en una unidad la
#      longitud de todas las ramas existentes.
#   5. Implementar el método quitar_rama para eliminar una rama en una
#      posición específica.
#   6. Implementar el método info_arbol para devolver información sobre la
#      longitud del tronco, el número de ramas y sus longitudes.
# Caso de uso: a. Crear un árbol. b. Hacer crecer el tronco una unidad.
# c. Añadir una nueva rama. d. Hacer crecer todas las ramas una unidad.
# e. Añadir dos nuevas ramas. f. Retirar la rama situada en la posición 2.
# g. Obtener información sobre el árbol.

class Arbol:
    def __init__(self):
        # Cada rama es un número en la lista: su longitud
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        # Recorro por posición (i) para poder cambiar cada valor de la lista
        for i in range(len(self.ramas)):
            self.ramas[i] += 1

    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            print("No existe una rama en la posición", posicion)

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas,
        }

arbol = Arbol()           # a. tronco 1, ramas []
arbol.crecer_tronco()     # b. tronco 2
arbol.nueva_rama()        # c. ramas [1]
arbol.crecer_ramas()      # d. ramas [2]
arbol.nueva_rama()        # e. ramas [2, 1]
arbol.nueva_rama()        #    ramas [2, 1, 1]
arbol.quitar_rama(2)      # f. la posición 2 es la tercera (se empieza en 0): ramas [2, 1]
print(arbol.info_arbol()) # g.


# 35. Crea la clase UsuarioBanco.
# Representa a un usuario de un banco con su nombre, saldo y si tiene o no
# cuenta corriente.
# Métodos: retirar_dinero, transferir_dinero, agregar_dinero.
# Código a seguir:
#   1. Inicializar un usuario con nombre, saldo y un indicador (True o False)
#      de cuenta corriente.
#   2. Implementar retirar_dinero para sustraer dinero del saldo, lanzando un
#      error si no es posible.
#   3. Implementar transferir_dinero para transferir dinero desde otro
#      usuario, lanzando un error en caso de fallo.
#   4. Implementar agregar_dinero para aumentar el saldo del usuario.
# Caso de uso: a. Crear dos usuarios: "Alicia" con saldo inicial de 100 y
# "Bob" con saldo inicial de 50, ambos con cuenta corriente. b. Agregar 20
# unidades al saldo de Bob. c. Transferir 80 unidades de Bob a Alicia.
# d. Retirar 50 unidades del saldo de Alicia.

class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise ValueError(f"{self.nombre} no tiene cuenta corriente.")
        if cantidad <= 0:
            raise ValueError("La cantidad tiene que ser mayor que 0.")
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene saldo suficiente para retirar {cantidad}.")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        # "Desde otro usuario": el dinero sale de otro_usuario y entra en este.
        # Si retirar_dinero lanza un error, la línea de abajo no llega a
        # ejecutarse, así que nadie gana ni pierde dinero
        otro_usuario.retirar_dinero(cantidad)
        self.agregar_dinero(cantidad)

    def agregar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad tiene que ser mayor que 0.")
        self.saldo += cantidad

# a.
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)

# b.
bob.agregar_dinero(20)
print("Saldo de Bob:", bob.saldo)  # 70

# c. Bob solo tiene 70, así que la transferencia de 80 tiene que fallar
try:
    alicia.transferir_dinero(bob, 80)
except ValueError as error:
    print("Transferencia fallida:", error)

# d.
try:
    alicia.retirar_dinero(50)
except ValueError as error:
    print("Error al retirar:", error)

print("Saldo final de Alicia:", alicia.saldo)  # 50
print("Saldo final de Bob:", bob.saldo)        # 70
