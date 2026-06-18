#Fecha:17-6-2026
#Auto: Piero Garcia
#Tema :formateo de cadenas , modo tradicional

nombre = "Ana"
apellido = "Zambrano"
lenguaje = "Javascript"
cadena_formateada = "hola, n mi nombre es %s %s, y me gusta programar en %s." %(nombre, apellido , lenguaje)
print(cadena_formateada)

#cadenas y numero
radio = 10
pi = 3.1416
area = pi * ( radio**2)
nombre = 'Juan'
cadena_formateada = "hola %s ,el area del circulo de radio %d es %f" %(nombre,radio, area )
print()
print(cadena_formateada)

#Listadecadenas
ciudades =['Esmeraldas' , 'Quito' , 'Cuenca']
cadena_formateada = "Estas son ciudades de Ecuador : %s " %(ciudades)
print()
print(cadena_formateada)