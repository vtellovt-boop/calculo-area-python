#Calcular area de un circulo teniendo el radio
import math

#Paso 1: Pedir al usuario el radio
#Mostrar mensaje: "Por favor, ingrese el radio del círculo: "
#Leer el dato ingresado y asignarlo a variable radio
radio = float(input ("Por favor, ingrese el radio del círculo: "))


#Paso 2: calcular el área del círculo usando la fórmula area = pi*radio^2
#Definir y asignar a la variable area el resultado de pi*radio^2
area = math.pi * (radio**2)


#Paso 3: mostrar al usuario el área calculada
#Mostrar mensaje: "El área del círculo con radio",radio,"es:",area
print("El área del círculo con radio",radio,"es:",area)