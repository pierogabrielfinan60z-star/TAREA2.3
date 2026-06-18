#Fecha:18-6-2026
#Auto: Piero Garcia
#Tema : cadenas slicing

#En la siguiente cadena "Bienvenidos al mundo de programación en Python", 
# use slicing de cadenas para crear una nueva cadena con el siguiente contenido "Bienvenidos al mundo Python"
 
cadena = "Bienvenidos al mundo de programacion en Python"
parte_uno = cadena[0:21]
print(f"la primera parte es:'{parte_uno}'")
parte_dos = cadena[-6:]
print(f"la segunda parte(con indice negativo) es : '{parte_dos}'")
parte_tres = cadena [41:]
print(f"la segunda parte (con indice positivo) es: '{parte_tres}'")
nueva_cadena = parte_uno + parte_dos
print(f"la cadena final es '{nueva_cadena}'" )