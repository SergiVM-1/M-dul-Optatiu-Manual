#Genera 5 casos de prioridad de operadores
#1. solo con and, or y ()
print((15 > 5 and 6 > 3) or (15 > 6 and 6 < 3)) #true ya que una de las comparaciones del or que se comparan con and es cierta
print(15 - 2 == 13 and "Hola" != "Python") #true
print(("Hola" < "Python" or 1 < 2) and 10 < 20) #true
print(("Hola" != "Python" and 2 > 4) or 3 < 4) #true ya que una de las condiciones del or es cierta aunque las del and dentro del parentesis no lo sean
print(("Hola" != "Python" and 2 > 4) and 3 < 4) #false ya que una de las condiciones del and de dentro del parentesis no se cumple

#2. con not
print()   
print(not(15 > 5) and 10 < 20) #false ya que el not altera el resultado 
print(not("Hola" == "Python") and "Hola" == "Python") #false ya la condición del and no se cumple
print(not(1 < 2) or not(10 < 20)) #False ya que altera el resultado
print(not(15 < 10) and 10 > 5) #True ya que hacer que una de la condición que deberia ser false pase a true y por lo tanto ambas se cumplan
print(not("Hola" == "Python") and not(1 == 2)) #True ya que hace que ambas condiciones se cumplan con el not
