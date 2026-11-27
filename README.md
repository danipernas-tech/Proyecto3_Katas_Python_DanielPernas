# Proyecto 3: Katas Python

Resolución de las 40 katas de Python del Proyecto 3 del máster de especialización en Data Analyst (thePower).

**Autor:** Daniel Pernas Benito

## Estructura

Las katas están organizadas en carpetas por tema. Cada ejercicio lleva encima su enunciado como comentario.

```
Proyecto3_Katas_Python_DanielPernas/
├─ clase_oop/
│  └─ 01_clases.py            # 10, 34, 35
├─ condicionales/
│  └─ 01_condicionales.py     # 5, 37, 38, 39, 40
├─ estructura_datos/
│  ├─ 01_listas.py            # 2, 3, 4, 7, 9, 14, 15, 19, 20, 31, 33
│  ├─ 02_diccionarios.py      # 18, 32
│  └─ 03_sets.py              # 13
├─ funciones/
│  └─ 01_funciones.py         # 6, 27, 36
├─ iteracion/
│  └─ 01_bucles.py            # 1, 28
├─ modulos/
│  └─ 01_modulos.py           # 17, 22, 23, 24
├─ tipos_datos/
│  ├─ 01_numeros.py           # 8, 11, 21, 26
│  └─ 02_strings.py           # 12, 16, 25, 29, 30
└─ README.md
```

## Cómo ejecutarlo

Requiere Python 3. Desde la carpeta del proyecto:

```bash
python carpeta/archivo.py
```

Por ejemplo: `python modulos/01_modulos.py`

Algunos archivos piden datos por teclado (katas 8, 11, 31, 37, 38 y 40).

## Pasos seguidos

1. Creación del repositorio en GitHub y de la estructura de carpetas por temas.
2. Reparto de las 40 katas en cada archivo según el contenido que practican.
3. Copia de cada enunciado como comentario encima de su ejercicio.
4. Resolución por bloques: primero condicionales y funciones, después estructuras de datos y strings, luego excepciones y programación funcional (map, filter, reduce y lambda), y por último las clases.
5. Prueba de cada kata con varios casos, incluidos casos límite y errores (valores no numéricos, división por cero, listas vacías, saldo insuficiente...).
6. Comentarios explicativos en los pasos menos evidentes.

## Conceptos aplicados

- Tipos de datos básicos y funciones incorporadas (`len`, `sum`, `round`, `sorted`, `isinstance`...)
- Listas, diccionarios, sets y tuplas
- Condicionales (`if` / `elif` / `else`) y bucles
- Funciones, parámetros por defecto, `*args` y recursividad
- Manejo de excepciones y excepciones personalizadas
- Programación funcional: `map`, `filter`, `reduce` y `lambda`
- Clases y programación orientada a objetos
- Módulos: `math` y `functools`