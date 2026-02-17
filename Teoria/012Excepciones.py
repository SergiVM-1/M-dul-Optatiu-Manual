# ------------------------------------------------------------
# ¿Qué son las excepciones?
# ------------------------------------------------------------
# En programación es normal encontrar errores.
# Ningún programa está libre de fallos.
#
# Python incluye mecanismos para detectar, controlar
# y gestionar errores sin que el programa se detenga
# inesperadamente.

# ============================================================
# ESTRUCTURA GENERAL
# ============================================================
# try     → Intenta ejecutar el código
# except  → Se ejecuta si hay error
# else    → Se ejecuta si todo va bien
# finally → Se ejecuta siempre

# Truco para recordarlo:
# TRY     → Lo intento
# EXCEPT  → Si falla, lo controlo
# ELSE    → Si todo va bien, continúo
# FINALLY → Se ejecuta sí o sí

# ============================================================
# PROBLEMA DE TIPOS DE DATOS
# ============================================================

numberOne = 5
numberTwo = "1"

# Esto genera error (int + str)
# print(numberOne + numberTwo)

# En programas grandes, este tipo de error
# puede detener funcionalidades completas.
#
# Por eso es importante:
# - Controlar tipos de datos
# - Validar información
# - Manejar excepciones

# ============================================================
# TRY / EXCEPT
# ============================================================

try:
    print(numberOne + int(numberTwo))
    print("No se ha producido un error")
except:
    print("Se ha producido un error")

# Si ocurre un error:
# - El programa no se detiene
# - Se ejecuta el bloque except

# ============================================================
# TRY / EXCEPT / ELSE / FINALLY
# ============================================================

try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")

except:
    print("Se ha producido un error")

else:
    print("La ejecución continúa correctamente")

finally:
    print("Fin del bloque de control de excepciones")

# Resumen:
# except  → Controla errores
# else    → Opcional (si no hay error)
# finally → Opcional (siempre se ejecuta)

# finally se usa normalmente para:
# - Cerrar archivos
# - Cerrar conexiones
# - Liberar recursos

# ============================================================
# EXCEPCIONES POR TIPO
# ============================================================
# Podemos capturar errores específicos.

try:
    print(numberOne + numberTwo)

except ValueError:
    print("Se ha producido un ValueError")

except TypeError:
    print("Se ha producido un TypeError")

# Esto permite un control más preciso de los errores.

# ============================================================
# CAPTURAR INFORMACIÓN DEL ERROR
# ============================================================

try:
    print(numberOne + numberTwo)

except ValueError as error:
    print(error)

except Exception as my_random_error_name:
    print(my_random_error_name)

# Exception es la clase base de la mayoría de errores.
# Permite capturar cualquier excepción no controlada antes.

# Guardar el error en una variable permite:
# - Mostrar el mensaje real
# - Registrar el error
# - Analizar qué ocurrió