#El apartado 007 trata de diccionarios, el diccionario es una estructura de datos que almacena info mediante claves.
#Para crear un diccionario usamos .dict
#La clave o id debe ser unica 
my_other_dict = {
    "Nombre": "Sergio",
    "Apellido": "Valenzuela",
    "Edad": 23,
    1: "python"
} #Clave nombre - el valor 
print(my_other_dict)

my_dict = {
    "Nombre": "Sergio",
    "Apellido": "Valenzuela",
    "Edad": 23,
    "Lenguaje": {"Python", "Swift", "Kotlin"},
    "1": "algun python"
}
print(my_dict)

#Lenght cuenta cuantas claves tiene el dict no cuantos valores hay dentro de estos, no cuenta lo que se ve visualmente, sino los elementos
#reales dentro
print(len(my_other_dict))
print(len(my_dict))

#Una de las ventajas es que nos permiten acceder directamente a un valor accediendo a su clave
print(my_dict["Nombre"])

#También se puede modificar un valor que este asociado a una clave
my_dict["Nombre"] = "Sergi"
print("Nuevo nombre modificado: ", my_dict["Nombre"])

#Para agregar una nueva clave a un dict:
my_dict["Calle"] = "Calle nou"
print(my_dict)

#Para elmimniar un elemento concreto (si no especificamos se borra todo el dict)
del my_dict["Calle"]

#Que pasa si usamos in en un dict?
print("Sergi" in my_dict)
#Busca la clave, como Sergio es un valor y no una clave da also
print("Nombre" in my_dict)
#Da true ya que Nombre si es una clave

#Otros metodos son items() devuelve pares clave-valor / keys() solo claves de dict / values() solo devuelve valores de dict
print(my_dict.items())
print(my_dict.keys())
print(my_dict.values())

#fromkeys() no resulta muy útil ya que no conserva los datos del dict original, siempre crea un dict nuevo desde cero
my_new_dict = my_other_dict.fromkeys(("Nombre", 1)) #crea un nuevo dict con esas claves y valor none
print(my_new_dict)
#Puede ser útil cuando se crea un nuevo dict utilizando todas las claves del dict original.

#También podemos generar todas las claves en una sola linea de código en vez de tener que escribir 1 a 1
my_new_dict = dict.fromkeys(my_dict)
print(my_new_dict) #Sigue con valores none
#dict.fromkeys crea un nuevo diccionario con todas las claves de otro dict y asigna el mismo valor a todas
#my_new_dict = dict.fromkeys(my_dict, "Sergio")

