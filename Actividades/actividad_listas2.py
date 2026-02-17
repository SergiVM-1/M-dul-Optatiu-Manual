#2.3.Declara listas precios y empleados
precios = [10, 3.8, 4, 25, 10, 7.5]
empleado = ["Sergio", 22, "Entrenador", "Polinya"]

#4.
print(precios)
print(empleado)
print(len(precios))
print(len(empleado))
print(type(precios))
print(type(empleado))

#5.
print(empleado[0])
print(empleado[2])
print(empleado[-1])
print(empleado[-2])

#6.
empleado[-1] = "Barcelona"
print(empleado)

empleado.append("RRHH")
print(empleado)

empleado.insert(1, 5)
print(empleado)

#7.
precios.remove(precios[1])
print(precios)
print(precios.pop(-1))
print(precios)
del precios[1]
print(precios)

#8.
datos_empresa = empleado + precios
print(datos_empresa)

#9.
precios.count(10)
precios2 = precios.copy()  
precios.clear()
print(precios)
print(precios2)

#10.
ventas = [1, 5, 3, 2, 7, 8, 10]
print(ventas)
ventas.sort()
print(ventas)
ventas.reverse()
print(ventas)

#11.
lenguajes = ["Python", "JavaScript", "Go", "Rust"]
print("Lista original:", lenguajes, type(lenguajes))

print("Primeros dos lenguajes ([:2]):", lenguajes[:2])

lenguajes[2] = "C"
print("Después del cambio:", lenguajes)

lenguajes.append("Swift")
print("Después de append('Swift'):", lenguajes)

lenguajes.pop(0)
print("Después de pop(0):", lenguajes)