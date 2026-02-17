#Definición de una clase:
#Nos pèrmite definir un objeto desde su creación hasta su uso
#Puede contener atributos - describe la propiedad del objeto
#Métodos - acciones que el objeto puede realizar
#pass indica que no tiene contenido(así nos evitamos error)
class MyEmptyPerson:
    pass

#Diferencia entre clase y objeto:
print(MyEmptyPerson)
#Muestra la definición de la clase
print(MyEmptyPerson())
#Crea un objeto a partir de la clase

#Uso de constructor
class Person:
    def __init__(self, name, surname):
        pass
#El método init se ejecuta automátiamente después de crear un objeto de la clase
#y permite inicializar los atributos del objeto desde el momento de su creación

#uso del self y asignación de atributos:
#Con el self trabajamos directamente con la instancia del objeto
class Person:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

#Creación del objeto // el objeto almacena internamente los valores(name, surname)
my_person = Person("Sergio", "Valenzuela")
print(f"{my_person.name} {my_person.surname}")

#Un atributo puede tener o asignar cualquier tipo de datos

#otro ejemplo y su uso
class Person:
    def __init__(self, name, surname):
        self.full_name = f"{name} {surname}"

    def walk(self):
        print(f"{self.full_name} está caminando")
    
#Crear objeto  
my_person = Person("Sergio", "Valenzuela")
#Mostrar el atributo
print(my_person.full_name)
#Ejecutar el método
my_person.walk()

#Modificación de un atributo después de crear un objeto
#Crear objeto  
my_person = Person("Sergio", "Valenzuela")
#Mostrar el atributo
print(my_person.full_name)
#Ejecutar el método
my_person.walk()
#Modificar directamente el atributo
my_person.full_name = "Andrés (El loco de los gatos)"
#Volver a mostrar el atributo
print(my_person.full_name)
#Volver a ejecutar el método
my_person.walk()
#En python los atributos se pueden modificar desde fuera de la clase, son públicos por defecto.



