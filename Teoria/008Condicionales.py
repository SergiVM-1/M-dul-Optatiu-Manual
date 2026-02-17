#Estructuras que permiten que el código tome un camino u otro
#Fundamental para controlar el flujo y lógica del progaramador

my_condition = True

if my_condition:
    print("Se ejecuta la condición del if")

print("La ejecución contiuna")
#En python no se delimitan con llabes {} como en otros lenguajes, py usa identación, es decir, espacion o tab al inicio de la linea
#La identación es obligatoria y ayuda a ver que lineas son del if

my_condition = 5*2
print("my_condition = 5*2 = 10")
#Si la condición no se cumple el código continua sin mostrar su resultado
if my_condition == 11:
    print("Se ejecuta la condición del 2nd if")

print("El programa continua sin ver la 2nd condicion")

#Con el else decimos que si el if es falso se muestre el else

if my_condition > 10:
    print("Es mayor que 10")
else:
    print("Es menor a 10")

print("La ejecución continua")

#Tmb podemos tener más de una condición dentro del if usando operadores lógicos como and, or, not
if my_condition > 10 and my_condition < 20:
    print("ES mayor a 10 y menor a 20")
else:
    print("Es menor o igual a 10 o mayor o igual a 20")

print("La ejecución continua")

#Que es elif, queremos comprobar más de una condición
if my_condition > 10 and my_condition < 20:
    print("Es mayor a 10 y menor a 20")
elif my_condition == 1:
    print("Es igual a 1")
else:
    print("Es menor o igual a 10 o mayor o igual a 20")

print("La ejecución continua")

#String vacio en condicional
my_string = ""
if my_string  == "":
    print("My cadena de texto esta vacia")

#Uso de condicionales con strings
my_string == "Mi cadena de texto"
if not my_string:
    print("Mi cadena de texto esta vacia")