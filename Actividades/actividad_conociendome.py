#Parte 1 -- Datos Personales:
#Creamos variables
nombre = "Sergio"
#Miramos de que tipo son
print(type(nombre))
#Frases personalizadas
print("Hola, mi nombre es " + nombre)
edad = 22
print(type(edad))
print("Tengo " + str(edad) + " a nada de los 23")
estudiante = True
print(type(estudiante))
print("Estudio programación, por lo que a la pregunta de si soy estudiante la respuesta es " + str(estudiante))
#Cambiamos el valor de la variable estudiante a false 
estudiante = False
print(type(estudiante))
print("No estoy estudiando por lo que a si soy estudiante la respuesta es " + str(estudiante))

#Parte 2 -- Gustos Personales:
#1.
print("Dime 3 cosas que te gusten")
cosa1 = input("Primera cosa ")
cosa2 = input("Segunda cosa ")
cosa3 = input("Tercera cosa ")
#2.
gustos = [cosa1, cosa2, cosa3]
#3.
print("Tu lista de cosas es: " + str(gustos))
#4.
print(len(gustos))
#5.
gustos_modificados = [gustos * 2]
#6.Lo que puedo observar es que coge todos los elementos en orden y luego los vuelve a mostrar,
#en vez de coger el 1r y dulicarlo y así sucesivamente.
print(gustos_modificados)

#Parte 3 -- Comidas Favoritas
#1.
comidas_favoritas = ("pizza", "macarrones", "tortilla")
#2.
print("Mis comidas favoritas son: " + str(comidas_favoritas))
#3.Las tuplas no dejan modificar sus elementos una vez introducidos son inmutables
#comidas_favoritas[1] = "Arroz"
#4.
print(len(comidas_favoritas))

#Parte 4 -- Conjunto de números
#1.2.
numeros = {1, 2, 2, 3, 4, 4, 5}
#3.Los valores duplicados se eliminan al verse o solo se muetsra 1 vez el mismo valor
print("El set de números es: " + str(numeros))
#4.5.
numeros = numeros | {6}
#6.
print("El set de números es: " + str(numeros))
#7.
#En python los sets son colecciones de elementos únicos, cuando se agrega un elemento python verifica si ya existe
#si existe, no lo agrega, pero si no existe, lo agregaa.
#Los sets son perfectos para la unión o eliminación de datos duplicados.

#Parte 5 -- Tipos de Datos y Resumen
#1.
print(type(nombre))
print(type(gustos))
print(type(comidas_favoritas))
print(type(numeros))
#2.3.
resumen = [gustos, comidas_favoritas, numeros]
#4.
print("La lista de resumen da lo siguiente: " + str(resumen))
#Al crear una lista con los diferentes tipos no pasa absolutamente nada, es decir
#crea la lista y muestra los datos como los darian los otros tipos individualmente.

#Parte 6 -- Reto de lógica
#1.2.3.4.
if edad < 18:
    print("Eres menor de edad")
elif edad >= 18 & edad <= 30:
    print("Eres joven")
else:
    print("Eres adulto")
#Basicamente el codigo compara la edad dada al principio (22) con otros numeros enteros
#Para saber si estamos en una etapa u otra, el simbolo "& and" es para decirle si edad es myor a 18 y edad es menor a 30
#el simbolo "| or" también serviria en este caso al comparar.

#Parte 7 -- Reflexiona
#1. Los input devuelven valores de tipo string, da igual que el usuario envie números o letras
#2. Set no muestra duplicados ya que python verifica si el elemento ya existe, y si ve que si existe lo omite.
#3. La diferencia es que las listas se pueden modificar y las tuplas son inmutables, es decir, no se pueden modificar.
#4. No pasaría nada, ya que Set es una lista desordenada de elementos, no tendría un efecto visible.
#5. Es su función y para eso fueron diseñadas, en caso de querer una lista de elementos que no se puedan modíficar creas una tupla, si quieres
#  poder modificarla creas una lista.
#6. Permite eliminar elementos repetidos de forma automática, permite buscar elementos de forma más rápida y también generan un código más limpio.
#7. Se usa ese orden ya que evitan evaluaciones innecesarias y conflictos lógicos.

