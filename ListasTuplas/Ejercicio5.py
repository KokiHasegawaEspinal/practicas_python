#Ejercicio 5
#Escribir un programa que almacene en una
#lista los números del 1 al 10 y los muestre
#por pantalla en orden inverso separados por comas.

#numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#for numero in range (-10, -1, 1):
#    print(numero)

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#for i in range (1, 11):
#for a in range (1, 11):
for numero in numeros:
    if numero < 10:
        print (numeros[-numero], end=", ")
    else:
        print (numeros[-numero])