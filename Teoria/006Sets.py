#Permiten almacenar valores únicos, no admiten elementos repetidos.
#Los conjuntos no mantienen un orden definido, por lo que aparece en diferente posición cada vez que se ejecuta el programa
#Si usas llaves {} vacías pyton interpreta la creación de un diccionario
#Para crear un set vacio hay que hacer set()

my_set = set() #crea conjunto vacio
my_oter_set = {} #crea dccionario

print(type(my_set))
print(type(my_oter_set))
my_oter_set = {"Sergio", "Valenzuela", 22}

print(type(my_oter_set))

#len sirve para mirar el tamaño del conjunto
print(len(my_oter_set))

#La diferencia com listas y tuplas es que el set no mantiene el orden, las otras 2 si
#es por este motivo que no podemos recoger elementos por indice
print(my_oter_set)

#Otra diferencia es que set no reconoce elementos repetidos, aunque añada otra vez el nombre, no lo mostrará
my_oter_set.add("Sergio")
print(my_oter_set)

#Se puede comprobar si tenemos X elemento dentro del set
print("Sergio" in my_oter_set)

#Para eliminar un elemento especifico usamos el método .remove()
my_oter_set.remove("Sergio")
print(my_oter_set)

#Si queremos limpiar el set se usa el método .clear()
my_oter_set.clear()
print(my_oter_set)

#Para eliminarlo por completo usamos el método del
del my_oter_set
#print(my_oter_set) dará error ya que ya no existe

#También se puede pasar el set a lista usando el list
my_set = {"Sergio", 22}
my_list = list(my_set)
print(my_list[0])

#Para unir dos conjuntos o 2 set en un nuevo conjunto/set usamos el método .union()
my_oter_set = {22, 13, 20}
my_new_set = my_set.union(my_oter_set)
print(my_new_set)



