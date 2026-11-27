# 18. Escribe un programa en Python que cree una lista de diccionarios con
# información de estudiantes (nombre, edad, calificación) y use filter para
# extraer a los estudiantes con una calificación mayor o igual a 90.

estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 78},
    {"nombre": "Marta", "edad": 19, "calificacion": 90},
    {"nombre": "Pablo", "edad": 21, "calificacion": 85},
]

# Cada elemento de la lista es un diccionario, así que accedo a la nota con
# su clave: estudiante["calificacion"]
mejores = list(filter(lambda estudiante: estudiante["calificacion"] >= 90, estudiantes))

for estudiante in mejores:
    print(estudiante["nombre"], "-", estudiante["calificacion"])


# 32. Crea una función que tome un nombre completo y una lista de empleados,
# busque el nombre en la lista y devuelva el puesto del empleado si se
# encuentra; de lo contrario, devuelve un mensaje indicando que la persona no
# trabaja aquí.

empleados = [
    {"nombre": "Laura García", "puesto": "Analista de datos"},
    {"nombre": "Pedro López", "puesto": "Desarrollador"},
    {"nombre": "Sara Ruiz", "puesto": "Diseñadora"},
]

def buscar_puesto(nombre_completo, empleados):
    for empleado in empleados:
        # Comparo en minúsculas para que dé igual cómo lo escriban
        if empleado["nombre"].lower() == nombre_completo.lower():
            return empleado["puesto"]
    # Si el bucle termina sin hacer return, es que no lo ha encontrado
    return f"{nombre_completo} no trabaja aquí."

print(buscar_puesto("Pedro López", empleados))  # Desarrollador
print(buscar_puesto("Juan Pérez", empleados))   # Juan Pérez no trabaja aquí.
