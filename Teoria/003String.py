#String
my_string = "Mi String"
my_other_string = "Mi otro String"

print(len(my_string)) #9
print(len(my_other_string)) #14

print(my_string + my_other_string) #Concatena los String uno detrás del otro sin espacios entre medias
print(my_string + " " + my_other_string) #Lo concateno pero con un espacio en blanco entre medias

my_new_line_string = "Este es un String \n con un salto de linea"
print(my_new_line_string) #Para hacer un salto de linea se utiliza "\n" dentro de la cadena
my_tab_string = "Este es un String \t con una tabulación"
print(my_tab_string) #Para tabular se utiliza "\t" dentro de la cadena
my_scape_string = "Este es un String con \\ una barra invertida"
print(my_scape_string) #Para la barra invertida se utiliza la doble barra invertida dentro de la cadena "\\"

#Formateo de cadenas
name, surname, age = "Sergio", "Valenzuela", 22
print("Mi nombre es " + name + " " + surname + " y tengo " + str(age) + " años") #Para concatenar numeros en texto hay que poner "str()" para convertirlo a String

#Formateo con el operador %
print("Mi nombre es %s %s y tengo %d años" %("Sergio", "Valenzuela", 22)) #Se puede cncatenar de esta manera que proviene del lenguaje C

#Formateo con .format
print("Mi nombre es {} {} y tengo {} años".format(name, surname, age)) #También se puede formatear de esta otra manera

#Formateo moderno con f-strings (es la forma más rápida y práctica )
print(f"Mi nombre es {name} {surname} y tengo {age} años")

#Desempaquetado de caracteres en Python
lenguage = "Python"
a, b, c, d, e, f = lenguage
print(a) #Hace referencia a la posición de la p de python
print(e) #Hace referencia a la posición de la o de python

#División (String) de cadenas
language_slice = lenguage[1:3]
print(language_slice)