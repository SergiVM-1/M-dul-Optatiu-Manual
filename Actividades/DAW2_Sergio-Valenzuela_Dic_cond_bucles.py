#Parte 1 – Crear alumnos
alumnos = {}

alumnos["Sergio"] = {
    "edad" : 23,
    "curso" : "DAW2",
    "lenguajes" : {"Python", "Java"},
    "nota" : 7
}

alumnos["Fernando"] = {
    "edad" : 31,
    "curso" : "DAW1",
    "lenguajes" : {"Java"},
    "nota" : 5
}

alumnos["Joana"] = {
    "edad" : 23,
    "curso" : "DAW2",
    "lenguajes" : {"Python", "JavaScript", "Java"},
    "nota" : 9
}

#Parte 2 – Mostrar alumnos
print(alumnos["Sergio"])
print(alumnos["Fernando"])
print(alumnos["Joana"])

print()
#Parte 3 – Condicionales sobre notas
alumno1 = alumnos["Sergio"]
alumno2 = alumnos["Fernando"]
alumno3 = alumnos["Joana"]

print("La nota del primer alumno es " + str(alumno1["nota"]))
if alumno1["nota"] < 5 :
    print("Suspenso")
elif alumno1["nota"] >= 5 and alumno1["nota"] < 7:
    print("Aprobado")
elif alumno1["nota"] >= 7 and alumno1["nota"] <9:
    print("Notable")
else:
    print("Sobresaliente")

print("La nota del segundo alumno es " + str(alumno2["nota"]))
if alumno2["nota"] < 5 :
    print("Suspenso")
elif alumno2["nota"] >= 5 and alumno2["nota"] < 7:
    print("Aprobado")
elif alumno2["nota"] >= 7 and alumno2["nota"] <9:
    print("Notable")
else:
    print("Sobresaliente")

print("La nota del tercer alumno es " + str(alumno3["nota"]))
if alumno3["nota"] < 5 :
    print("Suspenso")
elif alumno3["nota"] >= 5 and alumno3["nota"] < 7:
    print("Aprobado")
elif alumno3["nota"] >= 7 and alumno3["nota"] <9:
    print("Notable")
else:
    print("Sobresaliente")

print()

#Parte 4 – Filtrar alumnos
filtrados = {}

for nombre, datos in alumnos.items():
    if datos["edad"] > 18 and datos["nota"] >= 7:
        filtrados[nombre] = datos

print(filtrados)

#Parte 5 – While con menú
while True:
    print("\n--- MENÚ ---")
    print("1. Mostrar alumnos")
    print("2. Buscar alumno")
    print("3. Añadir alumno")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    # Mostrar alumnos
    if opcion == "1":
        for nombre, datos in alumnos.items():
            print(nombre, "->", datos)

    # Buscar alumno
    elif opcion == "2":
        nombreAlumno = input("Introduce el nombre del alumno: ")
        if nombreAlumno in alumnos:
            print(alumnos[nombreAlumno])
        else:
            print("Alumno no encontrado")

    # Añadir alumno
    elif opcion == "3":
        nombre = input("Nombre del nuevo alumno: ")
        edad = int(input("Edad del nuevo alumno: "))
        curso = input("Curso del nuevo alumno: ")
        lenguajes = set(input("Lenguajes (separados por comas): ").split(","))
        nota = int(input("Nota media del nuevo alumno: "))

        alumnos[nombre] = {
            "edad": edad,
            "curso": curso,
            "lenguajes": lenguajes,
            "nota": nota
        }

        print("Alumno registrado correctamente")

    # Salir
    elif opcion == "4":
        print("Saliendo del programa")
        break

    else:
        print("Opción no válida")


