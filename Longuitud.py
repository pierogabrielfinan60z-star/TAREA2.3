#Fecha:17-6-2026
#Auto: Piero Garcia
#Tema : concatenacion de cadenas de caracteres

nombres = "Juan"
apellidos = "Andrade"
edad = "21"
espacio = "  "
peso = "70"
cadena_peso = " Y peso" + str(peso) + " kilogramo "
cadena_concatenada = "soy" + nombres + espacio + apellidos + "  y tengo " + edad + "años"
print (cadena_concatenada, " , longuitud: ", len (cadena_concatenada))
print(cadena_peso , "longuitud: " ,len (cadena_peso))

 #33> 20
print(len(cadena_concatenada) > len(cadena_concatenada)) #true
