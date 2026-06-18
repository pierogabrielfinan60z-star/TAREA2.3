#Fecha:18-6-2026
#Auto: Piero Garcia
#Tema :  cadena de caracteres
# La cadena de caracteres siguiente contiene números y letras: "1bc89x3m". 
# Usando desempaquetado de caracteres, sume solo los valores numéricos que se encuentran en la cadena.
#  Para este ejercicio el valor esperado es 21. Ayúdese con la función isdigit(). 
# A continuación, defina que hace la función isdigit() y que hace la función isnumeric().
#  Además investigue: Cual es la diferencia entre estas dos funciones.
#  Use comentarios para escribir el texto de las funciones investigadas.
cadena = "1bc89x3m"
a, b, c, d, e, f, g, h = cadena
suma = 0
lista_caracteres = [a, b, c, d, e, f, g, h]
for caracter in lista_caracteres:
    if caracter.isdigit():
        suma = suma + int(caracter)
print(f"la suma de los valores numericos es: {suma}")

#INVESTIGACIÓN DE FUNCIONES:- isdigit(): Devuelve True si todos los caracteres de la cadena son dígitos (0-9).
# Es muy estricto y solo funciona con números arábigos.
# isnumeric(): Devuelve True si todos los caracteres son numéricos. 
# Es más amplio que isdigit(): incluye dígitos, pero también fracciones, 
# números en superíndice y otros símbolos numéricos de Unicode.
# DIFERENCIA: 
# isdigit()' se limita a los números del 0 al 9. 'isnumeric()' permite reconocer 
# representaciones numéricas más complejas (como '½' o '²'), las cuales 
# 'isdigit()' marcaría como False.
# """