# ------------------------------------------------------------
# INTRODUCCIÓN
# ------------------------------------------------------------
# En Python existen funciones, una forma concreta de programar
# y una manera recomendada de escribir código.
#
# Las variables se nombran simplemente usando texto.
# No es necesario declarar su tipo, ya que Python lo asigna automáticamente.

# ------------------------------------------------------------
# CONVENCIÓN DE NOMBRES (PEP 8)
# ------------------------------------------------------------
# Existe una guía oficial de estilo llamada PEP 8 (Python Enhancement Proposal 8).
#
# La recomendación es:
# - Escribir variables en minúsculas.
# - Separar palabras con guiones bajos (_).
# - Este estilo se llama snake_case.
# - No usar nombres demasiado largos.

# Ejemplo correcto:
my_string_variable = "my string variable"
print(my_string_variable)

# ------------------------------------------------------------
# VARIABLES INCORRECTAS EN PYTHON
# ------------------------------------------------------------
# ❌ first-name  (no se permite guión)
# ❌ first@name  (no se permite @)
# ❌ first$sname (no se permite $)
# ❌ num-1       (no se permite -)
# ❌ 1num        (no puede empezar por número)

# ------------------------------------------------------------
# REGLAS DE VARIABLES VÁLIDAS
# ------------------------------------------------------------
# ✔ Solo pueden contener letras, números y guiones bajos (_).
# ✔ No pueden empezar con un número.
# ✔ No pueden usar símbolos especiales (@, $, -, #, etc.).
# ✔ Se recomienda usar snake_case (minúsculas + guiones bajos).

# ------------------------------------------------------------
# EJEMPLOS DE VARIABLES
# ------------------------------------------------------------

my_variable = "My string variable"
print(my_variable)

my_int_variable = 5
print(my_int_variable)

my_bool_variable = False
print(my_bool_variable)

# Podemos imprimir varias variables a la vez
print(my_variable, my_int_variable, my_bool_variable)

# ------------------------------------------------------------
# FUNCIÓN str() – CONVERSIÓN DE TIPOS
# ------------------------------------------------------------
# La función str() convierte un valor a cadena de texto.

my_int_variable = 5
print(my_int_variable)

my_int_to_str_variable = str(my_int_variable)
print(my_int_to_str_variable)
print(type(my_int_to_str_variable))  # Mostramos el tipo

# Python convierte automáticamente a str al usar print(),
# pero también podemos hacerlo manualmente:
print(my_variable, str(my_int_variable), my_bool_variable)

# ------------------------------------------------------------
# FUNCIÓN len()
# ------------------------------------------------------------
# len() se utiliza para contar la cantidad de elementos
# de un objeto (cadena, lista, tupla, diccionario, etc.)

print(len(my_variable))

# ------------------------------------------------------------
# VARIABLES EN UNA SOLA LÍNEA
# ------------------------------------------------------------
# Podemos declarar varias variables en una sola línea.
# Se puede hacer, pero no siempre es buena práctica.

name, surname, alias, age = "geraldin", "lopez", "geral", 34

print("Me llamo:", name, surname,
      ". Mi edad es:", age,
      "y mi alias es:", alias)

# ------------------------------------------------------------
# FUNCIÓN input()
# ------------------------------------------------------------
# input() permite recibir datos del usuario.
# El programa se detiene hasta que el usuario escribe algo.
# Siempre devuelve un dato de tipo str.

"""
first_name = input("¿Cuál es tu nombre?: ")
age = input("¿Cuántos años tienes?: ")
print(first_name)
print(age)
"""

# Se usa en programas que interactúan con el usuario
# desde la terminal o consola.

# ------------------------------------------------------------
# TIPADO DINÁMICO EN PYTHON
# ------------------------------------------------------------
# Las variables pueden cambiar de tipo dinámicamente.

name = 34      # Antes podría haber sido str
age = "geral"  # Antes podría haber sido int

# Python no tiene tipado fuerte estricto.
# El tipo depende del valor asignado.

# Esto puede generar errores si no se tiene cuidado:
# Ejemplo:
a = "1"
b = "2"
print(a + b)  # Resultado: "12" (concatena, no suma)

# ------------------------------------------------------------
# ¿PODEMOS FORZAR EL TIPO?
# ------------------------------------------------------------
# Podemos convertir valores manualmente usando:
# str(), int(), float(), bool()

address = str("Mi direccion")
address = 32
address = True
address = 2.2

print(type(address))

# El tipo dependerá del último valor asignado.