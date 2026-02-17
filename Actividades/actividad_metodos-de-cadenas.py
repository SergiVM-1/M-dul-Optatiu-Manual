#Objetivo: Practicar el uso de los métodos:

#capitalize(), upper(), count(), isnumeric(), lower(), isupper(), startswith()

#Escribe un programa en Python que almacene una palabra en la variable language y muestre por pantalla la siguiente
#información utilizando métodos de cadenas:

language = "palabra"
print(language)

#1. La palabra con la primera letra en mayúscula.
print(language.capitalize())

#2. La palabra completamente en mayúsculas.
print(language.upper())

#3. Cuantas veces aparece la letra en la palabra
print(language.count("a"))

#4. Si la palabra está formada únicamente por números
print(language.isnumeric())

#5. Una comprobación numérica usando el texto "1"
language2 = "123"
print(language2.isnumeric())
#6. La palabra en minusculas
print(language.lower())
#7.Si la palabra está completamente en mayusculas
print(language.isupper())
#8. Si la palabra comienza con "py"
print(language.startswith("py"))