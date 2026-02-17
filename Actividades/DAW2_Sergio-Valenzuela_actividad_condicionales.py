#1.
horas_trabajadas = 6
print("EL trabajador ha hecho hoy un total de" , horas_trabajadas , "horas de trabajo.")
print()
if horas_trabajadas > 0:
    print("Las horas fueron registradas correctamente")
    print()

#2.
hora_llegada = "14:03"
print("EL trabajador llego hoy a las" , hora_llegada)
print()
if hora_llegada == "14:00":
    print("EL trabajador llego a tiempo")
    print()
else:
    print("El trabajador llego con retraso")
    print()

#3.
horas_trabajadas_dia = 8
print("Hoy el trabajador hizo una jornada de" , horas_trabajadas_dia , "horas")
print()
if horas_trabajadas_dia > 0 and horas_trabajadas_dia < 12:
    print("El trabajador realizo una cantidad de horas aceptadas para el registro")
    print()
else: 
    print("No se pueden registrar esa cantidad de horas")
    print()

#4.
minutos_retraso = 7
print("EL trabajador tiene un total de" , minutos_retraso , "minutos de retraso el dia de hoy")
print()
if minutos_retraso > 0 and minutos_retraso <= 5:
    print("Tienes un retraso leve, que no se repita")
    print()
elif minutos_retraso > 5 and minutos_retraso <= 10:
    print("Tienes un retraso medio, al proximo tendras que trabajar extra")
    print()
else:
    print("Tienes un retraso grave, ven al despacho del director")
    print()

#5.
motivo_ausencia = "Medico"
print("El motivo de la ausencia fue" , motivo_ausencia)
print()
if motivo_ausencia  == "":
    print("My cadena de texto esta vacia")
    print()
else:
    print("El motivvo de la ausencia se ha registrado correctamente")
    print()

#6.
hora_salida = "20:00"
print("La hora de salida del trabajador es a las" , hora_salida)
print()
if not hora_salida:
    print("No se puede registrar la salida")
    print()
else:
    print("La salida se ha registrado correctamente")
    print()