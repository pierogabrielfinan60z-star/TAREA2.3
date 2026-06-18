#Fecha:18-6-2026
#Auto: Piero Garcia
#Tema : indice de cadenas y cadena de caracteres
#Use índice de cadenas para invertir la siguiente palabra: "PUCESE".
#  El resultado esperado será "ESECUP". Luego pida una cadena de caracteres por teclado, 
# y usando un bucle while/for e índice de cadenas, invierta esa cadena.

cadena= input("INGRESA UNA PALABRA:")
longitud = len(cadena)
print(f"la longitud de la cadena es {longitud}")
invertida =""
for i in range(longitud -1, -1, -1):
    letra_actual = cadena[i]
    invertida = invertida + letra_actual
print(f"la palabra invertida es {invertida}")