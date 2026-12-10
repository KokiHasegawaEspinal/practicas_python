#Ejercicio 4
#Escribir un programa que pregunte al usuario los números
#ganadores de la lotería primitiva, los almacene en una
#lista y los muestre por pantalla ordenados de menor a mayor.

numeros_loteria = input("Ingresa 5 números de la lotería primitiva: ")
numeros_ganadores = []
print("=x"*20)
print(numeros_loteria)
print("=x"*20)
#numeros_ganadores.append(numeros_loteria)
print(f"Cantidad de caracteres de numeros loteria es: {len(numeros_loteria)}")
#numeros_ganadores = int(numeros_ganadores)

print("="*30)
separar_numeros = numeros_loteria.split(",")
print(separar_numeros)
print("=x"*20)
print(f"Cantidad de números de separar_números es: {len(separar_numeros)}")
print("="*30)

for separar in separar_numeros:
    guardar_numero=int(separar)
    print(guardar_numero)
    numeros_ganadores.append(guardar_numero)
    
mostrar_numero = numeros_ganadores.sort()
print(mostrar_numero)
print("="*30)
print("Los números ordenados son:")
for mostrar in numeros_ganadores:
    print(mostrar)

#cesta = []
#cesta.append("pan, leche")
#cesta.append("pan")
#cesta.append("leche")
#print(*cesta)
#print(len(cesta))
#print(cesta)
#print("*****************")
#cesta_split=cesta.split(", ")
#print(cesta_split)
#for cestas in cesta_split:
#    print(cestas)



#colores = "rojo,azul,verde". Separa los colores,
#guarda la lista resultante en lista_colores y
#escribe un for que muestre un color por línea.
#print("=========================")
#colores = "rojo, azul, verde"
#print(colores)
#lista_colores=colores.split(", ")
#print(lista_colores)
#for color in lista_colores:
#    print(color)