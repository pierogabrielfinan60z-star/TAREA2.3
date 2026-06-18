#Fecha:18-6-2026
#Auto: Piero Garcia
#Tema : indice de cadenas 
 #Transforme la cadena "fundamentos de programación" en "Fundamentos DE Programación". 
 # Use el índice de las cadenas.
cadena = "fundamentos de programacion"
longitud = len(cadena)
print(f"la longuitud total es: {longitud}")
letra_F = cadena [0].upper()
letra_P = cadena[15]
cadena_final = letra_F + cadena[1:11] + cadena[11:15].upper() + letra_P + cadena[16:]
print(f"cadena_final: {cadena_final}")