# ------------------------------------------------------------
# ¿Qué es un loop?
# ------------------------------------------------------------
# Un loop o bucle permite repetir un bloque de código
# mientras se cumpla una condición o mientras haya
# elementos que recorrer.
#
# Evita repetir el mismo código manualmente.

# ============================================================
# TIPOS DE BUCLES
# ============================================================
# 1. while
# 2. for

# ============================================================
# BUCLE WHILE
# ============================================================
# Se ejecuta mientras la condición sea True.

# ⚠ Si la condición nunca cambia → bucle infinito.

# ❌ Ejemplo incorrecto (bucle infinito):
# my_condition = 0
# while my_condition < 10:
#     print(my_condition)

# ✔ Ejemplo correcto:
my_condition = 0
while my_condition < 10:
    print(my_condition)
    my_condition += 2   # La condición cambia

# ------------------------------------------------------------
# WHILE CON ELSE (característica propia de Python)
# ------------------------------------------------------------
# El else se ejecuta cuando el bucle termina de forma natural
# (no por break).

my_condition = 0
while my_condition < 10:
    print(my_condition)
    my_condition += 2
else:
    print("La condición ya no se cumple")

print("La ejecución continúa")

# ------------------------------------------------------------
# WHILE + IF
# ------------------------------------------------------------
# El while repite.
# El if evalúa condiciones dentro del bucle.

my_condition = 0
while my_condition < 20:
    my_condition += 1
    if my_condition == 15:
        print("Mi condición es 15")
    print(my_condition)

# ------------------------------------------------------------
# BREAK
# ------------------------------------------------------------
# break detiene el bucle inmediatamente,
# aunque la condición siga siendo True.

my_condition = 0
while my_condition < 20:
    my_condition += 1
    if my_condition == 15:
        print("Se detiene la ejecución")
        break
    print(my_condition)

print("La ejecución continúa")

# ============================================================
# BUCLE FOR
# ============================================================
# Se usa para recorrer colecciones:
# listas, tuplas, sets y diccionarios.

# LISTA
my_list = [35, 24, 62, 52, 30, 17]
for element in my_list:
    print(element)

# SET
my_set = {"geral", "Molopez", 35}
for element in my_set:
    print(element)

# TUPLA
my_tuple = (35, 1.77, "geral", "lopez")
for element in my_tuple:
    print(element)

# DICCIONARIO (por defecto recorre las claves)
my_dict = {"Nombre": "geral", "Apellido": "lopez", "Edad": 35}
for element in my_dict:
    print(element)

# Recorrer solo valores
for value in my_dict.values():
    print(value)

# Recorrer clave y valor
for key, value in my_dict.items():
    print(key, value)

# ------------------------------------------------------------
# CONTINUE
# ------------------------------------------------------------
# continue salta la iteración actual
# y pasa a la siguiente.

for element in my_dict:
    if element == "Edad":
        continue
    print(element)

# ------------------------------------------------------------
# FOR CON ELSE
# ------------------------------------------------------------
# El else se ejecuta si el bucle termina
# sin interrupción (sin break).

for element in my_dict:
    print(element)
else:
    print("El bucle for ha finalizado")

# ============================================================
# NOTA IMPORTANTE
# ============================================================
# - break se usa cuando necesitamos salir del bucle antes.
# - continue solo cuando mejora la claridad del código.
# - El else en bucles es una característica de Python,
#   pero no se usa con mucha frecuencia en proyectos reales.
# - Es importante conocer estas estructuras, pero no abusar de ellas.