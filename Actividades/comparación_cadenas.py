print("hola" > "Python")
print("hola" < "Python")
print("hola" >= "Python")
print("hola" <= "Python")
print("hola" == "Python")
print("hola" != "Python")

print(ord("H"))
print(ord("P"))

#1. ¿Qué resultado obtuviste en cada comparación?
#False, True, False, True, False, True.

#2. ¿Por qué &quot;Hola&quot; &lt; &quot;Python&quot; devuelve True y &quot;Hola&quot; &gt; &quot;Python&quot; devuelve
#False?
#Da estos resultados ya que la cadena "Hola" es más pequeña que la cadena "Python", y lo que esta haciendo es comparar las 2.

#3. ¿Qué sucede si cambias &quot;Hola&quot; por &quot;hola&quot; (con minúscula)?
#Los resultados cambian a True, False, True, False, False, True.

#4. ¿Por qué &quot;Hola&quot; == &quot;hola&quot; da False aunque parecen iguales?
#Porque es case sensitive, significa que importan las letras en mayuscula y minusula, entonces aunque sea la misma palabra al una tener mayuscula es distinta.

#5. ¿Qué crees que hace Python internamente para comparar dos textos?
#Compara el tipo de dato y luego compara caracter por caracter, entonce si difiere es false, si es lo mismo es true

#6. Escribe en el intérprete lo siguiente y anota el resultado:
#7.print(ord("H")) == 72 // 8.print(ord("P")) == 80
#¿Qué representan esos números?
#Basicamente cada caracter esta asociado a un valor entero único y este numero lo representa en la tabla ASCII.

#9. Cambia las palabras y prueba con ejemplos como:


#10. print(&quot;a&quot; &lt; &quot;b&quot;)
print("a" < "b")
#True. Se obtiene este resultado ya que en los valores numericos la a viene antes que la b, por 
#lo tanto si es cierto que seria menor.

#11. print(&quot;Z&quot; &lt; &quot;a&quot;)
print("z" < "a")
#False. Al igual que antes, a viene antes que z entonces a representa un numero 
#más pequeño que z.

#12. print(&quot;Casa&quot; &gt; &quot;casa&quot;)
print("Casa" > "casa")
#False. En el caso de mayusculas y minusculas, las mayusculas estan representadas antes que las minusculas, 
#entonces aunque sea la misma palabra su valor es distinto.

#13. print(&quot;Python&quot; &gt; &quot;Py&quot;)
print("Python" > "Py")
#True. En este caso, al tener más digitos, su valor total sería más grande.

#Explica en tus palabras por qué se obtienen esos resultados.
