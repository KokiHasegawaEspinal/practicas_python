#Ejercicio 6
#Escribir un programa que almacene las asignaturas de un curso (por ejemplo Matemáticas,
#Física, Química, Historia y Lengua) en una lista, pregunte al usuario la nota que ha
#sacado en cada asignatura y elimine de la lista las asignaturas aprobadas.

#Al final el programa debe mostrar por pantalla las asignaturas que el usuario tiene que repetir.

asignaturas=["Matemáticas", "Física", "Química", "Historia", "Lengua"]
print(len(asignaturas))
print("="*20)
notas_asignaturas=[]
for asignatura in asignaturas:
    nota_usuario = int(input(f"Qué nota has sacado en {asignatura}: "))
    notas_asignaturas.append(nota_usuario)
print("="*20)
print(notas_asignaturas)
print("#"*20)
print("#"*20)
for i in range(len(notas_asignaturas)-1, -1, -1):
    if notas_asignaturas[i] < 11:
        print(f"Desaprobaste {asignaturas[i]} con {notas_asignaturas[i]} ")
    else:
        print(f"Aprobaste {asignaturas[i]} con {notas_asignaturas[i]}")
#       asignaturas.pop(i) & notas_asignaturas.pop(i)
        asignaturas.pop(i)
        notas_asignaturas.pop(i)
        
print(f"Debes repetir las siguientes asignaturas: {(', ').join(asignaturas)}")
print("#"*20)
print("#"*20)
print(*asignaturas, sep=", ")
print("#"*20)
print("#"*20)

#for asignatura in asignaturas:
    
