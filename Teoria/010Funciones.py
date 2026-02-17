#Una función es un bloque de codigo reutilizable para una tarea especifica
#Código más limpio y division en partes pequeñas de un problema grande

#La función se define con la palabra def
def my_function():
    print("Esto es una función")
#Cuando queramos ejecutar la operación lllamamos la funcion
my_function()

#Permite cambiar los valores sin modificar el código interno
def sum_two_values(first_number, second_number):
    print(first_number + second_number)

sum_two_values(5, 7)
sum_two_values(54754, 71231)
sum_two_values(1.4, 5.2)
#Las anotaciones de tipo(type int) no obligan a python a cumplir el tipo

#Funciones con return, no muestra en pantalla, sino que devuelve y se usa más adelante
def sum_two_values_with_return(first_value, second_value):
    return first_value + second_value

sum_two_values_with_return(10, 5)
#guardamos el valor devuelto y lo mostramos por pantalla
my_result = sum_two_values_with_return(10, 5)
print(my_result)

#Funciones con varios parametros y f-strings
def print_name(name, surname):
    print(f"{name} {surname}")

print_name("Sergio", "Valenzuela")

#Funciones con parámetros por defecto

#Que significa ·text
#El simbolo * indica a la función que puede recibir un número
#variable de argumentos que se almacenan en una tupla llamada text
def print_name_with_default(name, surname, alias="Sin alias"):
    print(f"{name} {surname} {alias}")

print_name_with_default("Sergio", "Valenzuela")

#*args permite recibir muchos parametros sin saber cuantos serán
#cada texto se procesa dentro del bucle for y se convierte a mayusculas mostrando upper

