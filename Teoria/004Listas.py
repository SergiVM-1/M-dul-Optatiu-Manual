#Listas
my_list = [35,24,62,52,30,30,17]

print(my_list) #Muestra la lista
print(len(my_list)) #Muestra a cantidad de elementos en la lista

#lista con distintos datos
my_other_list = [22, 1.77, "Sergio", "Valenzuela"]

#para saber el elemento especifico
print(my_other_list[0])

#Para dar el último elemento
print(my_other_list[-1])

#El metodo count devuelve la cantidad de veces que sale x elemento 
print(my_list(30))

#Se pueden asignar los valores de la lista a distintas variables (desempaquetado)
#se asigna por posición y no por tipo
age, height, name, surname = my_other_list

#tambien se puede hacer accediendo directamente a las posiciones (útil cuando solo necesitamos algunos valores o para reorganizar)
name, height, age, surname = my_other_list[2], my_other_list[1], my_other_list[0], my_other_list[3]

#Se pueden concatenar listas (no se puede hacer entre lista y otro tipo de dato)
print(my_list + my_other_list)

#Agregar datos a la lista
my_other_list.append("Ilerna")
print(my_other_list)

#.insert() deja inserta en un lugar exacto
my_other_list.insert(1, "Amarillo")
print(my_other_list)

#Las estructuras son mutables, por lo que podemos cambiar el valor
my_other_list[1] = "Rojo"
print(my_other_list)

#.remove elimina el primer elemento que coincida
my_list.remove(30)
print(my_list)

#.pop slimina elementos de una lista, trabaja con el indice del elemento y devuelve el valor eliminado
print(my_list.pop(2))

#del elimina elementos de una lista indicando su posicion pero no devuele el valor eliminado
del my_list[2]

#.clear vacia completamente la lista pero la mantiene creada
my_list.clear()
print(my_list)

#.copy permite copiar/duplicar la lista sin modificar la original
my_new_list = my_list.copy()

#.reverse invierte el orden de los elementos de la lista
my_other_list.reverse()
print(my_other_list)

#.sort ordena los elementos de la lista de menor a mayor

#  
