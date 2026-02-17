#Una tupla es una estructura similar a una lista, pero sus elementos no se
#pueden modificar, es decir, son inmutables.

#Creación de tupla:
my_tuple = tuple()
my_other_tuple = ()

my_tuple = (22, 1.77, "Sergio", "Valenzuela")
print(my_tuple)

#Las tuplas permiten acceder a sus elementos mediante el indice
print(my_tuple[0])
print(my_tuple[-1])

#Si creamos la tupla con corchetes Python entenderá que estamos creando una lista,
#la tupla se crea con parentesis
my_list = list[1, 2, "sergio", "valenzuela"]
print(type(my_list))
print(type(my_tuple))

#El método .count() funciona igual que en las listas, sirve para contar
#cuantas veces aparece el valor dentro de la estructura
print(my_tuple.count(22))

#El método .index() sirve para encontrar la posición de un elemento
print(my_tuple.index(22))

#No podemos cambiar ni agregar elementos ya que son inmutables, saltará error
#my_tuple[1] = 1.80
#print(my_tuple)

#Concatenación de tuplas: 
#Aunque no se pueden modificar, se pueden unir, con el operador +
my_sum_tuple = my_tuple + my_other_tuple
print(my_sum_tuple)

#Como cambiar una tupla a lista usando el constructor List()
#Su uso no es de lo más correcto, pero permitiría cambiar sus valores
my_tuple = list(my_tuple)
print(type(my_tuple))

my_tuple[2] = "Ilerna"
my_tuple.insert(1, "Azul")
print(my_tuple)
#lo volvemos a tupla
my_tuple = tuple(my_tuple)
print(my_tuple)
print(type(my_tuple))

#operador del sirve para eliminar elementos o variables, en una tupla la borra por completo
#si quieres eliminar el contenido pero guardar la variable es usando .clear()
#del my_tuple[2] == error ya que no deja borrar elemento por indice
del my_tuple #correcto ya que elimina completo