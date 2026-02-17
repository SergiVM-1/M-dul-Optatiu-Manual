# ------------------------------------------------------------
# ¿Qué es un operador?
# ------------------------------------------------------------
# Un operador es un símbolo o palabra especial que realiza
# una operación entre uno o más valores (operandos).

# ------------------------------------------------------------
# TIPOS DE OPERADORES
# ------------------------------------------------------------
# 1. Aritméticos: +  -  *  /  %  **  //
# 2. Asignación: =  +=  -=  *=  /=  %=
# 3. Comparación: ==  !=  >  <  >=  <=
# 4. Lógicos: and  or  not
# 5. Bit a bit: &  |  ^  ~  <<  >>
# 6. Membresía: in  not in
# 7. Identidad: is  is not

# ============================================================
# OPERADORES ARITMÉTICOS
# ============================================================

print(3 + 4)   # Suma
print(3 - 4)   # Resta
print(3 * 4)   # Multiplicación
print(3 / 4)   # División (resultado decimal)

# ------------------------------------------------------------
# MÓDULO (%)
# Devuelve el residuo (resto) de una división.
# ------------------------------------------------------------

print(10 % 3)  # Resultado: 1

# ------------------------------------------------------------
# DIVISIÓN ENTERA (//)
# Devuelve solo la parte entera (floor division).
# ------------------------------------------------------------

print(10 // 3)  # Resultado: 3

# ------------------------------------------------------------
# POTENCIACIÓN (**)
# Eleva un número a una potencia.
# ------------------------------------------------------------

print(2 ** 3)  # Resultado: 8

# ============================================================
# OPERADORES CON STRINGS
# ============================================================

# El operador + concatena textos
print("Hola " + "Python")

# El operador * repite texto (solo con enteros)
print("Hola " * 3)

# No se puede multiplicar texto por decimal
# print("Hola" * 2.5)  # ❌ Error

# Solución: convertir a entero
my_float = 2.5 * 2
print("Hola " * int(my_float))

# No se pueden mezclar tipos directamente
# print("Hola " + 5)  # ❌ Error

# Solución:
print("Hola " + str(5))

# ============================================================
# OPERADORES DE COMPARACIÓN
# ============================================================

print(3 > 4)
print(3 < 4)
print(3 >= 4)
print(3 <= 4)
print(3 == 4)
print(3 != 4)

# Las comparaciones devuelven siempre True o False.

# ------------------------------------------------------------
# COMPARACIÓN ENTRE STRINGS
# ------------------------------------------------------------
# Se comparan carácter por carácter según Unicode (ASCII).
# Las mayúsculas y minúsculas tienen valores distintos.

print("Hola" > "Python")
print("Hola" < "Python")
print("Hola" == "Hola")
print("Hola" != "Python")

# También podemos comparar longitudes:
print(len("aaaa") > len("abaa"))

# ============================================================
# OPERADORES LÓGICOS
# ============================================================

# and  → True si ambas condiciones son verdaderas
# or   → True si al menos una es verdadera
# not  → Invierte el valor lógico

print(3 < 4 and "Hola" < "Python")
print(3 < 4 or "Hola" > "Python")
print(not 3 > 4)

# ------------------------------------------------------------
# PRIORIDAD DE OPERADORES LÓGICOS
# ------------------------------------------------------------
# Orden de evaluación:
# 1. Paréntesis ()
# 2. not
# 3. and
# 4. or

print(3 < 4 or ("Hola" > "Python" and 4 == 4))